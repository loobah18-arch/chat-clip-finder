#!/usr/bin/env python3
"""Upload catalogue: target slots (+30 min per upload), locked slot, 24h views."""
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import MagicMock, patch

import upload_catalogue as uc
import upload_time_tuner as tuner


UTC = timezone.utc


def utc(*a):
    return datetime(*a, tzinfo=UTC)


class TestUploadCatalogue(unittest.TestCase):
    def _cat(self, d, records):
        path = Path(d) / "upload_catalogue.json"
        path.write_text(json.dumps(records))
        return path

    def test_next_target_is_previous_target_plus_30(self):
        with tempfile.TemporaryDirectory() as d:
            # went out 14:00 EST (19:00Z) on its 14:00 target
            cat = self._cat(d, [{"video_id": "a", "status": "uploaded", "timestamp": "2026-12-14T19:00:00+00:00",
                                 "target_slot": "14:00"}])
            with patch.object(uc, "_recommended_slot", return_value=None):
                self.assertEqual(uc.next_target_slot(path=cat), "14:30")
                self.assertEqual(uc.due_at(utc(2026, 12, 14, 20), path=cat), utc(2026, 12, 15, 19, 30))

    def test_late_upload_does_not_drift_the_chain(self):
        with tempfile.TemporaryDirectory() as d:
            # target 14:00 but a late cron published it at 21:10 EST
            cat = self._cat(d, [{"video_id": "a", "status": "uploaded", "timestamp": "2026-12-15T02:10:00+00:00",
                                 "target_slot": "14:00"}])
            with patch.object(uc, "_recommended_slot", return_value=None):
                self.assertEqual(uc.next_target_slot(path=cat), "14:30")
                # 14:30 EST the next day is only 17h20m later (< 23h), so the day after
                self.assertEqual(uc.due_at(path=cat), utc(2026, 12, 16, 19, 30))

    def test_render_starts_90_min_early(self):
        with tempfile.TemporaryDirectory() as d:
            cat = self._cat(d, [{"video_id": "a", "status": "uploaded", "timestamp": "2026-12-14T19:00:00+00:00",
                                 "target_slot": "14:00"}])
            with patch.object(uc, "_recommended_slot", return_value=None):
                lead = timedelta(minutes=90)
                self.assertFalse(uc.due_decision(utc(2026, 12, 15, 17, 59), path=cat, lead=lead)["ok"])
                self.assertTrue(uc.due_decision(utc(2026, 12, 15, 18, 0), path=cat, lead=lead)["ok"])

    def test_wait_until_due_sleeps_to_the_slot(self):
        with tempfile.TemporaryDirectory() as d:
            cat = self._cat(d, [{"video_id": "a", "status": "uploaded", "timestamp": "2026-12-14T19:00:00+00:00",
                                 "target_slot": "14:00"}])
            slept = []
            with patch.object(uc, "_recommended_slot", return_value=None):
                n = uc.wait_until_due(path=cat, now_fn=lambda: utc(2026, 12, 15, 19, 0),
                                      sleep_fn=slept.append)
            self.assertEqual(n, 1800)
            self.assertEqual(sum(slept), 1800)

    def test_locked_slot_replaces_the_step(self):
        with tempfile.TemporaryDirectory() as d:
            cat = self._cat(d, [{"video_id": "a", "status": "uploaded", "timestamp": "2026-12-14T18:00:00+00:00",
                                 "target_slot": "13:00"}])
            with patch.object(uc, "_recommended_slot", return_value=(13, 0)):
                self.assertEqual(uc.next_target_slot(path=cat), "13:00")
                self.assertEqual(uc.due_at(path=cat), utc(2026, 12, 15, 18, 0))

    def test_record_upload_stores_target_and_game(self):
        with tempfile.TemporaryDirectory() as d:
            cat = self._cat(d, [{"video_id": "a", "status": "uploaded", "timestamp": "2026-12-14T19:00:00+00:00",
                                 "target_slot": "14:00"}])
            with patch.object(uc, "_recommended_slot", return_value=None):
                uc.record_upload("b", "New clip", published_at=utc(2026, 12, 15, 19, 31), path=cat, game="valorant")
            rec = json.loads(cat.read_text())[-1]
            self.assertEqual((rec["video_id"], rec["target_slot"], rec["game"], rec["time_of_day"]),
                             ("b", "14:30", "valorant", "14:31"))

    def test_seed_from_old_history_gets_slots(self):
        with tempfile.TemporaryDirectory() as d:
            history = Path(d) / "upload_history.json"
            history.write_text(json.dumps([{"video_id": "x", "status": "uploaded",
                                            "timestamp": "2026-12-14T19:08:53Z"}]))
            cat = Path(d) / "upload_catalogue.json"
            recs = uc.seed_from_history(history_path=history, path=cat)
            self.assertEqual(recs[-1]["target_slot"], "14:00")

    def test_views_exact_or_scaled_to_24h(self):
        self.assertEqual(uc.views_at_24h(3000, timedelta(hours=25)), (3000, False))
        self.assertEqual(uc.views_at_24h(3600, timedelta(hours=36)), (2400, True))

    def test_tuner_slot_uses_target_only_when_on_time(self):
        on_time = {"timestamp": "2026-12-15T19:40:00+00:00", "target_slot": "14:30"}
        late = {"timestamp": "2026-12-16T00:05:00+00:00", "target_slot": "14:30"}
        self.assertEqual(uc.tuner_slot(on_time), "14:30")
        self.assertEqual(uc.tuner_slot(late), "19:00")

    def test_sample_views_feeds_tuner_at_24h(self):
        with tempfile.TemporaryDirectory() as d:
            cat = self._cat(d, [{"video_id": "v1", "status": "uploaded", "timestamp": "2026-12-14T19:00:00+00:00",
                                 "target_slot": "14:00", "views_24h": None}])
            state = Path(d) / "tuner.json"
            client = MagicMock()
            client.videos.return_value.list.return_value.execute.return_value = {
                "items": [{"id": "v1", "statistics": {"viewCount": "2500"}}]}
            n = uc.sample_views(client=client, now=utc(2026, 12, 15, 19, 20), path=cat, tuner_path=state)
            self.assertEqual(n, 1)
            rec = json.loads(cat.read_text())[0]
            self.assertEqual((rec["views_24h"], rec["marked"], rec["views_estimated"]), (2500, True, False))
            st = json.loads(state.read_text())
            self.assertIn("14:00", st["samples"])
            # not sampled twice
            self.assertEqual(uc.views_due(utc(2026, 12, 15, 20), path=cat), [])


if __name__ == "__main__":
    unittest.main()
