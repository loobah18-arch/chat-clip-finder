"""Passive best-upload-time tuner (chat-clip-finder).

Default = existing fixed 1:00 PM ET slot. Only recommends a different slot when
confidently locked with enough evidence; any error/opt-out => default.
"""
from __future__ import annotations

import json, os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
DEFAULT_STATE = Path(__file__).resolve().parent / "upload_time_tuner.json"
DEFAULT_SLOT = (13, 0)  # 1:00 PM ET (existing)
# Keep inside the workflow pre-slot window (10:00..13:25 ET window => candidates before 13:20).
CANDIDATES = [(13, 0), (12, 40)]
MIN_SAMPLES_PER_CANDIDATE = 2
MIN_TOTAL = 4
LEAD_RATIO = 1.15


def _load(path: Path = DEFAULT_STATE) -> Dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {"version": 1, "locked": False, "default": list(DEFAULT_SLOT), "slots": {}}


def _save(state: Dict[str, Any], path: Path = DEFAULT_STATE) -> None:
    _tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    _tmp.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(_tmp, path)


def _score_entry(entry: Dict[str, Any]) -> Optional[float]:
    for k in ("avg_view_percentage", "average_view_percentage", "views_48h", "view_count", "views"):
        v = entry.get(k)
        if isinstance(v, (int, float)) and v >= 0:
            return float(v)
    return None


def record_observation(entry: Dict[str, Any], path: Path = DEFAULT_STATE) -> Dict[str, Any]:
    state = _load(path)
    slots = state.setdefault("slots", {})
    try:
        ts = str(entry.get("uploaded_at") or entry.get("timestamp") or entry.get("published_at") or "")
        if ts.endswith("Z"):
            ts = ts[:-1] + "+00:00"
        dt = datetime.fromisoformat(ts) if ts else None
        if dt is None:
            return state
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        local = dt.astimezone(ET)
        vid = str(entry.get("video_id") or entry.get("youtube_id") or entry.get("id") or "")
        recorded = state.setdefault("recorded", [])
        if vid and vid in recorded:
            return state  # once per video
        cand = min(CANDIDATES, key=lambda c: abs((c[0] * 60 + c[1]) - (local.hour * 60 + local.minute)))
        if abs((cand[0] * 60 + cand[1]) - (local.hour * 60 + local.minute)) > 25:
            return state  # late catch-up/off-slot upload: upload it, but do not learn from it
        key = f"{cand[0]:02d}:{cand[1]:02d}"
        score = _score_entry(entry)
        if score is None:
            return state
        if vid:
            recorded.append(vid)
        bucket = slots.setdefault(key, {"samples": 0, "total_score": 0.0})
        bucket["samples"] = int(bucket.get("samples", 0)) + 1
        bucket["total_score"] = float(bucket.get("total_score", 0.0)) + score
        bucket["avg"] = bucket["total_score"] / max(bucket["samples"], 1)
        ready = [k for k, v in slots.items() if int(v.get("samples", 0)) >= MIN_SAMPLES_PER_CANDIDATE]
        total = sum(int(v.get("samples", 0)) for v in slots.values())
        state["locked"] = False
        state["recommended"] = None
        if len(ready) >= 2 and total >= MIN_TOTAL:
            ranked = sorted(slots.items(), key=lambda kv: float(kv[1].get("avg", 0.0)), reverse=True)
            best_k, best_v = ranked[0]
            second_avg = float(ranked[1][1].get("avg", 0.0))
            best_avg = float(best_v.get("avg", 0.0))
            if best_avg >= second_avg * LEAD_RATIO:
                state["locked"] = True
                state["recommended"] = best_k
        _save(state, path)
    except Exception:
        return state
    return state


def recommended_slot(path: Path = DEFAULT_STATE) -> tuple[int, int]:
    if os.environ.get("DISABLE_BEST_UPLOAD_TIME", "").strip().lower() in {"1", "true", "yes"}:
        return DEFAULT_SLOT
    try:
        state = _load(path)
        if not state.get("locked"):
            return DEFAULT_SLOT
        rec = str(state.get("recommended") or "")
        if ":" in rec:
            h, m = rec.split(":", 1)
            h, m = int(h), int(m)
            if (h, m) in CANDIDATES:
                return (h, m)
    except Exception:
        pass
    return DEFAULT_SLOT
