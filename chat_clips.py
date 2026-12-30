#!/usr/bin/env python3
"""
chat-clips: let chat (or the audio) find the best moments of a stream, then turn them into
ready-to-post vertical Shorts / Reels / TikToks: word-by-word captions, hook title, facecam stack.

Usage:
    python3 chat_clips.py <chat.json | Twitch URL | YouTube URL> [options]

Sources:
    chat.json                 TwitchDownloader chat file, or a yt-dlp *.live_chat.json (YouTube)
    --url <link>              Twitch VOD or YouTube video / past live stream: chat and clips are
                              downloaded automatically (YouTube uses your cookies file)
    --vod <ID/URL>            (old name for --url, Twitch)
    --video <file.mp4>        Cut from a local video you already have
    --no-chat                 Find moments from loudness spikes instead (gameplay videos, trailers)
    --cookies <file>          YouTube cookies (default: youtube_cookies.txt / cookies.txt here)
    --proxy <url>             Proxy for YouTube (or $YOUTUBE_PROXY)

Finding moments:
    --game <gta6|none>        Game-tuned reactions & titles (default: gta6)
    --emotes                  Count only reaction messages (LMAO, KEKW, 💀, WTF, WASTED...), weighted
    --min-score <n>           Minimum spike multiplier (default 1.0)
    --top <n>                 Number of clips (default 5)
    --before / --after <s>    Seconds before / after the spike (default 20 / 10)
    --gap <s>                 Minimum seconds between clips (default 90)
    --bucket <s>              Counting window (default 10)
    --skip-start / --skip-end <s>  Ignore "Starting soon" / ending screen (default 120 / 60)

Making the Short:
    --layout <auto|stack|viceprint|gameplay|blur|crop>   (default stack; viceprint = unbranded 1:1 on blur)
    --cam <auto|top-left|top-right|bottom-left|bottom-right>   Webcam position (default auto-detect)
    --captions <ig-comment|word|viceprint|on|off>   Caption mode
    --whisper-model <name>    tiny / base / small / medium (default small)
    --lang <code>             Spoken language, e.g. en, hi (default: auto-detect)
    --hook <text>             Fixed hook title for every clip (default: picked per clip from chat)
    --credit <name>           Streamer name shown on screen and in the description
    --out <dir>               Output folder (default clips)
    --tdl <path>              TwitchDownloaderCLI path
    --dry-run                 Only find moments and write moments.json
"""

import argparse
import json
import math
import os
import re
import sys
from pathlib import Path

from ccf import chat as chatmod
from ccf import gamecheck, quality, sources, titles
from ccf.timefmt import hms


def format_hms(seconds):
    return hms(seconds)


def calculate_median(arr):
    if not arr:
        return 0
    s = sorted(arr)
    return s[len(s) // 2]


def parse_args(argv=None):
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("source", nargs="?")
    p.add_argument("-h", "--help", action="store_true")
    p.add_argument("--url"); p.add_argument("--vod"); p.add_argument("--video")
    p.add_argument("--no-chat", action="store_true")
    p.add_argument("--cookies"); p.add_argument("--proxy")
    p.add_argument("--game", default="gta6")
    p.add_argument("--emotes", "--filter-emotes", action="store_true")
    p.add_argument("--min-score", type=float, default=1.0)
    p.add_argument("--top", type=int, default=5)
    p.add_argument("--before", type=int, default=20)
    p.add_argument("--after", type=int, default=10)
    p.add_argument("--chat-delay", type=float, default=0.0, help="Stream latency compensation in seconds (default 0.0)")
    p.add_argument("--gap", type=int, default=90)
    p.add_argument("--bucket", type=int, default=10)
    p.add_argument("--skip-start", type=int, default=120)
    p.add_argument("--skip-end", type=int, default=60)
    p.add_argument("--layout", default="stack", choices=["auto", "stack", "gameplay", "viceprint", "blur", "crop"])
    p.add_argument("--require-cam", action="store_true", default=True, help="skip candidate if no webcam detected")
    p.add_argument("--no-require-cam", dest="require_cam", action="store_false")
    p.add_argument("--cam", default="auto", choices=["auto", "top-left", "top-right", "bottom-left", "bottom-right"])
    p.add_argument("--captions", default="ig-comment", choices=["ig-comment", "word", "viceprint", "on", "off"])
    p.add_argument("--whisper-model", default="small")
    p.add_argument("--lang")
    p.add_argument("--hook", default="")
    p.add_argument("--credit", default="")
    p.add_argument("--out", default="clips")
    p.add_argument("--min-height", type=int, default=720, help="Minimum source video height (default 720)")
    p.add_argument("--source-title", default="",
                   help="source stream/video title, used as game evidence and for the other-game veto")
    p.add_argument("--source-verified", action="store_true",
                   help="source category/title was already verified as the target --game")
    p.add_argument("--game-windows", default="",
                   help="comma-separated VOD seconds where viewers clipped this game; spikes must be near one")
    p.add_argument("--window-radius", type=int, default=600,
                   help="how far (s) a spike may be from a --game-windows point (default 600)")
    p.add_argument("--tdl")
    p.add_argument("--dry-run", action="store_true")
    a, unknown = p.parse_known_args(argv)
    if a.help or (not a.source and not a.url and not a.vod and not (a.no_chat and a.video)):
        print(__doc__)
        sys.exit(0 if a.help else 1)
    if unknown:
        print(f"Error: unknown option(s): {' '.join(unknown)}  (see --help)", file=sys.stderr)
        sys.exit(2)
    a.url = a.url or a.vod
    a.game_windows = [int(float(x)) for x in str(a.game_windows or "").split(",") if x.strip()]
    if a.source and sources.kind_of(a.source) in ("youtube", "twitch") and not Path(a.source).exists():
        a.url, a.source = a.url or a.source, None
    return a


def resolve_tdl(custom_path=None):
    import os
    if custom_path:
        return custom_path
    for p in ("./TwitchDownloaderCLI", "./TwitchDownloaderCLI.exe"):
        if os.path.exists(p):
            return p
    return "TwitchDownloaderCLI.exe" if sys.platform == "win32" else "TwitchDownloaderCLI"


def bucket_counts(a, messages, length):
    nb = math.ceil(length / a.bucket) + 1
    counts = [0] * nb
    use_weights = a.emotes
    for m in messages:
        i = int(m["t"] // a.bucket)
        if i >= nb:
            continue
        if use_weights:
            w, _ = chatmod.classify(m["text"], a.game)
            counts[i] += w
        else:
            counts[i] += 1
    if use_weights:
        counts = [round(c, 2) for c in counts]
    return counts


MUSIC_RE = re.compile(r"\b(beat|beats|song|songs|music|banger|track|album|lyrics|vibe|vibes|verse|rap|rapper|"
                      r"producer|instrumental|remix|cypher|mv|music video)\b", re.I)


def music_share(messages, t, bucket):
    """Share of chat in a spike that is about music (a song/beat/music video on stream)."""
    if not messages:
        return 0.0
    win = [m for m in messages if (t - 15) <= m["t"] <= (t + bucket + 15)]
    if not win:
        return 0.0
    return sum(1 for m in win if MUSIC_RE.search(m.get("text", ""))) / len(win)


def near_window(t, windows, radius):
    return not windows or any(abs(t - w) <= radius for w in windows)


def find_peaks(a, counts, messages=None):
    nb = len(counts)
    around = max(1, round(300 / a.bucket))
    scores = []
    for i in range(nb):
        base = calculate_median(counts[max(0, i - around): min(nb, i + around + 1)])
        scores.append(counts[i] / (base + 1.0))
    first_ok = math.ceil(a.skip_start / a.bucket) if nb * a.bucket > (a.skip_start + a.skip_end) * 3 else 0
    last_ok = nb - 1 - (math.ceil(a.skip_end / a.bucket) if first_ok else 0)
    peaks = []
    for idx in sorted(range(nb), key=lambda i: scores[i], reverse=True):
        if len(peaks) >= a.top:
            break
        if counts[idx] < 5 or scores[idx] < a.min_score or not (first_ok <= idx <= last_ok):
            continue
        t = idx * a.bucket
        if any(abs(p["t"] - t) < a.gap for p in peaks):
            continue
        # Other games: the spike must sit where viewers clipped that game,
        # not in a Just Chatting / music part of the same VOD.
        if not near_window(t, getattr(a, "game_windows", []), getattr(a, "window_radius", 600)):
            continue
        # Chat hyping a song or beat is a music-video reaction, not a gameplay moment.
        if music_share(messages, t, a.bucket) >= 0.08:
            continue
        msgs = counts[idx]
        peaks.append({"t": t, "msgs": int(msgs) if float(msgs).is_integer() else msgs, "score": round(scores[idx], 1)})
    peaks.sort(key=lambda p: p["t"])
    return peaks


def ascii_graph(counts, total_length):
    bars = " ▁▂▃▄▅▆▇█"
    per = max(1, math.ceil(len(counts) / 60))
    cols = [max(counts[k * per:(k + 1) * per] or [0]) for k in range(math.ceil(len(counts) / per))]
    top = max(cols) if cols and max(cols) > 0 else 1
    g = "".join(bars[min(8, round(c / top * 8))] for c in cols)
    end = hms(total_length)
    return f"{g}\n0:00:00{' ' * max(1, len(cols) - len(end) - 7)}{end}"


def main(argv=None):
    a = parse_args(argv)
    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    tdl = resolve_tdl(a.tdl)
    info = {"title": "", "channel": "", "duration": 0.0}

    # 1. Signal: chat (file or downloaded) or loudness
    messages, length, chat_file = [], 0.0, None
    if a.source:
        chat_file = Path(a.source)
        if not chat_file.exists():
            print(f"Error: Chat file not found: {chat_file}", file=sys.stderr)
            sys.exit(1)
    elif a.url and not a.no_chat:
        print(f"💬 Downloading chat replay for {a.url} ...", flush=True)
        chat_file = sources.fetch_chat(a.url, out_dir, a.cookies, a.proxy, tdl)
        if not chat_file:
            print("   ! This video has no chat replay. Falling back to loudness spikes (--no-chat).", flush=True)
            a.no_chat = True

    if chat_file and not a.no_chat:
        try:
            messages, length = chatmod.load_chat(chat_file)
        except Exception as e:
            print(f"Error reading chat from {chat_file}: {e}", file=sys.stderr)
            sys.exit(1)
        if a.emotes:
            messages_used = [m for m in messages if chatmod.classify(m["text"], a.game)[0] > 0]
        else:
            messages_used = messages
        if not messages_used:
            print("Error: No messages matched reaction emotes/keywords. Try without --emotes." if a.emotes
                  else "Error: No chat messages found. Is this a TwitchDownloader / YouTube live-chat file?",
                  file=sys.stderr)
            sys.exit(1)
        counts = bucket_counts(a, messages_used, length)
        peak_messages = messages
        label = f"{len(messages_used)} chat messages" + (" (reaction filter active)" if a.emotes else "")
    else:
        from ccf import audio
        src = a.video or a.url
        if not src:
            print("Error: --no-chat needs --video or --url", file=sys.stderr)
            sys.exit(1)
        print("🔊 Finding moments from loudness spikes ...", flush=True)
        aud = sources.download_audio(src, out_dir / "audio", a.cookies, a.proxy)
        counts = audio.loudness_buckets(aud, a.bucket)
        length = len(counts) * a.bucket
        label = "audio loudness (no chat)"
        peak_messages = None

    peaks = find_peaks(a, counts, peak_messages)
    if not peaks and a.game_windows:
        print(f"   ! no chat spike near the {len(a.game_windows)} clipped {a.game} moments of this VOD", flush=True)
    print(f"\n💬 {label}, ⏱ {hms(length)} of stream\n")
    print(ascii_graph(counts, length) + "\n")
    if not peaks:
        print(f"No moments reached the minimum multiplier threshold of {a.min_score}x. Try lowering --min-score.")
        sys.exit(0)

    # 2. Name things
    streamer = a.credit or (chatmod.streamer_name(chat_file) if chat_file else "")
    if a.url and not a.dry_run and (not streamer or not info.get("title")):
        info = sources.video_info(a.url, a.cookies, a.proxy)
        if not streamer:
            streamer = info.get("channel", "")

    print("Top Moments:")
    moments = []
    for i, p in enumerate(peaks):
        nominal_t = max(0.0, p["t"] - a.chat_delay)
        start = max(0, int(nominal_t - a.before) if float(nominal_t).is_integer() else round(nominal_t - a.before, 2))
        end = int(nominal_t + a.after) if float(nominal_t).is_integer() else round(nominal_t + a.after, 2)
        kind, phrase = chatmod.top_reaction(messages, p["t"] - 5, p["t"] + a.bucket + 10, a.game) if messages else (None, "")
        spike_chats = [msg for msg in messages if (p["t"] - 10) <= msg["t"] <= (p["t"] + a.bucket + 15)] if messages else []
        meta = titles.make(i + 1, kind, phrase, streamer, a.game, a.hook)
        clip_file = f"clip_{i + 1:02d}.mp4"
        spike_info = f"#{i + 1}  {hms(nominal_t)}" + (f" (chat spike {hms(p['t'])})" if a.chat_delay > 0 else "")
        print(f"{spike_info}  {p['msgs']} msgs in {a.bucket}s  ({p['score']}x normal)  "
              f"-> clip {hms(start)} to {hms(end)}" + (f"  [{kind}]" if kind else ""))
        moments.append({"rank": i + 1, "t": p["t"], "nominalEvent": nominal_t, "chatDelay": a.chat_delay,
                        "timestamp": hms(nominal_t), "chatTimestamp": hms(p["t"]), "msgs": p["msgs"],
                        "score": p["score"], "start": start, "end": end, "clipStart": hms(start),
                        "clipEnd": hms(end), "duration": end - start, "clipFile": clip_file,
                        "reaction": kind, "chatPhrase": phrase, "chatMessages": spike_chats[:40], **meta})

    with open(out_dir / "moments.json", "w", encoding="utf-8") as f:
        json.dump(moments, f, indent=2, ensure_ascii=False)
    print(f"\n✅ Saved moment data to {out_dir / 'moments.json'}.")

    if a.dry_run:
        print("Dry run requested; skipping video cutting.")
        sys.exit(0)
    if not a.url and not a.video:
        print("To cut video clips, provide --url <Twitch/YouTube link> or --video <local.mp4>")
        sys.exit(0)

    # 3. Cut + render
    from ccf import audio, captions, render
    posts = []
    for m in moments:
        out_path = out_dir / m["clipFile"]
        piece = out_dir / f"piece_{m['rank']}.mp4"
        print(f"\n✂️  #{m['rank']} {m['clipStart']} -> {m['clipEnd']}  \"{m['hook']}\"", flush=True)
        if a.video:
            sources.download_section(a.video, m["start"], m["end"], piece)
        else:
            sources.download_section(a.url, m["start"], m["end"], piece, a.cookies, a.proxy, tdl)

        # Probe piece resolution and enforce minimum quality (>= 720p)
        src_w, src_h, _ = render.probe(piece)
        if a.min_height and src_h < a.min_height:
            print(f"   ! skipping candidate: resolution {src_w}x{src_h} is below minimum {a.min_height}p", flush=True)
            piece.unlink(missing_ok=True)
            continue

        # Never publish a browser, social feed or someone else's video.
        ok_screen, screen_reason = gamecheck.screen_is_gameplay(piece)
        if not ok_screen:
            print(f"   ! skipping candidate: {screen_reason}", flush=True)
            piece.unlink(missing_ok=True)
            continue

        # Prove the footage is the claimed game. GTA 6 keeps its recipe; any
        # other game needs evidence from THIS moment: the game's name on screen,
        # or viewers' clips of that game right around it (--game-windows).
        # Metadata alone (VOD chapters/title cover the whole stream) is not enough.
        if a.game and a.game != "none" and gamecheck.resolve_game_profile(a.game) is None:
            print(f"   ! skipping candidate: no way to verify {a.game!r} footage", flush=True)
            piece.unlink(missing_ok=True)
            continue
        if gamecheck.resolve_game_profile(a.game) is not None:
            # Every game, GTA 6 included, needs proof from THIS moment: the game
            # on screen, or viewers' clips of it nearby. (A "GTA 6 after" stream
            # title once let another game's footage go out as GTA 6.)
            # Last-resort pass (CCF_RELAX_GAMECHECK=1): metadata may confirm the
            # game, but anything showing another game on screen is still rejected.
            strict = not a.game_windows and os.environ.get("CCF_RELAX_GAMECHECK") != "1"
            meta_extra = a.source_title or ""
            if a.source_verified:
                profile = gamecheck.resolve_game_profile(a.game)
                if profile:
                    meta_extra = f"category: {profile['label']}\n{meta_extra}"
            ok_game, game_reason = gamecheck.verify_clip(
                piece, require_screen_text=strict, expected_game=a.game,
                extra_meta=meta_extra, verified_source=a.source_verified,
            )
            if not ok_game and a.game_windows and "footage is" not in game_reason:
                ok_game, game_reason = True, "inside a stretch viewers clipped as " + a.game
            if not ok_game:
                print(f"   ! skipping candidate: footage check failed ({game_reason})", flush=True)
                piece.unlink(missing_ok=True)
                continue

        # Early check for webcam if required to avoid wasted whisper and render time
        if a.layout == "viceprint":
            a.require_cam = False

        if a.require_cam:
            layout, cam = render.choose_layout(a.layout, a.cam, piece, src_w, src_h, require_cam=True)
            if not layout:
                print(f"   ! skipping candidate: no webcam detected (require-cam active)", flush=True)
                piece.unlink(missing_ok=True)
                continue

        # 1. Audio peak alignment around nominal climax
        climax_offset = max(0.0, float(m["nominalEvent"]) - float(m["start"]))
        peak_sec, peak_db = audio.find_audio_peak(piece, target_offset=climax_offset, window_radius=4.5)
        print(f"   🔊 Audio peak aligned at {peak_sec:.1f}s ({peak_db:.1f} dB RMS)", flush=True)

        # 2. Whisper transcription
        words = captions.transcribe(piece, a.whisper_model, a.lang) if a.captions != "off" else []

        # 2b. Ground title & IG comment to actual spoken words, spike chat, and stream title
        m.update(titles.ground_to_clip(
            m,
            words=words,
            chat_messages=m.get("chatMessages"),
            source_title=info.get("title", ""),
            streamer=streamer,
            game=a.game,
            kind=m.get("reaction"),
            rank=m.get("rank", 1),
        ))

        # 3. Sentence & speech boundary snapping
        snapped_dur = captions.snap_speech_boundaries(words, m["duration"]) if words else m["duration"]
        if snapped_dur < m["duration"]:
            print(f"   ✂️ Snapped to natural speech boundary: {snapped_dur:.1f}s (trimmed {m['duration'] - snapped_dur:.1f}s)", flush=True)

        # 4. Highlight accuracy & coherence score
        coherence = chatmod.score_moment(words, peak_db, snapped_dur)
        print(f"   🎯 Highlight accuracy & coherence score: {coherence}/100", flush=True)
        if not quality.moment_ok(coherence, peak_db, snapped_dur):
            print(f"   ! skipping candidate: low quality (score {coherence}, audio {peak_db:.1f} dB)", flush=True)
            piece.unlink(missing_ok=True)
            continue

        if a.captions == "viceprint" or a.layout == "viceprint":
            caption_style = "viceprint"
        elif a.captions == "word":
            caption_style = "word"
        elif a.captions == "off":
            caption_style = "off"
        else:
            caption_style = "ig-comment"

        ig_comment = m.get("ig_comment")
        if caption_style == "ig-comment" and ig_comment:
            print(f"   💬 Instagram comment sticker: \"{ig_comment['text']}\" (@{ig_comment['username']})", flush=True)

        r = render.render(piece, out_path, a.layout, a.cam, words, m["hook"],
                          "" if caption_style == "viceprint" else m["credit"],
                          require_cam=a.require_cam, duration=snapped_dur,
                          ig_comment=ig_comment, caption_style=caption_style)
        piece.unlink(missing_ok=True)
        if not r or not r.get("layout"):
            print(f"   ! skipping candidate: render failed or no webcam detected", flush=True)
            continue
        print(f"   ✅ {out_path}  ({r['layout']} layout, {len(words)} caption words)")
        posts.append({"file": str(out_path), "title": m["title"], "description": m["description"],
                      "tags": m["tags"], "layout": r["layout"],
                      "mode": "viceprint" if r["layout"] == "viceprint" else "stream",
                      "coherence_score": coherence,
                      "audio_peak_db": round(peak_db, 1), "snapped_duration": snapped_dur})

    if not posts:
        print("   ! no usable clips: every candidate was skipped", flush=True)
        sys.exit(3)

    with open(out_dir / "posts.json", "w", encoding="utf-8") as f:
        json.dump(posts, f, indent=2, ensure_ascii=False)
    print(f"\n🎉 Finished! {len(posts)} Shorts in {out_dir}/ (titles + captions in posts.json)")


if __name__ == "__main__":
    main()
