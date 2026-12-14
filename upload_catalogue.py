#!/usr/bin/env python3
"""Catalogue of real uploads and the due time for the next one.

The fixed clock is gone. Each upload records the moment it actually went
out; the next upload is due 24h30m later (a 30-minute step each day) while
the best-time finder is scanning. Once the finder locks a time, uploads
are due at that New York wall-clock time instead.

CLI (used by auto_clip.yml):
  python3 upload_catalogue.py due [--catalogue F]  -> ok=true only when due
  python3 upload_catalogue.py status               -> prints last upload + due
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

CATALOGUE = Path(__file__).resolve().parent / "upload_catalogue.json"
HISTORY = Path(__file__).resolve().parent / "upload_history.json"
ET = ZoneInfo("America/New_York")
SCAN_STEP = timedelta(hours=24, minutes=30)  # 30 minutes later every day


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
                    "time_of_day": local.strftime("%H:%M"), "views_24h": None, "marked": None,
                    "status": rec.get("status", "uploaded")})
    if out:
        _save(out, path)
    return out


def last_upload(records=None, path=CATALOGUE):
    records = seed_from_history(path=path) if records is None else records
    real = [r for r in records if _real(r)]
    if not real:
        return None
    return max(real, key=lambda r: r.get("timestamp", ""))


def _recommended_slot():
    try:
        from upload_time_tuner import recommended_slot
        return recommended_slot()
    except Exception:
        return None


def due_at(now=None, path=CATALOGUE):
    """When the next upload is due, in aware UTC."""
    now = _aware(now)
    last = last_upload(path=path)
    if not last:
        return now
    last_ts = _parse(last.get("timestamp", ""))
    locked = _recommended_slot()
    if locked:
        h, m = int(locked[0]), int(locked[1])
        local = last_ts.astimezone(ET)
        cand = datetime(local.year, local.month, local.day, h, m, tzinfo=ET).astimezone(timezone.utc)
        # Next occurrence strictly after the last upload, at least 12h away
        # so a locked time can never produce two uploads in one day.
        while cand <= last_ts or cand - last_ts < timedelta(hours=12):
            cand += timedelta(days=1)
        return cand
    return last_ts + SCAN_STEP


def due_decision(now=None, path=CATALOGUE):
    now = _aware(now)
    due = due_at(now, path)
    if now >= due:
        return {"ok": True, "state": "due", "due_at": due.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "reason": "next upload is due"}
    return {"ok": False, "state": "early", "due_at": due.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "wait_seconds": int((due - now).total_seconds()),
            "reason": f"next upload due at {due.strftime('%Y-%m-%dT%H:%M:%SZ')}"}


def record_upload(video_id, title, published_at=None, path=CATALOGUE, history_path=HISTORY):
    ts = _aware(published_at)
    records = seed_from_history(path=path)
    local = ts.astimezone(ET)
    records.append({"video_id": str(video_id), "title": title, "timestamp": ts.isoformat(),
                    "time_of_day": local.strftime("%H:%M"), "views_24h": None, "marked": None,
                    "status": "uploaded"})
    _save(records, path)


def record_views(video_id, views_24h, path=CATALOGUE, tuner_path=None):
    """Update the 24h view count, then let the tuner mark/reset/lock."""
    records = seed_from_history(path=path)
    for rec in records:
        if str(rec.get("video_id")) == str(video_id):
            rec["views_24h"] = views_24h
            rec["marked"] = bool(views_24h and views_24h >= 2000)
    _save(records, path)
    try:
        from upload_time_tuner import record_observation
        entry = {"video_id": str(video_id), "views_24h": views_24h}
        for rec in records:
            if str(rec.get("video_id")) == str(video_id):
                entry["timestamp"] = rec.get("timestamp")
                break
        kw = {"path": tuner_path} if tuner_path is not None else {}
        return record_observation(entry, **kw)
    except Exception as exc:
        print(f"⚠️ best-time sample skipped ({exc})", flush=True)
        return None


def _write_output(key, value):
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"{key}={value}\n")


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("command", nargs="?", default="status", choices=["due", "status"])
    ap.add_argument("--catalogue", default=str(CATALOGUE))
    args = ap.parse_args(argv)
    if args.command == "due":
        d = due_decision(path=Path(args.catalogue))
        print(f"📅 {d['state']}: {d['reason']}")
        _write_output("ok", "true" if d["ok"] else "false")
        _write_output("state", d["state"])
        _write_output("due_at", d["due_at"])
    else:
        last = last_upload(path=Path(args.catalogue))
        print(f"last upload: {last['timestamp'] if last else 'none'}")
        print(f"next due:    {due_at(path=Path(args.catalogue)).strftime('%Y-%m-%dT%H:%M:%SZ')}")
        print(f"locked slot: {_recommended_slot() or 'scanning'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
