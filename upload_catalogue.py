#!/usr/bin/env python3
"""Catalogue of real uploads and the due time for the next one.

Scheduling is anchored to a *target slot* (a New York half-hour such as
"14:30"), never to the moment an upload happened to go out. While the
best-time finder is scanning, each upload's target is the previous target
+ 30 minutes, on the first day that keeps at least MIN_GAP since the last
real upload. A late GitHub cron, a slow render or a Candle Gate pause can
delay one upload, but it can no longer push the whole chain later.

Once the finder locks a slot, every upload targets that slot.

The workflow starts rendering LEAD before the due time and the uploader
waits (``wait``) until the due time, so the Short goes out on the slot.

CLI (used by auto_clip.yml):
  python3 upload_catalogue.py due [--lead-minutes N]  -> ok=true when due-lead has passed
  python3 upload_catalogue.py wait [--max-wait S]     -> sleep until the due time
  python3 upload_catalogue.py sample-views            -> record 24h views of past uploads
  python3 upload_catalogue.py status
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

CATALOGUE = Path(__file__).resolve().parent / "upload_catalogue.json"
HISTORY = Path(__file__).resolve().parent / "upload_history.json"
ET = ZoneInfo("America/New_York")
SCAN_STEP = timedelta(minutes=30)        # target moves 30 minutes later every upload
MIN_GAP = timedelta(hours=23)            # never two uploads closer than this
DEFAULT_LEAD = timedelta(minutes=90)     # start rendering this long before the slot
SLOT_MATCH = timedelta(minutes=30)       # upload within this of its target counts for that slot
VIEW_AGE = timedelta(hours=24)           # views are judged at 24h
VIEW_EXACT_WINDOW = timedelta(hours=2)   # sampled within 24h..26h counts as exact
VIEW_MAX_AGE = timedelta(hours=48)       # later than this the 24h number is too unreliable to use


def _aware(value):
    if value is None:
        return datetime.now(timezone.utc)
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value


def _parse(raw):
    ts = str(raw or "").strip()
    if not ts:
        raise ValueError("empty timestamp")
    if ts.endswith("Z"):
        ts = ts[:-1] + "+00:00"
    dt = datetime.fromisoformat(ts)
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def _slot_of(dt):
    """Nearest New York half-hour slot ("HH:MM") for an aware datetime."""
    local = dt.astimezone(ET)
    total = local.hour * 60 + local.minute
    total = int(round(total / 30.0)) * 30 % (24 * 60)
    return f"{total // 60:02d}:{total % 60:02d}"


def _slot_minutes(slot):
    h, m = str(slot).split(":", 1)
    return int(h) * 60 + int(m)


def _add_slot(slot, delta=SCAN_STEP):
    total = (_slot_minutes(slot) + int(delta.total_seconds() // 60)) % (24 * 60)
    return f"{total // 60:02d}:{total % 60:02d}"


def _save(records, path=CATALOGUE):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    _tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    _tmp.write_text(json.dumps(records[-200:], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(_tmp, path)


def _real(rec):
    if not isinstance(rec, dict):
        return False
    vid = str(rec.get("video_id") or rec.get("youtube_id") or "")
    if not vid or vid.startswith("dry_run"):
        return False
    return rec.get("status") in {"uploaded", "published"} or bool(rec.get("published", False))


def seed_from_history(history_path=HISTORY, path=CATALOGUE):
    """First run: build the catalogue from upload_history.json. Later runs
    keep their own copy (it also stores finder samples)."""
    path = Path(path)
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            return []
    try:
        records = json.loads(Path(history_path).read_text(encoding="utf-8"))
    except Exception:
        records = []
    out = []
    for rec in records if isinstance(records, list) else []:
        if not _real(rec):
            continue
        try:
            ts = _parse(rec.get("timestamp", ""))
        except Exception:
            continue
        local = ts.astimezone(ET)
        out.append({"video_id": rec.get("video_id") or rec.get("youtube_id"),
                    "title": rec.get("title", ""), "timestamp": ts.isoformat(),
                    "time_of_day": local.strftime("%H:%M"), "target_slot": _slot_of(ts),
                    "views_24h": None, "marked": None,
                    "status": rec.get("status", "uploaded")})
    if out:
        _save(out, path)
    return out


def load(path=CATALOGUE):
    return seed_from_history(path=path)


def last_upload(records=None, path=CATALOGUE):
    records = seed_from_history(path=path) if records is None else records
    real = [r for r in records if _real(r)]
    if not real:
        return None
    return max(real, key=lambda r: _parse(r.get("timestamp", "")))


def _recommended_slot():
    try:
        from upload_time_tuner import recommended_slot
        return recommended_slot()
    except Exception:
        return None


def _target_of(rec):
    slot = rec.get("target_slot")
    if slot and ":" in str(slot):
        return str(slot)
    return _slot_of(_parse(rec.get("timestamp", "")))


def next_target_slot(path=CATALOGUE, records=None):
    """The slot the next upload aims for ("HH:MM" New York)."""
    locked = _recommended_slot()
    if locked:
        return f"{int(locked[0]):02d}:{int(locked[1]):02d}"
    last = last_upload(records=records, path=path)
    if not last:
        return None
    return _add_slot(_target_of(last))


def _next_occurrence(slot, not_before):
    """First datetime at New York wall time `slot` that is >= not_before."""
    h, m = (int(x) for x in slot.split(":", 1))
    local = not_before.astimezone(ET)
    cand = datetime(local.year, local.month, local.day, h, m, tzinfo=ET)
    for _ in range(3):
        if cand.astimezone(timezone.utc) >= not_before:
            return cand.astimezone(timezone.utc)
        # step a calendar day in New York time (DST-safe)
        d = (cand.date() + timedelta(days=1))
        cand = datetime(d.year, d.month, d.day, h, m, tzinfo=ET)
    return cand.astimezone(timezone.utc)


def due_at(now=None, path=CATALOGUE):
    """When the next upload is due, in aware UTC."""
    now = _aware(now)
    last = last_upload(path=path)
    if not last:
        return now
    last_ts = _parse(last.get("timestamp", ""))
    slot = next_target_slot(path=path)
    return _next_occurrence(slot, last_ts + MIN_GAP)


def due_decision(now=None, path=CATALOGUE, lead=timedelta(0)):
    now = _aware(now)
    due = due_at(now, path)
    start = due - lead
    base = {"due_at": due.strftime("%Y-%m-%dT%H:%M:%SZ"), "slot": next_target_slot(path=path) or ""}
    if now >= start:
        return {**base, "ok": True, "state": "due",
                "reason": f"next upload due at {base['due_at']} (slot {base['slot']} ET); rendering now"}
    return {**base, "ok": False, "state": "early", "wait_seconds": int((start - now).total_seconds()),
            "reason": f"next upload due at {base['due_at']} (slot {base['slot']} ET); "
                      f"render starts {int(lead.total_seconds() // 60)} min before"}


def wait_until_due(max_wait=7200, path=CATALOGUE, now_fn=None, sleep_fn=time.sleep):
    """Sleep until the due time (at most max_wait seconds). Returns seconds slept."""
    now_fn = now_fn or (lambda: datetime.now(timezone.utc))
    due = due_at(now_fn(), path)
    remaining = (due - now_fn()).total_seconds()
    if remaining <= 0:
        return 0
    remaining = min(remaining, max_wait)
    print(f"⏳ Holding the finished Short until its slot ({due.strftime('%Y-%m-%dT%H:%M:%SZ')}), "
          f"{int(remaining // 60)} min...", flush=True)
    slept = 0
    while slept < remaining:
        step = min(600, remaining - slept)
        sleep_fn(step)
        slept += step
    return int(slept)


def record_upload(video_id, title, published_at=None, path=CATALOGUE, history_path=HISTORY, game=""):
    ts = _aware(published_at)
    records = seed_from_history(path=path)
    target = next_target_slot(path=path, records=records) or _slot_of(ts)
    local = ts.astimezone(ET)
    records.append({"video_id": str(video_id), "title": title, "timestamp": ts.isoformat(),
                    "time_of_day": local.strftime("%H:%M"), "target_slot": target,
                    "game": game or "", "views_24h": None, "marked": None,
                    "status": "uploaded"})
    _save(records, path)


def tuner_slot(rec):
    """Slot a sample counts for: its target when it went out on time,
    otherwise the half-hour it really went out in."""
    ts = _parse(rec.get("timestamp", ""))
    target = _target_of(rec)
    actual = _slot_minutes(_slot_of(ts))
    local = ts.astimezone(ET)
    exact = local.hour * 60 + local.minute
    diff = abs(exact - _slot_minutes(target))
    diff = min(diff, 24 * 60 - diff)
    if diff <= SLOT_MATCH.total_seconds() // 60:
        return target
    return f"{actual // 60:02d}:{actual % 60:02d}"


def record_views(video_id, views_24h, path=CATALOGUE, tuner_path=None, estimated=False, age_hours=None):
    """Store the 24h view count, then let the tuner mark/reset/lock."""
    records = seed_from_history(path=path)
    entry = None
    for rec in records:
        if str(rec.get("video_id")) == str(video_id):
            rec["views_24h"] = views_24h
            rec["views_estimated"] = bool(estimated)
            if age_hours is not None:
                rec["views_age_hours"] = round(float(age_hours), 2)
            rec["marked"] = bool(views_24h and views_24h >= 2000)
            entry = {"video_id": str(video_id), "views_24h": views_24h,
                     "timestamp": rec.get("timestamp"), "slot": tuner_slot(rec)}
    _save(records, path)
    if entry is None:
        return None
    try:
        from upload_time_tuner import record_observation
        kw = {"path": tuner_path} if tuner_path is not None else {}
        return record_observation(entry, **kw)
    except Exception as exc:
        print(f"⚠️ best-time sample skipped ({exc})", flush=True)
        return None


def views_due(now=None, path=CATALOGUE):
    """Uploads that are >=24h old and have no 24h view count yet."""
    now = _aware(now)
    out = []
    for rec in seed_from_history(path=path):
        if not _real(rec) or rec.get("views_24h") is not None:
            continue
        try:
            ts = _parse(rec.get("timestamp", ""))
        except Exception:
            continue
        age = now - ts
        # Skip ancient uploads that predate the finder (no fair 24h number).
        if VIEW_AGE <= age <= VIEW_MAX_AGE:
            out.append((rec, age))
    return out


def views_at_24h(views, age):
    """Exact when sampled within 24-26h; otherwise scaled back to 24h
    (linear, which slightly flatters a late sample less than raw totals)."""
    hours = age.total_seconds() / 3600.0
    if age <= VIEW_AGE + VIEW_EXACT_WINDOW:
        return int(views), False
    return int(round(views * 24.0 / max(hours, 24.0))), True


def sample_views(client=None, now=None, path=CATALOGUE, tuner_path=None):
    """Read the view count of every upload that just passed 24h."""
    pending = views_due(now, path)
    if not pending:
        print("📊 No upload is waiting for its 24h view count.", flush=True)
        return 0
    if client is None:
        from youtube_uploader import youtube_client
        client = youtube_client()
    ids = [str(r["video_id"]) for r, _ in pending]
    resp = client.videos().list(part="statistics", id=",".join(ids)).execute()
    stats = {it["id"]: int(it.get("statistics", {}).get("viewCount", 0)) for it in resp.get("items", [])}
    done = 0
    for rec, age in pending:
        vid = str(rec["video_id"])
        if vid not in stats:
            continue
        v24, est = views_at_24h(stats[vid], age)
        print(f"📊 {vid}: {stats[vid]} views at {age.total_seconds() / 3600:.1f}h -> "
              f"{v24} at 24h{' (estimated)' if est else ''}", flush=True)
        record_views(vid, v24, path=path, tuner_path=tuner_path, estimated=est,
                     age_hours=age.total_seconds() / 3600.0)
        done += 1
    return done


def _write_output(key, value):
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"{key}={value}\n")


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("command", nargs="?", default="status",
                    choices=["due", "status", "wait", "sample-views"])
    ap.add_argument("--catalogue", default=str(CATALOGUE))
    ap.add_argument("--lead-minutes", type=int, default=int(DEFAULT_LEAD.total_seconds() // 60))
    ap.add_argument("--max-wait", type=int, default=7200)
    args = ap.parse_args(argv)
    path = Path(args.catalogue)
    if args.command == "due":
        d = due_decision(path=path, lead=timedelta(minutes=args.lead_minutes))
        print(f"📅 {d['state']}: {d['reason']}")
        _write_output("ok", "true" if d["ok"] else "false")
        _write_output("state", d["state"])
        _write_output("due_at", d["due_at"])
    elif args.command == "wait":
        wait_until_due(max_wait=args.max_wait, path=path)
    elif args.command == "sample-views":
        try:
            sample_views(path=path)
        except Exception as exc:  # never break the cheap check
            print(f"⚠️ 24h view sampling skipped ({exc})", flush=True)
    else:
        last = last_upload(path=path)
        print(f"last upload: {last['timestamp'] if last else 'none'}")
        print(f"next slot:   {next_target_slot(path=path) or 'any'} ET")
        print(f"next due:    {due_at(path=path).strftime('%Y-%m-%dT%H:%M:%SZ')}")
        print(f"locked slot: {_recommended_slot() or 'scanning'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
