#!/usr/bin/env python3
"""
Comprehensive test suite for Chat Clip Finder (both Node.js and Python implementations)
"""

import unittest
from unittest import mock
import json
import subprocess
import tempfile
import os
from pathlib import Path

from chat_clips import format_hms, calculate_median


class TestChatClipFinder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo_dir = Path(__file__).resolve().parent
        cls.demo_json = cls.repo_dir / "demo_chat.json"
        if not cls.demo_json.exists():
            from generate_demo_chat import generate_demo_chat
            generate_demo_chat(str(cls.demo_json))

    def test_format_hms(self):
        self.assertEqual(format_hms(0), "0:00:00")
        self.assertEqual(format_hms(59), "0:00:59")
        self.assertEqual(format_hms(60), "0:01:00")
        self.assertEqual(format_hms(3665), "1:01:05")
        self.assertEqual(format_hms(7200), "2:00:00")

    def test_calculate_median(self):
        self.assertEqual(calculate_median([]), 0)
        self.assertEqual(calculate_median([5]), 5)
        self.assertEqual(calculate_median([1, 10, 2]), 2)
        self.assertEqual(calculate_median([1, 2, 3, 4]), 3)

    def test_spike_detection_logic(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            test_chat = tmp_path / "test_chat.json"

            # 600 seconds total (10 mins)
            # Baseline: 1 msg every 10s (indices 0..59)
            # Big spike at 300s (index 30): 50 msgs
            comments = [{"content_offset_seconds": float(t)} for t in range(0, 600, 10)]
            for _ in range(50):
                comments.append({"content_offset_seconds": 300.0 + (_ * 0.1)})
            comments.sort(key=lambda c: c["content_offset_seconds"])

            with open(test_chat, "w", encoding="utf-8") as f:
                json.dump({"comments": comments}, f)

            out_dir = tmp_path / "out"
            res = subprocess.run(
                ["python3", str(self.repo_dir / "chat_clips.py"), str(test_chat), "--out", str(out_dir), "--dry-run"],
                capture_output=True,
                text=True
            )
            self.assertEqual(res.returncode, 0, f"Python CLI failed: {res.stderr}")

            moments_file = out_dir / "moments.json"
            self.assertTrue(moments_file.exists())

            with open(moments_file, "r") as f:
                data = json.load(f)

            self.assertGreaterEqual(len(data), 1)
            top_moment = data[0]
            self.assertEqual(top_moment["t"], 300)
            self.assertEqual(top_moment["timestamp"], "0:05:00")
            self.assertEqual(top_moment["start"], 280)  # 300 - 20 (before)
            self.assertEqual(top_moment["end"], 310)    # 300 + 10 (after)

    def test_node_and_python_parity_on_demo_chat(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            out_py = tmp_path / "clips_py"
            out_node = tmp_path / "clips_node"

            # Run Python implementation
            res_py = subprocess.run(
                ["python3", str(self.repo_dir / "chat_clips.py"), str(self.demo_json), "--out", str(out_py), "--dry-run"],
                capture_output=True,
                text=True
            )
            self.assertEqual(res_py.returncode, 0, f"Python run failed: {res_py.stderr}")

            # Run Node implementation
            res_node = subprocess.run(
                ["node", str(self.repo_dir / "chat-clips.mjs"), str(self.demo_json), "--out", str(out_node), "--dry-run"],
                capture_output=True,
                text=True
            )
            self.assertEqual(res_node.returncode, 0, f"Node run failed: {res_node.stderr}")

            with open(out_py / "moments.json") as f:
                data_py = json.load(f)

            with open(out_node / "moments.json") as f:
                data_node = json.load(f)

            self.assertEqual(len(data_py), len(data_node))
            for p, n in zip(data_py, data_node):
                self.assertEqual(p["t"], n["t"], "Peak timestamps do not match")
                self.assertEqual(p["start"], n["start"], "Clip start times do not match")
                self.assertEqual(p["end"], n["end"], "Clip end times do not match")
                self.assertEqual(p["clipStart"], n["clipStart"])
                self.assertEqual(p["clipEnd"], n["clipEnd"])

    def test_custom_cli_flags(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            out_dir = tmp_path / "custom_out"

            res = subprocess.run(
                [
                    "python3", str(self.repo_dir / "chat_clips.py"),
                    str(self.demo_json),
                    "--out", str(out_dir),
                    "--top", "3",
                    "--before", "15",
                    "--after", "15",
                    "--gap", "120",
                    "--dry-run"
                ],
                capture_output=True,
                text=True
            )
            self.assertEqual(res.returncode, 0)
            with open(out_dir / "moments.json") as f:
                data = json.load(f)

            self.assertEqual(len(data), 3)
            for item in data:
                self.assertEqual(item["duration"], 30)
                self.assertEqual(item["end"] - item["start"], 30)

    def test_caption_helper_help(self):
        res = subprocess.run(
            ["python3", str(self.repo_dir / "caption_helper.py"), "--help"],
            capture_output=True,
            text=True
        )
        self.assertEqual(res.returncode, 0)
        self.assertIn("Caption Helper", res.stdout)

    def test_reaction_classifier_emoji_and_gta6(self):
        from ccf.chat import classify
        self.assertGreater(classify("💀💀", "gta6")[0], 0)        # emoji-only messages count now
        self.assertGreater(classify("😭", "gta6")[0], 0)
        self.assertEqual(classify("well done", "gta6")[0], 0)      # 'l' inside words is not an L
        self.assertEqual(classify("WASTED", "gta6")[1], "game")
        self.assertLess(classify("W", "gta6")[0], classify("KEKW", "gta6")[0])  # single letters weigh less
        # "other" games still score game words, so spikes are not random chatter
        self.assertEqual(classify("ace clutch", "valorant")[1], "game")
        self.assertEqual(classify("los santos", "gta5")[1], "game")
        self.assertEqual(classify("nice shirt", "valorant")[0], 0)
        from ccf.titles import _game_label
        self.assertEqual(_game_label("cyberpunk2077"), "Cyberpunk 2077")
        self.assertEqual(_game_label("valorant"), "Valorant")

    def test_youtube_live_chat_loader(self):
        from ccf.chat import load_chat
        with tempfile.TemporaryDirectory() as tmpdir:
            p = Path(tmpdir) / "x.live_chat.json"
            line = {"replayChatItemAction": {"videoOffsetTimeMsec": "12500", "actions": [{"addChatItemAction": {
                "item": {"liveChatTextMessageRenderer": {"message": {"runs": [{"text": "NO WAY "},
                {"emoji": {"emojiId": "💀"}}]}, "authorName": {"simpleText": "a"}}}}}]}}
            p.write_text(json.dumps(line, ensure_ascii=False) + "\n", encoding="utf-8")
            msgs, length = load_chat(p)
            self.assertEqual(len(msgs), 1)
            self.assertAlmostEqual(msgs[0]["t"], 12.5)
            self.assertIn("💀", msgs[0]["text"])

    def test_source_kinds(self):
        from ccf.sources import kind_of
        self.assertEqual(kind_of("https://www.youtube.com/watch?v=abc"), "youtube")
        self.assertEqual(kind_of("https://youtu.be/abc"), "youtube")
        self.assertEqual(kind_of("https://www.twitch.tv/videos/1234567890"), "twitch")

    def test_titles_are_unique_per_clip(self):
        from ccf import titles
        a = titles.make(1, "laugh", "", "kai", "gta6")
        b = titles.make(2, "shock", "", "kai", "gta6")
        self.assertNotEqual(a["title"], b["title"])
        self.assertIn("GTA6", a["tags"])
        self.assertEqual(a["credit"], "@kai")
        # Streamer credit goes at the end, never as a leading "@handle:" prefix.
        self.assertFalse(a["title"].startswith("@"))
        self.assertFalse(b["title"].startswith("@"))
        self.assertIn("@kai", a["title"])

    def test_ground_to_clip_matches_heist_scene_and_avoids_wrong_pronouns(self):
        from ccf import titles
        meta = titles.make(1, "game", "", "EmmaLayneToo", "gta6")
        words = [
            {"w": "we", "s": 1.0, "e": 1.2},
            {"w": "just", "s": 1.2, "e": 1.4},
            {"w": "cut", "s": 1.4, "e": 1.6},
            {"w": "the", "s": 1.6, "e": 1.7},
            {"w": "container", "s": 1.7, "e": 2.1},
            {"w": "lock", "s": 2.1, "e": 2.4},
            {"w": "and", "s": 2.4, "e": 2.6},
            {"w": "stole", "s": 2.6, "e": 2.9},
            {"w": "a", "s": 2.9, "e": 3.0},
            {"w": "supercar", "s": 3.0, "e": 3.5},
        ]
        chats = [
            {"author": "nightbot", "text": "!discord join now"},
            {"author": "viewer1", "text": "no way she actually stole the whole supercar 💀"},
        ]
        with mock.patch.dict("os.environ", {"GROQ_API_KEY": ""}, clear=False):
            grounded = titles.ground_to_clip(
                meta,
                words=words,
                chat_messages=chats,
                source_title="Lucia Cosplay - Chapter 4 [Gta6 Day 12] !s",
                streamer="EmmaLayneToo",
                game="gta6",
                kind="game",
                rank=1,
            )
        low_title = grounded["title"].lower()
        self.assertIn("@emmalaynetoo", low_title)
        self.assertTrue(any(k in low_title for k in ("container", "car", "heist", "supercar")))
        self.assertNotIn("physics", low_title)
        self.assertEqual(grounded["ig_comment"]["text"], "no way she actually stole the whole supercar 💀")
        self.assertNotIn("folded like laundry", grounded["ig_comment"]["text"].lower())

    def test_ground_to_clip_theme_fallback_without_chat_quote(self):
        from ccf import titles
        meta = titles.make(1, "shock", "", "EmmaLayneToo", "gta6")
        words = [{"w": "unlock", "s": 0.5, "e": 0.9}, {"w": "container", "s": 1.0, "e": 1.5}]
        with mock.patch.dict("os.environ", {"GROQ_API_KEY": ""}, clear=False):
            grounded = titles.ground_to_clip(
                meta,
                words=words,
                chat_messages=[],
                source_title="Lucia Cosplay",
                streamer="EmmaLayneToo",
                game="gta6",
                kind="shock",
                rank=1,
            )
        # No real viewer comment in chat -> no sticker (never an invented one).
        self.assertIsNone(grounded["ig_comment"])

    def test_ground_to_clip_spoken_quote(self):
        from ccf import titles
        meta = titles.make(1, "shock", "", "EmmaLayneToo", "gta6")
        words = [
            {"w": "Wait", "s": 0.1, "e": 0.3},
            {"w": "what", "s": 0.3, "e": 0.5},
            {"w": "is", "s": 0.5, "e": 0.7},
            {"w": "that!", "s": 0.7, "e": 1.0},
        ]
        with mock.patch.dict("os.environ", {"GROQ_API_KEY": ""}, clear=False):
            q = titles.ground_to_clip(meta, words=words, chat_messages=[], source_title="", streamer="EmmaLayneToo", game="gta6", kind="shock")
        self.assertIn("Wait what is that", q["title"])
        self.assertIn("@EmmaLayneToo", q["title"])
        self.assertIn("Did NOT Expect", q["title"])  # says what happens, not a bare quote

    def test_other_game_titles_describe_the_moment(self):
        from ccf import titles
        words = [{"w": w} for w in "what is this".split()]
        t = titles.ground_to_clip({"title": "t", "hook": "h"}, words=words, chat_messages=[], source_title="",
                                  streamer="tarik", game="valorant", kind="laugh", rank=1)["title"]
        self.assertTrue(t.startswith('Chat Lost It When @tarik Said "what is this"'), t)
        self.assertIn("Valorant", t)
        self.assertNotIn("GTA", t)
        words = [{"w": w} for w in "he got the headshot and the whole fight flipped".split()]
        t = titles.ground_to_clip({"title": "t", "hook": "h"}, words=words, chat_messages=[], source_title="",
                                  streamer="tarik", game="valorant", kind="hype", rank=1)["title"]
        self.assertIn("Valorant", t)
        self.assertNotIn("GTA", t)
        self.assertNotIn("Vice City", t)


    def test_real_chat_comment_skips_off_topic_and_never_fakes_handles(self):
        from ccf import titles
        msgs = [
            {"t": 1, "text": "hey ron im about to doordash what should i get and from where", "author": "menchyy"},
            {"t": 2, "text": "FIRE BEAT", "author": "a"},
            {"t": 3, "text": "no way he actually hit that shot 💀", "author": "realviewer"},
        ]
        pick = titles.pick_real_chat_comment(msgs, "i hit that shot", "stableronaldo")
        self.assertEqual(pick, {"text": "no way he actually hit that shot 💀", "username": "realviewer"})
        self.assertIsNone(titles.pick_real_chat_comment(msgs[:2], "", "stableronaldo"))
        g = titles.ground_to_clip({"title": "t", "hook": "h"}, words=[], chat_messages=msgs,
                                  streamer="stableronaldo", game="fortnite")
        self.assertEqual(g["ig_comment"]["username"], "realviewer")
        self.assertEqual(g["ig_comment"]["likes"], "")
        self.assertNotIn("gta6_clips", json.dumps(g))

    def test_spike_filters_music_and_game_windows(self):
        import chat_clips
        music = [{"t": 100 + i, "text": t} for i, t in enumerate(["FIRE BEAT", "W", "jshock", "this song", "W", "W"])]
        self.assertGreaterEqual(chat_clips.music_share(music, 105, 10), 0.08)
        gameplay = [{"t": 100 + i, "text": t} for i, t in enumerate(["LMAO", "no way", "W", "clip it"])]
        self.assertEqual(chat_clips.music_share(gameplay, 105, 10), 0.0)
        self.assertTrue(chat_clips.near_window(4100, [], 600))
        self.assertTrue(chat_clips.near_window(4100, [3700], 600))
        self.assertFalse(chat_clips.near_window(4100, [9000, 12000], 600))

    def test_ass_builder(self):
        from ccf.captions import build_ass
        with tempfile.TemporaryDirectory() as tmpdir:
            out = Path(tmpdir) / "c.ass"
            words = [{"w": "no", "s": 0.0, "e": 0.3}, {"w": "way", "s": 0.3, "e": 0.7}, {"w": "bro", "s": 0.8, "e": 1.1}]
            build_ass(out, words, 5.0, hook="WAIT FOR IT", credit="@kai")
            txt = out.read_text(encoding="utf-8")
            self.assertIn("NO WAY BRO", txt.replace("{\\c&H0000E5FF&\\fscx112\\fscy112}", "").replace("{\\c&H00FFFFFF&\\fscx100\\fscy100}", ""))
            self.assertIn("WAIT FOR IT", txt)
            self.assertIn("@kai", txt)

    def test_ass_builder_ig_comment(self):
        from ccf.captions import build_ass
        with tempfile.TemporaryDirectory() as tmpdir:
            out = Path(tmpdir) / "ig.ass"
            ig_comment = {
                "text": "bro was NOT ready for GTA 6 💀💀",
                "username": "vicecity_daily",
                "time": "2h",
                "likes": "38.4K",
            }
            build_ass(out, [], 10.0, ig_comment=ig_comment, style="ig-comment", credit="@ohnePixel")
            txt = out.read_text(encoding="utf-8")
            self.assertIn("bro was NOT ready for GTA 6", txt)
            self.assertIn("vicecity_daily", txt)
            self.assertIn("38.4K", txt)
            self.assertIn("@ohnePixel", txt)
            # Ensure word-by-word subtitles are omitted
            self.assertNotIn("Cap", txt.split("[Events]")[1])

            # Chat text must not inject ASS codes or extra event lines
            evil = dict(ig_comment, text="nice play {\\pos(10,10)} wow\nINJECTED",
                        username="eve{il", likes="1\\N2")
            build_ass(out, [], 10.0, ig_comment=evil, style="ig-comment")
            txt = out.read_text(encoding="utf-8")
            self.assertNotIn("INJECTED", txt.splitlines()[0])
            # the injected line must not become its own event line
            self.assertFalse(any(line.strip() == "INJECTED" for line in txt.splitlines()))
            self.assertNotIn("{\\pos(10,10)} wow", txt)
            self.assertIn("nice play pos(10,10) wow INJECTED", txt)

            # Stage HUD badges (HOOK/SETUP/CLIMAX/PAYOFF) must not appear on 50s clips
            out_50 = Path(tmpdir) / "ig_50.ass"
            build_ass(out_50, [], 50.0, ig_comment=ig_comment, style="ig-comment", credit="@ohnePixel")
            txt_50 = out_50.read_text(encoding="utf-8")
            self.assertNotIn("[ 01 · THE HOOK ]", txt_50)
            self.assertNotIn("[ 02 · THE SETUP ]", txt_50)
            self.assertNotIn("[ 03 · THE CLIMAX ]", txt_50)
            self.assertNotIn("[ 04 · THE PAYOFF ]", txt_50)

    def test_generate_instagram_sticker(self):
        from ccf.sticker import generate_instagram_sticker
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmpdir:
            out_png = Path(tmpdir) / "sticker.png"
            info = generate_instagram_sticker(
                username="@vicecity_daily",
                time_ago="2h",
                text="bro was NOT ready for GTA 6 💀💀",
                likes="38.4K",
                out_path=out_png,
                is_verified=True,
                width=940
            )
            self.assertTrue(out_png.exists())
            self.assertGreater(out_png.stat().st_size, 1000)
            self.assertEqual(info["card_width"], 940)
            self.assertGreater(info["card_height"], 180)
            self.assertEqual(info["margin"], 50)
            with Image.open(out_png) as im:
                self.assertEqual(im.mode, "RGBA")
                self.assertEqual(im.size, (info["width"], info["height"]))


    def test_discover_keeps_only_gta6_gameplay(self):
        from ccf.discover import is_gta6_gameplay as g
        self.assertTrue(g("🔴 GTA 6 LIVE - FIRST TIME PLAYING"))
        self.assertTrue(g("GTA 6 Gameplay Walkthrough Part 1"))
        self.assertFalse(g("GTA 6 Just Got a MASSIVE Last Minute Info Dump..."))
        self.assertFalse(g("GTA San Andreas Live Stream | GTA 6 soon"))
        self.assertFalse(g("GTA 5 Funny Moments"))
        self.assertFalse(g("LIVE: Playing Fortnite + Talking about GTA 6"))

    def test_choose_layout_require_cam(self):
        from ccf.render import choose_layout
        # When cam_pos preset is given, stack layout and preset box are returned
        layout, cam = choose_layout("stack", "bottom-left", None, 1920, 1080, require_cam=True)
        self.assertEqual(layout, "stack")
        self.assertIsNotNone(cam)

        # When auto layout has no cam detected and require_cam=True, None is returned to skip candidate
        layout, cam = choose_layout("auto", "auto", Path("nonexistent.mp4"), 1920, 1080, require_cam=True)
        self.assertIsNone(layout)
        self.assertIsNone(cam)

        # --no-require-cam with stack layout must still produce a streamer clip (gameplay layout)
        layout, cam = choose_layout("stack", "auto", Path("nonexistent.mp4"), 1920, 1080, require_cam=False)
        self.assertEqual(layout, "gameplay")
        self.assertIsNone(cam)

    def test_video_graph_original_screen_ratio(self):
        from ccf.render import video_graph, CAM_H
        # Exact screen ratio check: CAM_H is 700, gameplay gets 1220, vstack is used
        self.assertEqual(CAM_H, 700)
        graph, cap_y, credit_v = video_graph("stack", 1920, 1080, cam=(0, 0, 480, 270))
        self.assertIn("scale=1080:700", graph)
        self.assertIn("scale=1080:1220", graph)
        self.assertIn("vstack=inputs=2", graph)
        self.assertEqual(cap_y, 700)
        self.assertEqual(credit_v, 190)

    def test_donation_and_sub_filtering(self):
        from ccf.chat import classify
        # Sub bombs, bits, and donation alerts return 0 weight
        self.assertEqual(classify("thanks for the 5 gifted subs", "gta6")[0], 0.0)
        self.assertEqual(classify("cheer500 lets go", "gta6")[0], 0.0)
        self.assertEqual(classify("subscribed with Prime", "gta6")[0], 0.0)
        self.assertEqual(classify("!uptime", "gta6")[0], 0.0)
        # Genuine reactions are still high weight
        self.assertGreater(classify("NO WAY LMAOOO 💀💀", "gta6")[0], 1.0)

    def test_chat_delay_latency_compensation(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            test_chat = tmp_path / "test_chat.json"
            comments = [{"content_offset_seconds": float(t)} for t in range(0, 600, 10)]
            for _ in range(50):
                comments.append({"content_offset_seconds": 300.0 + (_ * 0.1)})
            comments.sort(key=lambda c: c["content_offset_seconds"])
            with open(test_chat, "w", encoding="utf-8") as f:
                json.dump({"comments": comments}, f)

            out_dir = tmp_path / "out"
            res = subprocess.run(
                ["python3", str(self.repo_dir / "chat_clips.py"), str(test_chat), "--out", str(out_dir),
                 "--chat-delay", "4.0", "--dry-run"],
                capture_output=True,
                text=True
            )
            self.assertEqual(res.returncode, 0)
            with open(out_dir / "moments.json") as f:
                data = json.load(f)
            top = data[0]
            self.assertEqual(top["t"], 300)
            self.assertEqual(top["nominalEvent"], 296)  # 300 - 4
            self.assertEqual(top["start"], 276)         # 296 - 20
            self.assertEqual(top["end"], 306)           # 296 + 10

    def test_speech_boundary_snapping(self):
        from ccf.captions import snap_speech_boundaries
        words = [
            {"w": "LOOK", "s": 22.0, "e": 22.4},
            {"w": "AT", "s": 22.5, "e": 22.7},
            {"w": "THAT!", "s": 22.8, "e": 23.2},
            {"w": "HE", "s": 24.0, "e": 24.3},
            {"w": "DIED!", "s": 24.4, "e": 24.8},
        ]
        # Punctuation at 24.8s + 0.35s breathing room = 25.15s (snapping off the remaining 4.85s dead air)
        snapped = snap_speech_boundaries(words, raw_duration=30.0, min_duration=15.0)
        self.assertAlmostEqual(snapped, 25.15, places=2)

        # Min duration guard
        snapped_min = snap_speech_boundaries(words, raw_duration=14.0, min_duration=15.0)
        self.assertEqual(snapped_min, 14.0)

    def test_audio_peak_and_moment_scoring(self):
        from ccf.chat import score_moment

        # High energy moment with words and loud audio
        words = [{"w": "BRO"}, {"w": "WHAT"}, {"w": "THE"}, {"w": "HELL"}, {"w": "NO"}, {"w": "WAY"}]
        high_score = score_moment(words, peak_db=-15.0)
        self.assertGreaterEqual(high_score, 85.0)

        # Quiet / flat moment with no words
        low_score = score_moment([], peak_db=-50.0)
        self.assertLessEqual(low_score, 30.0)

    def test_min_height_and_quality_tiers(self):
        import argparse
        import sys
        from unittest.mock import patch
        # Verify CLI parser has --min-height defaulting to 720
        with patch.object(sys, "argv", ["chat_clips.py", str(self.demo_json), "--dry-run"]):
            from chat_clips import main
            with self.assertRaises(SystemExit) as cm:
                main()
            self.assertEqual(cm.exception.code, 0)

        # Verify YouTube tiers enforce height >= 720
        from ccf import sources
        import inspect
        src = inspect.getsource(sources.download_section)
        self.assertIn("height>=720", src)
        self.assertNotIn("/18/b", src)

    def test_viceprint_layout_and_video_graph(self):
        from ccf.render import choose_layout, video_graph
        layout, cam = choose_layout("viceprint", "auto", None, 1920, 1080, require_cam=True)
        self.assertEqual(layout, "viceprint")
        self.assertIsNone(cam)

        graph, cap_y, credit_v = video_graph("viceprint", 1920, 1080)
        self.assertIn("overlay=0:420", graph)
        self.assertIn("crop=1080:1080:(iw-1080)/2:(ih-1080)/2", graph)
        self.assertIn("scale=1080:1080", graph)
        self.assertIn("boxblur=30:3", graph)
        self.assertEqual(cap_y, 580)
        self.assertEqual(credit_v, 0)

        # Portrait input must crop true square (never squish 1080:1920 into 1080:1080)
        portrait_graph, _, _ = video_graph("viceprint", 1080, 1920)
        self.assertIn("crop=1080:1080:(iw-1080)/2:(ih-1080)/2", portrait_graph)

    def test_viceprint_ass_builder_unbranded(self):
        from ccf.captions import build_ass
        with tempfile.TemporaryDirectory() as tmpdir:
            out_ass = Path(tmpdir) / "viceprint.ass"
            words = [
                {"w": "SECRET", "s": 0.0, "e": 0.4},
                {"w": "GTA", "s": 0.45, "e": 0.8},
                {"w": "WORKOUT", "s": 0.85, "e": 1.2},
            ]
            # Even if credit is passed, Viceprint mode must remove all channel branding and HUD badges
            build_ass(out_ass, words, duration=55.0, hook="", style="viceprint", credit="@grandtheftclipper")
            content = out_ass.read_text(encoding="utf-8")
            self.assertNotIn("@grandtheftclipper", content)
            self.assertNotIn("Dialogue: 0,", content)
            self.assertNotIn("[ 01 · THE HOOK ]", content)
            self.assertIn("SECRET", content)
            self.assertIn("Cap", content)

    def test_viceprint_easter_egg_games_and_discovery_filter(self):
        from ccf import viceprint
        self.assertGreaterEqual(len(viceprint.VICEPRINT_GAMES), 7)
        self.assertEqual(viceprint.VICEPRINT_TOPICS, [])

        # Multi-game Easter-egg filter accepts popular games' secrets & rejects trailers/news/non-English
        self.assertTrue(viceprint.is_viceprint_candidate("10 SECRET DETAILS You Missed in GTA 5"))
        self.assertTrue(viceprint.is_viceprint_candidate("Creepy Easter Eggs Hidden in Red Dead Redemption 2"))
        self.assertTrue(viceprint.is_viceprint_candidate("Cyberpunk 2077 Hidden Details in Night City"))
        self.assertTrue(viceprint.is_viceprint_candidate("Elden Ring Secrets Nobody Found Yet"))
        self.assertTrue(viceprint.is_viceprint_candidate("10 SECRET DETAILS You Missed in GTA 6"))
        self.assertFalse(viceprint.is_viceprint_candidate("GTA 6 Trailer 2 Official Breakdown & Release Date"))
        self.assertFalse(viceprint.is_viceprint_candidate("Top 10 Weapons in Skyrim"))  # lacks Easter egg/secret signal
        self.assertFalse(viceprint.is_viceprint_candidate("Secretos Ocultos en GTA 5 (Español)"))

    def test_viceprint_twitch_filter_and_game_rotation(self):
        from unittest.mock import patch
        from ccf import viceprint
        # Rejects RP/reacts/variety streams; accepts actual game Easter-egg hunts
        self.assertFalse(viceprint.is_viceprint_twitch_candidate("KAI VS SPEED: FIRST TO MAKE A MILLION DOLLARS IN GTA 6", strict_gameplay=False))
        self.assertFalse(viceprint.is_viceprint_twitch_candidate("Reacting to GTA 6 Trailer!", strict_gameplay=False))
        self.assertFalse(viceprint.is_viceprint_twitch_candidate("GTA V RP Chaos Gameplay", strict_gameplay=False))
        self.assertTrue(viceprint.is_viceprint_twitch_candidate("Red Dead Redemption 2 Easter Egg Hunt!", strict_gameplay=True))

        # Query rotation deprioritizes the game from the most recent upload so every Short isn't the same game
        queries = viceprint._ordered_queries(history_records=[{"title": "Ghost Secret in GTA 5 #Shorts #GTA5"}])
        self.assertFalse(queries[0].startswith("gta 5"))

        seen_games = []
        def fake_twitch_top(game_name="Grand Theft Auto VI", n=20, logins=()):
            seen_games.append(game_name)
            return []
        with patch("ccf.discover._ytdlp_flat", return_value=[]), \
             patch("ccf.discover.twitch_top", side_effect=fake_twitch_top):
            viceprint.discover_viceprint_candidates(count=5)
        self.assertIn("Grand Theft Auto V", seen_games)
        self.assertIn("Red Dead Redemption 2", seen_games)

    def test_viceprint_path_a_density_gate_and_egg_windows(self):
        import auto_clips
        from ccf import viceprint

        # 37 sparse words over 52s (trailer bug) MUST return False -> forces Path B grounded narration
        sparse_words = [{"w": f"W{i}", "s": i * 1.4, "e": i * 1.4 + 0.3} for i in range(37)]
        self.assertFalse(auto_clips._is_dense_guide_speech(sparse_words, 52.5))

        # Conversational ~68 WPM Easter-egg creator explanation with dramatic pause returns True (keeps creator voice)
        explainer_words = [{"w": f"Word{i}", "s": 1.0 + i * 0.85, "e": 1.0 + i * 0.85 + 0.5} for i in range(56)]
        self.assertTrue(auto_clips._is_dense_guide_speech(explainer_words, 52.0))

        # Continuous ~150 WPM guide narration returns True
        dense_words = [{"w": f"W{i}", "s": 0.2 + i * 0.4, "e": 0.2 + i * 0.4 + 0.35} for i in range(120)]
        self.assertTrue(auto_clips._is_dense_guide_speech(dense_words, 50.0))

        # Chapter-locked window skips Intro/Sponsor and isolates ONE Easter-egg chapter + its exact VTT cues
        info = {
            "duration": 300.0,
            "chapters": [
                {"start_time": 0.0, "end_time": 35.0, "title": "Intro & Sponsor"},
                {"start_time": 35.0, "end_time": 80.0, "title": "3. Ghost on Mount Gordo Easter Egg"},
                {"start_time": 80.0, "end_time": 120.0, "title": "Outro"},
            ],
        }
        cues = [
            {"start": 5.0, "end": 12.0, "text": "Thanks to today's sponsor"},
            {"start": 38.0, "end": 44.0, "text": "Climb Mount Gordo before midnight to spot the ghost"},
            {"start": 45.0, "end": 52.0, "text": "Notice the blood message Jock written right beside her"},
        ]
        win = viceprint.pick_best_egg_window(info, cues)
        self.assertEqual(win["source"], "chapter")
        self.assertIn("Ghost on Mount Gordo", win["chapter_title"])
        self.assertGreaterEqual(win["start_s"], 35.0)
        self.assertLessEqual(win["end_s"], 80.0)
        self.assertEqual(len(win["window_cues"]), 2)
        self.assertNotIn("sponsor", win["spoken_summary"].lower())

    def test_viceprint_validation_strips_trailers_and_centered_cams(self):
        from unittest.mock import patch
        from ccf import render, viceprint

        # 1. Reject 2.39:1 ultrawide cinema trailer inside 16:9
        with patch("ccf.render.probe", return_value=(1920, 1080, 16.0)), \
             patch("ccf.viceprint.detect_active_box", return_value=(0, 140, 1920, 800)):
            ok, reason, _ = viceprint.validate_gameplay_segment(Path("dummy.mp4"))
            self.assertFalse(ok)
            self.assertIn("ultrawide", reason)

        # 2. Reject centered talking-head webcam
        with patch("ccf.render.probe", return_value=(1920, 1080, 16.0)), \
             patch("ccf.viceprint.detect_active_box", return_value=(0, 0, 1920, 1080)), \
             patch("ccf.facecam.detect", return_value=(700, 200, 520, 400)):
            ok, reason, _ = viceprint.validate_gameplay_segment(Path("dummy.mp4"))
            self.assertFalse(ok)
            self.assertIn("facecam", reason)

        # 3. Clean 16:9 gameplay with optional far-corner cam (excluded from 1:1 center) passes
        with patch("ccf.render.probe", return_value=(1920, 1080, 16.0)), \
             patch("ccf.viceprint.detect_active_box", return_value=(0, 0, 1920, 1080)), \
             patch("ccf.facecam.detect", return_value=(20, 20, 320, 220)):
            ok, _reason, box = viceprint.validate_gameplay_segment(Path("dummy.mp4"))
            self.assertTrue(ok)
            self.assertEqual(box, (0, 0, 1920, 1080))

        # Borderless active_box crop works in video_graph
        g, _, _ = render.video_graph("viceprint", 1920, 1080, active_box=(0, 120, 1920, 840))
        self.assertIn("crop=840:840:", g)

    def test_viceprint_script_alignment_and_bgm(self):
        from ccf import viceprint
        self.assertTrue(viceprint.DEFAULT_BGM_PATH.is_file())
        script = "Here is twenty percent power in GTA 6 right now!"
        whisper_words = [
            {"w": "Here", "s": 0.1, "e": 0.3},
            {"w": "is", "s": 0.32, "e": 0.45},
            {"w": "20%", "s": 0.5, "e": 0.9},
            {"w": "power", "s": 0.95, "e": 1.3},
            {"w": "in", "s": 1.35, "e": 1.5},
            {"w": "GTA", "s": 1.55, "e": 1.8},
            {"w": "6", "s": 1.85, "e": 2.0},
            {"w": "right", "s": 2.05, "e": 2.3},
            {"w": "now", "s": 2.35, "e": 2.6},
        ]
        aligned = viceprint.align_script_words(script, whisper_words, 2.8)
        self.assertEqual(len(aligned), 10)
        self.assertEqual(aligned[-1]["w"], "NOW!")
        self.assertEqual(aligned[6]["w"], "GTA")

    def test_auto_clips_dual_mode_and_cli_entry(self):
        import auto_clips
        with tempfile.TemporaryDirectory() as tmpdir:
            hist = Path(tmpdir) / "upload_history.json"
            # Twitch-only policy: always stream (no YouTube/viceprint sourcing).
            self.assertEqual(auto_clips.resolve_mode("auto", hist), "stream")
            hist.write_text(json.dumps([{"video_id": "v1", "status": "uploaded", "mode": "viceprint"}]), encoding="utf-8")
            self.assertEqual(auto_clips.resolve_mode("auto", hist), "stream")
            hist.write_text(json.dumps([{"video_id": "v2", "status": "uploaded", "mode": "stream"}]), encoding="utf-8")
            self.assertEqual(auto_clips.resolve_mode("auto", hist), "stream")
            # Explicit viceprint from a hand run is honoured; daily auto stays stream.
            self.assertEqual(auto_clips.resolve_mode("viceprint", hist), "viceprint")
            self.assertEqual(auto_clips.resolve_mode("stream", hist), "stream")

        # Verify auto_clips.main exists and handles --help cleanly
        with self.assertRaises(SystemExit) as cm:
            auto_clips.main(["--help"])
        self.assertEqual(cm.exception.code, 0)

    def test_viceprint_andrew_voice_expression_and_grounded_narration(self):
        from ccf import viceprint
        self.assertEqual(viceprint.DEFAULT_VOICE, "en-US-AndrewMultilingualNeural")
        self.assertEqual(viceprint.DEFAULT_RATE, "+10%")
        self.assertEqual(viceprint.DEFAULT_PITCH, "+2Hz")
        self.assertIn("highpass=f=85", viceprint.STUDIO_MIC_AF)

        self.assertEqual(
            viceprint.sanitize_tts_text("GTA\u2019s wildest world\u2019s moment \u2014 don\u2019t blink"),
            "GTA's wildest world's moment, don't blink",
        )

        grounded = viceprint.build_grounded_narration(
            "15 Crazy Secrets in Red Dead Redemption 2 #Shorts",
            chapter_title="2. The Vampire of Saint Denis",
            window_cues=[{"start": 10.0, "end": 16.0, "text": "Follow the five mysterious writings across Saint Denis alleys at midnight"}],
            is_muted=False,
        )
        self.assertIn("Vampire of Saint Denis", grounded["title"])
        self.assertIn("#RedDeadRedemption2", grounded["title"])
        self.assertNotIn("#GTA6", grounded["title"])
        self.assertIn("Red Dead Redemption 2", grounded["script"])
        self.assertIn("Saint Denis alleys", grounded["script"])
        self.assertNotIn("predator snake", grounded["script"].lower())

        # Whisper ALL-CAPS input normalizes to natural mixed case without echoing profanity or muted audio
        whisper_norm = viceprint.build_grounded_narration(
            "GTA 6 Mount Kalaga UFO Mystery [Part 4] on the !vods channel",
            transcript_words=[{"w": "NO"}, {"w": "WAY"}, {"w": "LOOK"}, {"w": "AT"}, {"w": "THAT"}, {"w": "UFO"}, {"w": "RIGHT"}, {"w": "NOW"}],
            is_muted=False,
        )
        self.assertIn("No way look at that ufo right now", whisper_norm["script"])

        clean_muted = viceprint.build_grounded_narration(
            "GTA 6 Secret UFO",
            transcript_words=[{"w": "WE"}, {"w": "WANNA"}, {"w": "FUCKING"}, {"w": "GO"}, {"w": "NOW"}, {"w": "OK"}, {"w": "YES"}, {"w": "BOOM"}],
            is_muted=True,
        )
        self.assertNotIn("fuck", clean_muted["script"].lower())

    def test_viceprint_preserves_twitch_backups_and_blocks_mismatched_listicles(self):
        from unittest.mock import patch
        from ccf import discover, viceprint

        self.assertFalse(discover.is_gta6_gameplay("Granny Live #shorts #gta6", "gta6"))
        yt_entries = [{"id": f"ytvid{i:06d}", "title": f"GTA 5 Secret Details #{i}", "view_count": 900000 - i * 1000, "duration": 600} for i in range(12)]
        tw_entries = [{"id": "tw:1234567", "url": "https://www.twitch.tv/videos/1234567", "title": "RDR2 Secret Easter Egg Hunt", "channel": "Explorer", "views": 2000, "duration": 7200, "live_status": "was_live", "platform": "twitch"}]
        with patch("ccf.discover._ytdlp_flat", return_value=yt_entries), \
             patch("ccf.discover.twitch_top", return_value=tw_entries):
            cands = viceprint.discover_viceprint_candidates(count=12)
        self.assertEqual(len(cands), 12)
        self.assertTrue(any(c.get("platform") == "twitch" for c in cands))

        # Silent unchaptered compilation WITHOUT VTT cues or Whisper words must NOT invent mismatched voiceover!
        self.assertFalse(
            viceprint.has_grounded_egg_context(
                chapter_title="",
                window_cues=[],
                whisper_words=[],
                source_title="15 Easter Eggs You Missed in Elden Ring",
            )
        )
        # Single-secret title OR chapter title OR VTT cues passes groundedness gate
        self.assertTrue(
            viceprint.has_grounded_egg_context(
                chapter_title="3. Secret Invisible Wall in Volcano Manor",
                window_cues=[],
                whisper_words=[],
                source_title="15 Easter Eggs in Elden Ring",
            )
        )

    def test_fetch_chat_forwards_custom_timeout(self):
        from unittest.mock import patch
        from ccf import sources
        with tempfile.TemporaryDirectory() as tmpdir, \
             patch("ccf.sources._run") as mock_run:
            sources.fetch_chat("https://www.twitch.tv/videos/1234567", tmpdir, timeout=45)
        self.assertEqual(mock_run.call_args.kwargs.get("timeout"), 45)

    def test_run_log_redacts_po_token_and_visitor_data(self):
        import contextlib
        import io
        from ccf import sources
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            with self.assertRaises(RuntimeError):
                sources._run(["false", "--extractor-args",
                              "youtube:po_token=web.gvs+SECRETTOKEN;visitor_data=VISITORDATA"], "test")
        out = buf.getvalue()
        self.assertNotIn("SECRETTOKEN", out)
        self.assertNotIn("VISITORDATA", out)
        self.assertIn("[REDACTED]", out)

    def test_phone_offline_stamp_skips_rewait_within_run(self):
        import os
        from unittest.mock import patch
        from ccf import phone_route
        with tempfile.TemporaryDirectory() as td, \
                patch.dict(os.environ, {"RUNNER_TEMP": td, "PHONE_WAIT_MINUTES": "10"}):
            phone_route._phone_wait_left = None
            calls = []
            def fake_wait(node, max_wait, **kw):
                calls.append(1)
                return False
            with patch.object(phone_route, "wait_until_online", fake_wait):
                self.assertFalse(phone_route._phone_ready("node1"))
                self.assertFalse(phone_route._phone_ready("node1"))
            self.assertEqual(len(calls), 1)  # waited once, then remembered offline
            phone_route._phone_wait_left = None

    def test_viceprint_strips_vod_dates_parses_vtt_and_aborts_webcam_vod(self):
        from unittest.mock import patch
        import auto_clips
        from ccf import sources, viceprint

        self.assertEqual(
            viceprint._clean_speakable_title("Grand Theft Auto VI - 4th December 2026", game_label="GTA 6"),
            "GTA 6 Hidden Secret",
        )
        titled = viceprint._clean_viceprint_title("2. The Vampire of Saint Denis", game_key="rdr2")
        self.assertIn("Vampire of Saint Denis", titled)
        self.assertIn("#RedDeadRedemption2", titled)

        # Rolling YouTube VTT parser strips tags & overlapping duplicates cleanly
        sample_vtt = (
            "WEBVTT\n\n"
            "00:00:05.000 --> 00:00:08.000\n"
            "<c>Look behind the waterfall</c>\n\n"
            "00:00:08.000 --> 00:00:11.000\n"
            "Look behind the waterfall for a secret cave\n"
        )
        cues = sources.parse_vtt_cues(sample_vtt)
        self.assertEqual(len(cues), 2)
        self.assertEqual(cues[1]["text"], "for a secret cave")

        # Streamer with 1 accidental dark pass followed by 2 webcam bursts MUST abort cleanly
        with tempfile.TemporaryDirectory() as tmpdir:
            td = Path(tmpdir)
            cand = [{"id": "tw:999", "url": "https://www.twitch.tv/videos/999", "title": "GTA 5 Secret Hunt", "channel": "CamStreamer", "duration": 7200, "platform": "twitch", "game": "gta5"}]
            def fake_dl(url, s, e, out_p, **kw):
                Path(out_p).write_bytes(b"fake")
                return Path(out_p)
            verdicts = [
                (True, "ok", (0, 0, 1920, 1080)),
                (False, "streamer webcam overlaps 1:1 crop at x=1414..1838", None),
                (False, "streamer webcam overlaps 1:1 crop at x=1420..1850", None),
            ]
            with patch("auto_clips._load_upload_history", return_value=[]), \
                 patch("ccf.viceprint.discover_viceprint_candidates", return_value=cand), \
                 patch("ccf.viceprint.pick_twitch_peak_segments", return_value=[(100, 116), (200, 216), (300, 316), (400, 416)]), \
                 patch("ccf.sources.download_section", side_effect=fake_dl), \
                 patch("ccf.viceprint.validate_gameplay_segment", side_effect=verdicts), \
                 patch("ccf.gamecheck.verify_clip", return_value=(True, "ok")), \
                 patch("auto_clips.save_state"):
                posts = auto_clips.produce_viceprint_short(td, state={})
            self.assertEqual(posts, [])

    def test_non_english_filter_and_twitch_stream_category(self):
        from ccf import discover
        self.assertFalse(discover.is_english_candidate("GTA 6 EN 2055 !!", language="es"))
        self.assertFalse(discover.is_english_candidate("GTA 6 EN 2055 !!"))
        self.assertFalse(discover.is_english_candidate("WE FOUND GOLD IN SEA | GTA 6 PART 2 (HINDI DUBBED)"))
        self.assertTrue(discover.is_english_candidate("GTA 6 Vice City Free Roam", language="en"))
        self.assertTrue(discover.is_gta6_gameplay("Vice City Tonight", game="gta6", category_gta6=True))
        self.assertFalse(discover.is_gta6_gameplay("Just Chatting with GTA 6 trailer", game="gta6", category_gta6=True))

    def test_viceprint_rejects_single_burst_and_upgrades_narration_seo(self):
        from unittest.mock import patch
        import auto_clips
        from ccf import viceprint

        res = viceprint.build_grounded_narration(
            "Cyberpunk 2077 EN 2055 !!",
            chapter_title="Skippy Talking Gun Secret",
            window_cues=[{"start": 20.0, "end": 30.0, "text": "Walk into the Vista del Rey alley behind the dumpster to unlock the talking AI pistol."}],
            is_muted=False,
        )
        self.assertNotIn("2055", res["title"])
        self.assertIn("#Cyberpunk2077", res["title"])
        self.assertIn("talking AI pistol", res["script"])
        self.assertGreaterEqual(len(res["tags"]), 12)

        # Single surviving 16s burst from a multi-window VOD must be rejected
        with tempfile.TemporaryDirectory() as tmpdir:
            td = Path(tmpdir)
            cand = [{"id": "tw:777", "url": "https://www.twitch.tv/videos/777", "title": "GTA 5 Secret Hunt", "channel": "Runner", "duration": 7200, "platform": "twitch", "game": "gta5"}]
            def fake_dl(url, s, e, out_p, **kw):
                Path(out_p).write_bytes(b"fake")
                return Path(out_p)
            verdicts = [
                (True, "ok", (0, 0, 1920, 1080)),
                (False, "could not confirm GTA 5 footage", None),
                (False, "opens on a black frame", None),
                (False, "ultrawide cinema letterbox", None),
            ]
            with patch("auto_clips._load_upload_history", return_value=[]), \
                 patch("ccf.viceprint.discover_viceprint_candidates", return_value=cand), \
                 patch("ccf.viceprint.pick_twitch_peak_segments", return_value=[(100, 116), (200, 216), (300, 316), (400, 416)]), \
                 patch("ccf.sources.download_section", side_effect=fake_dl), \
                 patch("ccf.viceprint.validate_gameplay_segment", side_effect=verdicts), \
                 patch("ccf.gamecheck.verify_clip", return_value=(True, "ok")), \
                 patch("auto_clips.save_state"):
                posts = auto_clips.produce_viceprint_short(td, state={})
            self.assertEqual(posts, [])

    def test_viceprint_audio_stereo_and_twitch_metadata_flag(self):
        import inspect
        from ccf import sources, viceprint
        self.assertIn("--add-metadata", inspect.getsource(sources.download_section))
        self.assertIn("aformat=channel_layouts=stereo", inspect.getsource(viceprint.mix_viceprint_audio))
        self.assertIn("retries", inspect.getsource(viceprint.synthesize_narration))
        self.assertIn("cut_sec <= 0", inspect.getsource(viceprint.build_viceprint_jumpcuts))
        self.assertIn("tv,web_safari", inspect.getsource(sources.download_section))

        from ccf import phone_route
        status = {
            "Peer": {
                "p1": {"HostName": "phone", "DNSName": "phone.ts.net.", "TailscaleIPs": ["100.68.1.2"], "ExitNodeOption": True, "Online": True},
                "p2": {"HostName": "laptop", "DNSName": "laptop.ts.net.", "TailscaleIPs": ["100.68.1.3"], "ExitNodeOption": False, "Online": True},
            }
        }
        self.assertEqual(phone_route.resolve_exit_node(status), "100.68.1.2")
        self.assertTrue(phone_route.is_online(status, "100.68.1.2"))
        self.assertFalse(phone_route.is_online(status, "100.68.1.99"))

    def test_corner_overlay_detects_sliver_overlapping_square(self):
        from unittest.mock import patch
        from ccf import viceprint
        try:
            import cv2
            import numpy as np
        except ImportError:
            self.skipTest("opencv-python/numpy unavailable in local Termux env")

        with tempfile.TemporaryDirectory() as tmpdir:
            vid = Path(tmpdir) / "overlay.mp4"
            vid.write_bytes(b"0")
            frames = []
            for k in range(10):
                # Moving gameplay background across 1280x720
                rng = np.random.default_rng(100 + k)
                frame = rng.integers(30, 180, size=(720, 1280, 3), dtype=np.uint8)
                # Static bottom-right webcam box extending from x=950..1280 (overlaps 1:1 square x=280..1000)
                frame[490:720, 950:1280] = (210, 195, 180)
                frames.append(frame)

            class FakeCap:
                def __init__(self, seq):
                    self.seq = seq
                    self.idx = 0
                def isOpened(self):
                    return True
                def get(self, prop):
                    return float(len(self.seq)) if prop == cv2.CAP_PROP_FRAME_COUNT else 30.0
                def set(self, prop, val):
                    self.idx = max(0, min(len(self.seq) - 1, int(val)))
                def read(self):
                    return True, self.seq[self.idx]
                def release(self):
                    pass

            with patch("cv2.VideoCapture", return_value=FakeCap(frames)):
                found, reason = viceprint._detect_corner_overlay_in_square(vid, (0, 0, 1280, 720))
            self.assertTrue(found, f"Expected corner overlay detection, got: {reason}")
            self.assertIn("bottom-right", reason)

            # Negative controls: HUD minimap strictly outside 1:1, top-left text HUD inside 1:1,
            # and full-width letterbox bars must NOT falsely reject clean gameplay.
            for label in ("minimap_outside", "hud_text_inside", "letterbox"):
                clean_frames = []
                for k in range(10):
                    rng = np.random.default_rng(300 + k)
                    f = rng.integers(30, 180, size=(720, 1280, 3), dtype=np.uint8)
                    if label == "minimap_outside":
                        f[530:700, 20:230] = (200, 200, 200)
                    elif label == "hud_text_inside":
                        f[25:70, 290:430] = (240, 240, 240)
                        f[25:180, 300:310] = (240, 240, 240)
                    elif label == "letterbox":
                        f[0:70, :] = (0, 0, 0)
                        f[650:720, :] = (0, 0, 0)
                    clean_frames.append(f)
                with patch("cv2.VideoCapture", return_value=FakeCap(clean_frames)):
                    bad, why = viceprint._detect_corner_overlay_in_square(vid, (0, 0, 1280, 720))
                self.assertFalse(bad, f"{label} should not trigger corner rejection, got: {why}")

    def test_motion_quality_rejects_map_menu_screen_and_keeps_gameplay(self):
        from unittest.mock import patch
        from ccf import viceprint
        try:
            import cv2
            import numpy as np
        except ImportError:
            self.skipTest("opencv-python/numpy unavailable in local Termux env")

        class FakeCap:
            def __init__(self, seq):
                self.seq = seq
                self.idx = 0
            def isOpened(self):
                return True
            def get(self, prop):
                return float(len(self.seq)) if prop == cv2.CAP_PROP_FRAME_COUNT else 30.0
            def set(self, prop, val):
                self.idx = max(0, min(len(self.seq) - 1, int(val)))
            def read(self):
                return True, self.seq[self.idx]
            def release(self):
                pass

        with tempfile.TemporaryDirectory() as tmpdir:
            vid = Path(tmpdir) / "menu.mp4"
            vid.write_bytes(b"0")
            # Panning map islands underneath a static dark header bar (top ~5.5% of center square)
            map_frames = []
            for k in range(8):
                f = np.full((720, 1280, 3), (120, 175, 110), dtype=np.uint8)
                shift = k * 80
                f[90:680, (shift % 600) + 180:(shift % 600) + 520] = (230, 190, 60)
                f[160:640, 820 - (k * 65) % 500:1040 - (k * 65) % 500] = (35, 70, 150)
                f[0:38, :] = (40, 36, 36)
                map_frames.append(f)
            with patch("cv2.VideoCapture", return_value=FakeCap(map_frames)):
                ok, reason = viceprint._check_motion_quality(vid, (0, 0, 1280, 720))
            self.assertFalse(ok, "Map/pause menu ribbon must be rejected")
            self.assertIn("menu", reason)

            # Moving outdoor gameplay (top changes cleanly across frames) must pass
            gp_frames = []
            for k in range(8):
                rng = np.random.default_rng(600 + k)
                f = rng.integers(25, 220, size=(720, 1280, 3), dtype=np.uint8)
                x0 = 200 + k * 75
                f[0:680, x0:x0 + 220] = (235, 210, 180)
                gp_frames.append(f)
            with patch("cv2.VideoCapture", return_value=FakeCap(gp_frames)):
                ok2, reason2 = viceprint._check_motion_quality(vid, (0, 0, 1280, 720))
            self.assertTrue(ok2, f"Clean moving gameplay should pass, got: {reason2}")

            # Blurred photo-mode menu overlay (high coarse color change, very low spatial sharpness) must reject
            blur_frames = []
            for k in range(8):
                base = np.full((720, 1280, 3), (30 + (k % 2) * 35, 25 + (k % 2) * 30, 45), dtype=np.uint8)
                x0 = (k * 90) % 700 + 100
                base[120:600, x0:x0 + 360] = (140, 80, 160)
                blur_frames.append(cv2.GaussianBlur(base, (51, 51), 18))
            with patch("cv2.VideoCapture", return_value=FakeCap(blur_frames)):
                ok3, reason3 = viceprint._check_motion_quality(vid, (0, 0, 1280, 720))
            self.assertFalse(ok3, "Blurred photo-mode overlay must be rejected")
            self.assertIn("blurred pause/photo-mode", reason3)

            # Save/Load cursor menu (>75% static backdrop while one cursor highlight row moves) must reject
            saveload_frames = []
            for k in range(8):
                f = np.full((720, 1280, 3), (150, 110, 135), dtype=np.uint8)
                y0 = 150 + k * 45
                f[y0:y0 + 55, 160:720] = (240, 240, 245)
                saveload_frames.append(f)
            with patch("cv2.VideoCapture", return_value=FakeCap(saveload_frames)):
                ok4, reason4 = viceprint._check_motion_quality(vid, (0, 0, 1280, 720))
            self.assertFalse(ok4, "Static Save/Load cursor menu must be rejected")
            self.assertIn("frozen", reason4)

            # Flat 2D Save/Load menu even when preview panels change on every scroll step must reject
            ui_scroll_frames = []
            for k in range(8):
                f = np.full((720, 1280, 3), (140, 105, 130), dtype=np.uint8)
                y0 = 140 + (k % 2) * 140
                f[y0:y0 + 130, 140:640] = (235, 235, 240)
                f[200:520, 680:1120] = (60 + (k % 2) * 110, 90, 175)
                ui_scroll_frames.append(f)
            with patch("cv2.VideoCapture", return_value=FakeCap(ui_scroll_frames)):
                ok5, reason5 = viceprint._check_motion_quality(vid, (0, 0, 1280, 720))
            self.assertFalse(ok5, "Dynamic Save/Load UI menu with smooth panels must be rejected")
            self.assertIn("flat UI/menu", reason5)

            # Loading screen transitioning once to gameplay (>50% frozen frames -> median_motion < 1.35) must reject
            art_a = np.full((720, 1280, 3), (35, 35, 45), dtype=np.uint8)
            art_b = np.full((720, 1280, 3), (185, 190, 200), dtype=np.uint8)
            loading_frames = [art_a if k < 5 else art_b for k in range(8)]
            with patch("cv2.VideoCapture", return_value=FakeCap(loading_frames)):
                ok6, reason6 = viceprint._check_motion_quality(vid, (0, 0, 1280, 720))
            self.assertFalse(ok6, "Mostly-frozen loading screen transition must be rejected")
            self.assertIn("loading/paused", reason6)

    def test_movie_watchalong_is_not_gameplay_and_gets_no_gta_title(self):
        # Regression: a Kai Cenat Marvel watch-along VOD was clipped and titled "GTA 6 Physics".
        from ccf import discover, titles
        watchalong = "🍿WATCHING EVERY MARVEL MOVIE ON STREAM: The Avengers (2012)🍿"
        self.assertFalse(discover.is_other_game_gameplay(watchalong))
        self.assertFalse(discover.is_gta6_gameplay(watchalong, "gta6", category_gta6=True))
        self.assertTrue(discover.is_other_game_gameplay("Elden Ring DLC final boss gameplay"))
        self.assertTrue(discover.is_non_game_category("Just Chatting"))
        self.assertFalse(discover.is_non_game_category("Grand Theft Auto VI"))
        meta = {"title": "x", "hook": "y", "ig_comment": {"text": "hi"}}
        words = [{"w": w} for w in "he fell down and everyone screamed he is dead".split()]
        grounded = titles.ground_to_clip(meta, words=words, chat_messages=[],
                                         source_title=watchalong, streamer="KaiCenat",
                                         game="other", kind="shock", rank=1)
        self.assertNotIn("GTA", grounded["title"])

    def test_followed_twitch_user_without_gta6_category_or_title_rejected(self):
        from ccf import discover
        self.assertFalse(discover.is_gta6_gameplay("NEW RAINBOW 6 SIEGE SEASON DAY 3", "gta6", category_gta6=True))
        self.assertFalse(discover.is_gta6_gameplay("DRAKE LIVE EVENT", "gta6", category_gta6=False))
        self.assertTrue(discover.is_gta6_gameplay("I WILL FININSH THIS CHAPTER. I SWEAR IT.", "gta6", category_gta6=True))
        self.assertFalse(discover.is_gta6_gameplay("Offline !socials !discord", "gta6", category_gta6=False))


if __name__ == "__main__":
    unittest.main()
