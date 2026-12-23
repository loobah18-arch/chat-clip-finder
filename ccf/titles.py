"""Hook text, title, caption and hashtags for each clip, from what chat reacted with.

Every clip gets its own title (identical titles look like spam to YouTube) and credits the streamer."""
import json
import os
import random
import re
import urllib.request

HOOKS = {
    "laugh": ["CHAT COULDN'T STOP LAUGHING", "I CAN'T BREATHE", "THIS IS SO DUMB", "DID NOT SEE THAT COMING"],
    "hype": ["THIS IS INSANE", "WAIT FOR IT...", "CLEANEST PLAY EVER?", "CHAT WENT CRAZY"],
    "shock": ["WAIT... WHAT JUST HAPPENED?", "NO WAY THIS HAPPENED", "NOT READY FOR THIS", "WATCH TILL THE END"],
    "game": ["13 YEARS WAS WORTH IT", "VICE CITY IS UNREAL", "VICE CITY IS NOT SAFE",
             "ONLY IN GTA 6"],
    None: ["WAIT FOR IT...", "WATCH TILL THE END", "CHAT LOST IT HERE"],
}

GTA6_TAGS = [
    "#GTA6", "#GTAVI", "#GrandTheftAuto6", "#GTA6Gameplay", "#GTA6Clips",
    "#GTA6Moments", "#ViceCity", "#Leonida", "#RockstarGames", "#GTA6Shorts",
    "#Shorts", "#Gaming", "#Clips",
]
GENERIC_TAGS = ["#Shorts", "#Gaming", "#Twitch", "#Streamer", "#Clips"]

GTA6_TITLES = {
    "laugh": [
        "Instant Regret in GTA 6",
        "The Exact Second Chat Lost It in GTA 6",
        "Broke Character So Fast in GTA 6",
        "Thought That Plan Was Safe in Vice City",
        "Found Out What Happens in Vice City",
        "Rockstar Timing Strikes Again in GTA 6",
        "Tried to Hold It Together and Failed in GTA 6",
        "When Vice City Humbles the Plan",
        "NOT Prepared for What Happened Next in GTA 6",
        "All 5 Stages of Grief in 5 Seconds in GTA 6",
    ],
    "shock": [
        "Did NOT Expect Vice City to Do This",
        "The Exact Moment Everything Changed in GTA 6",
        "Discovered GTA 6 AI the Hard Way",
        "Silence Hit the Whole Stream After This in GTA 6",
        "Rockstar Made GTA 6 NPCs Way Too Ruthless",
        "Thought Plot Armor Existed in GTA 6",
        "Chat Could Not Believe This GTA 6 Moment",
        "When Everything Goes Sideways in GTA 6",
        "Realized the Mistake One Second Too Late in GTA 6",
    ],
    "hype": [
        "Pulled Off the Cleanest Play in GTA 6",
        "The Most Insane Interaction in GTA 6 So Far",
        "Pulled Off the Impossible in Vice City",
        "12 Years of Waiting Was Worth This One Play",
        "Actually Outsmarted Vice City Security in GTA 6",
        "When Flow State Hits in GTA 6",
        "The Cleanest Move You Will See in GTA 6 Today",
    ],
    "game": [
        "When GTA 6 Decides Your Fate",
        "GTA 6 Just Delivered an Unreal Moment",
        "Rockstar Spent 12 Years Perfecting This Detail",
        "Vice City in GTA 6 is Completely Out of Pocket",
        "Unbelievable Moment in GTA 6",
        "The Most Unhinged NPC Interaction in GTA 6",
        "Vice City Delivered an Instant Reality Check",
    ],
    None: [
        "Unforgettable Moment in GTA 6 So Far",
        "Nobody Was Ready for This in GTA 6",
        "When Vice City Reality Hits Hard",
        "Pure Chaos on Stream in GTA 6",
    ],
}

IG_COMMENTS = {
    "laugh": [
        "chat went through all 5 stages of grief in 3 seconds 😭💀",
        "the silence of pure realization killed me 💀",
        "looked at the camera like 'chat please tell me that didn't happen' 😭",
        "Rockstar really spent 12 years coding this exact timing 💀",
        "nah the silence right after it happened was deafening 😭",
        "the instant regret in 4K 😭💀",
        "chat could not hold it together at all 💀",
        "Vice City really humbled that plan real quick 💀",
        "that laugh slowly turning into disbelief 😭😭",
        "thought plot armor was active in GTA 6 💀",
    ],
    "shock": [
        "chat went dead silent for a solid second 💀",
        "ain't no way that just happened on a live stream 😳",
        "even the NPCs in the background were stunned 😳",
        "did NOT read the terms and conditions of Vice City 💀",
        "that wasn't in the mission briefing 😭💀",
        "my soul would've left the room right there 😳",
        "Rockstar programmed the AI with zero chill 💀",
        "everyone in chat froze in 1080p 😭",
    ],
    "hype": [
        "actually the main character 🐐🔥",
        "cleanest play in Vice City and it's not even close 🔥",
        "nah that timing was straight out of a movie 🤯",
        "played that like 10,000 hours in Vice City 🔥",
        "flow state kicked in at the exact right second 🤯",
        "12 years of waiting was worth this exact play 🔥",
        "that execution was actually unreal 🤯",
    ],
    "game": [
        "Vice City 2026 is actually unreal 😭💀",
        "Rockstar really spent 12 years making every detail count 💀",
        "nah Vice City is completely lawless and I love it 💀",
        "the details in this game are dangerously good 🤯",
        "Vice City delivered an immediate reality check 😭",
    ],
    None: [
        "nobody was ready for that moment 💀",
        "nah Vice City is totally out of pocket 💀",
        "ain't no way that just happened on stream 😳",
        "chat was not prepared for this 😭💀",
    ],
}

SCENE_THEMES = [
    {
        "name": "steal_heist",
        "keywords": (
            "steal", "stole", "stolen", "heist", "container", "lock", "unlock",
            "cut", "loot", "rob", "vault", "crate", "getaway", "supercar",
            "sports car", "car", "keys", "sneak", "cargo", "yard", "escape",
        ),
        "titles": [
            "The Sneakiest Car Steal in GTA 6",
            "Cracking the Container for a Supercar in GTA 6",
            "Cleanest Heist Getaway in Vice City",
            "Wait Until the Container Opens in GTA 6",
        ],
        "ig_comments": [
            "the way {who} cracked that container and dipped 😭🔥",
            "cleanest car steal in Vice City so far 🚗💨",
            "chat watched that lock pop open in pure suspense 👀",
            "zero hesitation once that container door opened 🔥",
        ],
    },
    {
        "name": "police_chase",
        "keywords": (
            "cop", "cops", "police", "wanted", "stars", "siren", "sirens",
            "arrest", "busted", "swat", "chopper", "chase", "pulled over",
        ),
        "titles": [
            "Vice City Police Showed Zero Mercy in GTA 6",
            "How This GTA 6 Police Chase Started",
            "Escaping Vice City Cops by Inches in GTA 6",
        ],
        "ig_comments": [
            "Vice City police do NOT negotiate 😭🚔",
            "that wanted level escalated way too fast 💀🚔",
            "escaping those sirens by inches was insane 🔥",
        ],
    },
    {
        "name": "crash_fail",
        "keywords": (
            "crash", "crashed", "wreck", "died", "dead", "wasted", "exploded",
            "explosion", "fell", "ragdoll", "physics", "launch", "launched", "flipped",
        ),
        "titles": [
            "Everything Went Wrong in One Second in GTA 6",
            "When GTA 6 Physics Take Over",
            "That Crash Came Out of Nowhere in GTA 6",
        ],
        "ig_comments": [
            "that crash came out of literally nowhere 💀",
            "the physics engine took that personally 😭💀",
            "0 to 100 disaster in half a second 💀",
        ],
    },
    {
        "name": "npc_chaos",
        "keywords": (
            "npc", "npcs", "guard", "guards", "security", "alligator", "gator",
            "pedestrian", "witness", "spotted",
        ),
        "titles": [
            "GTA 6 NPCs Have Zero Chill",
            "Getting Spotted at the Worst Time in GTA 6",
            "Vice City Security Caught Everything in GTA 6",
        ],
        "ig_comments": [
            "GTA 6 NPCs really have zero chill 💀",
            "getting spotted right at that moment was foul 😭",
            "even the NPCs weren't having it today 💀",
        ],
    },
    {
        "name": "stunt_driving",
        "keywords": (
            "drive", "driving", "drift", "drifting", "jump", "ramp", "bike",
            "motorcycle", "boat", "helicopter", "heli", "plane", "jet",
            "highway", "speed", "fast", "stunt", "wheelie",
        ),
        "titles": [
            "Wait Until This GTA 6 Stunt Actually Lands 🔥",
            "Driving Like There Are Zero Rules in GTA 6",
            "Nobody Expected That Escape Move in Vice City 😳",
        ],
        "ig_comments": [
            "not that stunt actually landing on the first try 😭🔥",
            "driving in Vice City like rent is due in 5 minutes 💀",
            "the way {who} threaded that gap was illegal 🔥",
        ],
    },
    {
        "name": "combat_shootout",
        "keywords": (
            "shoot", "shooting", "gun", "sniper", "rpg", "fight", "fighting",
            "punch", "knock", "knocked", "ammo", "headshot", "ambush", "shot",
        ),
        "titles": [
            "That Ambush Went 0 to 100 Fast in GTA 6 🚨",
            "Wait Until You See How This Fight Ended in GTA 6",
            "Cleanest Clutch in Vice City Right Now 🔥",
        ],
        "ig_comments": [
            "that went from calm to full action movie in 1 second 😭",
            "chat really watched a whole movie clutch live 🔥",
            "the reaction time on that play was unreal 😳",
        ],
    },
    {
        "name": "glitch_bug",
        "keywords": (
            "glitch", "glitched", "bug", "invisible", "stuck", "spawned",
            "floating", "clipped", "broken", "desync",
        ),
        "titles": [
            "GTA 6 Just Broke Reality on Live Stream 💀",
            "Wait... How Did That Even Happen in GTA 6? 😳",
            "Even the Game Didn't Know What to Do Here 💀",
        ],
        "ig_comments": [
            "nah the game engine just gave up right there 💀",
            "not the day-one Vice City glitch hitting mid-mission 😭",
            "Rockstar definitely didn't test for whatever just happened 😳",
        ],
    },
    {
        "name": "dialogue_cutscene",
        "keywords": (
            "cutscene", "lucia", "jason", "dialogue", "mission", "chapter",
            "cosplay", "story", "talking", "voice",
        ),
        "titles": [
            "Wait Until You Hear What Just Happened in GTA 6 😳",
            "This GTA 6 Scene Caught Everyone Off Guard 💀",
            "When the Stream Reacts at the Exact Right Second 🔥",
        ],
        "ig_comments": [
            "not the timing lining up with the cutscene like that 😭💀",
            "chat lost it the exact millisecond that happened 🔥",
            "the reaction made this scene 10x funnier 💀",
        ],
    },
]

_BANNED_UNGROUNDED = (
    "folded like laundry",
    "fold streamers",
    "paused the game",
    "stared into the void",
    "5 stars",
    "five stars",
)

IG_USERNAMES = [
    "vicecity_daily", "gta6_clips", "floridaman_moments", "rockstar_central",
    "npc_behaviour", "streamer_outtakes", "clipdimension", "hoodclips_gaming",
    "vicecity_pd", "daily_ragdolls", "gta6memes", "pixelated_moments"
]
IG_TIMES = ["2h", "4h", "7h", "11h", "14h", "1d"]
IG_LIKES = ["24.8K", "38.2K", "47.6K", "61.3K", "78.9K", "94.2K", "118K"]


def _tc(text):
    """Title Case without breaking apostrophes (Couldn't, not Couldn'T)."""
    return " ".join(w[:1].upper() + w[1:].lower() for w in text.split())


def make(rank, kind, phrase, streamer="", game="none", fixed_hook="", seed=None):
    rnd = random.Random(seed if seed is not None else rank)
    # HOOKS["game"] is GTA 6-flavoured; never use it for other games.
    pool = HOOKS[None] if (kind == "game" and game not in ("gta6", "gta")) else (HOOKS.get(kind) or HOOKS[None])
    hook = fixed_hook or rnd.choice(pool)
    who = streamer.strip()
    clean_handle = who.lstrip("@") if who else ""
    who_label = f"@{clean_handle}" if clean_handle else "this streamer"
    # IG comment must relate to the chosen streamer/clip.
    clip_hint = _tc(str(phrase or "").strip()[:60]) if phrase else ""
    if clean_handle and clip_hint:
        base_comment = rnd.choice([
            f"nah {who_label} was WILD for this: '{clip_hint}' 😭💀",
            f"chat couldn't believe {who_label} did this 😭🔥",
            f"{who_label} really pulled this off on stream?? '{clip_hint}' 😳",
        ])
    elif clean_handle:
        base_comment = rnd.choice([
            f"chat was NOT ready for what {who_label} just did 😭💀",
            f"only {who_label} could pull off a moment this wild 😳🔥",
            f"nah {who_label} had chat losing it on this one 💀",
        ])
    else:
        base_comment = rnd.choice(IG_COMMENTS.get(kind) or IG_COMMENTS[None])
    # Placeholder only: ground_to_clip() replaces it with a real viewer's chat
    # message and name, or drops the sticker. No invented handles or likes.
    ig_comment = None
    if game in ("gta6", "gta"):
        options = GTA6_TITLES.get(kind) or GTA6_TITLES[None]
        pick = rnd.choice(options)
        if clean_handle and rnd.random() < 0.40:
            pick = f"@{clean_handle}: {pick}"
        base = pick
        tags = GTA6_TAGS
    else:
        base = f"{who + ': ' if who else ''}{_tc(hook)}"
        tags = GENERIC_TAGS
    emoji = {"laugh": " 💀", "hype": " 🔥", "shock": " 😳", "game": " 🚨"}.get(kind, "")
    title = (base + emoji)[:90]
    credit_line = f"Credit: @{clean_handle} (go follow!)" if clean_handle else ""
    description = "\n".join(x for x in [title, credit_line, "", " ".join(tags)] if x is not None)
    return {"hook": hook, "title": title, "description": description,
            "tags": [t.lstrip("#") for t in tags], "credit": f"@{clean_handle}" if clean_handle else "",
            "ig_comment": ig_comment}


def _clean_chat_samples(chat_messages, limit=15):
    """Return clean, human-readable viewer messages from a chat spike window."""
    if not chat_messages:
        return []
    seen = set()
    cleaned = []
    bot_names = {"nightbot", "streamelements", "streamlabs", "fossabot", "moobot"}
    for msg in chat_messages:
        author = str(msg.get("author", "")).strip().lower()
        text = re.sub(r"\s+", " ", str(msg.get("text", "")).strip())
        if not text or author in bot_names:
            continue
        if text.startswith("!") or "http://" in text or "https://" in text:
            continue
        if len(text) < 12 or len(text) > 100:
            continue
        words = text.split()
        if len(words) < 3:
            continue
        key = text.lower()
        if key in seen:
            continue
        seen.add(key)
        cleaned.append(text)
        if len(cleaned) >= limit:
            break
    return cleaned


CHAT_ADDRESS_RE = re.compile(r"^\s*(hey|hi|hello|yo|sup|hii+|gm|gn)\b", re.I)
OFF_TOPIC_RE = re.compile(r"\b(doordash|ubereats|uber eats|what should i (get|eat|buy)|first time here|"
                          r"what game|when (is|are) you|can you play|follow me|sub(scribe)? to|discord|"
                          r"onlyfans|giveaway|drop(s)? on)\b", re.I)
_STOP = {"the", "and", "you", "that", "this", "what", "with", "for", "are", "was", "bro", "its", "it's",
         "just", "like", "but", "not", "have", "his", "her", "him", "they", "she", "get", "got"}


def pick_real_chat_comment(chat_messages, transcript_text="", streamer=""):
    """A real viewer message from the spike that reacts to THIS moment, with its author.

    Returns {"text", "username"} or None. Never invents a handle or a like count.
    """
    if not chat_messages:
        return None
    bot_names = {"nightbot", "streamelements", "streamlabs", "fossabot", "moobot"}
    talk = {w for w in re.findall(r"[a-z']{3,}", (transcript_text or "").lower()) if w not in _STOP}
    name = (streamer or "").lstrip("@").lower()
    best, best_score = None, -1
    for msg in chat_messages:
        author = str(msg.get("author", "")).strip()
        text = re.sub(r"\s+", " ", str(msg.get("text", "")).strip())
        low = text.lower()
        if not author or author.lower() in bot_names or not text:
            continue
        if text.startswith("!") or "http" in low or "@" in text:
            continue
        if not (12 <= len(text) <= 82):
            continue
        if CHAT_ADDRESS_RE.search(text) or OFF_TOPIC_RE.search(text):
            continue  # talking to the streamer about something else, not reacting
        if name and re.match(rf"^\s*{re.escape(name)}\b", low):
            continue
        if low.count(low.split()[0]) >= 3:
            continue  # spam
        score = 0
        if any(w in low for w in ("no way", "insane", "actually", "literally", "how did", "bro really",
                                  "clip it", "clip that", "wait", "lmao", "lmfao", "crazy", "nah", "wtf")):
            score += 2
        if any(ch in text for ch in ("!", "💀", "😭", "🔥", "😳", "😂")):
            score += 1
        overlap = talk & set(re.findall(r"[a-z']{3,}", low))
        score += min(3, 2 * len(overlap))  # mentions what was actually said
        if score > best_score:
            best, best_score = {"text": text[:100], "username": author}, score
    # Prefer a message that clearly reacts (score >= 3), but never ship a Short
    # without the comment sticker: any real, clean viewer message beats none.
    return best


def _pick_chat_comment(chat_samples):
    """Pick the best authentic viewer reaction from spike chat if one stands out."""
    best, best_score = "", -1
    for text in chat_samples:
        low = text.lower()
        if "@" in text or low.count(text.split()[0].lower()) >= 3:
            continue
        score = 0
        if 18 <= len(text) <= 82:
            score += 2
        if any(w in low for w in ("no way", "bro", "she", "he", "car", "lock", "steal", "clean", "insane", "what", "wait", "actually", "literally")):
            score += 2
        if any(ch in text for ch in ("?", "!", "💀", "😭", "🔥", "😳")):
            score += 1
        if score > best_score:
            best, best_score = text, score
    return best if best_score >= 3 else ""


# Moment-describing titles for games other than GTA 6 (the SCENE_THEMES titles
# all say GTA 6 / Vice City). Only themes that make sense in any game.
GENERIC_THEME_TITLES = {
    "combat_shootout": [
        "That Fight Went 0 to 100 Fast in {game}",
        "Wait Until You See How This Fight Ended in {game}",
        "Cleanest Clutch in {game} Right Now",
    ],
    "crash_fail": [
        "Everything Went Wrong in One Second in {game}",
        "Nobody Saw That Coming in {game}",
    ],
    "glitch_bug": [
        "{game} Just Broke on Live Stream",
        "Wait... How Did That Even Happen in {game}?",
    ],
}

# When no scene theme matches: say what chat did, with the spoken line in it.
KIND_QUOTE_TITLES = {
    "laugh": 'Chat Lost It When {who} Said "{quote}"{where}',
    "shock": '{who} Did NOT Expect This{where}: "{quote}"',
    "hype": 'Chat Went Crazy When {who} Said "{quote}"{where}',
    "game": '"{quote}" - Wait for {who}\'s Reaction{where}',
}


def describe_quote_title(quote, handle, game_tag, kind, emoji=""):
    """A title that tells a scroller what happens (chat's reaction + the line),
    instead of a bare out-of-context quote."""
    who = f"@{handle}" if handle else "The Streamer"
    tpl = KIND_QUOTE_TITLES.get(kind) or KIND_QUOTE_TITLES["game"]
    for where in ((f" in {game_tag}" if game_tag else ""), ""):
        t = tpl.format(who=who, quote=quote, where=where) + emoji
        if len(t) <= 80:
            return t
    return t[:90]


def _match_theme(context_text, allowed=None):
    """Find the strongest matching SCENE_THEMES entry for the clip's transcript/chat/title."""
    low = context_text.lower()
    best_theme, best_hits = None, 0
    for theme in SCENE_THEMES:
        if allowed is not None and theme["name"] not in allowed:
            continue
        hits = sum(1 for kw in theme["keywords"] if re.search(rf"\b{re.escape(kw)}\b", low))
        if hits > best_hits:
            best_theme, best_hits = theme, hits
    return best_theme if best_hits >= 1 else None


def _extract_punchy_quote(transcript_text):
    """Pull a short, punchy 3-7 word spoken reaction from Whisper transcript if present."""
    if not transcript_text:
        return ""
    sentences = [s.strip() for s in re.split(r"[.!?]+", transcript_text) if s.strip()]
    best = ""
    for sent in sentences:
        words = re.findall(r"[A-Za-z0-9']+", sent)
        if 3 <= len(words) <= 7:
            low = sent.lower()
            if any(k in low for k in ("wait", "what", "no way", "bro", "oh my", "why", "how", "hold", "stop", "look", "actually", "literally")):
                return " ".join(words)
            if not best:
                best = " ".join(words)
    return best


def _pronoun_hint(transcript_text, chat_samples, source_title):
    """Detect pronoun cues in chat/transcript so LLM/fallback never misgenders."""
    low = f"{transcript_text} {' '.join(chat_samples)} {source_title}".lower()
    if re.search(r"\b(she|her|hers|girl|queen|lucia cosplay)\b", low):
        return "she/her (do NOT use he/him)"
    if re.search(r"\b(he|him|his)\b", low):
        return "he/him"
    return "neutral (use streamer @handle or gender-neutral wording; do NOT guess he/she)"


GAME_LABELS = {
    "gta5": "GTA 5", "rdr2": "Red Dead Redemption 2", "cyberpunk2077": "Cyberpunk 2077",
    "eldenring": "Elden Ring", "skyrim": "Skyrim", "spiderman": "Spider-Man",
    "valorant": "Valorant", "minecraft": "Minecraft", "fortnite": "Fortnite",
    "callofduty": "Call of Duty", "apex": "Apex Legends",
    "leagueoflegends": "League of Legends", "cs2": "Counter-Strike 2",
    "rainbow6": "Rainbow Six Siege",
}


def _game_label(game: str) -> str:
    """Readable game name for a non-GTA title instead of the word 'Stream'."""
    key = str(game or "").strip().lower()
    if key in ("gta6", "gta"):
        return "GTA 6"
    if key in GAME_LABELS:
        return GAME_LABELS[key]
    if not key or key in ("none", "other"):
        return "Stream"
    try:
        from ccf import viceprint
        profile = viceprint._GAME_BY_KEY.get(key)
        if profile:
            return profile["label"]
    except Exception:
        pass
    return " ".join(w.capitalize() for w in re.split(r"[^a-z0-9]+", key) if w) or "Stream"


def ground_to_clip(meta, words=None, chat_messages=None, source_title="", streamer="", game="gta6", kind=None, rank=1):
    """Ground an existing clip metadata dict to the actual Whisper transcript, chat, and stream title."""
    updated = dict(meta)
    transcript_text = " ".join(
        str(w.get("w") or w.get("word") or "").strip()
        for w in (words or [])
        if str(w.get("w") or w.get("word") or "").strip()
    ).strip()
    chat_samples = _clean_chat_samples(chat_messages)
    who = streamer.strip()
    clean_handle = who.lstrip("@") if who else ""

    context = " ".join(x for x in [transcript_text, " ".join(chat_samples), source_title] if x)
    is_gta6 = game in ("gta6", "gta")
    # SCENE_THEMES titles all say GTA 6 / Vice City; other games get the
    # game-neutral versions of the themes that fit any game.
    theme = _match_theme(context) if is_gta6 else _match_theme(context, allowed=GENERIC_THEME_TITLES)
    rnd = random.Random(rank + len(transcript_text))
    emoji = {"laugh": " 💀", "hype": " 🔥", "shock": " 😳", "game": " 🚨"}.get(kind, "")
    quote = _extract_punchy_quote(transcript_text)
    game_tag = "GTA 6" if is_gta6 else (_game_label(game) if game not in ("none", "") else "")
    if game_tag == "Stream":
        game_tag = ""
    if theme:
        if is_gta6:
            base_title = rnd.choice(theme["titles"])
        else:
            base_title = rnd.choice(GENERIC_THEME_TITLES[theme["name"]]).format(game=game_tag or "This Game")
        if clean_handle and clean_handle.lower() not in base_title.lower():
            updated["title"] = f"@{clean_handle}: {base_title}{emoji}"[:90]
        else:
            updated["title"] = f"{base_title}{emoji}"[:90]
    elif quote:
        updated["title"] = describe_quote_title(quote, clean_handle, game_tag, kind, emoji)

    # The comment sticker is a real viewer's chat message under their own
    # Twitch name, or nothing at all.
    real = pick_real_chat_comment(chat_messages, transcript_text, streamer)
    ig = {"text": real["text"], "username": real["username"], "time": "twitch chat",
          "likes": "", "verified": False} if real else None
    updated["ig_comment"] = ig
    tags = GTA6_TAGS if game in ("gta6", "gta") else GENERIC_TAGS
    credit_line = f"Credit: @{clean_handle} (go follow!)" if clean_handle else ""
    updated["description"] = "\n".join(
        x for x in [updated["title"], credit_line, "", " ".join(tags)] if x is not None
    )
    return updated
