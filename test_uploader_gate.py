#!/usr/bin/env python3
"""Candle Gate wiring in youtube_uploader.py (no network)."""
import json
import tempfile
import unittest
from pathlib import Path

import youtube_uploader as yu


class FakeGate:
    def __init__(self, evals):
        self.evals = list(evals)

    def evaluate_live_channel(self, client):
        return {"candle_evaluation": self.evals.pop(0)}


class TestUploaderGate(unittest.TestCase):
    def test_force_skips_gate(self):
        ok, msg = yu.check_candle_gate(force=True)
        self.assertTrue(ok)

    def test_blocked_by_spacing(self):
        gate = FakeGate([{"can_upload": False, "active_layer": "Layer 0", "recommendation": "wait"}])
        ok, msg = yu.check_candle_gate(client=object(), gate=gate)
        self.assertFalse(ok)
        self.assertIn("Layer 0", msg)

    def test_inline_spacing_wait_then_upload(self):
        slept = []
        gate = FakeGate([{"can_upload": False, "requires_spacing_sleep": True, "spacing_sleep_seconds": 600}])
        ok, _ = yu.check_candle_gate(client=object(), gate=gate, sleep_fn=slept.append)
        self.assertTrue(ok)
        self.assertEqual(slept, [600])

    def test_near_threshold_timer_rechecks(self):
        slept = []
        gate = FakeGate([{"can_upload": False, "requires_timer": True, "timer_seconds": 3600},
                         {"can_upload": True, "active_layer": "All Layers Cleared", "recommendation": "go"}])
        ok, _ = yu.check_candle_gate(client=object(), gate=gate, sleep_fn=slept.append)
        self.assertTrue(ok)
        self.assertEqual(sum(slept), 3600)

    def test_record_upload_feeds_preflight(self):
        from preflight_gate import decide
        with tempfile.TemporaryDirectory() as d:
            yu.HISTORY_FILE = Path(d) / "upload_history.json"
            cat = Path(d) / "upload_catalogue.json"
            yu.record_upload("abc123", "t", "clip.mp4", "public", mode="viceprint",
                             layout="viceprint", catalogue_path=cat)
            saved = json.loads(yu.HISTORY_FILE.read_text())
            self.assertEqual(saved[0]["status"], "uploaded")
            self.assertEqual(saved[0]["mode"], "viceprint")
            self.assertEqual(saved[0]["layout"], "viceprint")
            res = decide(history_path=yu.HISTORY_FILE)
            self.assertFalse(res["proceed"])  # just uploaded -> next run is skipped

    def test_candle_check_no_longer_samples_views(self):
        # 24h views are sampled by the preflight at ~24h (upload_catalogue.py
        # sample-views), not at upload time, which could be 35h later.
        from unittest.mock import patch
        gate = FakeGate([{"can_upload": True, "active_layer": "All Layers Cleared", "recommendation": "go"}])
        orig = gate.evaluate_live_channel
        def eval_with_snap(client):
            r = orig(client)
            r["last_snapshot"] = {"video_id": "prev1", "total_views": 5000}
            return r
        gate.evaluate_live_channel = eval_with_snap
        with patch("upload_catalogue.record_views") as rec:
            ok, _ = yu.check_candle_gate(client=object(), gate=gate, auto_timer=False)
        self.assertTrue(ok)
        rec.assert_not_called()

    def test_local_layer0_enforced_when_youtube_api_unreachable(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as d:
            yu.HISTORY_FILE = Path(d) / "upload_history.json"
            yu.record_upload("recent99", "t", "clip.mp4", "public", mode="stream",
                             layout="stack", catalogue_path=Path(d) / "upload_catalogue.json")
            with patch.object(yu, "youtube_client", side_effect=RuntimeError("token expired")):
                ok, msg = yu.check_candle_gate(force=False, auto_timer=False)
                self.assertFalse(ok)
                self.assertIn("Layer 0", msg)


class TestBestTimeTunerGuards(unittest.TestCase):
    def _entry(self, vid, hour, minute, views):
        # 2026-12-01 is a Tuesday (EST, UTC-5)
        return {"video_id": vid, "timestamp": f"2026-12-01T{hour + 5:02d}:{minute:02d}:00Z",
                "views_24h": views}

    def test_marks_only_2k_and_locks_after_48_slots(self):
        import upload_time_tuner as tuner
        with tempfile.TemporaryDirectory() as d:
            state = Path(d) / "tuner.json"
            weak = self._entry("weak", 3, 0, 1500)  # below 2k: not marked
            strong = self._entry("strong", 13, 0, 9000)
            tuner.record_observation(weak, path=state)
            saved = json.loads(state.read_text())
            self.assertEqual(saved["samples"], {})  # weak video not marked
            self.assertEqual(saved["seen"], ["03:00"])
            tuner.record_observation(strong, path=state)
            saved = json.loads(state.read_text())
            self.assertEqual(saved["samples"]["13:00"]["samples"], 1)
            self.assertIsNone(tuner.recommended_slot(path=state))  # not locked yet

    def test_lock_then_underperformance_restarts_scan(self):
        import upload_time_tuner as tuner
        with tempfile.TemporaryDirectory() as d:
            state = Path(d) / "tuner.json"
            tuner._reset(tuner._blank())
            seeded = tuner._blank()
            seeded["locked"] = True
            seeded["recommended"] = "13:00"
            seeded["recorded"] = []
            state.write_text(json.dumps(seeded))
            tuner.record_observation(self._entry("locked1", 13, 0, 1400), path=state)
            saved = json.loads(state.read_text())
            self.assertFalse(saved["locked"])
            self.assertEqual(saved["samples"], {})
            self.assertEqual(saved["seen"], [])


if __name__ == "__main__":
    unittest.main()
