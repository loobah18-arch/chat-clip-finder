"""Find fresh streams to clip automatically (Twitch-only).

Sources:
  * Twitch top past broadcasts of the day for the requested game (TWITCH_CLIENT_ID/SECRET required)
  * Only channels listed in streamers.txt are clipped (popular/followed streamers only)

Non-gameplay/news/talk/shorts are skipped.
"""
import json
import os
import re
import subprocess
import urllib.parse
import urllib.request
from typing import Optional

GTA6_RE = re.compile(r"\b(gta\s?(6|vi)|gta6|grand\s+theft\s+auto\s+(6|vi))\b", re.I)
OTHER_GTA_RE = re.compile(r"\b(gta\s?(5|v|iv|4|3|iii|online|rp|sa)|gta5|gtav|grand\s+theft\s+auto\s+(5|v|iv)|"
                          r"san\s+andreas|vice\s+city\s+stories|liberty\s+city|red\s+dead|rdr\s?2|roleplay|\w+rp)\b", re.I)
OTHER_GAME_RE = re.compile(
    r"\b(playing\s+(?!gta|grand|the\s+new\s+gta)\w|granny\b|naraka\b|bladepoint\b|fortnite\b|minecraft\b|"
    r"valorant\b|rainbow\s*(?:6|six)|siege\b|counter[\s-]*strike|cs2\b|csgo\b|apex\s+legends|"
    r"league\s+of\s+legends|call\s+of\s+duty|warzone\b|elden\s+ring|overwatch\b)\b",
    re.I,
)
NON_ENGLISH_SCRIPT_RE = re.compile(r"[\u0400-\u04FF\u0600-\u06FF\u0900-\u097F\u3040-\u30FF\u4E00-\u9FFF\uAC00-\uD7AF]")
NON_ENGLISH_TITLE_RE = re.compile(
    r"\b(hindi\s+dubbed|hindi\s+gameplay|espa[nñ]ol|en\s+vivo|en\s+directo|directo|jugando|"
    r"fran[cç]ais|portugu[eê]s|ao\s+vivo|deutsch|italiano|t[uü]rk[cç]e|turkce|polski|"
    r"subtitulado|dublado|cap[ií]tulo\s*\d+|gta\s*(?:6|vi)\s+en\s+(?:\d+|directo|vivo|espa[nñ]ol))\b",
    re.I,
)
NOT_GAMEPLAY_RE = re.compile(
    r"(#shorts\b|#shortslive\b|#shortsfeed\b|\b(?:news|leak(s|ed)?|trailer|countdown|count\s?down|everything\s+we\s+know|explained|theory|theories|"
    r"predictions?|review(s|ed)?|price|pre-?order|reaction\s+to\s+(the\s+)?trailer|why\s+gta|"
    r"before\s+(gta|the\s+game|you\s+buy)|stuff\s+before|at\s+\d+\s*(am|pm)|release\s+(date|time)|unlock\s+time|podcast|tier\s?list|ranking|"
    r"top\s+\d+|\d+\s+things|watch\s+this\s+first|how\s+to\s+(start|grow)|downloading|pre-?load|"
    r"info(s|rmation)?|setup|tour|should\s+\w+\s+play|talking|awards?|screenshots?|videos?\s+per\s+day|"
    r"comparison|compared|soon|waiting|hype\s+train|unboxing|collector'?s\s+edition|pc\s+port|specs|requirements|map\s+size)\b)", re.I)
GAMEPLAY_HINT_RE = re.compile(
    r"\b(gameplay|playthrough|walkthrough|let'?s\s+play|part\s*\d+|ep(isode)?\.?\s*\d+|#\d+|first\s+(time|hour|day|look)|"
    r"day\s*1|live|stream|chaos|funny|moments|rampage|heist|chase|wanted|missions?|full\s+game|blind|early\s+access|drops)\b", re.I)

# sp filters: CAMSBAgCEAE = sort by views + uploaded today + type video
YT_SEARCHES = [
    "https://www.youtube.com/results?search_query={q}&sp=CAMSBAgCEAE%253D",
]
YT_QUERIES = ["gta 6 gameplay", "gta 6 live stream", "gta 6 funny moments", "gta 6 first time playing"]

# Messages yt-dlp prints when YouTube refuses the runner's IP or the cookies.
# YouTube answers a blocked datacenter IP with a challenge instead of the video;
# the refusal is IP-wide, not video-specific, so one hit means every other
# YouTube URL will fail the same way until the run switches to another source
# (Twitch). A rate-limited runner is often answered with "Video unavailable.
# This content isn't available." -- sometimes with a curly apostrophe and no
# 429 line -- so those count as blocks too. Genuinely removed/private videos
# are excluded below so two dead candidates cannot abort every YouTube source.
BOT_BLOCK_MARKERS = (
    "sign in to confirm you",
    "only images are available for download",
    "http error 403",
    "http error 429",
    "failed to extract any player response",
    "this content isn",  # matches both ' and the curly apostrophe
    "video unavailable",
    "not a bot",
    "bot check",
)

UNAVAILABLE_MARKERS = (
    "removed by the uploader",
    "private video",
    "has been terminated",
    "does not exist",
    "account associated with this video has been terminated",
)


def is_youtube_bot_block(text: str) -> bool:
    """True when yt-dlp output shows a runner-wide YouTube refusal (bot check,
    403/429, or throttled 'Video unavailable'), excluding genuinely dead videos."""
    low = (text or "").lower()
    if not any(marker in low for marker in BOT_BLOCK_MARKERS):
        return False
    return not any(marker in low for marker in UNAVAILABLE_MARKERS)


def _ytdlp_flat(url, n, cookies=None, proxy=None):
    cmd = ["yt-dlp", "--flat-playlist", "-J", "--playlist-end", str(n), "--no-warnings"]
    if cookies:
        cmd += ["--cookies", str(cookies)]
    if proxy:
        cmd += ["--proxy", proxy]
    try:
        out = subprocess.run(cmd + [url], capture_output=True, text=True, timeout=180)
        if out.returncode != 0:
            print(f"   ! search failed: {url[:80]} ({out.stderr.strip()[-160:]})", flush=True)
            return []
        return json.loads(out.stdout).get("entries") or []
    except Exception as e:
        print(f"   ! search failed: {url[:80]} ({e})", flush=True)
        return []


def is_game_gameplay(title, game_name):
    """Any other game: title must name the game and not be news/talk."""
    t = title or ""
    words = [w for w in re.split(r"\W+", game_name.lower()) if w]
    if not words or not all(re.search(r"\b" + re.escape(w) + r"\b", t.lower()) for w in words):
        return False
    return not NOT_GAMEPLAY_RE.search(t)


def is_english_candidate(title, language=""):
    """Rejects explicitly non-English Twitch VODs and non-English stream titles."""
    lang = (language or "").strip().lower()
    if lang and not lang.startswith("en"):
        return False
    t = title or ""
    if NON_ENGLISH_SCRIPT_RE.search(t) or NON_ENGLISH_TITLE_RE.search(t):
        return False
    return True


# Movie watch-alongs / reactions / chat streams from followed streamers are not gameplay,
# whatever the title's keywords say (e.g. Kai Cenat watching every Marvel movie).
NON_GAME_TITLE_RE = re.compile(
    r"\b(watching|watch\s*party|movies?\b|films?\b|just\s+chatting|karaoke|"
    r"react(s|ing)?\s+to|talking\s+to\s+chat|chess|checkers|poker|scrabble|"
    r"board\s+games?|trivia|quiz(?:z)?)\b", re.I)
NON_GAME_CATEGORIES = {
    "just chatting", "irl", "music", "movies & tv", "movies and tv",
    "special events", "react", "reaction", "karaoke", "talking",
    "chess", "poker", "board games", "trivia",
}
# "Other games" must be a real video game the saved streamers actually play,
# not just "anything that is not GTA 6" (a chess OBS stream used to pass).
# Only games the footage checker can verify (ccf/gamecheck.py profiles).
OTHER_GAME_TITLE_RE = re.compile(
    r"\b(gta\s?5|gta\s?v|grand\s+theft\s+auto\s?(?:5|v)|los\s+santos|"
    r"red\s+dead(?:\s+redemption)?(?:\s*2)?|rdr\s?2|arthur\s+morgan|"
    r"cyberpunk(?:\s*2077)?|night\s+city|elden\s+ring|skyrim|elder\s+scrolls|"
    r"spider[-\s]?man|valorant|minecraft|fortnite|call\s+of\s+duty|warzone|"
    r"apex\s+legends|league\s+of\s+legends|counter[-\s]?strike|cs2|rainbow\s+six|siege)\b", re.I)
# Categories for the "other games" turns: only these games are verified by
# ccf/gamecheck.py, and only VODs from streamers.txt count.
VERIFIED_GAME_CATEGORIES = (
    "Grand Theft Auto V", "Red Dead Redemption 2", "Cyberpunk 2077",
    "Elden Ring", "The Elder Scrolls V: Skyrim", "Marvel's Spider-Man 2",
    "VALORANT", "Minecraft", "Fortnite", "Call of Duty: Warzone",
    "Apex Legends", "League of Legends", "Counter-Strike 2", "Rainbow Six Siege",
)
OTHER_GAME_KEYS = (
    ("gta5", re.compile(r"gta\s?(?:5|v)|grand\s+theft\s+auto\s+(?:5|v)|los\s+santos", re.I)),
    ("rdr2", re.compile(r"red\s+dead|rdr\s?2|arthur\s+morgan", re.I)),
    ("cyberpunk2077", re.compile(r"cyberpunk|night\s+city", re.I)),
    ("eldenring", re.compile(r"elden\s+ring", re.I)),
    ("skyrim", re.compile(r"skyrim|elder\s+scrolls", re.I)),
    ("spiderman", re.compile(r"spider[-\s]?man", re.I)),
    ("valorant", re.compile(r"valorant", re.I)),
    ("minecraft", re.compile(r"minecraft", re.I)),
    ("fortnite", re.compile(r"fortnite", re.I)),
    ("callofduty", re.compile(r"call\s+of\s+duty|warzone", re.I)),
    ("apex", re.compile(r"apex\s+legends", re.I)),
    ("leagueoflegends", re.compile(r"league\s+of\s+legends", re.I)),
    ("cs2", re.compile(r"counter[-\s]?strike|cs2|csgo", re.I)),
    ("rainbow6", re.compile(r"rainbow\s+six|siege", re.I)),
)


def other_game_key(text: str) -> Optional[str]:
    """Verified game key named in the title/category, else None."""
    t = str(text or "")
    for key, pattern in OTHER_GAME_KEYS:
        if pattern.search(t):
            return key
    return None


def is_non_game_category(name):
    return str(name or "").strip().lower() in NON_GAME_CATEGORIES


def is_other_game_gameplay(title, category=""):
    """Real video-game gameplay from a followed streamer that is NOT GTA 6."""
    t = f"{title or ''} {category or ''}"
    if not is_english_candidate(title or ""):
        return False
    if GTA6_RE.search(t):
        return False
    if NON_GAME_TITLE_RE.search(t):
        return False
    if NOT_GAMEPLAY_RE.search(t):
        return False
    # A title like "[712/730] WITTY ALIEN vs GOTHAM CHESS" used to pass just
    # because it was not GTA 6; require an actual game name.
    return bool(OTHER_GAME_TITLE_RE.search(t))


def is_gta6_gameplay(title, game="gta6", category_gta6=False, category=""):
    if str(game).lower() in ("other", "non-gta6", "notgta6", "not_gta6"):
        return is_other_game_gameplay(title, category)
    if game != "gta6":
        return is_game_gameplay(title, game)
    t = title or ""
    if not is_english_candidate(t):
        return False
    if NON_GAME_TITLE_RE.search(t):
        return False
    if not category_gta6 and not GTA6_RE.search(t):
        return False
    if OTHER_GTA_RE.search(t):
        return False
    if NOT_GAMEPLAY_RE.search(t) or OTHER_GAME_RE.search(t):
        return False
    if category_gta6:
        if re.search(r"\b(react(s|ing|ion)?|just\s+chatting|podcast|irl|tier\s?list|waiting\s+room)\b", t, re.I):
            return False
        return True
    return bool(GAMEPLAY_HINT_RE.search(t))


def _yt_candidate(e, origin):
    vid = e.get("id")
    if not vid or len(vid) != 11:
        return None
    return {
        "id": f"yt:{vid}",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "title": e.get("title") or "",
        "channel": e.get("channel") or e.get("uploader") or "",
        "views": int(e.get("view_count") or e.get("concurrent_view_count") or 0),
        "views_known": bool(e.get("view_count") or e.get("concurrent_view_count")),
        "duration": float(e.get("duration") or 0),
        "live_status": e.get("live_status") or "",
        "platform": "youtube",
        "origin": origin,
        "gameplay_hint": bool(GAMEPLAY_HINT_RE.search(e.get("title") or "")),
    }


def queries_for(game):
    if game == "gta6":
        return YT_QUERIES
    return [f"{game} gameplay", f"{game} highlights", f"{game} funny moments", f"{game} best plays"]


def youtube_search(per_query=20, cookies=None, proxy=None, game="gta6"):
    found = []
    for q in queries_for(game):
        for tmpl in YT_SEARCHES:
            url = tmpl.format(q=urllib.parse.quote_plus(q))
            entries = _ytdlp_flat(url, per_query, cookies, proxy)
            print(f"   YouTube '{q}': {len(entries)} results", flush=True)
            for e in entries:
                c = _yt_candidate(e, f"search: {q}")
                if c:
                    found.append(c)
    return found


def youtube_channels(handles, per_channel=5, cookies=None, proxy=None):
    found = []
    for h in handles:
        h = h if h.startswith("@") else "@" + h
        for tab in ("streams", "videos"):
            url = f"https://www.youtube.com/{h}/{tab}"
            for e in _ytdlp_flat(url, per_channel, cookies, proxy):
                c = _yt_candidate(e, f"channel {h}")
                if c:
                    c["channel"] = c["channel"] or h
                    c["followed"] = True
                    found.append(c)
    return found


def _twitch_get(path, token, client_id):
    req = urllib.request.Request("https://api.twitch.tv/helix/" + path,
                                 headers={"Client-Id": client_id, "Authorization": f"Bearer {token}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def twitch_top(game_name="Grand Theft Auto VI", n=20, logins=()):
    if game_name.lower() == "gta6":
        game_name = "Grand Theft Auto VI"
    cid, secret = os.environ.get("TWITCH_CLIENT_ID"), os.environ.get("TWITCH_CLIENT_SECRET")
    if not (cid and secret):
        print("   (Twitch skipped: add TWITCH_CLIENT_ID + TWITCH_CLIENT_SECRET to enable)", flush=True)
        return []
    try:
        body = urllib.parse.urlencode({"client_id": cid, "client_secret": secret,
                                       "grant_type": "client_credentials"}).encode()
        with urllib.request.urlopen("https://id.twitch.tv/oauth2/token", data=body, timeout=30) as r:
            token = json.load(r)["access_token"]
        vids = []
        seen_tw = set()
        is_other = str(game_name).lower() in ("other", "non-gta6", "notgta6", "not_gta6")
        if not is_other:
            games = _twitch_get("games?name=" + urllib.parse.quote(game_name), token, cid).get("data") or []
            if not games:
                # Exact names drift (e.g. "Red Dead Redemption 2" vs "Red Dead Redemption II"),
                # so fall back to category search, then a loose match against the top games.
                try:
                    games = _twitch_get("search/categories?query=" + urllib.parse.quote(game_name) + "&first=5",
                                        token, cid).get("data") or []
                except Exception:
                    games = []
            if not games:
                try:
                    needle = re.sub(r"[^a-z0-9]+", " ", game_name.lower()).strip()
                    top = _twitch_get("games/top?first=100", token, cid).get("data") or []
                    games = [
                        g for g in top
                        if needle and (needle in re.sub(r"[^a-z0-9]+", " ", g.get("name", "").lower())
                                       or re.sub(r"[^a-z0-9]+", " ", g.get("name", "").lower()).strip() in needle)
                    ]
                except Exception:
                    games = []
            if not games:
                print(f"   ! Twitch has no category named {game_name!r} yet", flush=True)
                games = []
            if games:
                gid = games[0]["id"]
                cat_vids = _twitch_get(f"videos?game_id={gid}&period=day&sort=views&type=archive&first={n}", token, cid)["data"]
                for v in cat_vids:
                    vc = dict(v)
                    vc["_cat_verified"] = True
                    vids.append(vc)
                    seen_tw.add(str(v.get("id")))
        if is_other:
            # Category-first: find which verified games the saved streamers
            # actually played, instead of scanning their recent VODs one by one.
            wanted = {str(l).lower() for l in logins}
            for category in VERIFIED_GAME_CATEGORIES:
                games = _twitch_get("games?name=" + urllib.parse.quote(category), token, cid).get("data") or []
                if not games:
                    try:
                        games = _twitch_get(
                            "search/categories?query=" + urllib.parse.quote(category) + "&first=5",
                            token, cid).get("data") or []
                    except Exception:
                        games = []
                for game in games[:1]:
                    try:
                        cat_vids = _twitch_get(
                            f"videos?game_id={game['id']}&period=month&sort=views&type=archive&first=100",
                            token, cid).get("data") or []
                    except Exception:
                        continue
                    for v in cat_vids:
                        if str(v.get("user_login", "")).lower() not in wanted:
                            continue
                        if str(v.get("id")) in seen_tw:
                            continue
                        vc = dict(v)
                        vc["_cat_verified"] = True
                        vids.append(vc)
                        seen_tw.add(str(v.get("id")))
            # Streamer-first: the saved streamers' own Twitch clips from the
            # last 14 days name the game and the VOD each clip came from.
            # The category top-100 list alone found only one VOD on 16 Dec.
            for v in _streamer_game_vods(token, cid, logins):
                if str(v.get("id")) in seen_tw:
                    continue
                vids.append(v)
                seen_tw.add(str(v.get("id")))
        else:
            # GTA 6: the saved streamers' recent VODs plus the category list.
            for login in logins:
                u = _twitch_get("users?login=" + urllib.parse.quote(login), token, cid).get("data") or []
                if u:
                    for v in _twitch_get(f"videos?user_id={u[0]['id']}&type=archive&first=5", token, cid)["data"]:
                        if str(v.get("id")) not in seen_tw:
                            vc = dict(v)
                            vc["_cat_verified"] = False
                            vids.append(vc)
                            seen_tw.add(str(v.get("id")))
    except Exception as e:
        print(f"   ! Twitch lookup failed: {e}", flush=True)
        return []
    out = []
    for v in vids:
        m = re.findall(r"(\d+)([hms])", v.get("duration", ""))
        dur = sum(int(x) * {"h": 3600, "m": 60, "s": 1}[u] for x, u in m)
        out.append({"id": f"tw:{v['id']}", "url": v["url"], "title": v.get("title", ""),
                    "channel": v.get("user_name", ""), "views": int(v.get("view_count") or 0),
                    "duration": float(dur), "live_status": "was_live", "platform": "twitch",
                    "origin": "twitch", "gameplay_hint": True, "category_gta6": bool(v.get("_cat_verified")),
                    "category": v.get("game_name") or "",
                    "game_windows": list(v.get("game_windows") or []),
                    "language": (v.get("language") or "").lower(),
                    "followed": v.get("user_login", "").lower() in {l.lower() for l in logins}})
    return out


_VERIFIED_LOWER = {c.lower() for c in VERIFIED_GAME_CATEGORIES}


def _streamer_game_vods(token, cid, logins, days=14):
    """VODs of the saved streamers playing a verified non-GTA-6 game, found
    through their recent Twitch clips (each clip carries game_id + video_id)."""
    import datetime as _dt
    since = (_dt.datetime.now(_dt.timezone.utc) - _dt.timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    vod_game, game_names = {}, {}
    vod_offsets = {}  # vid -> {gid: [vod_offset seconds of each viewer clip]}
    for login in logins:
        try:
            u = _twitch_get("users?login=" + urllib.parse.quote(login), token, cid).get("data") or []
            if not u:
                continue
            clips = _twitch_get(f"clips?broadcaster_id={u[0]['id']}&started_at={urllib.parse.quote(since)}&first=50",
                                token, cid).get("data") or []
        except Exception:
            continue
        for cl in clips:
            vid, gid = str(cl.get("video_id") or ""), str(cl.get("game_id") or "")
            if vid and gid:
                vod_game.setdefault(vid, {})
                vod_game[vid][gid] = vod_game[vid].get(gid, 0) + int(cl.get("view_count") or 0)
                off = cl.get("vod_offset")
                if off is not None:
                    vod_offsets.setdefault(vid, {}).setdefault(gid, []).append(int(off))
    gids = sorted({g for d in vod_game.values() for g in d})
    for i in range(0, len(gids), 100):
        try:
            q = "&".join("id=" + g for g in gids[i:i + 100])
            for g in _twitch_get("games?" + q, token, cid).get("data") or []:
                game_names[str(g["id"])] = g.get("name", "")
        except Exception:
            pass
    keep, windows = {}, {}
    for vid, d in vod_game.items():
        gid = max(d, key=d.get)  # the game the VOD's clips were mostly in
        name = game_names.get(gid, "")
        if name.lower() in _VERIFIED_LOWER:
            keep[vid] = name
            # Where in the VOD that game was actually on screen. A long stream
            # mixes games, Just Chatting and music: the 19 Dec Short came from a
            # music-video reaction inside a VOD labelled Fortnite.
            windows[vid] = sorted(set(vod_offsets.get(vid, {}).get(gid, [])))
    out, ids = [], list(keep)
    for i in range(0, len(ids), 100):
        try:
            q = "&".join("id=" + v for v in ids[i:i + 100])
            for v in _twitch_get("videos?" + q, token, cid).get("data") or []:
                if v.get("type") != "archive":
                    continue
                vc = dict(v)
                vc["game_name"] = keep.get(str(v.get("id")), "")
                vc["game_windows"] = windows.get(str(v.get("id")), [])
                vc["_cat_verified"] = True
                out.append(vc)
        except Exception:
            pass
    return out


def load_followed(path="streamers.txt"):
    yt, tw = [], []
    if not os.path.exists(path):
        return yt, tw
    for line in open(path, encoding="utf-8"):
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        if line.lower().startswith("twitch:"):
            tw.append(line.split(":", 1)[1].strip())
        else:
            yt.append(line.removeprefix("youtube:").strip())
    return yt, tw


def discover(game="gta6", count=2, min_minutes=10, min_views=1000, seen=(), cookies=None, proxy=None,
             streamers_file="streamers.txt"):
    """Return the best `count` new Twitch candidates (Twitch-only source policy)."""
    _yt_handles, tw_logins = load_followed(streamers_file)
    # Twitch-only: YouTube is intentionally not used as a source.
    cands = twitch_top(game, n=20, logins=tw_logins)

    best, why = {}, {}

    def skip(reason):
        why[reason] = why.get(reason, 0) + 1

    for c in cands:
        if c["id"] in seen or c["id"] in best:
            skip("already clipped / duplicate"); continue
        if c["live_status"] in ("is_live", "is_upcoming", "post_live"):
            skip("still live"); continue  # chat replay + seeking only work once the stream has ended
        if c["duration"] and c["duration"] < min_minutes * 60:
            skip("too short"); continue  # Shorts and short edits: nothing left to clip
        if not is_english_candidate(c.get("title", ""), c.get("language", "")):
            skip("non-english"); continue
        if is_non_game_category(c.get("category")):
            skip("non-game category"); continue
        if not is_gta6_gameplay(c["title"], game, category_gta6=bool(c.get("category_gta6")),
                                category=c.get("category", "")):
            skip("not gameplay of this game"); continue
        # some regions/runners get no view count from search: the search is already sorted by views
        if c.get("views_known", True) and c["views"] < min_views and not c.get("followed"):
            skip("too few views"); continue
        # Only clip popular/followed streamers (from streamers.txt).
        if not c.get("followed"):
            skip("not a followed/popular streamer"); continue
        # rank: followed creators first (+2).
        # On Twitch: finished streams (+1) have chat replays.
        # On YouTube: regular uploaded videos (+1) download cleanly without live manifest bot gates.
        is_twitch_vod = (c["platform"] == "twitch" and c["live_status"] == "was_live")
        is_yt_video = (c["platform"] == "youtube" and c["live_status"] != "was_live")
        c["score"] = (2.0 if c.get("followed") else 0.0) \
            + (1.0 if (is_twitch_vod or is_yt_video) else 0.0) \
            + (0.5 if c["gameplay_hint"] else 0.0) + min(c["views"], 5_000_000) / 5_000_000
        if str(game).lower() in ("other", "non-gta6", "notgta6", "not_gta6"):
            c["game"] = other_game_key(f"{c.get('category','')}") or other_game_key(f"{c.get('title','')}")
            if not c["game"]:
                skip("game cannot be verified"); continue
        best[c["id"]] = c
    if why:
        print("   skipped: " + ", ".join(f"{v} {k}" for k, v in sorted(why.items(), key=lambda kv: -kv[1])), flush=True)
    ranked = sorted(best.values(), key=lambda c: c["score"], reverse=True)
    return ranked[:count], ranked
