"""Hard quality floor: never render or publish a silent/flat clip.

A clip with these numbers went out on 2026-12-16: coherence 15/100,
audio peak -90 dB (no sound), facecam-only gameplay layout. It passed every
channel-safety gate because those guard cadence, not clip quality.
"""
from __future__ import annotations

from typing import Any, Mapping

MIN_COHERENCE = 50.0        # chat/audio/transcript agreement (0-100)
MIN_AUDIO_DB = -45.0        # below this the segment is effectively silent
MIN_DURATION = 20.0         # shorter than this is not a meaningful Short


def moment_ok(coherence: float, peak_db: float, duration: float) -> bool:
    try:
        return (float(coherence) >= MIN_COHERENCE
                and float(peak_db) >= MIN_AUDIO_DB
                and float(duration) >= MIN_DURATION)
    except (TypeError, ValueError):
        return False


def post_ok(post: Mapping[str, Any]) -> bool:
    """A rendered post must carry passing quality numbers."""
    if post.get("mode") == "viceprint":
        return True  # Viceprint has its own content gates and a fixed 96 score
    return moment_ok(post.get("coherence_score", 0),
                     post.get("audio_peak_db", -90),
                     post.get("snapped_duration", post.get("duration", 0)))
