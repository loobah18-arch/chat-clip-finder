#!/usr/bin/env python3
"""1:00 PM America/New_York daily upload slot (upload_slot.py): EST, EDT, DST days,
plus its wiring into the uploader, the spacing floor and the workflow (no network)."""
import json
import re
import sys
import tempfile
import unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

import upload_slot as us
import youtube_uploader as yu
from candle_gate import CandleGate, MIN_UPLOAD_SPACING_HOURS
from preflight_gate import decide

UTC = timezone.utc
WORKFLOW = Path(__file__).resolve().parent / ".github" / "workflows" / "auto_clip.yml"


def utc(*a):
    return datetime(*a, tzinfo=UTC)


class FakeClock:
    def __init__(self, start):
        self.now = start
        self.slept = []

    def __call__(self):
        return self.now

    def sleep(self, secs):
        self.slept.append(secs)
        self.now += timedelta(seconds=secs)


class TestSlotTimes(unittest.TestCase):
    def test_est_winter_day(self):
        now = utc(2026, 12, 3, 17, 5)
        self.assertEqual(us.slot_for(now), utc(2026, 12, 3, 18, 0))
        self.assertEqual(us.trigger_cron(now), "0 17 * * *")

    def test_edt_summer_day(self):
        now = utc(2026, 7, 15, 16, 2)
        self.assertEqual(us.slot_for(now), utc(2026, 7, 15, 17, 0))
        self.assertEqual(us.trigger_cron(now), "0 16 * * *")

    def test_spring_forward_day(self):
        # 2026-03-08: clocks jump 2 AM EST -> 3 AM EDT; by noon New York is UTC-4
        self.assertEqual(us.trigger_cron(utc(2026, 3, 7, 17)), "0 17 * * *")
        self.assertEqual(us.slot_for(utc(2026, 3, 7, 17)), utc(2026, 3, 7, 18))
        self.assertEqual(us.trigger_cron(utc(2026, 3, 8, 16)), "0 16 * * *")
        self.assertEqual(us.slot_for(utc(2026, 3, 8, 16)), utc(2026, 3, 8, 17))
        gap = us.slot_for(utc(2026, 3, 8, 16)) - us.slot_for(utc(2026, 3, 7, 17))
        self.assertEqual(gap, timedelta(hours=23))

    def test_fall_back_day(self):
        # 2026-11-01: clocks fall 2 AM EDT -> 1 AM EST; by noon New York is UTC-5
        self.assertEqual(us.trigger_cron(utc(2026, 10, 31, 16)), "0 16 * * *")
        self.assertEqual(us.trigger_cron(utc(2026, 11, 1, 17)), "0 17 * * *")
        self.assertEqual(us.slot_for(utc(2026, 11, 1, 17)), utc(2026, 11, 1, 18))
        gap = us.slot_for(utc(2026, 11, 1, 17)) - us.slot_for(utc(2026, 10, 31, 16))
        self.assertEqual(gap, timedelta(hours=25))

    def test_2027_dst_days(self):
        self.assertEqual(us.trigger_cron(utc(2027, 3, 13, 17)), "0 17 * * *")
        self.assertEqual(us.trigger_cron(utc(2027, 3, 14, 16)), "0 16 * * *")
        self.assertEqual(us.trigger_cron(utc(2027, 11, 6, 16)), "0 16 * * *")
        self.assertEqual(us.trigger_cron(utc(2027, 11, 7, 17)), "0 17 * * *")

    def test_naive_now_treated_as_utc(self):
        self.assertEqual(us.slot_for(datetime(2026, 12, 3, 17)), utc(2026, 12, 3, 18))


class TestSlotStatusAndWait(unittest.TestCase):
    def test_status_states(self):
        self.assertEqual(us.slot_status(utc(2026, 12, 3, 17, 30))["state"], "early")
        self.assertEqual(us.slot_status(utc(2026, 12, 3, 17, 30))["wait_seconds"], 1800)
        self.assertEqual(us.slot_status(utc(2026, 12, 3, 18, 0))["state"], "in_window")
        self.assertEqual(us.slot_status(utc(2026, 12, 3, 18, 20))["state"], "in_window")
        late = us.slot_status(utc(2026, 12, 3, 18, 21))
        self.assertEqual(late["state"], "late")
        self.assertEqual(late["minutes_late"], 21)

    def test_wait_lands_exactly_on_slot_est_and_edt(self):
        for start, slot in ((utc(2026, 12, 3, 17, 41, 7), utc(2026, 12, 3, 18)),
                            (utc(2026, 7, 15, 16, 12), utc(2026, 7, 15, 17))):
            clock = FakeClock(start)
            res = us.wait_for_slot(now_fn=clock, sleep_fn=clock.sleep, log=lambda *_: None)
            self.assertTrue(res["ok"])
            self.assertEqual(clock.now, slot)

    def test_in_window_and_late_do_not_sleep(self):
        for start in (utc(2026, 12, 3, 18, 10), utc(2026, 12, 3, 19, 30)):
            clock = FakeClock(start)
            res = us.wait_for_slot(now_fn=clock, sleep_fn=clock.sleep, log=lambda *_: None)
            self.assertTrue(res["ok"])
            self.assertEqual(clock.slept, [])

    def test_wait_beyond_cap_defers(self):
        clock = FakeClock(utc(2026, 12, 3, 12, 0))  # 7 AM ET, 6h early
        res = us.wait_for_slot(now_fn=clock, sleep_fn=clock.sleep, log=lambda *_: None)
        self.assertFalse(res["ok"])
        self.assertEqual(clock.slept, [])

    def test_due_ok_only_within_todays_window(self):
        now = utc(2026, 12, 3, 17, 5)
        self.assertTrue(us.due_ok("2026-12-03T18:05:00Z", now))
        self.assertTrue(us.due_ok("2026-12-03T18:20:00Z", now))
        self.assertFalse(us.due_ok("2026-12-03T18:21:00Z", now))
        self.assertFalse(us.due_ok("2026-12-04T03:00:00Z", now))
        self.assertFalse(us.due_ok("", now))
        # EDT
        self.assertTrue(us.due_ok("2026-07-15T17:00:00Z", utc(2026, 7, 15, 16)))
        self.assertFalse(us.due_ok("2026-07-15T18:00:00Z", utc(2026, 7, 15, 16)))


class TestYearOfDailySlots(unittest.TestCase):
    """Simulate every day 2026-01-01..2027-12-31: exactly one cron passes the clock
    guard, the 20h floor never blocks the slot (pre-flight at trigger time, Layer 0 at
    upload time), and the upload lands at 1:00 PM ET even with GitHub cron delay."""

    def test_every_day_including_dst(self):
        crons = {"0 16 * * *": 16, "0 17 * * *": 17}
        gate = CandleGate(state_file=Path(tempfile.mkdtemp()) / "s.json")
        last_upload = None
        d = date(2026, 1, 1)
        with tempfile.TemporaryDirectory() as tmp:
            hist = Path(tmp) / "upload_history.json"
            while d <= date(2027, 12, 31):
                matching = [c for c, h in crons.items() if us.trigger_cron(utc(d.year, d.month, d.day, h)) == c]
                self.assertEqual(len(matching), 1, d)
                fire = utc(d.year, d.month, d.day, crons[matching[0]]) + timedelta(minutes=(d.toordinal() % 4) * 10)
                if last_upload is not None:
                    hist.write_text(json.dumps([{"video_id": "v", "status": "uploaded",
                                                 "timestamp": last_upload.strftime("%Y-%m-%dT%H:%M:%SZ")}]))
                    self.assertTrue(decide(hist, fire, max_inline_wait_hours=0.0)["proceed"], (d, fire, last_upload))
                # render takes 15-50 min, then the uploader waits for the slot
                clock = FakeClock(fire + timedelta(minutes=15 + (d.toordinal() % 3) * 15))
                res = us.wait_for_slot(now_fn=clock, sleep_fn=clock.sleep, log=lambda *_: None)
                self.assertTrue(res["ok"])
                slot = us.slot_for(clock.now)
                self.assertLessEqual(abs(clock.now - slot), timedelta(minutes=20), d)
                local = clock.now.astimezone(us.SLOT_TZ)
                self.assertEqual((local.hour, local.date()), (13, d), d)
                if last_upload is not None:
                    elapsed = (clock.now - last_upload).total_seconds() / 3600
                    self.assertGreaterEqual(elapsed, 22.9, d)
                    self.assertTrue(gate.evaluate_upload_spacing(elapsed)["can_upload"], d)
                last_upload = clock.now
                d += timedelta(days=1)

    def test_floor_is_below_worst_case_slot_gap(self):
        # earliest pre-flight (trigger on spring-forward day, prior upload 20 min late) is ~21h40m
        self.assertLessEqual(MIN_UPLOAD_SPACING_HOURS, 21.0)
        # but still blocks a second upload the same day
        self.assertGreater(MIN_UPLOAD_SPACING_HOURS, 12.0)


class TestUploaderSlotWiring(unittest.TestCase):
    def test_wait_until_slot_sleeps_then_true(self):
        clock = FakeClock(utc(2026, 12, 3, 17, 30))
        self.assertTrue(yu.wait_until_slot(now_fn=clock, sleep_fn=clock.sleep))
        self.assertEqual(clock.now, utc(2026, 12, 3, 18))

    def _run_main(self, argv):
        order = []
        with tempfile.TemporaryDirectory() as d:
            clip = Path(d) / "c.mp4"
            clip.write_bytes(b"x")
            posts = Path(d) / "posts.json"
            posts.write_text(json.dumps([{"file": str(clip), "title": "t"}]))
            yu.HISTORY_FILE = Path(d) / "upload_history.json"
            with patch.object(sys, "argv", ["youtube_uploader.py", "--posts", str(posts), "--max", "1"] + argv), \
                 patch.object(yu, "wait_until_slot", side_effect=lambda: order.append("slot") or True), \
                 patch.object(yu, "check_candle_gate", side_effect=lambda *a, **k: order.append("gate") or (True, "ok")), \
                 patch.object(yu, "upload_short", side_effect=lambda *a, **k: order.append("upload") or "vid1"):
                with self.assertRaises(SystemExit) as cm:
                    yu.main()
        return order, cm.exception.code

    def test_slot_wait_runs_before_gate_and_upload(self):
        order, code = self._run_main(["--wait-for-slot"])
        self.assertEqual(order, ["slot", "gate", "upload"])
        self.assertEqual(code, 0)

    def test_no_slot_flag_no_wait(self):
        order, _ = self._run_main([])
        self.assertEqual(order, ["gate", "upload"])

    def test_slot_defer_exits_2_without_upload(self):
        with tempfile.TemporaryDirectory() as d:
            clip = Path(d) / "c.mp4"
            clip.write_bytes(b"x")
            posts = Path(d) / "posts.json"
            posts.write_text(json.dumps([{"file": str(clip), "title": "t"}]))
            with patch.object(sys, "argv", ["youtube_uploader.py", "--posts", str(posts), "--wait-for-slot"]), \
                 patch.object(yu, "wait_until_slot", return_value=False), \
                 patch.object(yu, "upload_short") as up:
                with self.assertRaises(SystemExit) as cm:
                    yu.main()
            self.assertEqual(cm.exception.code, yu.EXIT_DEFERRED)
            up.assert_not_called()


class TestWorkflowSchedule(unittest.TestCase):
    def test_workflow_crons_and_wiring(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        crons = set(re.findall(r"cron:\s*'([^']+)'", text))
        self.assertEqual(crons, {"0 16 * * *", "0 17 * * *"})
        self.assertIn("python3 upload_slot.py cron", text)
        self.assertIn("--wait-for-slot", text)
        self.assertIn("timer_ok == 'true'", text)
        self.assertIn("--max 1", text)
        self.assertNotIn("0 20 * * *", text)
        self.assertNotIn("0 21 * * *", text)


if __name__ == "__main__":
    unittest.main()
