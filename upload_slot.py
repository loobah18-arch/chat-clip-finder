#!/usr/bin/env python3
"""
Fixed daily upload slot: 1:00 PM America/New_York (EST or EDT), +/- 20 min.

GitHub cron is UTC only and GitHub drops or delays scheduled runs (top-of-hour
crons are the worst hit), so auto_clip.yml runs frequent quick checks
(every 10 minutes, 14:07-18:57 UTC) and the clock guard (`clock_decision`)
accepts any run that starts inside today's pre-slot window (New York calendar
day):
  window = [slot - 3h, slot + 20 min (+5 min start-up grace)]
  EST (UTC-5): slot 18:00 UTC -> window 15:00-18:25 UTC
  EDT (UTC-4): slot 17:00 UTC -> window 14:00-17:25 UTC
A check more than 3h early, or one the spacing gate holds, exits in seconds and
a later cron check runs the pipeline -- there is no long-sleeping timer job. A
run on an ET day that already has an upload is skipped (no double upload when cron and
dispatch both land). GitHub often starts checks many hours late, so a run that
starts up to 12h after a slot that has no upload yet still runs as a same-day
catch-up (including after ET midnight, for yesterday's slot) instead of
skipping the day; the 24h spacing gate and same-day dedupe still apply, and
the best-time tuner only learns from on-slot uploads. The pipeline (download + render) runs inside the window
and the uploader waits for the slot (--wait-for-slot, at most 3h) before the
Candle Gate and the upload, so spacing, Layer 1/2, history and dedupe are all
evaluated at slot time.

Pure helpers take an explicit `now` (timezone aware) so they are testable.

CLI (used by the workflow):
  python3 upload_slot.py clock [--history F ...]
                                        -> ok output (pre-slot window + same-day
                                           dedupe); early checks exit in seconds
  python3 upload_slot.py cron           -> legacy: the cron 1h before today's slot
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
LATE_START_GRACE = timedelta(minutes=5)  # runner queue/start-up jitter for a check due at slot+20
LATE_CATCHUP_WINDOW = timedelta(hours=12)  # a run starting this long after an unused slot still uploads that day


def _tuned_slot():
    """Best-upload-time (self-tuning) slot. Default stays 13:00 ET unless confidently locked."""
    # Explicit env override wins.
    raw = (os.environ.get("PUBLISH_SLOT_ET", "") or "").strip()
    if raw:
        try:
            hh, mm = raw.split(":", 1)
            h, m = int(hh), int(mm)
            if 0 <= h < 24 and 0 <= m < 60:
                return h, m
        except ValueError:
            pass
    try:
        from upload_time_tuner import recommended_slot
        h, m = recommended_slot()
        return int(h), int(m)
    except Exception:
        return SLOT_HOUR, SLOT_MINUTE


def _aware(now):
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    return now


def slot_for(now=None) -> datetime:
    """Today's (New York calendar day) upload slot, as an aware UTC datetime.
    Uses self-tuned slot when confidently locked; otherwise fixed 1:00 PM ET."""
    local = _aware(now).astimezone(SLOT_TZ)
    h, m = _tuned_slot()
    slot_local = datetime(local.year, local.month, local.day, h, m, tzinfo=SLOT_TZ)
    return slot_local.astimezone(timezone.utc)


def _recent_slot(now):
    """(slot, now_for_that_day) of the most recent slot within the catch-up
    window, else (None, None). Covers a run GitHub starts hours late, even
    after ET midnight (that run belongs to yesterday's slot)."""
    now = _aware(now)
    slot = slot_for(now)
    if now >= slot:
        return slot, now
    y_now = now - timedelta(days=1)
    y_slot = slot_for(y_now)
    if y_slot <= now <= y_slot + LATE_CATCHUP_WINDOW:
        return y_slot, y_now
    return None, None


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
    recent, _ = _recent_slot(now)
    ref = recent or slot
    if now < ref:
        state, wait = "early", int((ref - now).total_seconds())
    elif now <= ref + SLOT_TOLERANCE:
        state, wait = "in_window", 0
    else:
        state, wait = "late", 0
    return {"state": state, "wait_seconds": wait, "slot_at": ref.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "minutes_late": max(int((now - ref).total_seconds() // 60), 0)}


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
    run   -> inside [slot - 3h, slot + 20m + grace], or a late catch-up: up to
             LATE_CATCHUP_WINDOW after a slot with no upload that ET day
             (GitHub starts checks hours late; upload instead of skipping)
    early -> more than 3h before the slot: exit in seconds; a later frequent
             cron check starts the pipeline (no long-sleeping timer)
    skip   -> already uploaded on the slot's ET day, or past the catch-up window"""
    now = _aware(now)
    slot = slot_for(now)
    base = {"slot_at": slot.strftime("%Y-%m-%dT%H:%M:%SZ")}
    done = uploads_on_slot_day(history_paths, now)
    if done:
        return {**base, "state": "skip", "ok": False,
                "reason": f"already uploaded on this ET day ({', '.join(done)}); no second upload"}
    recent, recent_now = _recent_slot(now)
    if recent is not None and recent != slot:
        done_recent = uploads_on_slot_day(history_paths, recent_now)
        if done_recent:
            base = {**base, "slot_at": recent.strftime("%Y-%m-%dT%H:%M:%SZ")}
            return {**base, "state": "skip", "ok": False,
                    "reason": f"already uploaded on the catch-up day ({', '.join(done_recent)}); no second upload"}
    if recent is not None and now > recent + SLOT_TOLERANCE + LATE_START_GRACE:
        return {**base, "slot_at": recent.strftime("%Y-%m-%dT%H:%M:%SZ"), "state": "run", "ok": True,
                "reason": f"late catch-up: started {int((now - recent).total_seconds() // 60)}m after the "
                          f"slot with no upload that day; uploading instead of skipping the day"}
    if now < slot - PRE_SLOT_WINDOW:
        return {**base, "state": "early", "ok": False,
                "reason": f"{int((slot - now).total_seconds() // 60)}m before the 1 PM ET slot, outside the "
                          f"{int(PRE_SLOT_WINDOW.total_seconds() // 3600)}h pre-slot window; this quick check "
                          f"exits, a later cron check starts the pipeline"}
    if now <= slot + SLOT_TOLERANCE + LATE_START_GRACE:
        return {**base, "state": "run", "ok": True,
                "reason": "inside today's 1 PM ET pre-slot window"}
    return {**base, "state": "skip", "ok": False,
            "reason": f"{int((now - (recent or slot)).total_seconds() // 60)}m past the last unused slot; "
                      f"tomorrow's checks take it"}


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
        _write_output("state", d["state"])
    elif cmd == "cron":
        print(trigger_cron())
    elif cmd == "status":
        print(slot_status())
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
