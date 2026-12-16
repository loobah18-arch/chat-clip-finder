#!/usr/bin/env python3
"""
Unit tests for the upload spacing pre-flight gate (24h floor) (preflight_gate.py).
Pure `decide()` function tests — no sleeping, no network, no GITHUB outputs.
"""

import json
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from preflight_gate import decide

NOW = datetime(2026, 11, 12, 12, 0, 0, tzinfo=timezone.utc)


def entry(video_id="r-PaWu5OVgs", ts="2026-11-11T21:05:05.798513+00:00", status="uploaded"):
    return {
        "video_id": video_id,
        "source_video_id": "26P1KyvrmjI",
        "title": "Test Short",
        "url": "https://youtube.com/shorts/" + video_id,
        "creator": "mark_rober",
        "video_path": "output/test.mp4",
        "privacy": "public",
        "timestamp": ts,
        "status": status,
    }


class TestPreflightDecide(unittest.TestCase):

    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.path = Path(self.tmp.name) / "upload_history.json"

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, records):
        self.path.write_text(json.dumps(records), encoding="utf-8")

    def test_missing_history_file_proceeds(self):
        res = decide(self.path, NOW)
        self.assertTrue(res["proceed"])
        self.assertIn("no prior successful upload", res["reason"])

    def test_empty_history_proceeds(self):
        self.write([])
        self.assertTrue(decide(self.path, NOW)["proceed"])

    def test_dry_run_only_proceeds(self):
        self.write([entry(video_id="dry_run_1")])
        self.assertTrue(decide(self.path, NOW)["proceed"])

    def test_recent_upload_blocked(self):
        # 5h elapsed < 24h floor and beyond the 30-min inline window -> skip pipeline
        self.write([entry(ts=(NOW - timedelta(hours=5)).isoformat())])
        res = decide(self.path, NOW)
        self.assertFalse(res["proceed"])
        self.assertEqual(res["sleep_seconds"], 0)
        self.assertAlmostEqual(res["elapsed_hours"], 5.0, places=1)

    def test_skip_reports_exact_due_time(self):
        self.write([entry(ts=(NOW - timedelta(hours=17)).isoformat())])
        res = decide(self.path, NOW)
        self.assertFalse(res["proceed"])
        self.assertEqual(res["remaining_seconds"], 6 * 3600)
        self.assertEqual(res["due_at"], (NOW + timedelta(hours=6)).strftime("%Y-%m-%dT%H:%M:%SZ"))

    def test_spacing_projected_to_slot_proceeds(self):
        # Strict 24h floor, judged at the slot: render may start early when
        # the floor will clear by slot time; without a slot, real elapsed counts.
        for hours, slot_in in ((21, 2), (22, 1), (23, 0)):
            self.write([entry(ts=(NOW - timedelta(hours=hours)).isoformat())])
            res = decide(self.path, NOW, slot_at=NOW + timedelta(hours=slot_in))
            self.assertTrue(res["proceed"], (hours, slot_in))
        self.write([entry(ts=(NOW - timedelta(hours=22)).isoformat())])
        self.assertFalse(decide(self.path, NOW)["proceed"])  # no slot projection: 22h < 23h
        # after the slot+2h horizon there is no projection either
        self.assertFalse(decide(self.path, NOW, slot_at=NOW - timedelta(hours=3))["proceed"])

    def test_24h_elapsed_proceeds(self):
        self.write([entry(ts=(NOW - timedelta(hours=25)).isoformat())])
        res = decide(self.path, NOW)
        self.assertTrue(res["proceed"])
        self.assertEqual(res["sleep_seconds"], 0)

    def test_inline_sleep_window(self):
        # 10 minutes remaining -> inline sleep (capped), then proceed
        self.write([entry(ts=(NOW - timedelta(hours=22, minutes=50)).isoformat())])
        res = decide(self.path, NOW)
        self.assertTrue(res["proceed"])
        self.assertGreater(res["sleep_seconds"], 0)
        self.assertLessEqual(res["sleep_seconds"], 700)

    def test_failed_latest_entry_skipped(self):
        # Last entry FAILED 2h ago; last SUCCESS 30h ago -> proceed (gate measures
        # from the last successful upload, not the last failed attempt)
        self.write([
            entry(ts=(NOW - timedelta(hours=30)).isoformat()),
            entry(video_id="FAILEDvid", ts=(NOW - timedelta(hours=2)).isoformat(), status="failed"),
        ])
        res = decide(self.path, NOW)
        self.assertTrue(res["proceed"])
        self.assertEqual(res["last_video_id"], "r-PaWu5OVgs")

    def test_multiple_uploads_latest_wins(self):
        self.write([
            entry(ts=(NOW - timedelta(hours=30)).isoformat()),
            entry(video_id="NEWERvid1", ts=(NOW - timedelta(hours=5)).isoformat()),
        ])
        res = decide(self.path, NOW)
        self.assertFalse(res["proceed"])
        self.assertEqual(res["last_video_id"], "NEWERvid1")

    def test_malformed_timestamp_fail_open(self):
        self.write([entry(ts="not-a-timestamp")])
        res = decide(self.path, NOW)
        self.assertTrue(res["proceed"])
        self.assertIn("fail-open", res["reason"])

    def test_entry_without_timestamp_skipped(self):
        self.write([{"video_id": "abc", "status": "uploaded"}])
        self.assertTrue(decide(self.path, NOW)["proceed"])

    def test_corrupt_history_json_fail_open(self):
        self.path.write_text("{not valid json", encoding="utf-8")
        res = decide(self.path, NOW)
        self.assertTrue(res["proceed"])
        self.assertIn("fail-open", res["reason"])

    def test_live_youtube_client_layer2_blocks_when_spacing_cleared(self):
        # 28h elapsed (clears Layer 0), live YouTube client reports >2.5k views/hr velocity (Layer 2)
        from unittest.mock import MagicMock
        self.write([entry(ts=(NOW - timedelta(hours=28)).isoformat())])
        mock_client = MagicMock()
        mock_client.videos().list().execute.return_value = {
            "items": [{
                "id": "r-PaWu5OVgs",
                "snippet": {"title": "Test Short", "publishedAt": (NOW - timedelta(hours=28)).isoformat()},
                "statistics": {"viewCount": "100000"},
            }]
        }
        state_file = Path(self.tmp.name) / "gate_state.json"
        res = decide(self.path, NOW, max_inline_wait_hours=0.0, youtube_client=mock_client, state_file=state_file)
        self.assertFalse(res["proceed"])
        self.assertEqual(res["sleep_seconds"], 0)
        self.assertGreater(res["remaining_seconds"], 0)
        self.assertTrue("performing well" in res["reason"] or "Active push" in res["reason"])

    def test_zero_sleep_mode_defers_remaining_minutes_to_timer(self):
        # Match gameplay-walkthrough-shorts Zero-Sleep preflight: 10 mins remaining -> skip cleanly
        self.write([entry(ts=(NOW - timedelta(hours=22, minutes=50)).isoformat())])
        res = decide(self.path, NOW, max_inline_wait_hours=0.0)
        self.assertFalse(res["proceed"])
        self.assertEqual(res["sleep_seconds"], 0)
        self.assertEqual(res["remaining_seconds"], 600)
        self.assertTrue(res["next_cron"])


class TestProjectToDue(unittest.TestCase):
    """Render starts 90 min before the slot; spacing is judged at the slot."""

    def test_projection_to_due_time(self):
        with TemporaryDirectory() as d:
            path = Path(d) / "h.json"
            path.write_text(json.dumps([entry(ts=(NOW - timedelta(hours=22)).isoformat())]))
            self.assertFalse(decide(path, NOW, max_inline_wait_hours=0.0)["proceed"])
            self.assertTrue(decide(path, NOW, max_inline_wait_hours=0.0,
                                   project_to=NOW + timedelta(hours=1, minutes=30))["proceed"])


if __name__ == "__main__":
    unittest.main()
