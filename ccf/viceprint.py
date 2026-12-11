"""Viceprint Easter Egg & Secrets Formula Engine (Unbranded).

Implements unbranded vertical 9:16 Shorts focused on Easter eggs and hidden secrets
across popular open-world & story games, keeping visuals and narration tightly synced:
1. Visuals: Borderless 1:1 Square (1080x1080) centered in vertical 9:16 (1080x1920) over rich blurred fill.
2. Subtitles: High-contrast 1-2 word popping kinetic captions in Montserrat Black uppercase.
3. Unbranded: Zero channel watermarks, zero handle badges, zero centered talking-head webcams.
4. Sync-First Audio & Visuals:
   - Locks onto ONE cohesive Easter-egg chapter / VTT transcript reveal / heatmap window before download.
   - Keeps original creator voice whenever they clearly explain that exact secret on screen (Path A).
   - Uses studio AI narration grounded strictly in that exact chapter + transcript when clip is muted/sparse (Path B).
"""

import asyncio
import difflib
import json
import os
import re
import statistics
import subprocess
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union

from . import captions, discover, facecam, render, sources

DEFAULT_BGM_PATH = Path(__file__).resolve().parent.parent / "assets" / "audio" / "viceprint_bgm.mp3"
DEFAULT_VOICE = os.environ.get("VICEPRINT_VOICE", "en-US-AndrewMultilingualNeural")
DEFAULT_RATE = os.environ.get("VICEPRINT_RATE", "+10%")
DEFAULT_PITCH = os.environ.get("VICEPRINT_PITCH", "+2Hz")
STUDIO_MIC_AF = (
    "highpass=f=85,"
    "equalizer=f=180:width_type=o:width=1.5:g=2.5,"
    "equalizer=f=3200:width_type=o:width=1.5:g=2.0,"
    "acompressor=threshold=-18dB:ratio=3:attack=5:release=60"
)


def sanitize_tts_text(text: str) -> str:
    """Normalizes smart punctuation to ASCII before stripping emojis/non-ASCII for edge-tts."""
    normalized = (
        str(text or "")
        .replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u02bc", "'")
        .replace("\u201c", "")
        .replace("\u201d", "")
        .replace("\u2014", ", ")
        .replace("\u2013", ", ")
        .replace("\u2026", "...")
        .replace("\u00a0", " ")
    )
    clean_text = re.sub(r"[^\x00-\x7F]+", " ", normalized).replace("*", "").replace('"', "").strip()
    clean_text = re.sub(r"\s+", " ", clean_text)
    clean_text = re.sub(r"\s+([,.;!?])", r"\1", clean_text)
    return clean_text or str(text or "").strip()


_PROFANITY_RE = re.compile(
    r"\b(fuck(?:ing|ed|er|s)?|shit(?:ty|ting|s)?|bitch(?:es)?|asshole|cunt|dick|pussy|nigg(?:er|a)s?)\b",
    re.I,
)


VICEPRINT_GAMES: List[Dict[str, Any]] = [
    {
        "key": "gta5",
        "label": "GTA 5",
        "hashtag": "#GTA5",
        "twitch_category": "Grand Theft Auto V",
        "title_re": re.compile(r"\b(gta\s*(?:5|v)|gta5|gtav|grand\s+theft\s+auto\s*(?:5|v|online)|los\s+santos|mount\s+chiliad)\b", re.I),
        "queries": ["gta 5 easter eggs and secrets", "gta 5 hidden details you missed"],
        "tags": ["gta 5", "gta 5 easter eggs", "gta 5 secrets", "grand theft auto 5", "rockstar games"],
    },
    {
        "key": "rdr2",
        "label": "Red Dead Redemption 2",
        "hashtag": "#RedDeadRedemption2",
        "twitch_category": "Red Dead Redemption 2",
        "title_re": re.compile(r"\b(red\s+dead(?:\s+redemption)?(?:\s*2)?|rdr\s?2|arthur\s+morgan|saint\s+denis)\b", re.I),
        "queries": ["red dead redemption 2 easter eggs and secrets", "rdr2 hidden details you missed"],
        "tags": ["red dead redemption 2", "rdr2", "rdr2 easter eggs", "rdr2 secrets", "rockstar games"],
    },
    {
        "key": "cyberpunk2077",
        "label": "Cyberpunk 2077",
        "hashtag": "#Cyberpunk2077",
        "twitch_category": "Cyberpunk 2077",
        "title_re": re.compile(r"\b(cyberpunk(?:\s*2077)?|night\s+city|phantom\s+liberty|dogtown)\b", re.I),
        "queries": ["cyberpunk 2077 easter eggs and secrets", "cyberpunk 2077 hidden details you missed"],
        "tags": ["cyberpunk 2077", "cyberpunk 2077 easter eggs", "cyberpunk 2077 secrets", "night city"],
    },
    {
        "key": "eldenring",
        "label": "Elden Ring",
        "hashtag": "#EldenRing",
        "twitch_category": "Elden Ring",
        "title_re": re.compile(r"\b(elden\s+ring|shadow\s+of\s+the\s+erdtree|lands\s+between)\b", re.I),
        "queries": ["elden ring hidden secrets easter eggs", "elden ring secrets you missed"],
        "tags": ["elden ring", "elden ring secrets", "elden ring easter eggs", "elden ring lore"],
    },
    {
        "key": "skyrim",
        "label": "Skyrim",
        "hashtag": "#Skyrim",
        "twitch_category": "The Elder Scrolls V: Skyrim",
        "title_re": re.compile(r"\b(skyrim|elder\s+scrolls\s*(?:5|v)|dragonborn)\b", re.I),
        "queries": ["skyrim hidden secrets easter eggs", "skyrim details you missed"],
        "tags": ["skyrim", "skyrim secrets", "skyrim easter eggs", "elder scrolls"],
    },
    {
        "key": "spiderman",
        "label": "Spider-Man",
        "hashtag": "#SpiderMan",
        "twitch_category": "Marvel's Spider-Man 2",
        "title_re": re.compile(r"\b(spider[-\s]?man(?:\s*2|\s*miles)?|insomniac\s+spider[-\s]?man)\b", re.I),
        "queries": ["spider man 2 easter eggs and secrets", "spider man hidden secrets details"],
        "tags": ["spider-man", "spider man 2", "spider man easter eggs", "spider man secrets"],
    },
    {
        "key": "gta6",
        "label": "GTA 6",
        "hashtag": "#GTA6",
        "twitch_category": "Grand Theft Auto VI",
        "title_re": re.compile(r"\b(gta\s*(?:6|vi)|gta6|grand\s+theft\s+auto\s+(?:6|vi)|vice\s+city|leonida)\b", re.I),
        "queries": ["gta 6 hidden details easter eggs", "gta 6 secrets gameplay"],
        "tags": ["gta 6", "gta 6 secrets", "gta 6 easter eggs", "grand theft auto vi", "vice city"],
    },
]

_GAME_BY_KEY = {g["key"]: g for g in VICEPRINT_GAMES}

EASTER_EGG_SIGNAL_RE = re.compile(
    r"\b(easter\s*eggs?|secrets?|hidden|myster(?:y|ies)|details?|creepy|scary|disturbing|"
    r"myth(?:busters)?|clue|undiscovered|missed|weird|rare\s+(?:encounter|event|location))\b",
    re.I,
)

_FILLER_CHAPTER_RE = re.compile(
    r"\b(intro(?:duction)?|outro|subscribe|sponsor(?:ed)?|ad\s+read|giveaway|recap|"
    r"credits|end\s+screen|table\s+of\s+contents|patreon|merch|discord|thanks\s+for\s+watching)\b",
    re.I,
)

_LISTICLE_TITLE_RE = re.compile(
    r"\b(?:\d+|top\s+\d+|all|every)\s+(?:insane\s+|creepy\s+|secret\s+|hidden\s+|crazy\s+)?"
    r"(?:easter\s*eggs?|secrets?|hidden\s+details?|details?|things|myths)\b",
    re.I,
)


def detect_game(title: str = "", description: str = "", preferred_key: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """Matches a video title/description to its target open-world/story game profile."""
    if preferred_key and preferred_key in _GAME_BY_KEY:
        return _GAME_BY_KEY[preferred_key]
    for text in (title or "", description or ""):
        matches: List[Tuple[int, Dict[str, Any]]] = []
        for g in VICEPRINT_GAMES:
            m = g["title_re"].search(text)
            if m:
                matches.append((m.start(), g))
        if matches:
            matches.sort(key=lambda pair: pair[0])
            return matches[0][1]
    return None


def _clean_speakable_title(raw_title: str, channel_name: str = "", game_label: str = "") -> str:
    """Strips hashtags, numbering prefixes, bot commands, VOD tags, and dates so titles sound natural."""
    t = str(raw_title or "")
    t = re.sub(r"#\w+", "", t)
    t = re.sub(r"\bon\s+the\s+!\w+(\s+channel)?\b", "", t, flags=re.I)
    t = re.sub(r"!\w+", "", t)
    t = re.sub(r"\[[^\]]*\]|\([^)]*(?:unmuted|vod|drops|progress)[^)]*\)", "", t, flags=re.I)
    t = re.sub(r"\s*\|.*$", "", t)
    t = re.sub(
        r"\b(?:\d{1,2}(?:st|nd|rd|th)?\s+)?(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\s+\d{1,2}(?:st|nd|rd|th)?(?:,?\s*20\d{2})?\b"
        r"|\b\d{1,2}(?:st|nd|rd|th)?\s+(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\s+20\d{2}\b"
        r"|\b20\d{2}[-/]\d{1,2}[-/]\d{1,2}\b",
        "",
        t,
        flags=re.I,
    )
    t = re.sub(r"\b(?:unmuted\s+vod|live\s+vod|full\s+vod)\b", "", t, flags=re.I)
    t = re.sub(r"\ben\s+20\d{2}\b", "", t, flags=re.I)
    t = re.sub(r"^(?:#?\d{1,2}[.):\-–—\s]+)", "", t)
    t = re.sub(r"[\U00010000-\U0010ffff\u2600-\u27bf\ufe0f]", "", t)
    t = re.sub(r"[!?]{2,}", "", t)
    t = re.sub(r"\s*[-–—:|]+\s*$", "", t)
    t = re.sub(r"^\s*[-–—:|]+\s*", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    if channel_name:
        t = re.sub(rf"\bfrom\s+{re.escape(channel_name)}\b", "", t, flags=re.I).strip()
    fallback_game = game_label or "Gaming"
    if len(t) < 6 or t.lower() in {
        "gta 6", "gta vi", "grand theft auto vi", "grand theft auto 6", "gta 6 stream", "gta vi stream",
        "gta 5", "gta v", "grand theft auto v", "grand theft auto 5", "grand theft auto",
        "rdr2", "red dead redemption 2", "cyberpunk 2077", "elden ring", "skyrim",
        "spider-man", "spiderman", "spider-man 2",
    }:
        return f"{fallback_game} Hidden Secret"
    return t


def _clean_spoken_snippet(
    transcript_words: Optional[Sequence[Dict[str, Any]]] = None,
    cue_texts: Optional[Sequence[str]] = None,
    max_words: int = 75,
) -> str:
    """Extracts clean, profanity-free, deduplicated spoken text matching the visual slice."""
    tokens: List[str] = []
    if cue_texts:
        for line in cue_texts:
            tokens.extend(str(line or "").split())
    elif transcript_words:
        tokens = [
            str(w.get("w") or w.get("word") or "").strip()
            for w in transcript_words
            if str(w.get("w") or w.get("word") or "").strip()
        ]
    if len(tokens) < 6:
        return ""
    snippet = re.sub(r"\s+", " ", " ".join(tokens[:max_words])).strip()
    if _PROFANITY_RE.search(snippet):
        return ""
    alpha_tokens = [t for t in tokens[:max_words] if re.search(r"[A-Za-z]{2,}", t)]
    if len(alpha_tokens) < 5:
        return ""
    alpha_chars = sum(1 for ch in snippet if ch.isalpha())
    upper_chars = sum(1 for ch in snippet if ch.isupper())
    if alpha_chars and upper_chars > alpha_chars * 0.65:
        snippet = snippet.lower().capitalize()
    if snippet and snippet[-1] not in ".!?":
        snippet += "."
    return snippet


def build_viceprint_tags(title: str = "", game_key: Optional[str] = None) -> List[str]:
    """Builds 12-14 accurate Shorts SEO tags matching the video's actual game and Easter egg topic."""
    game = detect_game(title, preferred_key=game_key)
    tags: List[str] = []
    if game:
        tags.extend(game["tags"])
    tags.extend([
        "easter eggs",
        "video game easter eggs",
        "hidden secrets",
        "gaming secrets",
        "details you missed",
        "game secrets",
        "gaming",
        "youtube shorts",
        "shorts",
    ])
    low = (title or "").lower()
    if any(k in low for k in ("creepy", "scary", "ghost", "horror", "haunted")):
        tags.insert(2, "creepy easter eggs")
    elif any(k in low for k in ("ufo", "alien", "mystery")):
        tags.insert(2, "gaming mysteries")
    deduped = list(dict.fromkeys(tags))
    return deduped[:14]


def has_grounded_egg_context(
    chapter_title: str = "",
    window_cues: Optional[Sequence[Dict[str, Any]]] = None,
    whisper_words: Optional[Sequence[Dict[str, Any]]] = None,
    source_title: str = "",
) -> bool:
    """True when narration can be grounded strictly in the visual window (never blind guesswork)."""
    clean_ch = _clean_speakable_title(chapter_title) if chapter_title else ""
    if clean_ch and not _FILLER_CHAPTER_RE.search(clean_ch) and len(clean_ch.split()) >= 2:
        if not clean_ch.lower().endswith("hidden secret"):
            return True
    cue_tokens = sum(len(str(c.get("text") or "").split()) for c in (window_cues or []))
    whisper_tokens = len(whisper_words or [])
    if cue_tokens >= 10 or whisper_tokens >= 10:
        return True
    if source_title and EASTER_EGG_SIGNAL_RE.search(source_title) and not _LISTICLE_TITLE_RE.search(source_title):
        return True
    return False


def _rewrite_with_groq(
    game_label: str,
    source_title: str,
    chapter_title: str,
    transcript_excerpt: str,
    max_words: int = 85,
) -> Optional[str]:
    """Optional free Groq LLM rewrite locked strictly to chapter & transcript facts."""
    api_key = (os.environ.get("GROQ_API_KEY") or "").strip()
    if not api_key or (not chapter_title and not transcript_excerpt):
        return None
    prompt = (
        f"Game: {game_label}\n"
        f"Video Title: {source_title}\n"
        f"Chapter / Secret Name: {chapter_title or 'Not provided'}\n"
        f"Exact Transcript Inside Clip: {transcript_excerpt or 'None'}\n\n"
        f"Write a punchy YouTube Shorts voiceover script under {max_words} words explaining ONLY this exact Easter egg "
        f"or hidden detail while matching what is visible in the clip. Start with a curiosity hook, explain the secret "
        f"clearly using only facts above (invent NOTHING), end with one short engagement question. Plain spoken ASCII prose only, no hashtags."
    )
    payload = json.dumps({
        "model": os.environ.get("GROQ_MODEL", "llama-3.1-8b-instant"),
        "messages": [
            {"role": "system", "content": "You write accurate, punchy gaming Easter egg narration grounded strictly in provided context."},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.4,
        "max_tokens": 220,
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "chat-clip-finder/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="ignore"))
        text = ((data.get("choices") or [{}])[0].get("message") or {}).get("content", "")
        cleaned = sanitize_tts_text(text)
        if len(cleaned.split()) >= 18:
            return cleaned
    except Exception:
        pass
    return None


def build_grounded_narration(
    source_title: str,
    channel_name: str = "",
    transcript_words: Optional[Sequence[Dict[str, Any]]] = None,
    n_bursts: int = 1,
    is_muted: bool = False,
    history_records: Optional[Sequence[Dict[str, Any]]] = None,
    chapter_title: str = "",
    window_cues: Optional[Sequence[Dict[str, Any]]] = None,
    game_key: Optional[str] = None,
    max_words: int = 95,
) -> Dict[str, Any]:
    """Builds accurate Easter egg narration and SEO title locked to the clip's chapter and transcript."""
    game = detect_game(f"{source_title} {chapter_title}", preferred_key=game_key)
    game_label = game["label"] if game else "Gaming"
    game_canon = game["key"] if game else "gaming"

    clean_chapter = _clean_speakable_title(chapter_title, channel_name, game_label=game_label) if chapter_title else ""
    if clean_chapter.lower().endswith("hidden secret"):
        clean_chapter = ""
    clean_source = _clean_speakable_title(source_title, channel_name, game_label=game_label)

    # Focus the upload title on the specific Easter egg shown on screen
    display_focus = clean_chapter or clean_source
    upload_title = _clean_viceprint_title(display_focus, game_key=game_canon)
    used_titles = {str(r.get("title") or "").lower() for r in (history_records or []) if isinstance(r, dict)}
    if upload_title.lower() in used_titles and clean_chapter and clean_source and clean_chapter != clean_source:
        upload_title = _clean_viceprint_title(f"{clean_chapter} Secret", game_key=game_canon)

    cue_texts = [str(c.get("text") or "").strip() for c in (window_cues or []) if str(c.get("text") or "").strip()]
    snippet = _clean_spoken_snippet(
        None if is_muted else transcript_words,
        cue_texts=cue_texts or None,
        max_words=max(25, max_words - 24),
    )

    ai_script = _rewrite_with_groq(game_label, clean_source, clean_chapter, snippet, max_words=max_words)
    if ai_script:
        return {
            "title": upload_title,
            "script": ai_script,
            "tags": build_viceprint_tags(upload_title, game_key=game_canon),
            "game": game_canon,
            "game_label": game_label,
            "hashtag": game["hashtag"] if game else "#Gaming",
        }

    if clean_chapter:
        hook = f"Most players completely walk past this {clean_chapter} secret in {game_label}."
    elif snippet:
        hook = f"Look closely at what happens right here inside {game_label}."
    else:
        hook = f"Watch closely for this hidden detail in {game_label}: {clean_source}."

    if snippet:
        body = snippet
    elif clean_chapter:
        body = (
            f"Keep your eyes on the scene as this {clean_chapter} Easter egg triggers right on screen."
        )
    else:
        body = f"Pay close attention to the details unfolding here in {clean_source}."

    outro = "Did you spot this hidden detail on your playthrough?"
    words_list = sanitize_tts_text(f"{hook} {body} {outro}").split()
    if len(words_list) > max_words:
        words_list = words_list[: max(24, max_words)]
        script = " ".join(words_list).rstrip(",;:") + "."
    else:
        script = " ".join(words_list)

    return {
        "title": upload_title,
        "script": sanitize_tts_text(script),
        "tags": build_viceprint_tags(upload_title, game_key=game_canon),
        "game": game_canon,
        "game_label": game_label,
        "hashtag": game["hashtag"] if game else "#Gaming",
    }

VICEPRINT_QUERIES = [
    q for g in VICEPRINT_GAMES for q in g["queries"]
]

VICEPRINT_SEARCH_URLS = [
    "https://www.youtube.com/results?search_query={q}&sp=EgIQAQ%253D%253D",
]

EXCLUDE_TALK_RE = re.compile(
    r"\b(news|leak(s|ed)?|rumor(s|ed)?|trailer|countdown|count\s?down|release\s+(date|time)|"
    r"pre-?order|pc\s+port|specs|requirements|unboxing|collector'?s\s+edition|podcast|"
    r"reaction\s+to\s+(the\s+)?trailer|tier\s?list|review(s|ed)?)\b",
    re.I,
)

TWITCH_EXCLUDE_RE = re.compile(
    r"\b(react(s|ing|ion)?|trailer|just\s+chatting|podcast|sleeping|sleep\s+stream|"
    r"subathon|marry|kai\s+vs|vs\s+speed|waiting\s+room|countdown|irl|tier\s?list|"
    r"ranking\s+movies|watching\s+videos|music\s+review|drama|roleplay|\w+rp|\brp)\b",
    re.I,
)

TWITCH_GAMEPLAY_RE = re.compile(
    r"\b(easter\s*eggs?|secrets?|hidden|mythbusters?|mysteries|secret\s+hunt|lore|details?)\b",
    re.I,
)

# Deprecated fictional topics list kept empty so footage is never paired with fabricated scripts.
VICEPRINT_TOPICS: List[Dict[str, Any]] = []


def is_viceprint_candidate(title: str, game_key: Optional[str] = None) -> bool:
    """True for English Easter-egg / hidden-secret game videos; rejects news/trailers/podcasts."""
    t = title or ""
    if not discover.is_english_candidate(t):
        return False
    if EXCLUDE_TALK_RE.search(t):
        return False
    game = detect_game(t)
    if not game:
        return False
    if game_key and game["key"] != game_key:
        return False
    if not EASTER_EGG_SIGNAL_RE.search(t):
        return False
    return True


def is_viceprint_twitch_candidate(title: str, strict_gameplay: bool = True) -> bool:
    """Filters Twitch VOD backups strictly to multi-game Easter egg / secret exploration streams."""
    t = title or ""
    if not discover.is_english_candidate(t):
        return False
    if TWITCH_EXCLUDE_RE.search(t) or EXCLUDE_TALK_RE.search(t):
        return False
    if not detect_game(t):
        return False
    if strict_gameplay and not EASTER_EGG_SIGNAL_RE.search(t):
        return False
    return True


def _ordered_queries(
    history_records: Optional[Sequence[Dict[str, Any]]] = None,
    extra_query: Optional[str] = None,
) -> List[str]:
    """Rotates game queries so recently uploaded games don't repeat consecutively."""
    recent_titles = " ".join(
        str(r.get("title") or "") for r in (history_records or [])[-3:] if isinstance(r, dict)
    )
    last_game = detect_game(recent_titles)
    games_sorted = list(VICEPRINT_GAMES)
    if last_game:
        games_sorted = [g for g in games_sorted if g["key"] != last_game["key"]] + [last_game]
    rotated_queries = [q for g in games_sorted for q in g["queries"]]
    if extra_query:
        return list(dict.fromkeys([extra_query] + rotated_queries))
    return list(dict.fromkeys(rotated_queries))


def discover_viceprint_candidates(
    count: int = 12,
    seen_ids: Optional[set] = None,
    cookies: Optional[str] = None,
    proxy: Optional[str] = None,
    min_duration: int = 65,
    max_duration: int = 14400,
    min_views: int = 1000,
    extra_query: Optional[str] = None,
    history_records: Optional[Sequence[Dict[str, Any]]] = None,
) -> List[Dict[str, Any]]:
    """Discovers non-repeating Easter egg & hidden-secret videos across curated open-world games."""
    import urllib.parse

    seen = set(seen_ids or ())
    by_id: Dict[str, Dict[str, Any]] = {}
    recent_games = {
        g["key"]
        for r in (history_records or [])[-2:]
        if isinstance(r, dict)
        for g in [detect_game(str(r.get("title") or ""))]
        if g
    }

    for q in _ordered_queries(history_records=history_records, extra_query=extra_query):
        url = VICEPRINT_SEARCH_URLS[0].format(q=urllib.parse.quote_plus(q))
        entries = discover._ytdlp_flat(url, 10, cookies=cookies, proxy=proxy)
        for e in entries:
            c = discover._yt_candidate(e, f"viceprint: {q}")
            if c and c["id"] not in by_id:
                by_id[c["id"]] = c

    # Reserve optional Twitch Easter-egg hunt backups only as last-resort candidates
    tw_cands: List[Dict[str, Any]] = []
    try:
        _, tw_logins = discover.load_followed("streamers.txt")
        for g in VICEPRINT_GAMES[:4]:
            tw_cands.extend(discover.twitch_top(g["twitch_category"], n=10, logins=tw_logins))
    except Exception as e:
        print(f"   (Twitch Viceprint discovery skipped: {e})", flush=True)

    for c in tw_cands:
        if c and c["id"] not in by_id and is_viceprint_twitch_candidate(c.get("title", ""), strict_gameplay=True):
            by_id[c["id"]] = c

    ranked = []
    for c in by_id.values():
        if c["id"] in seen:
            continue
        if not discover.is_english_candidate(c.get("title", ""), c.get("language", "")):
            continue
        dur = float(c.get("duration") or 0)
        if dur and (dur < min_duration or dur > max_duration):
            continue
        if c.get("live_status") in ("is_live", "is_upcoming", "post_live"):
            continue
        if c.get("views_known") and c.get("views", 0) < min_views:
            continue
        is_twitch = c.get("platform") == "twitch"
        if is_twitch:
            if not is_viceprint_twitch_candidate(c.get("title", ""), strict_gameplay=True):
                continue
        elif not is_viceprint_candidate(c.get("title", "")):
            continue

        game = detect_game(c.get("title", "")) or {"key": "gaming", "label": "Gaming"}
        c["game"] = game["key"]
        c["game_label"] = game["label"]

        egg_bonus = 2.5 if re.search(r"\b(easter\s*eggs?|hidden\s+secrets?|secrets?)\b", c["title"], re.I) else 1.3
        diversity_bonus = 0.65 if game["key"] in recent_games else 1.5
        no_cam_bonus = 1.4 if re.search(r"\b(no\s*cam|no\s*facecam|no\s*commentary)\b", c["title"], re.I) else 1.0
        platform_weight = 0.25 if is_twitch else 1.0
        c["score"] = max(c.get("views", 1000), 1000) * egg_bonus * diversity_bonus * no_cam_bonus * platform_weight
        ranked.append(c)

    ranked.sort(key=lambda x: -x["score"])
    tw_ranked = [c for c in ranked if c.get("platform") == "twitch"]
    yt_ranked = [c for c in ranked if c.get("platform") != "twitch"]
    if tw_ranked and yt_ranked:
        reserve_tw = min(4, len(tw_ranked), max(1, count // 4))
        return yt_ranked[: count - reserve_tw] + tw_ranked[:reserve_tw]
    return ranked[:count]


def pick_best_egg_window(
    info: Dict[str, Any],
    cues: Optional[Sequence[Dict[str, Any]]] = None,
    target_len: float = 50.0,
    min_len: float = 26.0,
) -> Dict[str, Any]:
    """Selects ONE cohesive Easter-egg window using chapters first, then VTT cues, then heatmap."""
    dur = float(info.get("duration") or 0.0)
    chapters = list(info.get("chapters") or [])
    cue_list = list(cues or [])

    def _window_cues(s: float, e: float) -> Tuple[List[Dict[str, Any]], str]:
        inside = [c for c in cue_list if float(c.get("end", 0)) > s + 0.4 and float(c.get("start", 0)) < e - 0.4]
        summary = " ".join(str(c.get("text") or "").strip() for c in inside).strip()
        return inside, re.sub(r"\s+", " ", summary)

    # 1. Chapter-locked selection (strongest visual-to-narration match)
    scored_chapters: List[Tuple[float, float, float, str]] = []
    for idx, ch in enumerate(chapters):
        ch_start = float(ch.get("start_time") or 0.0)
        ch_end = float(ch.get("end_time") or 0.0)
        ch_title = str(ch.get("title") or "").strip()
        span = ch_end - ch_start
        if span < min_len or not ch_title or _FILLER_CHAPTER_RE.search(ch_title):
            continue
        trim_head = 1.5 if (span >= min_len + 2.5 and idx > 0) else 0.0
        s = ch_start + trim_head
        if ch_end - s > target_len + 4.0:
            # Anchor near an explicit reveal cue inside the chapter if VTT exists
            inner_cues = [c for c in cue_list if s <= float(c.get("start", 0)) <= ch_end - min_len]
            reveal_cue = next(
                (c for c in inner_cues if EASTER_EGG_SIGNAL_RE.search(str(c.get("text") or ""))),
                None,
            )
            if reveal_cue:
                s = float(reveal_cue["start"])
            e = min(ch_end - 0.3, s + target_len)
        else:
            e = min(ch_end - 0.3, s + target_len)
        if e - s < min_len:
            continue

        score = 0.0
        if EASTER_EGG_SIGNAL_RE.search(ch_title):
            score += 5.0
        if ch_start >= 10.0:
            score += 2.0
        if 26.0 <= span <= 85.0:
            score += 2.0
        n_inner_cues = sum(1 for c in cue_list if float(c.get("end", 0)) > s and float(c.get("start", 0)) < e)
        if n_inner_cues >= 6:
            score += 3.0
        elif n_inner_cues >= 3:
            score += 1.5
        scored_chapters.append((score, round(s, 2), round(e, 2), ch_title))

    if scored_chapters:
        scored_chapters.sort(key=lambda x: (-x[0], x[1]))
        _, s, e, ch_title = scored_chapters[0]
        wc, summary = _window_cues(s, e)
        return {
            "start_s": s, "end_s": e, "chapter_title": ch_title,
            "window_cues": wc, "spoken_summary": summary, "source": "chapter",
        }

    # 2. VTT transcript cue discovery (for unchaptered videos)
    if cue_list:
        min_start = min(25.0, max(0.0, dur * 0.08)) if dur > 90.0 else 0.0
        max_end = max(min_start + target_len, dur - 18.0) if dur > 90.0 else (dur or 9999.0)
        best_cue_score = -1.0
        best_range: Optional[Tuple[float, float]] = None
        for cue in cue_list:
            t0 = float(cue.get("start") or 0.0)
            if t0 < min_start or (dur and t0 + min_len > max_end):
                continue
            t1 = min(dur or (t0 + target_len), t0 + target_len)
            if dur and t1 - t0 < min_len:
                continue
            wc, txt = _window_cues(t0, t1)
            egg_hits = len(EASTER_EGG_SIGNAL_RE.findall(txt))
            if egg_hits == 0 and len(wc) < 6:
                continue
            score = egg_hits * 4.0 + min(len(txt.split()), 130) * 0.1
            if score > best_cue_score:
                best_cue_score = score
                best_range = (round(t0, 2), round(t1, 2))
        if best_range:
            wc, summary = _window_cues(*best_range)
            return {
                "start_s": best_range[0], "end_s": best_range[1], "chapter_title": "",
                "window_cues": wc, "spoken_summary": summary, "source": "transcript",
            }

    # 3. YouTube Most Replayed heatmap peak (avoiding intro/outro)
    heatmap = list(info.get("heatmap") or [])
    if heatmap and dur > min_len:
        best_hm = max(
            (
                h for h in heatmap
                if float(h.get("start_time") or 0) >= 12.0
                and float(h.get("start_time") or 0) <= max(12.0, dur - min_len - 10.0)
            ),
            key=lambda h: float(h.get("value") or 0.0),
            default=None,
        )
        if best_hm:
            s = round(max(12.0, min(dur - min_len, float(best_hm.get("start_time") or 12.0))), 2)
            e = round(min(dur, s + target_len), 2)
            wc, summary = _window_cues(s, e)
            return {
                "start_s": s, "end_s": e, "chapter_title": "",
                "window_cues": wc, "spoken_summary": summary, "source": "heatmap",
            }

    # 4. Safe mid-video fallback
    s, e = pick_best_segment("", dur, Path("."), target_len=target_len)
    wc, summary = _window_cues(s, e)
    return {
        "start_s": s, "end_s": e, "chapter_title": "",
        "window_cues": wc, "spoken_summary": summary, "source": "segment",
    }


def plan_easter_egg_window(
    video_url: str,
    duration: float,
    work_dir: Path,
    title: str = "",
    target_len: float = 50.0,
    cookies: Optional[str] = None,
    proxy: Optional[str] = None,
) -> Dict[str, Any]:
    """Fetches YouTube chapters + VTT subtitles + heatmap to lock visuals to one Easter egg."""
    info = sources.video_info(video_url, cookies=cookies, proxy=proxy)
    if not info.get("duration") and duration:
        info["duration"] = float(duration)
    cues = sources.fetch_subtitles(video_url, work_dir, cookies=cookies, proxy=proxy)
    plan = pick_best_egg_window(info, cues, target_len=target_len)
    plan["video_info"] = info
    return plan


def pick_topic(history_records: Optional[List[Dict[str, Any]]] = None, preferred_id: Optional[str] = None) -> Dict[str, Any]:
    """Legacy hook converted to real query passthrough so fabricated scripts are never used."""
    q = (preferred_id or "gta 5 easter eggs and secrets").replace("_", " ").strip()
    return {"id": q, "search_query": q, "title": q, "script": "", "tags": build_viceprint_tags(q)}


def align_script_words(script: str, whisper_words: List[Dict[str, Any]], total_dur: float) -> List[Dict[str, Any]]:
    """Maps studio-accurate Whisper word timings back onto exact script typography (preserving GTA 6, numbers)."""
    raw_tokens = [w for w in script.split() if re.sub(r"[^\w']", "", w)]
    if not raw_tokens or not whisper_words or len(whisper_words) < max(6, len(raw_tokens) // 2):
        return []

    norm_s = [re.sub(r"[^\w]", "", w).lower() for w in raw_tokens]
    norm_w = [re.sub(r"[^\w]", "", w.get("w", "")).lower() for w in whisper_words]

    sm = difflib.SequenceMatcher(None, norm_s, norm_w, autojunk=False)
    mapped: List[Optional[Tuple[float, float]]] = [None] * len(raw_tokens)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                mapped[i1 + k] = (float(whisper_words[j1 + k]["s"]), float(whisper_words[j1 + k]["e"]))
        elif tag == "replace" and (i2 - i1) > 0 and (j2 - j1) > 0:
            span_s = float(whisper_words[j1]["s"])
            span_e = float(whisper_words[j2 - 1]["e"])
            step = max(0.08, (span_e - span_s) / (i2 - i1))
            for k in range(i2 - i1):
                mapped[i1 + k] = (span_s + k * step, span_s + (k + 1) * step)

    # Interpolate any unmatched words smoothly between matched anchors
    anchors = [idx for idx, val in enumerate(mapped) if val is not None]
    if len(anchors) < max(5, len(raw_tokens) // 3):
        return []

    for i, val in enumerate(mapped):
        if val is not None:
            continue
        prev_idx = max((a for a in anchors if a < i), default=None)
        next_idx = min((a for a in anchors if a > i), default=None)
        if prev_idx is not None and next_idx is not None:
            t0 = mapped[prev_idx][1]
            t1 = mapped[next_idx][0]
            frac0 = (i - prev_idx) / (next_idx - prev_idx + 1)
            frac1 = (i - prev_idx + 1) / (next_idx - prev_idx + 1)
            mapped[i] = (t0 + frac0 * max(0.08, t1 - t0), t0 + frac1 * max(0.08, t1 - t0))
        elif next_idx is not None:
            t1 = mapped[next_idx][0]
            step = t1 / max(1, next_idx)
            mapped[i] = (i * step, (i + 1) * step)
        elif prev_idx is not None:
            t0 = mapped[prev_idx][1]
            tail = max(0.15, total_dur - t0) / max(1, len(raw_tokens) - prev_idx)
            k = i - prev_idx - 1
            mapped[i] = (t0 + k * tail, t0 + (k + 1) * tail)

    out = []
    for tok, span in zip(raw_tokens, mapped):
        w_clean = re.sub(r"[^\w'%!?.]", "", tok).upper()
        if w_clean and span:
            s_t = max(0.0, round(span[0], 2))
            e_t = max(s_t + 0.08, round(span[1], 2))
            out.append({"w": w_clean, "s": s_t, "e": e_t})
    return out


async def _synthesize_edge_tts(
    script: str,
    out_mp3: Path,
    voice: str = DEFAULT_VOICE,
    rate: str = DEFAULT_RATE,
    pitch: str = DEFAULT_PITCH,
) -> Tuple[List[Dict[str, Any]], float]:
    """Generates crisp expressive voiceover audio via edge-tts and derives tight word timestamps."""
    import edge_tts

    speak_text = sanitize_tts_text(script)
    try:
        comm = edge_tts.Communicate(speak_text, voice=voice, rate=rate, pitch=pitch, boundary="WordBoundary")
    except TypeError:
        comm = edge_tts.Communicate(speak_text, voice=voice, rate=rate, pitch=pitch)

    word_events = []
    sentences = []
    audio_bytes = bytearray()

    async for chunk in comm.stream():
        chunk_type = chunk.get("type")
        if chunk_type == "audio":
            audio_bytes.extend(chunk.get("data", b""))
        elif chunk_type == "WordBoundary":
            word_events.append({
                "offset": chunk["offset"],
                "duration": chunk["duration"],
                "text": chunk["text"],
            })
        elif chunk_type == "SentenceBoundary":
            sentences.append({
                "offset": chunk["offset"],
                "duration": chunk["duration"],
                "text": chunk["text"],
            })

    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    out_mp3.write_bytes(audio_bytes)

    dur = 52.0
    try:
        _, _, dur = render.probe(out_mp3)
    except Exception:
        pass

    words: List[Dict[str, Any]] = []
    if word_events:
        for we in word_events:
            w_clean = re.sub(r"[^\w'%]", "", we.get("text", "")).upper()
            if w_clean:
                s_t = round(we["offset"] / 1e7, 2)
                e_t = round((we["offset"] + max(we["duration"], 800000)) / 1e7, 2)
                words.append({"w": w_clean, "s": s_t, "e": e_t})
    else:
        for s in sentences:
            s_start = s["offset"] / 1e7
            s_dur = max(0.2, (s["duration"] / 1e7) * 0.92)
            raw_words = s["text"].split()
            if not raw_words:
                continue
            total_len = sum(len(w) for w in raw_words) or 1
            cur_t = s_start
            for w in raw_words:
                w_span = (len(w) / total_len) * s_dur
                w_clean = re.sub(r"[^\w'%]", "", w)
                if w_clean:
                    words.append({
                        "w": w_clean.upper(),
                        "s": round(cur_t, 2),
                        "e": round(cur_t + w_span, 2),
                    })
                cur_t += w_span

    if dur <= 0 and words:
        dur = words[-1]["e"] + 0.4

    # Try exact Whisper audio-waveform alignment mapped onto clean script tokens
    try:
        w_words = captions.transcribe(out_mp3, model_size="small")
        aligned = align_script_words(script, w_words, dur)
        if aligned:
            words = aligned
    except Exception:
        pass

    return words, dur


def synthesize_narration(
    script: str,
    out_mp3: Path,
    voice: str = DEFAULT_VOICE,
    rate: str = DEFAULT_RATE,
    pitch: str = DEFAULT_PITCH,
    retries: int = 3,
) -> Tuple[List[Dict[str, Any]], float]:
    """Sync wrapper for edge-tts synthesis with retry on transient WebSocket disconnects."""
    import time
    last_exc: Optional[Exception] = None
    for attempt in range(1, max(1, retries) + 1):
        try:
            return asyncio.run(_synthesize_edge_tts(script, out_mp3, voice=voice, rate=rate, pitch=pitch))
        except Exception as exc:
            last_exc = exc
            if attempt < retries:
                time.sleep(attempt * 1.5)
    assert last_exc is not None
    raise last_exc


def pick_best_segment(video_url: str, duration: float, work_dir: Path, target_len: float = 54.0,
                      cookies: Optional[str] = None, proxy: Optional[str] = None) -> Tuple[float, float]:
    """Picks an in-action segment skipping stream intros and trail-offs."""
    dur = float(duration or 0)
    if dur <= 0:
        return 20.0, 20.0 + target_len
    if dur > 1800.0:
        skip_start = round(dur * 0.30, 2)
    elif dur > 600.0:
        skip_start = round(dur * 0.25, 2)
    elif dur > 120.0:
        skip_start = 20.0
    elif dur > 80.0:
        skip_start = 10.0
    else:
        skip_start = 0.0
    start = min(skip_start, max(0.0, dur - target_len))
    return round(start, 2), round(min(dur, start + target_len), 2)


def pick_best_segments(
    duration: float, n_segments: int = 4, seg_len: float = 16.0
) -> List[Tuple[float, float]]:
    """Returns spread-out timestamps across long VODs/videos (skipping Twitch intros/react segments)."""
    dur = float(duration or 0)
    if dur <= 0:
        return [(20.0, 20.0 + seg_len)]
    if dur < 140.0:
        skip = 10.0 if dur > 80.0 else 0.0
        s = min(skip, max(0.0, dur - 54.0))
        return [(round(s, 2), round(min(dur, s + 54.0), 2))]

    # Sample well past streamer intro (~22% to ~86% across VOD)
    ratios = [0.28, 0.45, 0.62, 0.78, 0.36, 0.54, 0.70, 0.85, 0.23, 0.40, 0.58, 0.74]
    windows: List[Tuple[float, float]] = []
    for r in ratios:
        s = round(max(12.0, min(dur - seg_len - 5.0, dur * r)), 2)
        e = round(min(dur, s + seg_len), 2)
        if e - s >= 6.0 and all(abs(s - ws) >= seg_len for ws, _ in windows):
            windows.append((s, e))
        if len(windows) >= max(n_segments + 4, 8):
            break
    return windows or [pick_best_segment("", dur, Path("."))]


def pick_twitch_peak_segments(
    video_url: str,
    duration: float,
    work_dir: Path,
    tdl: str = "TwitchDownloaderCLI",
    n_segments: int = 4,
    seg_len: float = 16.0,
) -> List[Tuple[float, float]]:
    """Picks Twitch VOD windows anchored on real chat-activity spikes, topped up with even spread."""
    try:
        from . import chat as chatmod, sources
        chat_file = sources.fetch_chat(video_url, work_dir, tdl=tdl, timeout=45)
        if chat_file and Path(chat_file).is_file():
            msgs, chat_dur = chatmod.load_chat(chat_file)
            dur = float(duration or chat_dur or 0)
            if msgs and dur > 140.0:
                bucket = 10
                nb = int(dur // bucket) + 1
                counts = [0] * nb
                for m in msgs:
                    idx = int(float(m.get("t", 0)) // bucket)
                    if 0 <= idx < nb:
                        counts[idx] += 1
                skip_s = int(max(60, min(dur * 0.10, 300)) // bucket)
                end_s = max(skip_s + 1, nb - int(60 // bucket))
                ranked_idx = sorted(range(skip_s, end_s), key=lambda i: counts[i], reverse=True)
                peaks: List[Tuple[float, float]] = []
                want = max(n_segments + 4, 8)
                for idx in ranked_idx:
                    if counts[idx] < 3:
                        break
                    t_center = idx * bucket + 5.0
                    s = round(max(60.0, min(dur - seg_len - 5.0, t_center - seg_len * 0.65)), 2)
                    e = round(min(dur, s + seg_len), 2)
                    if e - s >= 6.0 and all(abs(s - ws) >= 90.0 for ws, _ in peaks):
                        peaks.append((s, e))
                    if len(peaks) >= want:
                        break
                if len(peaks) >= 2:
                    for s, e in pick_best_segments(dur, n_segments=want, seg_len=seg_len):
                        if len(peaks) >= want:
                            break
                        if all(abs(s - ws) >= seg_len for ws, _ in peaks):
                            peaks.append((s, e))
                    peaks.sort(key=lambda w: w[0])
                    return peaks
    except Exception:
        pass
    return pick_best_segments(duration, n_segments=n_segments, seg_len=seg_len)


def detect_active_box(
    video_path: Path, src_w: Optional[int] = None, src_h: Optional[int] = None
) -> Tuple[int, int, int, int]:
    """Uses ffmpeg cropdetect on 3 sample points to detect and strip black letterbox/pillarbox bars."""
    video_path = Path(video_path)
    if src_w is None or src_h is None:
        src_w, src_h, dur = render.probe(video_path)
    else:
        _, _, dur = render.probe(video_path)

    crops: List[Tuple[int, int, int, int]] = []
    sample_times = [max(0.2, min(dur * 0.25, dur - 0.5)), max(0.5, min(dur * 0.55, dur - 0.5))] if dur > 2.0 else [0.0]
    for st in sample_times:
        cmd = [
            "ffmpeg", "-hide_banner", "-ss", f"{st:.2f}", "-i", str(video_path),
            "-vframes", "8", "-vf", "cropdetect=24:2:0", "-f", "null", "-",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        for m in re.finditer(r"crop=(\d+):(\d+):(\d+):(\d+)", res.stderr or ""):
            cw, ch, cx, cy = (int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)))
            if cw >= 200 and ch >= 200 and cw <= src_w and ch <= src_h:
                crops.append((cw, ch, cx, cy))

    if not crops:
        return 0, 0, int(src_w) // 2 * 2, int(src_h) // 2 * 2

    cw = int(statistics.median(c[0] for c in crops)) // 2 * 2
    ch = int(statistics.median(c[1] for c in crops)) // 2 * 2
    cx = max(0, int(statistics.median(c[2] for c in crops)) // 2 * 2)
    cy = max(0, int(statistics.median(c[3] for c in crops)) // 2 * 2)

    cw = min(cw, src_w - cx) // 2 * 2
    ch = min(ch, src_h - cy) // 2 * 2

    # Snap near-full dims back to exact frame size to avoid micro 2-4px trims
    if cw >= src_w * 0.96 and cx <= src_w * 0.03:
        cx, cw = 0, int(src_w) // 2 * 2
    if ch >= src_h * 0.96 and cy <= src_h * 0.03:
        cy, ch = 0, int(src_h) // 2 * 2
    return cx, cy, max(2, cw), max(2, ch)


def _opens_on_black(video_path: Path, seconds: float = 0.5, threshold: float = 20.0):
    """(is_black, peak_luma) for the first `seconds` of the clip. Needs opencv."""
    try:
        import cv2
    except ImportError:
        return False, None
    cap = cv2.VideoCapture(str(video_path))
    try:
        fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
        means: List[float] = []
        for _ in range(max(1, int(round(fps * seconds)))):
            ok, frame = cap.read()
            if not ok:
                break
            means.append(float(frame.mean()))
    finally:
        cap.release()
    if not means:
        return False, None
    peak = max(means)
    return peak < threshold, peak


def _detect_corner_overlay_in_square(
    video_path: Path, active_box: Tuple[int, int, int, int]
) -> Tuple[bool, str]:
    """Detects persistent PiP / empty webcam corner boxes in 16:9 that overlap the 1:1 square."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        return False, ""
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        return False, ""
    frames_full = []
    try:
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
        if total < 8:
            return False, ""
        ax, ay, aw, ah = active_box
        for k in range(10):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(total * (k + 0.5) / 10))
            ok, frame = cap.read()
            if ok and frame is not None:
                act = frame[ay:ay + ah, ax:ax + aw]
                if act.size > 0:
                    gray = cv2.cvtColor(
                        cv2.resize(act, (96, 54), interpolation=cv2.INTER_AREA),
                        cv2.COLOR_BGR2GRAY,
                    )
                    frames_full.append(gray.astype(np.int16))
    finally:
        cap.release()
    if len(frames_full) < 8:
        return False, ""
    changes = sum(1 for a, b in zip(frames_full, frames_full[1:]) if float(np.abs(a - b).mean()) > 1.5)
    if changes < 2:
        return False, ""

    stack = np.stack(frames_full, axis=0)
    dx = np.abs(stack[:, 1:-1, 2:] - stack[:, 1:-1, :-2])   # 52x94
    dy = np.abs(stack[:, 2:, 1:-1] - stack[:, :-2, 1:-1])   # 52x94
    need = int(0.75 * len(frames_full))
    px = (dx > 18).sum(axis=0) >= need
    py = (dy > 18).sum(axis=0) >= need
    H, W = px.shape  # 52 x 94

    # Map centered 1:1 square onto the 94-wide grid
    fw = min(aw, ah)
    sq_left_frac = max(0.0, ((aw - fw) / 2.0) / max(1, aw))
    sq_right_frac = min(1.0, ((aw + fw) / 2.0) / max(1, aw))
    sq_c0 = int(round(sq_left_frac * W))
    sq_c1 = int(round(sq_right_frac * W))

    # Corner bands in full 16:9 frame (outer 36% width x outer 48% height)
    cw_band = int(round(W * 0.36))
    ch_band = int(round(H * 0.48))

    corners = [
        ("top-left", 0, ch_band, 0, cw_band, True),
        ("top-right", 0, ch_band, W - cw_band, W, False),
        ("bottom-left", H - ch_band, H, 0, cw_band, True),
        ("bottom-right", H - ch_band, H, W - cw_band, W, False),
    ]
    for name, r0, r1, c0, c1, is_left in corners:
        sq_slice_c0 = max(c0, sq_c0)
        sq_slice_c1 = min(c1, sq_c1)
        if sq_slice_c1 <= sq_slice_c0:
            continue
        outer_c0, outer_c1 = (2, sq_c0) if is_left else (sq_c1, W - 2)
        if outer_c1 <= outer_c0:
            continue
        # Require a continuous vertical overlay border inside the 1:1 crop AND a matching
        # horizontal edge extending continuously from that inner column across the outer 16:9 wing.
        col_fracs = px[r0:r1, sq_slice_c0:sq_slice_c1].mean(axis=0)
        best_c_rel = int(np.argmax(col_fracs))
        best_col_val = float(col_fracs[best_c_rel])
        if best_col_val < 0.35:
            continue
        c_edge = sq_slice_c0 + best_c_rel
        outer_row_fracs = py[r0:r1, outer_c0:outer_c1].mean(axis=1)
        b0, b1 = (sq_slice_c0, c_edge + 1) if is_left else (c_edge, sq_slice_c1)
        bridge_row_fracs = py[r0:r1, b0:b1].mean(axis=1)
        if float(np.minimum(outer_row_fracs, bridge_row_fracs).max()) >= 0.45:
            return True, f"persistent corner webcam/overlay box overlapping 1:1 crop ({name})"
    return False, ""


def _check_motion_quality(video_path: Path, active_box: Tuple[int, int, int, int]) -> Tuple[bool, str]:
    """Rejects frozen bursts and pause/map menu screens where the top bar stays fixed over moving UI."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        return True, ""
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        return True, ""
    samples_sm = []
    samples_hi = []
    try:
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
        if total < 6:
            return True, ""
        ax, ay, aw, ah = active_box
        fw = min(aw, ah)
        sq_x = max(0, ax + max(0, (aw - fw) // 2))
        sq_y = max(0, ay + max(0, (ah - fw) // 2))
        for k in range(8):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(total * (k + 0.5) / 8))
            ok, frame = cap.read()
            if ok and frame is not None:
                crop = frame[sq_y:sq_y + fw, sq_x:sq_x + fw]
                if crop.size > 0:
                    hi = cv2.cvtColor(
                        cv2.resize(crop, (180, 180), interpolation=cv2.INTER_AREA),
                        cv2.COLOR_BGR2GRAY,
                    ).astype(np.float32)
                    sm = cv2.resize(hi, (32, 32), interpolation=cv2.INTER_AREA)
                    samples_hi.append(hi)
                    samples_sm.append(sm)
    finally:
        cap.release()
    if len(samples_sm) < 4:
        return True, ""
    diffs = sorted(float(np.abs(a - b).mean()) for a, b in zip(samples_sm, samples_sm[1:]))
    mean_motion = sum(diffs) / len(diffs)
    median_motion = diffs[len(diffs) // 2]
    if mean_motion < 1.5:
        return False, f"static/frozen gameplay scene (motion {mean_motion:.2f})"
    if median_motion < 1.35:
        return False, f"loading/paused screen transition detected (median motion {median_motion:.2f})"

    # Detect pause/map menu UIs: opaque dark horizontal ribbon fixed across the top while map/cursor pans below
    stack = np.stack(samples_hi, axis=0)
    top_strip = stack[:, 0:10, :]
    top_diffs = [float(np.abs(a - b).mean()) for a, b in zip(top_strip, top_strip[1:])]
    mean_top_diff = sum(top_diffs) / max(1, len(top_diffs))
    med_top = np.median(top_strip, axis=0)
    row_med = np.median(med_top, axis=1)
    row_iqr = np.percentile(med_top, 80, axis=1) - np.percentile(med_top, 20, axis=1)
    dark_flat_rows = int(((row_med >= 18) & (row_med <= 72) & (row_iqr <= 6.5)).sum())
    if dark_flat_rows >= 4 and mean_top_diff <= 3.0:
        return False, f"pause/map menu screen detected (top_diff {mean_top_diff:.2f}, bar_rows={dark_flat_rows})"

    # Reject cursor-driven menus (Save/Load, Settings, Shop) where >75% of pixels stay frozen despite cursor motion
    static_shares = sorted(
        float((np.abs(a[25:165, :] - b[25:165, :]) <= 3.0).mean())
        for a, b in zip(samples_hi, samples_hi[1:])
    )
    if static_shares[len(static_shares) // 2] >= 0.75:
        return False, f"static UI/menu backdrop detected ({static_shares[len(static_shares) // 2]*100:.0f}% frozen pixels)"

    # Reject flat 2D UI menus (e.g. Save/Load lists with dynamic preview boxes): low 3D micro-texture + smooth UI rows
    tex_scores = []
    flat_row_scores = []
    for s in samples_hi:
        gx = np.abs(s[:, 1:] - s[:, :-1])
        tex_scores.append(float(((gx >= 3.0) & (gx <= 15.0)).mean()))
        r_iqr = np.percentile(s, 80, axis=1) - np.percentile(s, 20, axis=1)
        flat_row_scores.append(float((r_iqr <= 14.0).mean()))
    med_tex = sorted(tex_scores)[len(tex_scores) // 2]
    med_flat_r = sorted(flat_row_scores)[len(flat_row_scores) // 2]
    if med_tex < 0.145 and med_flat_r >= 0.38:
        return False, f"flat UI/menu screen detected (texture {med_tex:.3f}, flat_rows {med_flat_r:.2f})"

    # Detect blurred pause/photo-mode overlays (real 3D gameplay ~200-3000 Laplacian variance vs <10 in blur menus)
    blur_laps = sorted(float(cv2.Laplacian(s[50:155, 30:170], cv2.CV_32F).var()) for s in samples_hi)
    median_lap = blur_laps[len(blur_laps) // 2]
    if median_lap < 25.0:
        return False, f"blurred pause/photo-mode menu screen detected (sharpness {median_lap:.1f})"
    return True, ""


def validate_gameplay_segment(
    video_path: Path, allow_facecam: bool = False
) -> Tuple[bool, str, Optional[Tuple[int, int, int, int]]]:
    """Rejects trailers (ultrawide letterbox), black openings, static frames, and streamer webcams."""
    video_path = Path(video_path)
    src_w, src_h, dur = render.probe(video_path)
    if dur < 3.5:
        return False, f"duration {dur:.1f}s too short", None
    if src_h < 360 or src_w < 480:
        return False, f"resolution {src_w}x{src_h} < 360p", None

    ax, ay, aw, ah = detect_active_box(video_path, src_w, src_h)
    if aw < 360 or ah < 360:
        return False, f"active frame {aw}x{ah} too small (heavy letterboxing)", None

    # Reject cinema/movie trailers (e.g. 2.39:1 bars eating top/bottom > 22% inside 16:9)
    if ah < src_h * 0.78 and (aw / max(1, ah)) >= 2.02:
        return False, f"ultrawide cinema letterbox detected ({aw}x{ah} in {src_w}x{src_h})", None

    # Reject streamer webcams inside the centered 1:1 crop window unless allowed
    cam = facecam.detect(video_path, tight=True, min_hit_ratio=0.35)
    if cam:
        cx, cy, cw, ch = cam
        cam_mid_x = (cx + cw / 2.0) / max(1, src_w)
        centered = 0.24 <= cam_mid_x <= 0.76 or cw > 0.45 * src_w or ch > 0.55 * src_h
        if centered:
            return False, f"centered/dominant facecam reaction detected at x={cx}..{cx+cw}", None
        fw = min(aw, ah)
        sq_x = ax + max(0, (aw - fw) // 2)
        sq_y = ay + max(0, (ah - fw) // 2)
        overlaps_square = (cx < sq_x + fw) and (cx + cw > sq_x) and (cy < sq_y + fw) and (cy + ch > sq_y)
        if overlaps_square and not allow_facecam:
            return False, f"streamer webcam overlaps 1:1 crop at x={cx}..{cx+cw} (viceprint needs clean gameplay)", None

    if not allow_facecam:
        has_overlay, overlay_reason = _detect_corner_overlay_in_square(video_path, (ax, ay, aw, ah))
        if has_overlay:
            return False, overlay_reason, None

    black, peak = _opens_on_black(video_path)
    if black:
        return False, f"opens on a black frame (peak luma {peak:.0f})", None

    dark, dark_reason = _clip_dark_or_blank(video_path, (ax, ay, aw, ah))
    if dark:
        return False, dark_reason, None

    has_motion, motion_reason = _check_motion_quality(video_path, (ax, ay, aw, ah))
    if not has_motion:
        return False, motion_reason, None

    return True, "ok", (ax, ay, aw, ah)


def _clip_dark_or_blank(video_path: Path, active_box: Tuple[int, int, int, int]) -> Tuple[bool, str]:
    """Samples frames across the full clip to reject mid-clip blackouts and dark death screens."""
    try:
        import cv2
    except ImportError:
        return False, ""
    cap = cv2.VideoCapture(str(video_path))
    means: List[float] = []
    try:
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
        if total < 8:
            return False, ""
        ax, ay, aw, ah = active_box
        fw = min(aw, ah)
        sq_x = max(0, ax + max(0, (aw - fw) // 2))
        sq_y = max(0, ay + max(0, (ah - fw) // 2))
        for k in range(8):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(total * (k + 0.5) / 8))
            ok, frame = cap.read()
            if ok and frame is not None:
                crop = frame[sq_y:sq_y + fw, sq_x:sq_x + fw]
                if crop.size > 0:
                    means.append(float(crop.mean()))
    finally:
        cap.release()
    if len(means) < 4:
        return False, ""
    dark_count = sum(1 for m in means if m < 18.0)
    median_luma = sorted(means)[len(means) // 2]
    if dark_count > 2:
        return True, f"blackout/fade screen across clip ({dark_count}/{len(means)} dark frames)"
    if median_luma < 26.0:
        return True, f"scene too dark (median luma {median_luma:.0f})"
    return False, ""


def _has_audio_stream(video_path: Path) -> bool:
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_type",
         "-of", "default=nw=1", str(video_path)],
        capture_output=True, text=True,
    )
    return "codec_type=audio" in (res.stdout or "")


def build_viceprint_jumpcuts(
    src_videos: Union[Path, Sequence[Path]],
    target_duration: float,
    out_path: Path,
    cut_sec: float = 3.2,
    keep_audio: bool = False,
) -> Path:
    """Slices gameplay into dynamic multi-scene jump-cuts (~3.2s rhythm) normalized to border-free 1920x1080."""
    paths = [Path(src_videos)] if isinstance(src_videos, (str, Path)) else [Path(p) for p in src_videos]
    if not paths:
        raise RuntimeError("No gameplay clips provided to build_viceprint_jumpcuts")

    from . import audio as audio_mod

    infos = []
    for p in paths:
        w, h, dur = render.probe(p)
        if dur <= 0.5:
            continue
        ax, ay, aw, ah = detect_active_box(p, w, h)
        raw_has_aud = _has_audio_stream(p)
        has_aud = keep_audio and raw_has_aud
        peak_offset = None
        if raw_has_aud and dur > cut_sec + 1.0:
            try:
                pk, _ = audio_mod.find_audio_peak(p, target_offset=dur * 0.5, window_radius=dur * 0.45)
                peak_offset = max(0.0, min(dur - cut_sec, pk - cut_sec * 0.35))
            except Exception:
                peak_offset = None
        infos.append({"path": p, "dur": dur, "box": (ax, ay, aw, ah), "has_aud": has_aud, "peak_start": peak_offset})

    if not infos:
        raise RuntimeError("Invalid gameplay duration across source clips")

    all_have_aud = keep_audio and all(x["has_aud"] for x in infos)
    if len(infos) == 1 and cut_sec <= 0:
        n_cuts = 1
        effective_cut = min(target_duration, infos[0]["dur"])
    else:
        n_cuts = max(1, int(round(target_duration / max(0.5, cut_sec))))
        effective_cut = cut_sec

    ffmpeg_inputs: List[str] = []
    filter_parts: List[str] = []
    v_labels: List[str] = []
    a_labels: List[str] = []

    for idx, info in enumerate(infos):
        ffmpeg_inputs += ["-i", str(info["path"])]

    pos = 0.0
    per_src_idx = [0] * len(infos)
    # Round-robin across multi-bursts; keep continuous chronological showcase when single clip + cut_sec<=0
    for c_i in range(n_cuts):
        src_idx = c_i % len(infos)
        info = infos[src_idx]
        s_dur = info["dur"]
        local_turn = per_src_idx[src_idx]
        per_src_idx[src_idx] += 1

        if len(infos) == 1 and cut_sec <= 0:
            start = 0.0
        elif len(infos) == 1:
            # Spread cuts across single clip without trimming away short bursts prematurely
            edge = 0.5 if s_dur <= 24.0 else 2.0
            tail = 0.5 if s_dur <= 24.0 else 4.0
            usable = max(0.5, s_dur - effective_cut - edge - tail)
            start = round(min(s_dur - 1.0, edge + (c_i * max(effective_cut, usable / max(1, n_cuts))) % usable), 2)
        elif local_turn == 0 and info.get("peak_start") is not None:
            start = round(float(info["peak_start"]), 2)
        else:
            stride = max(effective_cut + 0.3, (s_dur - effective_cut) / max(1, (n_cuts // len(infos)) + 1))
            base_off = float(info["peak_start"]) if info.get("peak_start") is not None else 0.0
            start = round((base_off + local_turn * stride) % max(0.1, s_dur - effective_cut), 2)

        seg_dur = round(min(effective_cut, max(0.5, target_duration - pos)), 2)
        if seg_dur <= 0.15:
            break
        if start + seg_dur > s_dur:
            start = round(max(0.0, s_dur - seg_dur), 2)

        ax, ay, aw, ah = info["box"]
        # Strip black borders and standardize dimensions/fps so concat always succeeds cleanly
        v_filter = (
            f"[{src_idx}:v]trim=start={start:.2f}:duration={seg_dur:.2f},setpts=PTS-STARTPTS,"
            f"crop={aw}:{ah}:{ax}:{ay},"
            f"scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,"
            f"setsar=1,fps=30,format=yuv420p[v{c_i}]"
        )
        filter_parts.append(v_filter)
        v_labels.append(f"[v{c_i}]")

        if all_have_aud:
            a_filter = (
                f"[{src_idx}:a]atrim=start={start:.2f}:duration={seg_dur:.2f},"
                f"asetpts=PTS-STARTPTS,aresample=48000[a{c_i}]"
            )
            filter_parts.append(a_filter)
            a_labels.append(f"[a{c_i}]")
        pos += seg_dur

    if all_have_aud:
        paired = "".join(f"{v}{a}" for v, a in zip(v_labels, a_labels))
        fc = ";".join(filter_parts) + f";{paired}concat=n={len(v_labels)}:v=1:a=1[vout][aout]"
        maps = ["-map", "[vout]", "-map", "[aout]", "-c:a", "aac", "-b:a", "192k"]
    else:
        fc = ";".join(filter_parts) + f";{''.join(v_labels)}concat=n={len(v_labels)}:v=1:a=0[vout]"
        maps = ["-map", "[vout]"]

    out_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", *ffmpeg_inputs,
        "-filter_complex", fc, *maps,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
        str(out_path),
    ], check=True)
    return out_path


def mix_viceprint_audio(
    jumpcut_vid: Path,
    narration_mp3: Path,
    out_path: Path,
    duration: float,
    bgm_path: Optional[Path] = None,
    keep_game_audio: bool = False,
) -> Path:
    """Combines studio narration + sidechain-ducked BGM (+ optional non-vocal game SFX)."""
    # No extra BGM added by repo (keep original audio only).
    bgm = Path(bgm_path) if bgm_path else None
    has_bgm = False
    has_game = keep_game_audio and _has_audio_stream(jumpcut_vid)

    inputs = ["-i", str(jumpcut_vid), "-i", str(narration_mp3)]
    if has_bgm:
        inputs += ["-stream_loop", "-1", "-i", str(bgm)]

    if has_bgm and has_game:
        af = (
            f"[1:a]aresample=48000,aformat=channel_layouts=stereo,{STUDIO_MIC_AF},volume=1.35,asplit=3[narr_sc1][narr_sc2][narr_mix];"
            "[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.18[bgm_raw];"
            "[bgm_raw][narr_sc1]sidechaincompress=threshold=0.05:ratio=6:attack=15:release=220[bgm_duck];"
            "[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.13[game_raw];"
            "[game_raw][narr_sc2]sidechaincompress=threshold=0.05:ratio=5:attack=20:release=250[game_duck];"
            "[narr_mix][bgm_duck][game_duck]amix=inputs=3:duration=first:normalize=0[aout]"
        )
    elif has_bgm:
        af = (
            f"[1:a]aresample=48000,aformat=channel_layouts=stereo,{STUDIO_MIC_AF},volume=1.35,asplit=2[narr_sc][narr_mix];"
            "[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.18[bgm_raw];"
            "[bgm_raw][narr_sc]sidechaincompress=threshold=0.05:ratio=6:attack=15:release=220[bgm_duck];"
            "[narr_mix][bgm_duck]amix=inputs=2:duration=first:normalize=0[aout]"
        )
    elif has_game:
        af = (
            f"[1:a]aresample=48000,aformat=channel_layouts=stereo,{STUDIO_MIC_AF},volume=1.35,asplit=2[narr_sc][narr_mix];"
            "[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.15[game_raw];"
            "[game_raw][narr_sc]sidechaincompress=threshold=0.05:ratio=5:attack=20:release=250[game_duck];"
            "[narr_mix][game_duck]amix=inputs=2:duration=first:normalize=0[aout]"
        )
    else:
        af = f"[1:a]aresample=48000,aformat=channel_layouts=stereo,{STUDIO_MIC_AF},volume=1.35[aout]"

    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", *inputs,
        "-filter_complex", af, "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{duration:.2f}", str(out_path),
    ], check=True)
    return out_path


def _clean_viceprint_title(raw_title: str, game_key: Optional[str] = None) -> str:
    """Formats a crisp clickable Easter-egg Shorts title with accurate game hashtag."""
    game = detect_game(raw_title, preferred_key=game_key)
    game_label = game["label"] if game else "Gaming"
    hashtag = game["hashtag"] if game else "#Gaming"
    t = _clean_speakable_title(raw_title, game_label=game_label)
    if len(t) > 70:
        t = t[:67].rsplit(" ", 1)[0] + "..."
    if game and not game["title_re"].search(t):
        t = f"{t} in {game_label}"[:74]
    return f"{t} #Shorts {hashtag}"[:100]


def create_viceprint_post(
    rendered_file: Path,
    title: str,
    description: str,
    tags: List[str],
    words_count: int,
    duration: float,
    source_url: str = "",
) -> Dict[str, Any]:
    """Generates unbranded posts.json entry for the Viceprint Short."""
    return {
        "file": str(rendered_file),
        "title": title,
        "description": description,
        "tags": tags,
        "layout": "viceprint",
        "coherence_score": 96,
        "mode": "viceprint",
        "duration": round(float(duration), 2),
        "words_count": words_count,
        "source_url": source_url,
    }
