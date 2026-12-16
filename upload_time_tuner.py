#!/usr/bin/env python3
"""Best-upload-time finder (chat-clip-finder).

Every upload is 30 minutes later than the previous one while scanning. After
48 uploads the whole 24-hour clock is covered. Only uploads that reached
2,000 views in their first 24 hours are marked. The marked time with the
highest average 24h views is locked. If a locked-time video later gets under
1,500 views at 24h, the samples are cleared and a fresh scan starts now.
"""
from __future__ import annotations

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional, Tuple
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
DEFAULT_STATE = Path(__file__).resolve().parent / "upload_time_tuner.json"
CANDIDATES: Tuple[Tuple[int, int], ...] = tuple((h, m) for h in range(24) for m in (0, 30))
SCAN_SLOTS = 48
MARK_THRESHOLD = 2000      # only >=2k views in 24h are marked
RELOCK_FAIL_THRESHOLD = 1500  # locked-time video below this restarts the scan


def _blank() -> Dict[str, Any]:
    return {"version": 2, "locked": False, "recommended": None,
            "samples": {}, "seen": [], "recorded": [], "started_at": None}


def _load(path: Path = DEFAULT_STATE) -> Dict[str, Any]:
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
        if state.get("version") != 2:
            return _blank()
        return state
    except Exception:
        return _blank()


def _save(state: Dict[str, Any], path: Path = DEFAULT_STATE) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    _tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    _tmp.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(_tmp, path)


def _parse(ts: str) -> Optional[datetime]:
    raw = str(ts or "").strip()
    if not raw:
        return None
    if raw.endswith("Z"):
        raw = raw[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(raw)
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def _slot_key(dt: datetime) -> str:
    local = dt.astimezone(ET)
    minute = 0 if local.minute < 30 else 30
    return f"{local.hour:02d}:{minute:02d}"


def _reset(state: Dict[str, Any], now: Optional[datetime] = None) -> None:
    state["locked"] = False
    state["recommended"] = None
    state["samples"] = {}
    state["seen"] = []
    state["recorded"] = []
    state["started_at"] = (now or datetime.now(timezone.utc)).isoformat()


def record_observation(entry: Dict[str, Any], path: Path = DEFAULT_STATE) -> Dict[str, Any]:
    state = _load(path)
    dt = _parse(str(entry.get("timestamp") or entry.get("uploaded_at") or entry.get("published_at") or ""))
    if dt is None:
        return state
    vid = str(entry.get("video_id") or entry.get("youtube_id") or entry.get("id") or "")
    views = entry.get("views_24h")
    if isinstance(views, bool) or not isinstance(views, (int, float)):
        return state
    views = float(views)
    slot = str(entry.get("slot") or "")
    key = slot if re.fullmatch(r"\d{2}:(00|30)", slot) else _slot_key(dt)

    # Once locked, only judge the locked time. GitHub can start a few minutes
    # late and land in the next half-hour bucket, so allow one bucket of slack.
    if state.get("locked"):
        locked_key = str(state.get("recommended") or "")
        if locked_key and ":" in locked_key:
            lh, lm = locked_key.split(":", 1)
            dh, dm = key.split(":", 1)
            diff = abs((int(lh) * 60 + int(lm)) - (int(dh) * 60 + int(dm)))
            if diff > 30 and diff < 24 * 60 - 30:
                return state
        else:
            return state
        if vid and vid in state.get("recorded", []):
            return state
        if vid:
            state.setdefault("recorded", []).append(vid)
        if views < RELOCK_FAIL_THRESHOLD:
            _reset(state, dt)
            _save(state, path)
            print(f"🔓 Locked time underperformed ({views:.0f} views at 24h); scan restarted.", flush=True)
        _save(state, path)
        return state

    if vid and vid in state.get("recorded", []):
        return state
    if vid:
        state.setdefault("recorded", []).append(vid)

    seen = state.setdefault("seen", [])
    if key not in seen:
        seen.append(key)
    if views >= MARK_THRESHOLD:
        bucket = state.setdefault("samples", {}).setdefault(
            key, {"samples": 0, "total_views": 0.0})
        bucket["samples"] = int(bucket.get("samples", 0)) + 1
        bucket["total_views"] = float(bucket.get("total_views", 0.0)) + views
        bucket["avg"] = bucket["total_views"] / bucket["samples"]

    if len(seen) >= SCAN_SLOTS:
        samples = state.get("samples") or {}
        if samples:
            best_key = max(samples, key=lambda k: float(samples[k].get("avg", 0.0)))
            state["locked"] = True
            state["recommended"] = best_key
            print(f"🔒 Best time locked: {best_key} ET "
                  f"({float(samples[best_key].get('avg', 0)):.0f} avg views at 24h).", flush=True)
        else:
            print("🔄 24h scan finished with no marked time; starting again.", flush=True)
            _reset(state, dt)
    state.setdefault("started_at", dt.isoformat())
    _save(state, path)
    return state


def recommended_slot(path: Path = DEFAULT_STATE) -> Optional[Tuple[int, int]]:
    """Locked (hour, minute) in New York time, or None while scanning."""
    if os.environ.get("DISABLE_BEST_UPLOAD_TIME", "").strip().lower() in {"1", "true", "yes"}:
        return None
    try:
        state = _load(path)
        rec = str(state.get("recommended") or "")
        if state.get("locked") and ":" in rec:
            h, m = rec.split(":", 1)
            h, m = int(h), int(m)
            if (h, m) in CANDIDATES:
                return h, m
    except Exception:
        pass
    return None
