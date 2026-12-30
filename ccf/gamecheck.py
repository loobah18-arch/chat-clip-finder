"""Prove that a downloaded clip really shows the game we are about to claim.

A stream title is a claim, not evidence. A Twitch VOD can sit in the "Grand Theft
Auto VI" category while the streamer plays something else, which is exactly how a
NARAKA: BLADEPOINT VOD ended up under a GTA 6 title. This module looks for
evidence instead of names:

  1. container tags and chapter names - TwitchDownloader and yt-dlp copy the
     source title, description, comment field and chapters into the mp4
  2. the words actually printed on screen, read with Tesseract when it is
     installed (opencv + pytesseract + the tesseract binary)

A known other-game name in either place vetoes the clip. A GTA 6 marker in the
on-screen text, or in the file's own metadata, is what lets it through.
Fail-closed: no evidence, no Short.
"""

import json
import re
import shutil
import subprocess
from pathlib import Path

GAME_LABEL = "GTA 6"

# (pattern, human label). Vetoed in either metadata or on-screen text.
OTHER_GAMES = [
    (r"naraka|bladepoint", "Naraka: Bladepoint"),
    (r"valorant", "VALORANT"),
    (r"fortnite", "Fortnite"),
    (r"minecraft", "Minecraft"),
    (r"\bgranny\b", "Granny"),
    (r"call\s+of\s+duty|warzone|black\s+ops", "Call of Duty"),
    (r"apex\s+legends", "Apex Legends"),
    (r"counter[-\s]?strike|\bcs2\b|\bcs:?go\b", "Counter-Strike"),
    (r"\bdota\b", "Dota"),
    (r"league\s+of\s+legends", "League of Legends"),
    (r"genshin", "Genshin Impact"),
    (r"\bpubg\b", "PUBG"),
    (r"overwatch", "Overwatch"),
    (r"elden\s+ring", "Elden Ring"),
    (r"cyberpunk", "Cyberpunk 2077"),
    (r"roblox", "Roblox"),
    (r"free\s+fire", "Free Fire"),
    (r"marvel\s+rivals", "Marvel Rivals"),
    (r"delta\s+force", "Delta Force"),
    (r"black\s+myth", "Black Myth: Wukong"),
    (r"escape\s+from\s+tarkov", "Escape from Tarkov"),
    (r"rainbow\s+six", "Rainbow Six"),
    (r"\bbattlefield\b", "Battlefield"),
    (r"\bhalo\b", "Halo"),
    (r"destiny\s+2", "Destiny 2"),
    (r"rocket\s+league", "Rocket League"),
    (r"dead\s+by\s+daylight", "Dead by Daylight"),
    (r"helldivers", "Helldivers"),
    (r"baldur'?s\s+gate", "Baldur's Gate"),
    (r"red\s+dead", "Red Dead Redemption"),
    (r"skyrim|elder\s+scrolls\s+(?:5|v)\b", "Skyrim"),
    (r"spider[-\s]?man(?:\s*2|\s*miles)?", "Spider-Man"),
    (r"resident\s+evil|silent\s+hill|assassin'?s\s+creed|\bfifa\b|ea\s?fc|nba\s?2k", "another game"),
    # \b after the version digit, so "Grand Theft Auto VI" is not read as "V"
    (r"gta\s?(5|v)\b|gta\s?online|grand\s+theft\s+auto\s+(5|v|online)\b|san\s+andreas", "an older GTA"),
]

# Evidence that the footage really is the game we claim it is.
GTA_MARKERS = re.compile(
    r"\b(gta\s?6|gta\s?vi|grand\s+theft\s+auto\s+(6|vi)|vice\s+city|leonida|vice\s+beach|rockstar)\b",
    re.I,
)

GAME_PROFILES = {
    "gta6": {
        "label": "GTA 6",
        "ignore_other_labels": set(),
        "markers": GTA_MARKERS,
    },
    "gta5": {
        "label": "GTA 5",
        "ignore_other_labels": {"an older GTA"},
        "markers": re.compile(
            r"\b(gta\s?(5|v)|grand\s+theft\s+auto\s+(5|v|online)|los\s+santos|mount\s+chiliad|blaine\s+county|trevor|franklin|michael)\b",
            re.I,
        ),
    },
    "rdr2": {
        "label": "Red Dead Redemption 2",
        "ignore_other_labels": {"Red Dead Redemption"},
        "markers": re.compile(
            r"\b(red\s+dead(?:\s+redemption)?(?:\s*2)?|rdr\s?2|arthur\s+morgan|john\s+marston|saint\s+denis|valentine|van\s+der\s+linde|rhodes|lemoyne)\b",
            re.I,
        ),
    },
    "cyberpunk2077": {
        "label": "Cyberpunk 2077",
        "ignore_other_labels": {"Cyberpunk 2077"},
        "markers": re.compile(
            r"\b(cyberpunk(?:\s*2077)?|night\s+city|phantom\s+liberty|johnny\s+silverhand|arasaka|edgerunners|pacifica|watson|dogtown)\b",
            re.I,
        ),
    },
    "eldenring": {
        "label": "Elden Ring",
        "ignore_other_labels": {"Elden Ring"},
        "markers": re.compile(
            r"\b(elden\s+ring|shadow\s+of\s+the\s+erdtree|lands\s+between|limgrave|caelid|malenia|radahn|tarnished|grace)\b",
            re.I,
        ),
    },
    "skyrim": {
        "label": "Skyrim",
        "ignore_other_labels": {"Skyrim"},
        "markers": re.compile(
            r"\b(skyrim|elder\s+scrolls\s+(?:5|v)|dragonborn|whiterun|solitude|tamriel|daedric|dwemer|blackreach)\b",
            re.I,
        ),
    },
    "spiderman": {
        "label": "Spider-Man",
        "ignore_other_labels": {"Spider-Man"},
        "markers": re.compile(
            r"\b(spider[-\s]?man(?:\s*2)?|peter\s+parker|miles\s+morales|insomniac|symbiote|oscorp|venom|daily\s+bugle)\b",
            re.I,
        ),
    },
    "valorant": {
        "label": "Valorant",
        "ignore_other_labels": {"VALORANT"},
        "markers": re.compile(r"\b(valorant|vandal|operator|jett|sova|ascent|bind|split|ace|clutch)\b", re.I),
    },
    "minecraft": {
        "label": "Minecraft",
        "ignore_other_labels": {"Minecraft"},
        "markers": re.compile(r"\b(minecraft|creeper|enderman|nether|diamond|herobrine|village)\b", re.I),
    },
    "fortnite": {
        "label": "Fortnite",
        "ignore_other_labels": {"Fortnite"},
        "markers": re.compile(r"\b(fortnite|victory\s+royale|battle\s+royale|storm\s+(eye|shrinking|forming)|players?\s+left|eliminated|reboot\s+van|lobby\s+(pending|chat)|squad\s+(fill|members))\b", re.I),
    },
    "callofduty": {
        "label": "Call of Duty",
        "ignore_other_labels": {"Call of Duty"},
        "markers": re.compile(r"\b(call\s+of\s+duty|warzone|black\s+ops|modern\s+warfare|rebirth\s+island|verdansk)\b", re.I),
    },
    "apex": {
        "label": "Apex Legends",
        "ignore_other_labels": {"Apex Legends"},
        "markers": re.compile(r"\b(apex|pathfinder|wraith|octane|battle\s+royale|legend)\b", re.I),
    },
    "leagueoflegends": {
        "label": "League of Legends",
        "ignore_other_labels": {"League of Legends"},
        "markers": re.compile(r"\b(league\s+of\s+legends|summoner(?:'?s)?\s+rift|champion|baron|dragon|mid\s+lane)\b", re.I),
    },
    "cs2": {
        "label": "Counter-Strike 2",
        "ignore_other_labels": {"Counter-Strike"},
        "markers": re.compile(r"\b(cs2|csgo|counter[-\s]?strike|dust2|mirage|nuke|inferno|headshot)\b", re.I),
    },
    "rainbow6": {
        "label": "Rainbow Six Siege",
        "ignore_other_labels": {"Rainbow Six"},
        "markers": re.compile(r"\b(rainbow\s+six|siege|operator|objective|hostage|defuse|ash|doc)\b", re.I),
    },
}


def resolve_game_profile(expected_game: str = "gta6"):
    """Normalizes game names/aliases to a verification profile.
    Empty means GTA 6 (the default); an unknown game returns None so the
    caller fails closed instead of silently verifying as GTA 6."""
    key = re.sub(r"[^a-z0-9]", "", (expected_game or "gta6").lower())
    aliases = {
        "gta6": "gta6", "gtavi": "gta6", "grandtheftauto6": "gta6", "grandtheftautovi": "gta6",
        "gta5": "gta5", "gtav": "gta5", "grandtheftauto5": "gta5", "grandtheftautov": "gta5",
        "rdr2": "rdr2", "reddeadredemption2": "rdr2", "reddead2": "rdr2",
        "cyberpunk": "cyberpunk2077", "cyberpunk2077": "cyberpunk2077",
        "eldenring": "eldenring",
        "skyrim": "skyrim", "elderscrollsv": "skyrim", "elderscrolls5": "skyrim",
        "spiderman": "spiderman", "spiderman2": "spiderman", "marvelsspiderman": "spiderman",
        "valorant": "valorant", "minecraft": "minecraft", "fortnite": "fortnite",
        "callofduty": "callofduty", "cod": "callofduty", "warzone": "callofduty",
        "apex": "apex", "apexlegends": "apex",
        "leagueoflegends": "leagueoflegends", "lol": "leagueoflegends",
        "cs2": "cs2", "csgo": "cs2", "counterstrike": "cs2", "counterstrike2": "cs2",
        "rainbowsix": "rainbow6", "rainbowsixsiege": "rainbow6", "siege": "rainbow6",
    }
    if not key:
        return GAME_PROFILES["gta6"]
    canonical = aliases.get(key)
    if canonical is None and key in GAME_PROFILES:
        canonical = key
    return GAME_PROFILES.get(canonical) if canonical else None


def can_read_screen_text() -> bool:
    """True when opencv + pytesseract + the tesseract binary are all available."""
    if not shutil.which("tesseract"):
        return False
    try:
        import cv2  # noqa: F401
        import pytesseract  # noqa: F401
    except Exception:
        return False
    return True


def _flatten(value) -> str:
    if isinstance(value, dict):
        return "\n".join(_flatten(v) for v in value.values())
    if isinstance(value, (list, tuple)):
        return "\n".join(_flatten(v) for v in value)
    return "" if value is None else str(value)


def metadata_text(video_path) -> str:
    """Tags + chapter names the downloader copied into the container."""
    exe = shutil.which("ffprobe") or "ffprobe"
    try:
        res = subprocess.run(
            [exe, "-v", "error", "-show_format", "-show_chapters", "-show_streams", "-of", "json",
             str(video_path)],
            capture_output=True, text=True, timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    if res.returncode != 0 or not (res.stdout or "").strip():
        return ""
    try:
        data = json.loads(res.stdout)
    except ValueError:
        return ""
    parts = [_flatten((data.get("format") or {}).get("tags") or {})]
    for stream in data.get("streams") or []:
        parts.append(_flatten(stream.get("tags") or {}))
    for chapter in data.get("chapters") or []:
        parts.append(_flatten((chapter.get("tags") or {}).get("title") or ""))
    return "\n".join(p for p in parts if p)


_OCR_CACHE = {}


def screen_frames_text(video_path, frames: int = 8):
    """OCR text of each sampled frame (cached per file). Empty list when OCR is unavailable."""
    if not can_read_screen_text():
        return []
    path = Path(video_path)
    try:
        key = (str(path.resolve()), path.stat().st_mtime, frames)
    except OSError:
        return []
    if key in _OCR_CACHE:
        return _OCR_CACHE[key]
    import cv2
    import pytesseract

    captions = []
    cap = cv2.VideoCapture(str(video_path))
    try:
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
        for k in range(frames):
            if total:
                cap.set(cv2.CAP_PROP_POS_FRAMES, int(total * (k + 0.5) / frames))
            ok, frame = cap.read()
            if not ok:
                continue
            try:
                captions.append(pytesseract.image_to_string(frame))
            except Exception:
                continue
    finally:
        cap.release()
    _OCR_CACHE[key] = captions
    return captions


def screen_text(video_path, frames: int = 8) -> str:
    """Words printed on screen, sampled across the clip. Empty when OCR is unavailable."""
    return "\n".join(screen_frames_text(video_path, frames))


# Text that shows up when the stream is a browser, a social feed or someone
# else's video (music-video credits), and never on a game HUD.
NON_GAME_SCREEN = re.compile(
    r"(what'?s happening|post your reply|who to follow|subscribe|subscribers|trending|"
    r"\bfor you\b|\brepost|\bretweet|show more replies|\breplies\b|\bviews\b|"
    r"directed by|produced by|executive producer|edited by|hosted by|co-?directors?|co-?producers?|production company|title design|lighting design|"
    r"official (music )?video|\blyrics\b|youtube|twitter|x\.com|tiktok|instagram|reddit|"
    r"live chat replay|watch later|add to queue|\bshare\b|\bcomments?\b|search)",
    re.I)


def non_game_frame(text: str) -> bool:
    """A frame showing at least two distinct browser / video-player / credits cues."""
    hits = {m.group(0).lower() for m in NON_GAME_SCREEN.finditer(text or "")}
    return len(hits) >= 2


def classify_screen(frame_texts) -> tuple:
    """Pure: (ok, reason) from per-frame OCR text."""
    frames = [t for t in (frame_texts or [])]
    if not frames:
        return True, "on-screen check unavailable"
    bad = sum(1 for t in frames if non_game_frame(t))
    if bad >= max(2, round(len(frames) * 0.3)):
        return False, f"screen is a browser / social feed / video player in {bad} of {len(frames)} frames, not gameplay"
    return True, f"gameplay screen ({bad} of {len(frames)} frames look like a browser)"


def screen_is_gameplay(video_path):
    """(ok, reason): reject clips where the stream shows a website or someone else's video."""
    return classify_screen(screen_frames_text(video_path))


def classify(meta_text: str = "", on_screen: str = "", ocr_available: bool = True,
             require_screen_text: bool = False, expected_game: str = "gta6",
             verified_source: bool = False):
    """Decide from evidence alone. Returns (ok, reason).

    Pure function: no ffmpeg, no OCR, no network - so it can be unit tested.

    Real GTA 6 gameplay does not print "GTA 6" anywhere on screen, so a strict
    on-screen marker check rejects genuine streams. A Twitch category or title
    that names the game (verified_source) counts as evidence as long as neither
    the metadata nor the OCR frames name another game.
    """
    profile = resolve_game_profile(expected_game)
    if profile is None:
        return False, f"cannot verify unknown game {expected_game!r}"
    label = profile["label"]
    ignored = profile["ignore_other_labels"]
    blob = f"{meta_text or ''}\n{on_screen or ''}"
    for pattern, other_label in OTHER_GAMES:
        if other_label in ignored:
            continue
        match = re.search(pattern, blob, re.I)
        if match:
            return False, f"footage is {other_label}, not {label} (matched {match.group(0)!r})"

    markers = profile["markers"]
    on_screen_hit = markers.search(on_screen or "")
    meta_hit = markers.search(meta_text or "")

    if on_screen_hit:
        return True, f"confirmed on screen ({on_screen_hit.group(0)!r})"
    if require_screen_text and verified_source and meta_hit:
        return True, f"verified source names {label} ({meta_hit.group(0)!r}) and no other game"
    if require_screen_text:
        if not ocr_available:
            return False, "on-screen check unavailable, and this source needs it"
        return False, f"no {label} marker on screen"
    if meta_hit:
        return True, f"source metadata names {label} ({meta_hit.group(0)!r}) and no other game"
    return False, f"could not confirm {label} footage"


def verify_clip(video_path, require_screen_text: bool = False, expected_game: str = "gta6",
                extra_meta: str = "", verified_source: bool = False):
    """(ok, reason) for a downloaded clip. Fail-closed."""
    path = Path(video_path)
    if not path.is_file() or path.stat().st_size < 1000:
        return False, "clip missing or empty"
    available = can_read_screen_text()
    meta = metadata_text(path)
    if extra_meta:
        meta = f"{meta}\n{extra_meta}" if meta else str(extra_meta)
    ok, reason = classify(
        meta,
        screen_text(path) if available else "",
        ocr_available=available,
        require_screen_text=require_screen_text,
        expected_game=expected_game,
        verified_source=verified_source,
    )
    return ok, reason
