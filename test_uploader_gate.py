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
            yu.record_upload("abc123", "t", "clip.mp4", "public", mode="viceprint", layout="viceprint")
            saved = json.loads(yu.HISTORY_FILE.read_text())
            self.assertEqual(saved[0]["status"], "uploaded")
            self.assertEqual(saved[0]["mode"], "viceprint")
            self.assertEqual(saved[0]["layout"], "viceprint")
            res = decide(history_path=yu.HISTORY_FILE)
            self.assertFalse(res["proceed"])  # just uploaded -> next run is skipped

    def test_candle_check_records_one_best_time_sample(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as d:
            yu.HISTORY_FILE = Path(d) / "upload_history.json"
            yu.HISTORY_FILE.write_text(json.dumps(
                [{"video_id": "prev1", "status": "uploaded", "timestamp": "2026-12-04T18:00:00Z"}]))
            gate = FakeGate([{"can_upload": True, "active_layer": "All Layers Cleared", "recommendation": "go"}])
            # FakeGate returns no snapshot; give it one via a wrapper
            orig = gate.evaluate_live_channel
            def eval_with_snap(client):
                r = orig(client)
                r["last_snapshot"] = {"video_id": "prev1", "total_views": 5000}
                return r
            gate.evaluate_live_channel = eval_with_snap
            with patch("upload_time_tuner.record_observation") as rec:
                ok, _ = yu.check_candle_gate(client=object(), gate=gate, auto_timer=False)
            self.assertTrue(ok)
            rec.assert_called_once()
            entry = rec.call_args.args[0]
            self.assertEqual(entry["video_id"], "prev1")
            self.assertEqual(entry["timestamp"], "2026-12-04T18:00:00Z")
            self.assertEqual(entry["view_count"], 5000)

    def test_local_layer0_enforced_when_youtube_api_unreachable(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as d:
            yu.HISTORY_FILE = Path(d) / "upload_history.json"
            yu.record_upload("recent99", "t", "clip.mp4", "public", mode="stream", layout="stack")
            with patch.object(yu, "youtube_client", side_effect=RuntimeError("token expired")):
                ok, msg = yu.check_candle_gate(force=False, auto_timer=False)
                self.assertFalse(ok)
                self.assertIn("Layer 0", msg)


class TestBestTimeTunerGuards(unittest.TestCase):
    def test_once_per_video_and_on_slot_only(self):
        import upload_time_tuner as tuner
        with tempfile.TemporaryDirectory() as d:
            state = Path(d) / "tuner.json"
            on_slot = {"video_id": "v1", "timestamp": "2026-12-04T18:00:00Z", "view_count": 100}  # 1:00 PM EST
            late = {"video_id": "v2", "timestamp": "2026-12-05T01:00:00Z", "view_count": 99999}  # 8:00 PM EST
            tuner.record_observation(on_slot, path=state)
            tuner.record_observation(on_slot, path=state)  # duplicate: ignored
            tuner.record_observation(late, path=state)     # off-slot: ignored
            saved = json.loads(state.read_text())
            self.assertEqual(saved["slots"]["13:00"]["samples"], 1)
            self.assertEqual(saved["recorded"], ["v1"])
            self.assertEqual(tuner.recommended_slot(path=state), (13, 0))  # default undisturbed


if __name__ == "__main__":
    unittest.main()
