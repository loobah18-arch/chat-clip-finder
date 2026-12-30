#!/usr/bin/env python3
"""YouTube bot-block detection and the Twitch fallback used when a runner IP is blocked."""
import json
import os
import tempfile
import unittest
import urllib.request
from pathlib import Path
from unittest.mock import patch

import auto_clips
from ccf import discover, viceprint


class TestBotBlockDetection(unittest.TestCase):
    def test_detects_the_real_yt_dlp_messages(self):
        for text in (
            "ERROR: [youtube] yVbPvycZ_Xg: Sign in to confirm you're not a bot. This helps protect our community.",
            "ERROR: [youtube] x: Sign in to confirm you\u2019re not a bot.",
            "confirm you're not a bot",
            "Please sign in to confirm you are not a bot",
        ):
            self.assertTrue(discover.is_youtube_bot_block(text), text)

    def test_other_errors_are_not_bot_blocks(self):
        for text in (
            "TwitchDownloaderCLI failed",
            "Command exited with code 1",
            "",
            None,
        ):
            self.assertFalse(discover.is_youtube_bot_block(text), text)

    def test_throttled_video_unavailable_counts_as_a_block(self):
        # Verbatim from the other channels' runs: curly apostrophe, no 429 line.
        self.assertTrue(discover.is_youtube_bot_block(
            "ERROR: [youtube] rQLEb0W7REo: Video unavailable. This content isn\u2019t available."))
        self.assertTrue(discover.is_youtube_bot_block(
            "WARNING: Unable to download webpage: HTTP Error 429: Too Many Requests"))
        self.assertTrue(discover.is_youtube_bot_block("ERROR: HTTP Error 403: Forbidden"))

    def test_genuinely_dead_videos_are_not_blocks(self):
        for text in (
            "ERROR: [youtube] x: Video unavailable. This video has been removed by the uploader",
            "ERROR: [youtube] x: Private video. Sign in if you've been granted access",
            "ERROR: [youtube] x: This video is not available in your country",
            "ERROR: [youtube] x: The account associated with this video has been terminated",
        ):
            self.assertFalse(discover.is_youtube_bot_block(text), text)


class TestFallbackOrdering(unittest.TestCase):
    def setUp(self):
        self.yt1 = {"id": "yt:1", "platform": "youtube"}
        self.yt2 = {"id": "yt:2", "platform": "youtube"}
        self.yt3 = {"id": "yt:3", "platform": "youtube"}
        self.tw1 = {"id": "tw:1", "platform": "twitch"}
        self.tw2 = {"id": "tw:2", "platform": "twitch"}
        self.tw3 = {"id": "tw:3", "platform": "twitch"}

    def test_inserts_twitch_extras_and_drops_remaining_youtube(self):
        candidates = [self.yt1, self.yt2, self.tw1, self.yt3, self.tw2]
        merged = auto_clips._merge_twitch_fallback(candidates, 1, [self.tw3])
        self.assertEqual([c["id"] for c in merged], ["yt:1", "tw:3", "tw:1", "tw:2"])

    def test_keeps_existing_twitch_when_no_extras(self):
        candidates = [self.yt1, self.tw1, self.yt2, self.tw2]
        merged = auto_clips._merge_twitch_fallback(candidates, 1, [])
        self.assertEqual([c["id"] for c in merged], ["yt:1", "tw:1", "tw:2"])

    def test_twitch_lookup_is_deduped_and_filtered(self):
        fake = {
            "id": "tw:9", "url": "https://www.twitch.tv/videos/9",
            "title": "GTA 5 Easter Eggs and Secrets", "channel": "streamer",
            "views": 5000, "duration": 3600, "live_status": "was_live", "platform": "twitch",
        }
        creds = {"TWITCH_CLIENT_ID": "id", "TWITCH_CLIENT_SECRET": "secret"}
        with patch.dict(os.environ, creds), \
                patch.object(discover, "twitch_top", return_value=[fake]) as lookup, \
                patch.object(viceprint, "is_viceprint_twitch_candidate", return_value=True):
            found = auto_clips._twitch_fallback_candidates(set(), limit=4)
        self.assertEqual([c["id"] for c in found], ["tw:9"])
        self.assertGreaterEqual(lookup.call_count, 1)


class TestBotBlockUsesStreamerClipsOnly(unittest.TestCase):
    def test_streamer_candidates_are_english_gameplay_vods(self):
        vods = [
            {"id": "tw:1", "url": "https://twitch.tv/videos/1", "title": "GTA 6 free roam live",
             "channel": "Shroud", "duration": 4000, "platform": "twitch", "language": "en"},
            {"id": "tw:2", "url": "https://twitch.tv/videos/2", "title": "GTA VI, Maratona w/Sabaku + Days of Devs",
             "channel": "Sabaku", "duration": 4000, "platform": "twitch", "language": "pt"},
            {"id": "tw:3", "url": "https://twitch.tv/videos/3", "title": "Just Chatting with chat",
             "channel": "Someone", "duration": 4000, "platform": "twitch", "language": "en",
             "category_gta6": False},
        ]
        creds = {"TWITCH_CLIENT_ID": "id", "TWITCH_CLIENT_SECRET": "secret"}
        with patch.dict(os.environ, creds), patch.object(discover, "twitch_top", return_value=vods):
            found = auto_clips._streamer_candidates_for_fallback(set())
        self.assertEqual([c["id"] for c in found], ["tw:1"])

    def test_other_game_search_uses_categories_and_saved_streamers(self):
        class Resp:
            def __init__(self, body): self.body = body
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def read(self): return self.body.encode()

        def fake_urlopen(req, data=None, timeout=None):
            return Resp(json.dumps({"access_token": "tok"}))

        def fake_get(path, token, client_id):
            if path.startswith("games?name="):
                return {"data": [{"id": "g1", "name": "Cyberpunk 2077"}]}
            if path.startswith("videos?game_id="):
                return {"data": [
                    {"id": "11", "url": "https://twitch.tv/videos/11", "title": "Cyberpunk 2077 secrets",
                     "user_login": "shroud", "user_name": "Shroud", "duration": "1h0m0s",
                     "view_count": "20000", "game_name": "Cyberpunk 2077"},
                    {"id": "12", "url": "https://twitch.tv/videos/12", "title": "Cyberpunk 2077 speedrun",
                     "user_login": "random", "user_name": "Random", "duration": "1h0m0s",
                     "view_count": "90000", "game_name": "Cyberpunk 2077"},
                ]}
            return {"data": []}

        creds = {"TWITCH_CLIENT_ID": "id", "TWITCH_CLIENT_SECRET": "secret"}
        with patch.dict(os.environ, creds), \
                patch.object(urllib.request, "urlopen", fake_urlopen), \
                patch.object(discover, "_twitch_get", fake_get):
            found = discover.twitch_top("other", n=20, logins=["shroud"])
        self.assertEqual([c["id"] for c in found], ["tw:11"])
        self.assertTrue(found[0]["followed"])

    def test_chess_stream_is_not_other_gameplay(self):
        # The 14 Dec bad upload: "WITTY ALIEN vs GOTHAM CHESS" was clipped
        # on an "other games" turn. It must be rejected — chess is not a game
        # this clipper covers, and it produced an OBS-screen Short.
        title = "[712/730] ♟️ WITTY ALIEN vs GOTHAM CHESS @ 3PM ET ♟️"
        self.assertFalse(discover.is_other_game_gameplay(title, category="Chess"))
        self.assertTrue(discover.is_non_game_category("Chess"))
        vods = [{"id": "tw:bad", "url": "https://twitch.tv/videos/2957922346",
                 "title": title, "channel": "Jynxzi", "duration": 4000,
                 "platform": "twitch", "language": "en", "category": "Chess"}]
        creds = {"TWITCH_CLIENT_ID": "id", "TWITCH_CLIENT_SECRET": "secret"}
        with patch.dict(os.environ, creds), patch.object(discover, "twitch_top", return_value=vods):
            found = auto_clips._streamer_candidates_for_fallback(set(), game="other")
        self.assertEqual(found, [])

    def test_other_gameplay_requires_a_verified_game_name(self):
        self.assertTrue(discover.is_other_game_gameplay("Cyberpunk 2077 hidden secrets", "Cyberpunk 2077"))
        self.assertTrue(discover.is_other_game_gameplay("Valorant ranked grind", "VALORANT"))
        self.assertTrue(discover.is_other_game_gameplay("Minecraft build battle", "Minecraft"))
        self.assertFalse(discover.is_other_game_gameplay("just hanging out with chat", "Just Chatting"))

    def test_youtube_bot_block_stops_viceprint_without_substitute(self):
        cand = [{"id": "yt:1", "url": "https://youtube.com/watch?v=aaaaaaaaaaa",
                 "title": "GTA 6 secrets", "duration": 3600, "platform": "youtube"}]
        with tempfile.TemporaryDirectory() as td, \
                patch("auto_clips._load_upload_history", return_value=[]), \
                patch("ccf.viceprint.discover_viceprint_candidates", return_value=cand), \
                patch("ccf.viceprint.plan_easter_egg_window",
                      side_effect=RuntimeError("Sign in to confirm you're not a bot")), \
                patch("auto_clips.produce_streamer_fallback") as fb, \
                patch("auto_clips.save_state"):
            posts = auto_clips.produce_viceprint_short(Path(td), state={})
        self.assertEqual(posts, [])
        self.assertEqual(fb.call_count, 0)  # never substitute a different kind of clip

    def test_low_quality_clip_is_rejected_and_next_candidate_tried(self):
        from ccf import quality
        bad = {"coherence_score": 15.0, "audio_peak_db": -90.0, "snapped_duration": 52.0,
               "layout": "gameplay", "mode": "stream", "title": "Jynxzi: Wait For It... 🔥"}
        self.assertFalse(quality.post_ok(bad))  # the 2026-12-16 Short TT7XZcp__j4
        self.assertTrue(quality.post_ok(dict(bad, coherence_score=65.0, audio_peak_db=-24.0)))

        cand = {"id": "tw:bad", "url": "https://twitch.tv/videos/1234", "title": "Rainbow Six",
                "channel": "Jynxzi", "platform": "twitch", "duration": 4000,
                "live_status": "was_live", "views": 10000, "views_known": True,
                "gameplay_hint": True, "followed": True, "category": "Rainbow Six Siege"}

        class Proc:
            def __init__(self, cmd): self.cmd = cmd
            @property
            def stdout(self): return iter([])
            def wait(self):
                out = Path(self.cmd[self.cmd.index("--out") + 1])
                out.mkdir(parents=True, exist_ok=True)
                (out / "posts.json").write_text(json.dumps([bad]))
                return 0

        with tempfile.TemporaryDirectory() as td, \
                patch("auto_clips.load_state", return_value={}), \
                patch("auto_clips._load_upload_history", return_value=[]), \
                patch("auto_clips.save_state"), \
                patch("auto_clips.sources.find_cookies", return_value=None), \
                patch("auto_clips.discover.discover", return_value=([cand], [cand])), \
                patch("auto_clips.stream_clip_command", return_value=["cmd", "--out", str(Path(td) / "clips" / "01")]), \
                patch("auto_clips.subprocess.Popen", side_effect=lambda cmd, **kw: Proc(cmd)), \
                patch("auto_clips.produce_streamer_fallback", return_value=[]) as fb:
            code = auto_clips.main(["--game", "gta6", "--mode", "stream", "--out", str(Path(td) / "clips")])
        self.assertEqual(code, auto_clips.EXIT_NO_CLIPS)
        self.assertFalse((Path(td) / "clips" / "posts.json").exists())
        self.assertGreaterEqual(fb.call_count, 1)

    def test_no_webcam_vod_is_not_retried_and_no_gameplay_only_pass(self):
        cand = {"id": "tw:no-cam", "url": "https://twitch.tv/videos/1234",
                "title": "GTA 6 gameplay", "channel": "Shroud", "platform": "twitch",
                "duration": 4000, "live_status": "was_live", "views": 10000,
                "views_known": True, "gameplay_hint": True, "followed": True, "category": "Grand Theft Auto VI"}

        class Proc:
            stdout = iter(["no webcam found\n"])
            def wait(self): return 3

        with tempfile.TemporaryDirectory() as td, \
                patch("auto_clips.load_state", return_value={}), \
                patch("auto_clips._load_upload_history", return_value=[]), \
                patch("auto_clips.save_state"), \
                patch("auto_clips.sources.find_cookies", return_value=None), \
                patch("auto_clips.discover.discover", return_value=([cand], [cand])), \
                patch("auto_clips.stream_clip_command", return_value=["cmd"]), \
                patch("auto_clips.subprocess.Popen", return_value=Proc()), \
                patch("auto_clips.produce_streamer_fallback", return_value=[]) as fb:
            code = auto_clips.main(["--game", "gta6", "--mode", "stream", "--out", str(Path(td) / "clips")])
        self.assertEqual(code, auto_clips.EXIT_NO_CLIPS)
        self.assertGreaterEqual(fb.call_count, 1)
        for call in fb.call_args_list:
            # the VOD that just failed is not tried again this run ...
            self.assertIn("tw:no-cam", call.args[2])
            # ... and the gameplay-only (no facecam) layout is never used
            self.assertTrue(call.kwargs.get("require_cam", True))

    def test_stream_clip_command_skips_the_intro_screen(self):
        cmd = auto_clips.stream_clip_command(
            {"id": "tw:1", "url": "https://twitch.tv/videos/1", "channel": "Shroud", "platform": "twitch"},
            Path("clips/01"), "gta6", 1, "small", None, None, "TwitchDownloaderCLI", require_cam=True,
        )
        self.assertEqual(cmd[cmd.index("--skip-start") + 1], "600")

    def test_untagged_history_does_not_force_every_turn_to_other(self):
        hist = [{"title": "When GTA 6 Physics Decide to Humble You"}, {"title": "Jynxzi: Wait For It..."}]
        with patch("auto_clips._load_upload_history", return_value=hist):
            self.assertEqual(auto_clips.resolve_game("auto"), "gta6")

    def test_game_mix_alternates_gta6_and_other(self):
        hist = [{"title": "x", "game": "valorant"}, {"title": "a", "game": "gta6"}]
        with patch("auto_clips._load_upload_history", return_value=hist):
            self.assertEqual(auto_clips.resolve_game("auto"), "other")
        hist.append({"title": "b", "game": "fortnite"})
        with patch("auto_clips._load_upload_history", return_value=hist):
            self.assertEqual(auto_clips.resolve_game("auto"), "gta6")
        hist.append({"title": "c", "game": "gta6"})
        with patch("auto_clips._load_upload_history", return_value=hist):
            self.assertEqual(auto_clips.resolve_game("auto"), "other")

    def test_stream_clip_command_uses_facecam_stack_layout(self):
        cmd = auto_clips.stream_clip_command(
            {"id": "tw:1", "url": "https://twitch.tv/videos/1", "channel": "Shroud", "platform": "twitch"},
            Path("clips/01"), "gta6", 1, "small", None, None, "TwitchDownloaderCLI", require_cam=True,
        )
        self.assertIn("--require-cam", cmd)
        self.assertIn("--layout", cmd)
        self.assertEqual(cmd[cmd.index("--layout") + 1], "stack")
        self.assertNotIn("viceprint", cmd)
        self.assertIn("--tdl", cmd)
        self.assertNotIn("--emotes", cmd)  # GTA 6 keeps the original spike recipe
        gta6 = auto_clips.stream_clip_command(
            {"id": "tw:3", "url": "https://twitch.tv/videos/3", "channel": "Cupahnoodle",
             "platform": "twitch", "title": "GTA VI (80%)", "category_gta6": True},
            Path("clips/03"), "gta6", 1, "small", None, None, "TwitchDownloaderCLI",
        )
        self.assertIn("--source-verified", gta6)
        self.assertEqual(gta6[gta6.index("--source-title") + 1], "GTA VI (80%)")
        other = auto_clips.stream_clip_command(
            {"id": "tw:2", "url": "https://twitch.tv/videos/2", "channel": "Shroud",
             "platform": "twitch", "game": "cyberpunk2077"},
            Path("clips/02"), "other", 1, "small", None, None, "TwitchDownloaderCLI",
        )
        self.assertIn("--emotes", other)  # other games: only real reactions count
        self.assertEqual(other[other.index("--game") + 1], "cyberpunk2077")


class TestStreamerGameVods(unittest.TestCase):
    def test_clips_name_the_game_of_each_vod(self):
        from ccf import discover
        def fake(path, token, cid):
            if path.startswith("users?"):
                return {"data": [{"id": "1"}]}
            if path.startswith("clips?"):
                return {"data": [{"video_id": "v1", "game_id": "g1", "view_count": 900},
                                 {"video_id": "v2", "game_id": "g2", "view_count": 50}]}
            if path.startswith("games?"):
                return {"data": [{"id": "g1", "name": "VALORANT"}, {"id": "g2", "name": "Just Chatting"}]}
            if path.startswith("videos?"):
                return {"data": [{"id": "v1", "type": "archive", "title": "ranked grind", "user_login": "tenz"}]}
            return {"data": []}
        with patch.object(discover, "_twitch_get", side_effect=fake):
            vods = discover._streamer_game_vods("t", "c", ["tenz"])
        self.assertEqual([(v["id"], v["game_name"]) for v in vods], [("v1", "VALORANT")])
        self.assertTrue(discover.is_other_game_gameplay(vods[0]["title"], vods[0]["game_name"]))


if __name__ == "__main__":
    unittest.main()
