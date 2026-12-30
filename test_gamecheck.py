#!/usr/bin/env python3
"""Unit tests for the game-identity check (ccf/gamecheck.py)."""

import unittest

from ccf import gamecheck
from ccf.gamecheck import classify, resolve_game_profile


class TestClassify(unittest.TestCase):

    def test_rejects_mislabeled_twitch_vod(self):
        # The real failure: a Naraka stream filed under the GTA 6 category.
        meta = "title: Naraka Bladepoint ranked\ngenre: Grand Theft Auto VI\ncomment: chapters"
        ok, reason = classify(meta, "")
        self.assertFalse(ok)
        self.assertIn("Naraka", reason)

    def test_rejects_granny_spam(self):
        meta = "title: Granny Live #gta6"
        ok, reason = classify(meta, "")
        self.assertFalse(ok)
        self.assertIn("Granny", reason)

    def test_chapter_names_are_evidence(self):
        meta = "genre: Grand Theft Auto VI\nNARAKA: BLADEPOINT\nJust Chatting"
        ok, _ = classify(meta, "")
        self.assertFalse(ok)

    def test_accepts_metadata_that_names_the_game(self):
        ok, reason = classify("title: GTA 6 gameplay part 3 - no commentary", "")
        self.assertTrue(ok)
        self.assertIn("metadata", reason)

    def test_accepts_on_screen_marker(self):
        ok, reason = classify("title: some stream", "LEONIDA\nWEAR")
        self.assertTrue(ok)
        self.assertIn("on screen", reason)

    def test_metadata_alone_is_enough_when_screen_has_no_marker(self):
        ok, _ = classify("title: GTA 6 gameplay", "press X to crouch")
        self.assertTrue(ok)

    def test_older_gta_is_not_gta_6(self):
        ok, reason = classify("GTA 5 online heist", "")
        self.assertFalse(ok)
        self.assertIn("older GTA", reason)

    def test_grand_theft_auto_vi_is_not_read_as_gta_v(self):
        ok, _ = classify("Grand Theft Auto VI - free roam", "")
        self.assertTrue(ok)

    def test_no_evidence_fails_closed(self):
        ok, reason = classify("", "")
        self.assertFalse(ok)
        self.assertIn("could not confirm", reason)

    def test_require_screen_text_without_ocr_rejects(self):
        ok, reason = classify("title: GTA 6 gameplay", "", ocr_available=False,
                              require_screen_text=True)
        self.assertFalse(ok)
        self.assertIn("unavailable", reason)

    def test_verified_gta6_source_does_not_need_game_name_on_screen(self):
        # Real GTA 6 gameplay does not print "GTA 6" on screen; category/title
        # proof is accepted unless the footage names another game.
        ok, reason = classify(
            "category: GTA 6\ntitle: robbing every big bank in a row",
            "BANK ROBBERY COMPLETE",
            require_screen_text=True, expected_game="gta6", verified_source=True,
        )
        self.assertTrue(ok)
        self.assertIn("verified source", reason)
        # An unverified title claim still needs on-screen proof.
        ok, _ = classify("title: GTA 6 gameplay", "", require_screen_text=True,
                         expected_game="gta6")
        self.assertFalse(ok)
        # Another game on screen still vetoes a verified GTA 6 source.
        ok, reason = classify(
            "category: GTA 6\ntitle: GTA 6 stream", "NARAKA BLADEPOINT",
            require_screen_text=True, expected_game="gta6", verified_source=True,
        )
        self.assertFalse(ok)
        self.assertIn("Naraka", reason)

    def test_vice_city_counts_as_gta_6(self):
        ok, _ = classify("Vice City beach at night", "")
        self.assertTrue(ok)

    def test_multi_game_verification_for_viceprint_easter_eggs(self):
        # Accept valid metadata/HUD for target Easter-egg games
        ok_rdr2, _ = classify("title: RDR2 Saint Denis Vampire Secret", "", expected_game="rdr2")
        self.assertTrue(ok_rdr2)
        ok_gta5, _ = classify("title: GTA 5 Mount Chiliad UFO", "", expected_game="gta5")
        self.assertTrue(ok_gta5)
        ok_cp, _ = classify("", "NIGHT CITY - ARASAKA TOWER", expected_game="cyberpunk2077")
        self.assertTrue(ok_cp)
        ok_er, _ = classify("title: Elden Ring Hidden Path in Limgrave", "", expected_game="eldenring")
        self.assertTrue(ok_er)
        # Still cross-veto mismatched games even in multi-game mode
        ok_bad, reason = classify("title: Minecraft Secret House", "", expected_game="rdr2")
        self.assertFalse(ok_bad)
        self.assertIn("Minecraft", reason)

    def test_unknown_game_fails_closed_not_gta6(self):
        ok, reason = classify("title: Chess tournament", "", expected_game="chess")
        self.assertFalse(ok)
        self.assertIn("unknown game", reason)
        self.assertIsNone(resolve_game_profile("chess"))
        self.assertEqual(resolve_game_profile("")["label"], "GTA 6")

    def test_expanded_verified_games(self):
        for key, label, marker in (
            ("valorant", "Valorant", "VALORANT ace"),
            ("minecraft", "Minecraft", "Minecraft creeper"),
            ("fortnite", "Fortnite", "Fortnite victory royale"),
            ("callofduty", "Call of Duty", "Warzone win"),
            ("apex", "Apex Legends", "Apex Legends ranked"),
            ("leagueoflegends", "League of Legends", "League of Legends ranked"),
            ("cs2", "Counter-Strike 2", "CS2 dust2"),
            ("rainbow6", "Rainbow Six Siege", "Rainbow Six Siege objective"),
        ):
            profile = resolve_game_profile(key)
            self.assertEqual(profile["label"], label)
            ok, _ = classify(marker, "", expected_game=key)
            self.assertTrue(ok, (key, marker))


class TestNonGameScreen(unittest.TestCase):
    def test_browser_and_credits_frames_rejected(self):
        frames = ["DIRECTED BY Nate Hirsch EDITED BY Eren", "Live chat replay Search", "Search",
                  "What's happening Trending Post your reply", "", "", "", ""]
        ok, reason = gamecheck.classify_screen(frames)
        self.assertFalse(ok, reason)

    def test_gameplay_hud_passes(self):
        frames = ["Players Left 34  Eliminated", "STORM EYE SHRINKING", "", "100 HP", "", "", "", ""]
        self.assertTrue(gamecheck.classify_screen(frames)[0])
        self.assertTrue(gamecheck.classify_screen([])[0])

    def test_other_game_needs_screen_proof_when_strict(self):
        ok, _ = gamecheck.classify(meta_text="Fortnite", on_screen="", require_screen_text=True,
                                   expected_game="fortnite")
        self.assertFalse(ok)
        ok, _ = gamecheck.classify(meta_text="", on_screen="12 Players Left", require_screen_text=True,
                                   expected_game="fortnite")
        self.assertTrue(ok)


if __name__ == "__main__":
    unittest.main()
