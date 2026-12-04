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


CRONS = {"23 15 * * *": (15, 23), "47 15 * * *": (15, 47), "23 16 * * *": (16, 23), "47 16 * * *": (16, 47)}


def _hist(path, *stamps):
    path.write_text(json.dumps([{"video_id": f"v{i}", "status": "uploaded",
                                 "timestamp": t.strftime("%Y-%m-%dT%H:%M:%SZ")} for i, t in enumerate(stamps)]))
    return path


class TestYearOfDailySlots(unittest.TestCase):
    """Simulate every day 2026-01-01..2027-12-31 with all four off-the-hour crons
    (each delayed 0-30 min by GitHub, runs serialized by the workflow concurrency
    group): exactly one run per day uploads, at 1:00 PM ET, the 20h floor never
    blocks it, and every later run that day is skipped by the same-day dedupe."""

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
                for i, (h, m) in enumerate(sorted(CRONS.values())):
                    fire = utc(d.year, d.month, d.day, h, m) + timedelta(minutes=(d.toordinal() + i * 7) % 31)
                    start = max(fire, busy_until) if busy_until else fire
                    dec = us.clock_decision(start, [hist])
                    self.assertFalse(dec["handoff"], (d, start))
                    if not dec["ok"]:
                        if day_uploads:
                            self.assertIn("already uploaded", dec["reason"], (d, start))
                        busy_until = start + timedelta(minutes=2)
                        continue
                    self.assertEqual(day_uploads, 0, (d, start))  # never a second accepted run
                    if last_upload is not None:
                        self.assertTrue(decide(hist, start, max_inline_wait_hours=0.0)["proceed"], (d, start, last_upload))
                    clock = FakeClock(start + timedelta(minutes=15 + (d.toordinal() % 3) * 15))
                    res = us.wait_for_slot(now_fn=clock, sleep_fn=clock.sleep, log=lambda *_: None)
                    self.assertTrue(res["ok"])
                    local = clock.now.astimezone(us.SLOT_TZ)
                    self.assertEqual((local.hour, local.minute, local.date()), (13, 0, d), d)
                    if last_upload is not None:
                        elapsed = (clock.now - last_upload).total_seconds() / 3600
                        self.assertGreaterEqual(elapsed, 22.9, d)
                        self.assertTrue(gate.evaluate_upload_spacing(elapsed)["can_upload"], d)
                    last_upload = clock.now
                    _hist(hist, last_upload)
                    uploads.append(last_upload)
                    day_uploads += 1
                    busy_until = clock.now + timedelta(minutes=5)
                self.assertEqual(day_uploads, 1, d)
                d += timedelta(days=1)
        self.assertEqual(len(uploads), 730)

    def test_floor_is_below_worst_case_slot_gap(self):
        # earliest accepted cron pre-flight: 15:23 UTC on the spring-forward day
        # (11:23 EDT) after a prior upload 20 min late at 18:20 UTC -> ~21h03m
        self.assertLessEqual(MIN_UPLOAD_SPACING_HOURS, 21.0)
        # but still blocks a second upload the same day
        self.assertGreater(MIN_UPLOAD_SPACING_HOURS, 12.0)


class TestClockDecision(unittest.TestCase):
    def test_all_four_crons_inside_window_est_and_edt(self):
        for day in (date(2026, 12, 3), date(2026, 7, 15), date(2026, 3, 8), date(2026, 11, 1)):
            for h, m in CRONS.values():
                for delay in (0, 30):
                    t = utc(day.year, day.month, day.day, h, m) + timedelta(minutes=delay)
                    dec = us.clock_decision(t)
                    self.assertEqual(dec["state"], "run", (day, h, m, delay))

    def test_window_bounds_est(self):
        # slot 18:00 UTC (1 PM EST); window 15:00 .. 18:25 UTC
        self.assertEqual(us.clock_decision(utc(2026, 12, 4, 14, 59))["state"], "handoff")
        self.assertEqual(us.clock_decision(utc(2026, 12, 4, 15, 0))["state"], "run")
        self.assertEqual(us.clock_decision(utc(2026, 12, 4, 18, 25))["state"], "run")
        late = us.clock_decision(utc(2026, 12, 4, 18, 26))
        self.assertEqual((late["state"], late["ok"], late["handoff"]), ("skip", False, False))

    def test_window_bounds_edt(self):
        self.assertEqual(us.clock_decision(utc(2026, 7, 15, 13, 59))["state"], "handoff")
        self.assertEqual(us.clock_decision(utc(2026, 7, 15, 14, 0))["state"], "run")
        self.assertEqual(us.clock_decision(utc(2026, 7, 15, 17, 26))["state"], "skip")

    def test_accepted_run_can_always_wait_for_slot(self):
        # the earliest accepted start is within the uploader's wait cap, so it never defers
        self.assertEqual(us.PRE_SLOT_WINDOW, timedelta(seconds=us.MAX_SLOT_WAIT_SECONDS))
        clock = FakeClock(utc(2026, 12, 4, 15, 0) + timedelta(minutes=20))
        res = us.wait_for_slot(now_fn=clock, sleep_fn=clock.sleep, log=lambda *_: None)
        self.assertTrue(res["ok"])
        self.assertEqual(clock.now, utc(2026, 12, 4, 18))

    def test_timer_due_at_end_of_window_still_runs(self):
        # due_ok allows a re-check due at slot+20; the timer adds 60s and the runner queues
        due = utc(2026, 12, 3, 18, 20)
        self.assertTrue(us.due_ok(due, utc(2026, 12, 3, 17, 5)))
        self.assertEqual(us.clock_decision(due + timedelta(minutes=3))["state"], "run")

    def test_dec4_early_run_hands_off_and_chains_onto_the_slot(self):
        # Dec 4: GitHub started the run at ~08:54 UTC (03:54 EST), 9h early
        now = utc(2026, 12, 4, 8, 54)
        dec = us.clock_decision(now)
        self.assertEqual(dec["state"], "handoff")
        self.assertTrue(dec["handoff"])
        self.assertFalse(dec["ok"])
        self.assertEqual(dec["handoff_at"], "2026-12-04T17:00:00Z")  # noon EST
        self.assertEqual(dec["handoff_seconds"], 8 * 3600 + 6 * 60)
        hops = 0
        while dec["state"] == "handoff":
            hops += 1
            self.assertLessEqual(hops, 3)
            # exact_due_timer: sleep min(wait, cap), dispatch, the new run starts ~1 min later
            now += timedelta(seconds=min(dec["handoff_seconds"], us.TIMER_MAX_SLEEP_SECONDS) + 60)
            dec = us.clock_decision(now)
        self.assertEqual(hops, 2)
        self.assertEqual(dec["state"], "run")
        clock = FakeClock(now + timedelta(minutes=40))  # render
        self.assertTrue(us.wait_for_slot(now_fn=clock, sleep_fn=clock.sleep, log=lambda *_: None)["ok"])
        self.assertEqual(clock.now, utc(2026, 12, 4, 18))

    def test_handoff_edt_targets_noon_edt(self):
        dec = us.clock_decision(utc(2026, 7, 15, 9, 0))
        self.assertEqual(dec["handoff_at"], "2026-07-15T16:00:00Z")
        self.assertEqual(dec["handoff_seconds"], 7 * 3600)

    def test_timer_hop_fits_the_job_timeout(self):
        self.assertLessEqual(us.TIMER_MAX_SLEEP_SECONDS + 600, 360 * 60)
        text = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn(f"MAX_SLEEP={us.TIMER_MAX_SLEEP_SECONDS}", text)

    def test_no_handoff_when_already_uploaded_today(self):
        with tempfile.TemporaryDirectory() as d:
            # something already went up at 1 AM EST today; a 03:54 EST early run must not hand off
            hist = _hist(Path(d) / "h.json", utc(2026, 12, 4, 6, 0))
            dec = us.clock_decision(utc(2026, 12, 4, 8, 54), [hist])
            self.assertEqual(dec["state"], "skip")
            self.assertFalse(dec["handoff"])
            self.assertEqual(dec["handoff_seconds"], 0)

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
            self.assertIn(keys["handoff"], {"true", "false"})
            self.assertTrue(keys["handoff_seconds"].isdigit())
            self.assertIn("handoff_at", keys)


class TestNoDoubleUploadCronAndDispatch(unittest.TestCase):
    """A cron run and a slot_run (or timer) dispatch on the same ET day upload once."""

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
                 patch.object(yu, "upload_short", side_effect=lambda *a, **k: calls.append(a) or upload_ids[0]):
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
                self.assertFalse(dec["handoff"], later)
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
                 patch.object(yu, "upload_short", return_value="vid2") as up:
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
    def setUp(self):
        import yaml
        self.text = WORKFLOW.read_text(encoding="utf-8")
        self.wf = yaml.safe_load(self.text)
        self.on = self.wf.get("on", self.wf.get(True))

    def test_crons_off_the_hour(self):
        crons = [c["cron"] for c in self.on["schedule"]]
        self.assertEqual(set(crons), set(CRONS))
        self.assertTrue(all(not c.startswith("0 ") for c in crons))
        self.assertNotIn("upload_slot.py cron", self.text)
        self.assertIn("python3 upload_slot.py clock --history upload_history.json", self.text)

    def test_slot_run_input(self):
        inp = self.on["workflow_dispatch"]["inputs"]["slot_run"]
        self.assertEqual(inp["type"], "boolean")
        self.assertIs(inp["default"], False)
        self.assertLessEqual(len(self.on["workflow_dispatch"]["inputs"]), 25)

    def test_slot_run_wired_like_schedule(self):
        steps = {s.get("id") or s.get("name"): s for s in self.wf["jobs"]["preflight"]["steps"]}
        self.assertIn("inputs.slot_run", steps["clock"]["run"])
        self.assertIn("!inputs.slot_run", steps["gate"]["env"]["PREFLIGHT_BYPASS"])
        env = self.wf["jobs"]["auto-clip"]["env"]
        self.assertIn("inputs.slot_run", env["SLOT_RUN"])
        self.assertIn("vars.AUTO_UPLOAD", env["DO_UPLOAD"])
        self.assertIn("inputs.slot_run", env["DO_UPLOAD"])
        self.assertIn('[ "$SLOT_RUN" = "true" ]', self.text)
        self.assertIn("--wait-for-slot", self.text)
        self.assertIn("--also-history", self.text)
        self.assertIn("--max 1", self.text)
        self.assertIn("timer_ok == 'true'", self.text)

    def test_timer_takes_the_handoff(self):
        timer = self.wf["jobs"]["exact_due_timer"]
        self.assertIn("needs.preflight.outputs.handoff == 'true'", timer["if"])
        self.assertEqual(self.wf["jobs"]["preflight"]["outputs"]["handoff"], "${{ steps.clock.outputs.handoff }}")
        self.assertIn("-f slot_run=true", self.text)
        self.assertIn("-f from_timer=true", self.text)

    def test_runs_serialized(self):
        self.assertEqual(self.wf["concurrency"]["group"], "auto-clip")
        self.assertIs(self.wf["concurrency"]["cancel-in-progress"], False)


if __name__ == "__main__":
    unittest.main()
