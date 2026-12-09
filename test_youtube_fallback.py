#!/usr/bin/env python3
"""YouTube bot-block detection and the Twitch fallback used when a runner IP is blocked."""
import os
import unittest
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


if __name__ == "__main__":
    unittest.main()
