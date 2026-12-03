#!/usr/bin/env python3
"""
Fixed daily upload slot: 1:00 PM America/New_York (EST or EDT), +/- 20 min.

GitHub cron is UTC only, so auto_clip.yml schedules two triggers one hour
before the slot in each season and lets only the right one through:
  EDT (UTC-4): 1:00 PM ET = 17:00 UTC -> pipeline trigger '0 16 * * *'
  EST (UTC-5): 1:00 PM ET = 18:00 UTC -> pipeline trigger '0 17 * * *'
The pipeline (download + render) runs during that hour, and the uploader
then waits for the slot before checking the Candle Gate and uploading, so
spacing, live Layer 1/2, history and dedupe are all evaluated at slot time.

Pure helpers take an explicit `now` (timezone aware) so they are testable.

CLI (used by the workflow):
  python3 upload_slot.py cron           -> prints the trigger cron for today
  python3 upload_slot.py due-ok ISO     -> timer_ok=true|false (can a re-check
                                           due at ISO still make today's slot?)
  python3 upload_slot.py status         -> prints where now sits vs the slot
"""

import os
import sys
import time
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

SLOT_TZ = ZoneInfo("America/New_York")
SLOT_HOUR = 13
SLOT_MINUTE = 0
SLOT_TOLERANCE = timedelta(minutes=20)
PIPELINE_LEAD = timedelta(hours=1)  # trigger fires this long before the slot
MAX_SLOT_WAIT_SECONDS = 3 * 3600   # never park a job longer than this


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


def _write_output(key, value):
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"{key}={value}\n")


def main(argv) -> int:
    cmd = argv[1] if len(argv) > 1 else "status"
    if cmd == "cron":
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
