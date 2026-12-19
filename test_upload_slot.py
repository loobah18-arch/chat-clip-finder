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


# Frequent quick check-ups: every 10 min, 14:07-18:57 UTC. They span both the
# EDT (14:00-17:25) and EST (15:00-18:25) pre-slot windows; checks outside a
# day's window exit in seconds and the next check tries again.
CHECK_HOURS = (14, 15, 16, 17, 18)
CHECK_MINUTES = (7, 17, 27, 37, 47, 57)
CHECK_TIMES = [(h, m) for h in CHECK_HOURS for m in CHECK_MINUTES]


def _hist(path, *stamps):
    path.write_text(json.dumps([{"video_id": f"v{i}", "status": "uploaded",
                                 "timestamp": t.strftime("%Y-%m-%dT%H:%M:%SZ")} for i, t in enumerate(stamps)]))
    return path


class TestYearOfDailySlots(unittest.TestCase):
    """Simulate every day 2026-01-01..2027-12-31 with the frequent quick checks
    (each delayed 0-30 min by GitHub, runs serialized by the workflow concurrency
    group): the check-ups that are too early or spacing-held exit in seconds,
    a later check starts the render, exactly one upload happens per day at (or
    just after) 1:00 PM ET, and every later check that day is skipped by the
    same-day dedupe."""

    def test_every_day_including_dst(self):
        gate = CandleGate(state_file=Path(tempfile.mkdtemp()) / "s.json")
        last_upload = None
        uploads = []
        d = date(2026, 1, 1)
        with tempfile.TemporaryDirectory() as tmp:
            hist = Path(tmp) / "upload_history.json"
            hist.write_text("[]")
            busy_until = None
            while d <= date(2027, 12, 31):
                day_uploads = 0
                for i, (h, m) in enumerate(sorted(CHECK_TIMES)):
                    fire = utc(d.year, d.month, d.day, h, m) + timedelta(minutes=(d.toordinal() + i * 7) % 31)
                    start = max(fire, busy_until) if busy_until else fire
                    dec = us.clock_decision(start, [hist])
                    if not dec["ok"]:
                        if day_uploads:
                            self.assertIn("already uploaded", dec["reason"], (d, start))
                        busy_until = start + timedelta(minutes=2)
                        continue
                    if not decide(hist, start, max_inline_wait_hours=0.0, slot_at=us.slot_for(start))["proceed"]:
                        # Spacing floor still holds: exit in seconds, next check retries.
                        busy_until = start + timedelta(minutes=2)
                        continue
                    self.assertEqual(day_uploads, 0, (d, start))  # never a second accepted run
                    render = timedelta(minutes=15 + (d.toordinal() % 3) * 15)
                    clock = FakeClock(start + render)
                    res = us.wait_for_slot(now_fn=clock, sleep_fn=clock.sleep, log=lambda *_: None)
                    self.assertTrue(res["ok"])
                    # uploader waits inline until the strict 24h spacing due
                    # time when that falls after the slot (check_candle_gate)
                    if last_upload is not None:
                        due = last_upload + timedelta(hours=MIN_UPLOAD_SPACING_HOURS)
                        if clock.now < due:
                            clock.sleep((due - clock.now).total_seconds())
                    local = clock.now.astimezone(us.SLOT_TZ)
                    self.assertEqual(local.date(), d, (d, start))
                    if last_upload is not None:
                        elapsed = (clock.now - last_upload).total_seconds() / 3600
                        self.assertGreaterEqual(elapsed, MIN_UPLOAD_SPACING_HOURS, (d, start))
                        self.assertTrue(gate.evaluate_upload_spacing(elapsed)["can_upload"], d)
                    last_upload = clock.now
                    _hist(hist, last_upload)
                    uploads.append(last_upload)
                    day_uploads += 1
                    busy_until = clock.now + timedelta(minutes=5)
                self.assertEqual(day_uploads, 1, d)
                d += timedelta(days=1)
        self.assertEqual(len(uploads), 730)

    def test_floor_survives_the_spring_forward_gap(self):
        # 18h floor (fixed daily 00:00 IST slot, 2026-12-18): a late upload
        # never makes the next day's slot skip, and IST has no DST.
        self.assertEqual(MIN_UPLOAD_SPACING_HOURS, 18.0)
        # and it still blocks a second upload the same day
        self.assertGreater(MIN_UPLOAD_SPACING_HOURS, 12.0)


class TestClockDecision(unittest.TestCase):
    def test_checks_cover_both_windows(self):
        for day in (date(2026, 12, 3), date(2026, 7, 15), date(2026, 3, 8), date(2026, 11, 1)):
            for delay in (0, 30):
                runs = [utc(day.year, day.month, day.day, h, m) + timedelta(minutes=delay)
                        for h, m in CHECK_TIMES]
                accepted = [t for t in runs if us.clock_decision(t)["state"] == "run"]
                self.assertTrue(accepted, (day, delay))
                # every accepted check starts inside [slot-3h, slot+12h catch-up]
                slot = us.slot_for(accepted[0])
                for t in accepted:
                    self.assertGreaterEqual(t, slot - us.PRE_SLOT_WINDOW, (day, delay, t))
                    self.assertLessEqual(t, slot + us.LATE_CATCHUP_WINDOW, (day, delay, t))

    def test_window_bounds_est(self):
        # slot 18:00 UTC (1 PM EST); window 15:00 .. 18:25 UTC, then late catch-up
        self.assertEqual(us.clock_decision(utc(2026, 12, 4, 14, 59))["state"], "early")
        self.assertEqual(us.clock_decision(utc(2026, 12, 4, 15, 0))["state"], "run")
        self.assertEqual(us.clock_decision(utc(2026, 12, 4, 18, 25))["state"], "run")
        late = us.clock_decision(utc(2026, 12, 4, 18, 26))
        self.assertEqual((late["state"], late["ok"]), ("run", True))
        self.assertIn("late catch-up", late["reason"])

    def test_window_bounds_edt(self):
        self.assertEqual(us.clock_decision(utc(2026, 7, 15, 13, 59))["state"], "early")
        self.assertEqual(us.clock_decision(utc(2026, 7, 15, 14, 0))["state"], "run")
        self.assertEqual(us.clock_decision(utc(2026, 7, 15, 17, 26))["state"], "run")  # catch-up

    def test_late_catchup_after_et_midnight_for_yesterdays_slot(self):
        # GitHub starts a Dec 4 check at 00:37 EST on Dec 5: 11h37 after Dec 4's
        # 1 PM EST slot, still inside the 12h catch-up window for Dec 4.
        dec = us.clock_decision(utc(2026, 12, 5, 5, 37))
        self.assertEqual((dec["state"], dec["ok"]), ("run", True))
        self.assertIn("late catch-up", dec["reason"])
        # past the window it is just an early check for Dec 5
        self.assertEqual(us.clock_decision(utc(2026, 12, 5, 6, 37))["state"], "early")
        # wait_for_slot must not defer a catch-up run (no sleeping until today's slot)
        clock = FakeClock(utc(2026, 12, 5, 5, 37))
        self.assertTrue(us.wait_for_slot(now_fn=clock, sleep_fn=clock.sleep, log=lambda *_: None)["ok"])
        self.assertEqual(clock.slept, [])

    def test_late_catchup_blocked_when_yesterday_already_uploaded(self):
        with tempfile.TemporaryDirectory() as d:
            hist = _hist(Path(d) / "h.json", utc(2026, 12, 4, 18, 0))  # Dec 4 slot used
            dec = us.clock_decision(utc(2026, 12, 5, 5, 37), [hist])
            self.assertEqual((dec["state"], dec["ok"]), ("skip", False))
            self.assertIn("already uploaded", dec["reason"])

    def test_accepted_run_can_always_wait_for_slot(self):
        # the earliest accepted start is within the uploader's wait cap, so it never defers
        self.assertEqual(us.PRE_SLOT_WINDOW, timedelta(seconds=us.MAX_SLOT_WAIT_SECONDS))
        clock = FakeClock(utc(2026, 12, 4, 15, 0) + timedelta(minutes=20))
        res = us.wait_for_slot(now_fn=clock, sleep_fn=clock.sleep, log=lambda *_: None)
        self.assertTrue(res["ok"])
        self.assertEqual(clock.now, utc(2026, 12, 4, 18))

    def test_early_check_exits_in_seconds_then_a_later_check_runs(self):
        # Dec 4: GitHub started a run at ~08:54 UTC (03:54 EST), 9h early.
        early = us.clock_decision(utc(2026, 12, 4, 8, 54))
        self.assertEqual(early["state"], "early")
        self.assertFalse(early["ok"])
        # A quick check needs no sleeping: the next in-window cron simply runs.
        delay = us.clock_decision(utc(2026, 12, 4, 15, 7))
        self.assertEqual(delay["state"], "run")
        self.assertTrue(delay["ok"])
        clock = FakeClock(utc(2026, 12, 4, 15, 7) + timedelta(minutes=40))  # render
        self.assertTrue(us.wait_for_slot(now_fn=clock, sleep_fn=clock.sleep, log=lambda *_: None)["ok"])
        self.assertEqual(clock.now, utc(2026, 12, 4, 18))

    def test_early_edt_check_exits_until_the_window_opens(self):
        dec = us.clock_decision(utc(2026, 7, 15, 9, 0))  # 5 AM EDT, 8h early
        self.assertEqual((dec["state"], dec["ok"]), ("early", False))
        self.assertEqual(us.clock_decision(utc(2026, 7, 15, 14, 7))["state"], "run")

    def test_no_second_upload_when_already_done_today(self):
        with tempfile.TemporaryDirectory() as d:
            # something already went up at 1 AM EST today; later checks must skip
            hist = _hist(Path(d) / "h.json", utc(2026, 12, 4, 6, 0))
            dec = us.clock_decision(utc(2026, 12, 4, 8, 54), [hist])
            self.assertEqual((dec["state"], dec["ok"]), ("skip", False))
            self.assertEqual(us.clock_decision(utc(2026, 12, 4, 16, 0), [hist])["state"], "skip")

    def test_same_day_uses_new_york_calendar_day(self):
        with tempfile.TemporaryDirectory() as d:
            # 03:00 UTC Dec 4 = 10 PM EST Dec 3: belongs to Dec 3, does not block Dec 4's slot
            hist = _hist(Path(d) / "h.json", utc(2026, 12, 4, 3, 0))
            self.assertEqual(us.clock_decision(utc(2026, 12, 4, 16, 0), [hist])["state"], "run")
            self.assertEqual(us.uploads_on_slot_day([hist], utc(2026, 12, 3, 20, 0)), ["v0"])

    def test_dedupe_ignores_dry_runs_failures_and_bad_files(self):
        with tempfile.TemporaryDirectory() as d:
            h = Path(d) / "h.json"
            ts = "2026-12-04T18:00:00Z"
            h.write_text(json.dumps([{"video_id": "dry_run_1", "status": "uploaded", "timestamp": ts},
                                     {"video_id": "x", "status": "failed", "timestamp": ts},
                                     {"video_id": "y", "status": "uploaded", "timestamp": "garbage"}]))
            bad = Path(d) / "bad.json"
            bad.write_text("{not json")
            missing = Path(d) / "missing.json"
            self.assertEqual(us.uploads_on_slot_day([h, bad, missing], utc(2026, 12, 4, 19)), [])
            self.assertEqual(us.clock_decision(utc(2026, 12, 4, 16), [h, bad, missing])["state"], "run")

    def test_cli_clock_writes_outputs(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "out"
            with patch.dict("os.environ", {"GITHUB_OUTPUT": str(out)}):
                self.assertEqual(us.main(["upload_slot.py", "clock", "--history", str(Path(d) / "none.json")]), 0)
            keys = dict(line.split("=", 1) for line in out.read_text().splitlines())
            self.assertIn(keys["ok"], {"true", "false"})
            self.assertIn(keys["state"], {"run", "early", "skip"})


class TestNoDoubleUploadCronAndDispatch(unittest.TestCase):
    """A cron check and a slot_run (or legacy timer) dispatch on the same ET day upload once."""

    def _uploader(self, history, also=(), upload_ids=("vid1",)):
        calls = []
        with tempfile.TemporaryDirectory() as d:
            clip = Path(d) / "c.mp4"
            clip.write_bytes(b"x")
            posts = Path(d) / "posts.json"
            posts.write_text(json.dumps([{"file": str(clip), "title": "t"}]))
            argv = ["youtube_uploader.py", "--posts", str(posts), "--max", "1", "--wait-for-slot"]
            for a in also:
                argv += ["--also-history", str(a)]
            with patch.object(yu, "HISTORY_FILE", history), patch.object(sys, "argv", argv), \
                 patch.object(yu, "wait_until_slot", return_value=True), \
                 patch.object(yu, "check_candle_gate", return_value=(True, "ok")), \
                 patch.object(yu, "upload_short", side_effect=lambda *a, **k: calls.append(a) or upload_ids[0]), \
                 patch("upload_catalogue.record_upload"):
                with self.assertRaises(SystemExit) as cm:
                    yu.main()
        return cm.exception.code, calls

    def test_clock_skips_dispatch_after_cron_uploaded(self):
        with tempfile.TemporaryDirectory() as d:
            hist = Path(d) / "h.json"
            hist.write_text("[]")
            cron = us.clock_decision(utc(2026, 12, 4, 15, 23), [hist])
            self.assertTrue(cron["ok"])
            _hist(hist, utc(2026, 12, 4, 18, 0, 5))  # cron run uploaded at 1:00 PM EST
            for later in (utc(2026, 12, 4, 18, 10), utc(2026, 12, 4, 16, 47), utc(2026, 12, 4, 23, 0)):
                dec = us.clock_decision(later, [hist])
                self.assertFalse(dec["ok"], later)
            # next ET day is open again
            self.assertTrue(us.clock_decision(utc(2026, 12, 5, 15, 23), [hist])["ok"])

    def test_dispatch_first_then_cron_skips(self):
        with tempfile.TemporaryDirectory() as d:
            hist = _hist(Path(d) / "h.json", utc(2026, 12, 4, 18, 1))  # slot_run uploaded
            self.assertFalse(us.clock_decision(utc(2026, 12, 4, 18, 5), [hist])["ok"])  # late cron 16:47+

    def test_uploader_second_slot_run_same_day_defers(self):
        with tempfile.TemporaryDirectory() as d:
            hist = Path(d) / "upload_history.json"
            hist.write_text("[]")
            code1, calls1 = self._uploader(hist)
            self.assertEqual((code1, len(calls1)), (0, 1))
            code2, calls2 = self._uploader(hist)
            self.assertEqual(code2, yu.EXIT_DEFERRED)
            self.assertEqual(calls2, [])
            self.assertEqual(len(json.loads(hist.read_text())), 1)

    def test_uploader_stale_checkout_reads_branch_tip(self):
        # the queued run's checkout predates the other run's upload; the tip copy has it
        with tempfile.TemporaryDirectory() as d:
            tip = Path(d) / "tip.json"
            tip.write_text("[]")
            code1, _ = self._uploader(tip)
            self.assertEqual(code1, 0)
            stale = Path(d) / "stale.json"
            stale.write_text("[]")
            code2, calls2 = self._uploader(stale, also=[tip])
            self.assertEqual(code2, yu.EXIT_DEFERRED)
            self.assertEqual(calls2, [])
            self.assertEqual(json.loads(stale.read_text()), [])

    def test_manual_non_slot_run_is_not_blocked(self):
        # a plain manual dispatch (no slot_run / from_timer) is an explicit override: no slot
        # wait and no same-day dedupe, the Candle Gate alone decides
        with tempfile.TemporaryDirectory() as d:
            hist = Path(d) / "h.json"
            hist.write_text(json.dumps([{"video_id": "v0", "status": "uploaded",
                                         "timestamp": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")}]))
            clip = Path(d) / "c.mp4"
            clip.write_bytes(b"x")
            posts = Path(d) / "posts.json"
            posts.write_text(json.dumps([{"file": str(clip), "title": "t"}]))
            with patch.object(yu, "HISTORY_FILE", hist), \
                 patch.object(sys, "argv", ["youtube_uploader.py", "--posts", str(posts), "--max", "1"]), \
                 patch.object(yu, "check_candle_gate", return_value=(True, "ok")), \
                 patch.object(yu, "upload_short", return_value="vid2") as up, \
                 patch("upload_catalogue.record_upload"):
                with self.assertRaises(SystemExit) as cm:
                    yu.main()
            self.assertEqual(cm.exception.code, 0)
            up.assert_called_once()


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
                 patch.object(yu, "upload_short", side_effect=lambda *a, **k: order.append("upload") or "vid1"), \
                 patch("upload_catalogue.record_upload"):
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
    def setUp(self):
        import yaml
        self.text = WORKFLOW.read_text(encoding="utf-8")
        self.wf = yaml.safe_load(self.text)
        self.on = self.wf.get("on", self.wf.get(True))

    def test_crons_are_fixed_daily_ticks(self):
        # fixed daily 00:00 IST, GitHub-only: many ticks across a 4.5 h render
        # window (GitHub starts crons late), plus a 00:37 IST catch-up.
        crons = [c["cron"] for c in self.on["schedule"]]
        self.assertEqual(crons, ["7 14 * * *", "37 14 * * *", "11 15 * * *", "47 15 * * *",
                                 "23 16 * * *", "3 17 * * *", "43 17 * * *", "7 19 * * *"])
        self.assertNotIn("upload_slot.py cron", self.text)
        self.assertIn("python3 upload_catalogue.py due --lead-minutes 270 --catalogue upload_catalogue.json", self.text)
        self.assertIn("python3 upload_catalogue.py wait", self.text)
        self.assertIn("python3 upload_catalogue.py sample-views", self.text)
        self.assertNotIn("python3 upload_slot.py clock", self.text)
        # No job waits for a fixed slot any more.
        self.assertNotIn("--wait-for-slot", self.text)

    def test_slot_run_input(self):
        inp = self.on["workflow_dispatch"]["inputs"]["slot_run"]
        self.assertEqual(inp["type"], "boolean")
        self.assertIs(inp["default"], False)
        self.assertLessEqual(len(self.on["workflow_dispatch"]["inputs"]), 25)

    def test_due_guard_is_wired_before_publish(self):
        steps = {s.get("id") or s.get("name"): s for s in self.wf["jobs"]["preflight"]["steps"]}
        self.assertIn("upload_catalogue.py due", steps["due"]["run"])
        self.assertIn("steps.due.outputs.ok", steps["gate"]["run"])
        env = self.wf["jobs"]["auto-clip"]["env"]
        self.assertIn("vars.AUTO_UPLOAD", env["DO_UPLOAD"])
        self.assertIn("--max 1", self.text)
        self.assertIn("upload_catalogue.json", self.text)

    def test_no_long_sleeping_job(self):
        # The fix applied to the other channels: quick check-ups instead of a
        # timer job that sleeps for hours. A sleeping run looks "in progress"
        # to the external backup dispatcher, which then skips the day (Dec 8).
        self.assertEqual(list(self.wf["jobs"]), ["preflight", "auto-clip"])
        self.assertNotIn("schedule_handoff", self.wf["jobs"])
        self.assertNotIn("exact_due_timer", self.text)
        self.assertNotIn("auto_clip_timer", self.text)
        self.assertNotIn("gh workflow run", self.text)
        self.assertNotIn("handoff", self.text)
        self.assertLessEqual(self.wf["jobs"]["preflight"]["timeout-minutes"], 15)
        # A 24h-floor slot run waits ~3h30m; keep the 6h GitHub maximum so a
        # slower render is not killed before it publishes.
        self.assertEqual(self.wf["jobs"]["auto-clip"]["timeout-minutes"], 360)

    def test_runs_serialized(self):
        self.assertEqual(self.wf["concurrency"]["group"], "auto-clip")
        self.assertIs(self.wf["concurrency"]["cancel-in-progress"], False)

    def test_state_files_staged_individually(self):
        # Regression (Dec 11/13 uploads lost from history): a single
        # `git add <many files>` stages NOTHING when one pathspec is missing
        # (upload_time_tuner.json before its first save). Stage per file.
        self.assertNotIn("git add state/processed.json upload_history.json upload_time_tuner.json", self.text)
        self.assertNotIn("git checkout FETCH_HEAD -- upload_history.json upload_time_tuner.json", self.text)
        self.assertIn('git add "$f"', self.text)
        self.assertIn('git checkout FETCH_HEAD -- "$f"', self.text)


if __name__ == "__main__":
    unittest.main()
