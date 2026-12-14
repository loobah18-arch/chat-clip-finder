#!/usr/bin/env python3
"""Upload catalogue: due time, 30-minute daily step, locked best-time slot."""
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

import upload_catalogue as uc


UTC = timezone.utc


def utc(*a):
    return datetime(*a, tzinfo=UTC)


class TestUploadCatalogue(unittest.TestCase):
    def _seed(self, tmp, stamp="2026-12-14T18:38:53Z"):
        history = Path(tmp) / "upload_history.json"
        history.write_text(json.dumps([
            {"video_id": "old", "status": "uploaded", "timestamp": "2026-12-01T10:00:00Z"},
            {"video_id": "last", "status": "uploaded", "timestamp": stamp, "title": "last"},
        ]))
        catalogue = Path(tmp) / "upload_catalogue.json"
        with patch.object(uc, "HISTORY", history):
            records = uc.seed_from_history(history_path=history, path=catalogue)
        return catalogue, records

    def test_seed_and_24h30m_step(self):
        with tempfile.TemporaryDirectory() as d:
            cat, records = self._seed(d)
            self.assertEqual(records[-1]["time_of_day"], "13:38")  # EST
            with patch.object(uc, "_recommended_slot", return_value=None):
                self.assertEqual(uc.due_at(utc(2026, 12, 14, 19), path=cat),
                                 utc(2026, 12, 15, 19, 8, 53))
                self.assertFalse(uc.due_decision(utc(2026, 12, 14, 19), path=cat)["ok"])
                self.assertTrue(uc.due_decision(utc(2026, 12, 15, 19, 9), path=cat)["ok"])

    def test_locked_slot_replaces_the_step(self):
        with tempfile.TemporaryDirectory() as d:
            cat, _ = self._seed(d, stamp="2026-12-14T19:00:00Z")  # 14:00 EST
            with patch.object(uc, "_recommended_slot", return_value=(13, 0)):
                # 13:00 EST already passed today -> next day 18:00Z
                self.assertEqual(uc.due_at(utc(2026, 12, 14, 20), path=cat), utc(2026, 12, 15, 18, 0))
                # never less than 12h away
                self.assertGreaterEqual(uc.due_at(utc(2026, 12, 14, 20), path=cat)
                                        - utc(2026, 12, 14, 19), timedelta(hours=12))

    def test_record_upload_adds_to_catalogue(self):
        with tempfile.TemporaryDirectory() as d:
            cat, _ = self._seed(d)
            uc.record_upload("new1", "New clip", published_at=utc(2026, 12, 15, 19, 8, 53), path=cat)
            records = uc.load(cat) if hasattr(uc, "load") else json.loads(cat.read_text())
            self.assertEqual(records[-1]["video_id"], "new1")
            self.assertEqual(records[-1]["time_of_day"], "14:08")  # EST


if __name__ == "__main__":
    unittest.main()
