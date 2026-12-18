#!/usr/bin/env python3
"""Upload catalogue: fixed daily slot (00:00 IST) and the 24h views log."""
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import MagicMock

import upload_catalogue as uc


UTC = timezone.utc


def utc(*a):
    return datetime(*a, tzinfo=UTC)


class TestUploadCatalogue(unittest.TestCase):
    def _cat(self, d, records):
        path = Path(d) / "upload_catalogue.json"
        path.write_text(json.dumps(records))
        return path

    def test_slot_is_fixed_midnight_ist(self):
        self.assertEqual(uc.next_target_slot(), "00:00")

    def test_on_time_upload_next_is_next_midnight(self):
        with tempfile.TemporaryDirectory() as d:
            # went out 00:00 IST 19 Dec = 18:30Z 18 Dec
            cat = self._cat(d, [{"video_id": "a", "status": "uploaded",
                                 "timestamp": "2026-12-18T18:30:00+00:00"}])
            self.assertEqual(uc.due_at(utc(2026, 12, 19, 10), path=cat), utc(2026, 12, 19, 18, 30))

    def test_late_upload_does_not_skip_next_day(self):
        with tempfile.TemporaryDirectory() as d:
            # 17:40 IST 17 Dec (12:10Z): next is 00:00 IST 19 Dec, not 20 Dec
            cat = self._cat(d, [{"video_id": "a", "status": "uploaded",
                                 "timestamp": "2026-12-17T12:10:00+00:00"}])
            self.assertEqual(uc.due_at(path=cat), utc(2026, 12, 18, 18, 30))

    def test_very_late_upload_keeps_18h_gap(self):
        with tempfile.TemporaryDirectory() as d:
            # 03:00 IST (21:30Z) -> midnight that night is only 21h later: fine
            cat = self._cat(d, [{"video_id": "a", "status": "uploaded",
                                 "timestamp": "2026-12-18T21:30:00+00:00"}])
            self.assertEqual(uc.due_at(path=cat), utc(2026, 12, 19, 18, 30))
            # 08:00 IST (02:30Z) -> midnight is 16h later (< 18h): the next one
            cat = self._cat(d, [{"video_id": "a", "status": "uploaded",
                                 "timestamp": "2026-12-19T02:30:00+00:00"}])
            self.assertEqual(uc.due_at(path=cat), utc(2026, 12, 20, 18, 30))

    def test_render_starts_90_min_early(self):
        with tempfile.TemporaryDirectory() as d:
            cat = self._cat(d, [{"video_id": "a", "status": "uploaded",
                                 "timestamp": "2026-12-17T12:10:00+00:00"}])
            lead = timedelta(minutes=90)
            self.assertFalse(uc.due_decision(utc(2026, 12, 18, 16, 59), path=cat, lead=lead)["ok"])
            self.assertTrue(uc.due_decision(utc(2026, 12, 18, 17, 3), path=cat, lead=lead)["ok"])

    def test_wait_until_due_sleeps_to_the_slot(self):
        with tempfile.TemporaryDirectory() as d:
            cat = self._cat(d, [{"video_id": "a", "status": "uploaded",
                                 "timestamp": "2026-12-17T12:10:00+00:00"}])
            slept = []
            n = uc.wait_until_due(path=cat, now_fn=lambda: utc(2026, 12, 18, 18, 0),
                                  sleep_fn=slept.append)
            self.assertEqual(n, 1800)
            self.assertEqual(sum(slept), 1800)

    def test_record_upload_logs_ist_and_et_times(self):
        with tempfile.TemporaryDirectory() as d:
            cat = self._cat(d, [])
            uc.record_upload("b", "New clip", published_at=utc(2026, 12, 18, 18, 31), path=cat, game="valorant")
            rec = json.loads(cat.read_text())[-1]
            self.assertEqual((rec["video_id"], rec["time_ist"], rec["time_et"], rec["game"]),
                             ("b", "2026-12-19 00:01", "2026-12-18 13:31", "valorant"))

    def test_views_exact_or_scaled_to_24h(self):
        self.assertEqual(uc.views_at_24h(3000, timedelta(hours=25)), (3000, False))
        self.assertEqual(uc.views_at_24h(3600, timedelta(hours=36)), (2400, True))

    def test_sample_views_logs_24h_views(self):
        with tempfile.TemporaryDirectory() as d:
            cat = self._cat(d, [{"video_id": "v1", "status": "uploaded",
                                 "timestamp": "2026-12-18T18:30:00+00:00", "views_24h": None}])
            client = MagicMock()
            client.videos.return_value.list.return_value.execute.return_value = {
                "items": [{"id": "v1", "statistics": {"viewCount": "2500"}}]}
            n = uc.sample_views(client=client, now=utc(2026, 12, 19, 19, 7), path=cat)
            self.assertEqual(n, 1)
            rec = json.loads(cat.read_text())[0]
            self.assertEqual((rec["views_24h"], rec["views_estimated"]), (2500, False))
            self.assertEqual(uc.views_due(utc(2026, 12, 19, 20), path=cat), [])


if __name__ == "__main__":
    unittest.main()
