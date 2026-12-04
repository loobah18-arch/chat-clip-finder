#!/usr/bin/env python3
"""
Fixed daily upload slot: 1:00 PM America/New_York (EST or EDT), +/- 20 min.

GitHub cron is UTC only and GitHub drops or delays scheduled runs (top-of-hour
crons are the worst hit), so auto_clip.yml schedules several off-the-hour
triggers ('23 15', '47 15', '23 16', '47 16' UTC) and the clock guard
(`clock_decision`) accepts any run that starts inside today's pre-slot window
(New York calendar day):
  window = [slot - 3h, slot + 20 min (+5 min start-up grace)]
  EST (UTC-5): slot 18:00 UTC -> window 15:00-18:25 UTC
  EDT (UTC-4): slot 17:00 UTC -> window 14:00-17:25 UTC
A run more than 3h early is handed off to the workflow's exact_due_timer,
which sleeps and re-dispatches (slot_run=true) 1h before the slot; a run past
the window is skipped (tomorrow's run takes it); a run on an ET day that
already has an upload is skipped (no double upload when cron and dispatch
both land). The pipeline (download + render) runs inside the window and the
uploader waits for the slot (--wait-for-slot, at most 3h) before the Candle
Gate and the upload, so spacing, Layer 1/2, history and dedupe are all
evaluated at slot time.

Pure helpers take an explicit `now` (timezone aware) so they are testable.

CLI (used by the workflow):
  python3 upload_slot.py clock [--history F ...]
                                        -> ok / handoff / handoff_seconds outputs
                                           (pre-slot window + same-day dedupe)
  python3 upload_slot.py cron           -> legacy: the cron 1h before today's slot
  python3 upload_slot.py due-ok ISO     -> timer_ok=true|false (can a re-check
                                           due at ISO still make today's slot?)
  python3 upload_slot.py status         -> prints where now sits vs the slot
"""

import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

SLOT_TZ = ZoneInfo("America/New_York")
SLOT_HOUR = 13
SLOT_MINUTE = 0
SLOT_TOLERANCE = timedelta(minutes=20)
PIPELINE_LEAD = timedelta(hours=1)  # trigger fires this long before the slot
MAX_SLOT_WAIT_SECONDS = 3 * 3600   # never park a job longer than this
PRE_SLOT_WINDOW = timedelta(seconds=MAX_SLOT_WAIT_SECONDS)  # earliest accepted run start
LATE_START_GRACE = timedelta(minutes=5)  # runner queue/start-up jitter for a timer due at slot+20
HANDOFF_LEAD = PIPELINE_LEAD       # an early run is re-dispatched this long before the slot
TIMER_MAX_SLEEP_SECONDS = 20400    # exact_due_timer sleep cap (job timeout is 6h); longer waits chain


def _aware(now):
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    return now


def slot_for(now=None) -> datetime:
    """Today's (New York calendar day) 1:00 PM ET slot, as an aware UTC datetime."""
    local = _aware(now).astimezone(SLOT_TZ)
    slot_local = datetime(local.year, local.month, local.day, SLOT_HOUR, SLOT_MINUTE, tzinfo=SLOT_TZ)
    return slot_local.astimezone(timezone.utc)


def trigger_cron(now=None) -> str:
    """The cron line (UTC) that fires PIPELINE_LEAD before today's slot."""
    trig = slot_for(now) - PIPELINE_LEAD
    return f"{trig.minute} {trig.hour} * * *"


def slot_status(now=None) -> dict:
    """Where `now` sits relative to today's slot.
    early     -> wait_seconds until the slot
    in_window -> upload now (slot <= now <= slot + tolerance)
    late      -> past the window (pipeline overran or GitHub delayed the cron)
    """
    now = _aware(now)
    slot = slot_for(now)
    if now < slot:
        state, wait = "early", int((slot - now).total_seconds())
    elif now <= slot + SLOT_TOLERANCE:
        state, wait = "in_window", 0
    else:
        state, wait = "late", 0
    return {"state": state, "wait_seconds": wait, "slot_at": slot.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "minutes_late": max(int((now - slot).total_seconds() // 60), 0)}


def due_ok(due_at, now=None) -> bool:
    """Should the exact-due timer re-dispatch? Only if the re-check is due no
    later than the end of today's slot window; otherwise tomorrow's cron runs it."""
    if isinstance(due_at, str):
        raw = due_at.strip()
        if not raw:
            return False
        due_at = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    due_at = _aware(due_at)
    return due_at <= slot_for(now) + SLOT_TOLERANCE


def wait_for_slot(now_fn=None, sleep_fn=time.sleep, log=print, max_wait=MAX_SLOT_WAIT_SECONDS) -> dict:
    """Block until today's slot. Returns the status dict with `ok`:
    ok=False only when the slot is further away than max_wait (caller defers)."""
    now_fn = now_fn or (lambda: datetime.now(timezone.utc))
    st = slot_status(now_fn())
    if st["state"] == "early":
        if st["wait_seconds"] > max_wait:
            log(f"🕐 1 PM ET slot ({st['slot_at']}) is {st['wait_seconds'] // 60}m away, beyond the "
                f"{max_wait // 60}m cap; deferring to the next scheduled run.")
            return {**st, "ok": False}
        log(f"🕐 Waiting {st['wait_seconds'] // 60}m {st['wait_seconds'] % 60}s for the 1 PM ET slot ({st['slot_at']})...")
        sleep_fn(st["wait_seconds"])
        st = slot_status(now_fn())
        if st["state"] == "early":  # clock skew: finish the last few seconds
            sleep_fn(st["wait_seconds"])
    elif st["state"] == "late":
        log(f"⚠️ {st['minutes_late']}m past the 1 PM ET slot ({st['slot_at']}): pipeline or cron ran late; "
            f"uploading now (gates still apply).")
    else:
        log(f"🕐 Inside the 1 PM ET slot window ({st['slot_at']} +{int(SLOT_TOLERANCE.total_seconds() // 60)}m).")
    return {**st, "ok": True}


def _parse_ts(raw):
    ts = str(raw).strip()
    if ts.endswith("Z"):
        ts = ts[:-1] + "+00:00"
    dt = datetime.fromisoformat(ts)
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def uploads_on_slot_day(history_paths, now=None) -> list:
    """Video ids of real uploads (status uploaded/published, not dry-run) whose
    timestamp falls on today's New York calendar day, across every history file
    given (the run's checkout plus the branch tip). Unreadable files are ignored."""
    day = _aware(now).astimezone(SLOT_TZ).date()
    found = []
    for path in history_paths or ():
        try:
            records = json.loads(Path(path).read_text(encoding="utf-8"))
        except Exception:
            continue
        for rec in records if isinstance(records, list) else []:
            if not isinstance(rec, dict):
                continue
            vid = str(rec.get("video_id") or rec.get("youtube_id") or "")
            if not vid or vid.startswith("dry_run"):
                continue
            if rec.get("status") not in {"uploaded", "published"} and not rec.get("published", False):
                continue
            try:
                when = _parse_ts(rec.get("timestamp", ""))
            except Exception:
                continue
            if when.astimezone(SLOT_TZ).date() == day and vid not in found:
                found.append(vid)
    return found


def clock_decision(now=None, history_paths=()) -> dict:
    """Clock guard for slot-bound runs (schedule, slot_run dispatch, from_timer).
    run     -> start inside [slot - 3h, slot + 20m + grace]: proceed to the gate
    handoff -> more than 3h early: exact_due_timer sleeps handoff_seconds
               (capped per hop, chains) and re-dispatches 1h before the slot
    skip    -> already uploaded this ET day, or past the window"""
    now = _aware(now)
    slot = slot_for(now)
    base = {"slot_at": slot.strftime("%Y-%m-%dT%H:%M:%SZ"), "handoff_seconds": 0, "handoff_at": ""}
    done = uploads_on_slot_day(history_paths, now)
    if done:
        return {**base, "state": "skip", "ok": False, "handoff": False,
                "reason": f"already uploaded on this ET day ({', '.join(done)}); no second upload"}
    if now < slot - PRE_SLOT_WINDOW:
        target = slot - HANDOFF_LEAD
        secs = int((target - now).total_seconds())
        return {**base, "state": "handoff", "ok": False, "handoff": True, "handoff_seconds": secs,
                "handoff_at": target.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "reason": f"{int((slot - now).total_seconds() // 60)}m before the 1 PM ET slot, beyond the "
                          f"{int(PRE_SLOT_WINDOW.total_seconds() // 3600)}h pre-slot window; handing off to the "
                          f"timer to re-dispatch at {target.strftime('%H:%M')} UTC"}
    if now <= slot + SLOT_TOLERANCE + LATE_START_GRACE:
        return {**base, "state": "run", "ok": True, "handoff": False,
                "reason": "inside today's 1 PM ET pre-slot window"}
    return {**base, "state": "skip", "ok": False, "handoff": False,
            "reason": f"{int((now - slot).total_seconds() // 60)}m past today's 1 PM ET slot; "
                      f"tomorrow's run takes it"}


def _write_output(key, value):
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"{key}={value}\n")


def main(argv) -> int:
    cmd = argv[1] if len(argv) > 1 else "status"
    if cmd == "clock":
        rest = argv[2:]
        hist = [rest[i + 1] for i, a in enumerate(rest) if a == "--history" and i + 1 < len(rest)]
        d = clock_decision(history_paths=hist)
        print(f"🕐 New York {datetime.now(SLOT_TZ):%Y-%m-%d %H:%M %Z}; slot {d['slot_at']}: {d['state']} ({d['reason']})")
        _write_output("ok", "true" if d["ok"] else "false")
        _write_output("handoff", "true" if d["handoff"] else "false")
        _write_output("handoff_seconds", d["handoff_seconds"])
        _write_output("handoff_at", d["handoff_at"])
    elif cmd == "cron":
        print(trigger_cron())
    elif cmd == "due-ok":
        ok = False
        try:
            ok = due_ok(argv[2] if len(argv) > 2 else "")
        except Exception as exc:
            print(f"unparseable due_at ({exc})", file=sys.stderr)
        print(f"Re-check due {argv[2] if len(argv) > 2 else '?'}; today's slot {slot_for()}: timer_ok={ok}")
        _write_output("timer_ok", "true" if ok else "false")
    elif cmd == "status":
        print(slot_status())
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
