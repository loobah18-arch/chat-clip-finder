#!/usr/bin/env python3
"""Hands-free Dual Mode Short generator for GTA 6:
  - Mode A (stream): Top streamer webcam stack + Instagram comment sticker
  - Mode B (viceprint): Unbranded 1:1-in-9:16 blur + kinetic 1-2 word popping captions

    python3 auto_clips.py                      # Dual Mode (auto-alternates & falls back)
    python3 auto_clips.py --mode viceprint     # Unbranded Viceprint formula
    python3 auto_clips.py --mode stream        # Streamer facecam stack
    python3 auto_clips.py --list               # Show what it would pick

Remembers what it already clipped in state/processed.json, so each run picks new videos.
Extra flags after `--` go straight to chat_clips.py (e.g. -- --emotes --layout stack).
"""
import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

from ccf import captions, discover, quality, sources

STATE = Path("state/processed.json")
EXIT_NO_CLIPS = 3
DISCLOSURE = (
    "AI-narrated fan-made highlight short. Footage is credited to its source below."
)
CREATOR_DISCLOSURE = (
    "Gaming Easter egg & secret highlight short. Original commentary and footage credited below."
)


def load_state() -> Dict[str, Any]:
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_state(state: Dict[str, Any]) -> None:
    STATE.parent.mkdir(parents=True, exist_ok=True)
    items = sorted(state.items(), key=lambda kv: kv[1].get("at", 0), reverse=True)[:500]
    _tmp = STATE.with_name(f"{STATE.name}.{os.getpid()}.tmp")
    _tmp.write_text(json.dumps(dict(items), indent=1, ensure_ascii=False), encoding="utf-8")
    os.replace(_tmp, STATE)


def _load_upload_history(history_path: Path = Path("upload_history.json")) -> List[Dict[str, Any]]:
    if not history_path.exists():
        return []
    try:
        data = json.loads(history_path.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []


def resolve_mode(requested_mode: str, history_path: Path = Path("upload_history.json")) -> str:
    """Daily/scheduled runs use stream mode (auto -> stream, Twitch-only).
    An explicit viceprint request from a hand run is honoured as asked."""
    return "viceprint" if str(requested_mode).lower() == "viceprint" else "stream"


GTA6_STREAK = 3  # GTA 6 uploads in a row before one other-game turn


def resolve_game(requested: str, history_path: Path = Path("upload_history.json")) -> str:
    """3:1 mix: GTA 6 three turns in four, other (non-GTA6) games the fourth.
    'Other' means the popular streamers in streamers.txt playing games other than GTA 6."""
    if requested and str(requested).lower() not in ("auto", ""):
        return requested
    records = _load_upload_history(history_path)
    def is_gta(rec):
        g = str(rec.get("game") or rec.get("game_name") or "").lower()
        if g:
            return g in ("gta6", "gta 6", "grand theft auto vi", "grand theft auto 6")
        # Older history has no game field: read it from the title. (Defaulting
        # every untagged upload to GTA 6 made every turn an 'other' turn.)
        return bool(re.search(r"gta\s?6|gta\s?vi|vice\s+city|lucia|leonida", str(rec.get("title", "")), re.I))
    # GTA 6 Shorts are what the channel's audience watches (Dec 2026: ~7.9K views
    # vs 1-5 for other games), so GTA 6 gets three turns in four: an "other"
    # turn only comes after three GTA 6 uploads in a row.
    recent = [r for r in records if str(r.get("status", "uploaded")) == "uploaded"][-GTA6_STREAK:]
    if len(recent) == GTA6_STREAK and all(is_gta(r) for r in recent):
        return "other"
    return "gta6"


def _uploaded_source_ids(records: List[Dict[str, Any]]) -> set:
    ids = set()
    for rec in records:
        src = str(rec.get("source_url") or "")
        mtw = re.search(r"twitch\.tv/videos/(\d+)", src)
        if mtw:
            ids.add(f"tw:{mtw.group(1)}")
            continue
        m = re.search(r"(?:v=|youtu\.be/|videos/)([A-Za-z0-9_-]{6,15})", src)
        if m:
            ids.add(f"yt:{m.group(1)}")
    return ids


def _seen_success_ids(state: Dict[str, Any], history_records: Optional[List[Dict[str, Any]]] = None) -> set:
    """Ids to skip: successful clips + uploaded sources. Failed attempts are
    NOT remembered forever, so a transient failure can be retried next run."""
    if history_records is None:
        history_records = _load_upload_history()
    return ({k for k, v in state.items() if isinstance(v, dict) and v.get("ok", False)}
            | _uploaded_source_ids(history_records))


def _is_dense_guide_speech(words: List[Dict[str, Any]], raw_dur: float) -> bool:
    """True when creator speaks clearly and steadily over the segment (~55+ WPM, natural pauses <=6.5s)."""
    min_words = max(42, int(max(10.0, float(raw_dur)) * 0.92))
    if len(words) < min_words:
        return False
    if float(words[0].get("s", 99.0)) > 6.5:
        return False
    prev_end = float(words[0].get("e", 0.0))
    for w in words[1:]:
        s = float(w.get("s", prev_end))
        if s - prev_end > 6.5:
            return False
        prev_end = max(prev_end, float(w.get("e", s)))
    if float(raw_dur) - prev_end > 8.0:
        return False
    return True


def _merge_twitch_fallback(
    candidates: List[Dict[str, Any]], failed_at: int, extra: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:
    """After a YouTube bot-block, try fresh Twitch candidates next and drop the
    remaining YouTube ones (the block is IP-wide, so they cannot succeed)."""
    return candidates[:failed_at] + list(extra) + [
        c for c in candidates[failed_at:] if c.get("platform") == "twitch"
    ]


def _twitch_fallback_candidates(
    seen_ids: set,
    limit: int = 8,
    streamers_file: str = "streamers.txt",
) -> List[Dict[str, Any]]:
    """Fetch Twitch VODs on demand when YouTube blocks the runner IP.

    Twitch needs no YouTube cookies or phone exit node, so it is the one source
    that still works when YouTube says 'Sign in to confirm you're not a bot'.
    """
    from ccf import viceprint

    if not (os.environ.get("TWITCH_CLIENT_ID") and os.environ.get("TWITCH_CLIENT_SECRET")):
        print("   (Twitch fallback needs TWITCH_CLIENT_ID + TWITCH_CLIENT_SECRET)", flush=True)
        return []

    try:
        _, tw_logins = discover.load_followed(streamers_file)
    except Exception:
        tw_logins = []

    seen = set(seen_ids)
    found: List[Dict[str, Any]] = []
    # Main game first, then the curated Easter-egg games.
    categories = ["Grand Theft Auto VI"] + [g["twitch_category"] for g in viceprint.VICEPRINT_GAMES]
    for category in dict.fromkeys(categories):
        try:
            cands = discover.twitch_top(category, n=20, logins=tw_logins)
        except Exception as exc:
            print(f"   ! Twitch fallback for {category!r} failed: {exc}", flush=True)
            continue
        for cand in cands:
            if cand["id"] in seen:
                continue
            if not viceprint.is_viceprint_twitch_candidate(cand.get("title", ""), strict_gameplay=False):
                continue
            profile = viceprint.detect_game(cand.get("title", "")) or {"key": "gta6"}
            cand["game"] = profile["key"]
            found.append(cand)
            seen.add(cand["id"])
            if len(found) >= limit:
                return found
    return found


def stream_clip_command(c: Dict[str, Any], sub: Path, game: str, top: int, whisper_model: str,
                        cookies: Optional[str], proxy: Optional[str], tdl: str,
                        require_cam: bool = True, passthru=()) -> List[str]:
    """The streamer-clip command (facecam stack), shared by normal and fallback runs."""
    cmd = [sys.executable, "chat_clips.py", "--url", c["url"],
           "--game", ("gta6" if game == "gta6" else c.get("game") or "none"), "--top", str(top),
           "--out", str(sub), "--credit", c["channel"] or "", "--layout", "stack",
           "--chat-delay", "4.0", "--before", "34", "--after", "18",
           "--whisper-model", whisper_model,
           # Never clip the "starting soon" / intro screen: the 16 Dec Short
           # came from 1:32-2:24 of a VOD (silent, no facecam).
           "--skip-start", "600"]
    # GTA 6 keeps the original chat-spike recipe that made the good clips.
    # Other games score only real reactions so random chatter cannot become
    # a spike (that is how the chess/OBS Short was chosen).
    if game != "gta6":
        cmd.append("--emotes")
    if c.get("game_windows"):
        # only look for chat spikes where viewers clipped this game
        cmd += ["--game-windows", ",".join(str(int(t)) for t in c["game_windows"])]
    cmd += ["--require-cam"] if require_cam else ["--no-require-cam"]
    if cookies:
        cmd += ["--cookies", str(cookies)]
    if proxy:
        cmd += ["--proxy", proxy]
    if c.get("platform") == "twitch":
        cmd += ["--tdl", tdl]
    cmd += list(passthru)
    return cmd


def _streamer_candidates_for_fallback(seen_ids: set, streamers_file: str = "streamers.txt",
                                      game: str = "gta6", limit: int = 8) -> List[Dict[str, Any]]:
    """Fresh English gameplay VODs from real Twitch streamers (NOT Viceprint secrets edits).

    Twitch is the one source that still works when YouTube blocks the runner IP,
    so the bot-block fallback switches to streamer clips with facecam + chat replay.
    """
    if not (os.environ.get("TWITCH_CLIENT_ID") and os.environ.get("TWITCH_CLIENT_SECRET")):
        print("   (Twitch streamer fallback needs TWITCH_CLIENT_ID + TWITCH_CLIENT_SECRET)", flush=True)
        return []
    try:
        _, tw_logins = discover.load_followed(streamers_file)
    except Exception:
        tw_logins = []
    try:
        vods = discover.twitch_top(game, n=30, logins=tw_logins)
    except Exception as exc:
        print(f"   ! Twitch streamer fallback lookup failed: {exc}", flush=True)
        return []
    found: List[Dict[str, Any]] = []
    seen = set(seen_ids)
    for c in vods:
        if c.get("id") in seen:
            continue
        if not discover.is_english_candidate(c.get("title", ""), c.get("language", "")):
            continue
        if discover.is_non_game_category(c.get("category")):
            continue
        if not discover.is_gta6_gameplay(c.get("title", ""), game,
                                         category_gta6=bool(c.get("category_gta6")),
                                         category=c.get("category", "")):
            continue
        if c.get("duration", 0) < 10 * 60:
            continue
        # Carry a verifiable game key into the clip command so footage is
        # checked for known games instead of silently skipping verification.
        if str(game).lower() != "gta6":
            c["game"] = discover.other_game_key(f"{c.get('title','')} {c.get('category','')}")
        found.append(c)
        seen.add(c["id"])
        if len(found) >= limit:
            break
    return found


def produce_streamer_fallback(out_dir: Path, state: Dict[str, Any], seen_ids: set,
                              game: str = "gta6", count: int = 1, top: int = 1,
                              min_views: int = 1000, cookies: Optional[str] = None,
                              proxy: Optional[str] = None, whisper_model: str = "small",
                              tdl: str = "TwitchDownloaderCLI", streamers_file: str = "streamers.txt",
                              require_cam: bool = True, passthru=()) -> List[Dict[str, Any]]:
    """Render real streamer clips from Twitch so the channel still gets a Short every day.

    Only facecam/chat-replay stream clips are made here -- never Viceprint edits.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    cands = _streamer_candidates_for_fallback(seen_ids, streamers_file=streamers_file, game=game)
    if not cands:
        print("   ⚠️ No fresh Twitch streamer VODs for the fallback.", flush=True)
        return []
    print(f"   🎥 Twitch streamer fallback: {len(cands)} VOD(s) (stream clips only, no Viceprint).", flush=True)
    posts: List[Dict[str, Any]] = []
    for n, c in enumerate(cands, 1):
        if len(posts) >= count:
            break
        sub = out_dir / f"fallback_{n:02d}_{c['id'].replace(':', '_')}"
        print(f"\n🎬 [Twitch Streamer {n}/{len(cands)}] {c.get('channel','')} | {c.get('title','')}\n   {c['url']}", flush=True)
        cmd = stream_clip_command(c, sub, game, top, whisper_model, cookies, proxy, tdl, require_cam, passthru)
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        tail: List[str] = []
        assert proc.stdout is not None
        for line in proc.stdout:
            print(line, end="", flush=True)
            tail.append(line)
            if len(tail) > 200:
                del tail[:100]
        rc = proc.wait()
        posts_file = sub / "posts.json"
        new = []
        if rc == 0 and posts_file.exists():
            new = [p for p in json.loads(posts_file.read_text(encoding="utf-8")) if quality.post_ok(p)]
        state[c["id"]] = {"title": c.get("title", ""), "channel": c.get("channel", ""),
                          "url": c["url"], "at": int(time.time()), "ok": bool(new), "mode": "stream"}
        save_state(state)
        if new:
            for post in new:
                post["source_url"] = c["url"]
                post["source_title"] = c.get("title", "")
                post["mode"] = "stream"
                post["game"] = "gta6" if str(game).lower() == "gta6" else (c.get("game") or "other")
            posts += new
        else:
            why = "low quality" if rc == 0 else f"exit {rc}"
            print(f"   ! streamer clip failed ({why}), trying next VOD...", flush=True)
    return posts


def produce_viceprint_short(
    out_dir: Path,
    state: Dict[str, Any],
    topic_id: Optional[str] = None,
    proxy: Optional[str] = None,
    cookies: Optional[str] = None,
    whisper_model: str = "small",
    list_only: bool = False,
    tdl: str = "TwitchDownloaderCLI",
    game: str = "gta6",
    count: int = 1,
    top: int = 1,
    min_views: int = 1000,
    streamers_file: str = "streamers.txt",
    passthru=(),
) -> List[Dict[str, Any]]:
    """Discovers game Easter eggs & secrets and renders unbranded Viceprint Shorts with synced visuals."""
    from ccf import gamecheck, render, viceprint

    out_dir.mkdir(parents=True, exist_ok=True)
    records = _load_upload_history()
    seen_ids = _seen_success_ids(state, records)
    print("🔎 Searching for game Easter eggs & hidden secrets for Viceprint mode...", flush=True)
    extra_q = topic_id.replace("_", " ").strip() if topic_id else None
    candidates = viceprint.discover_viceprint_candidates(
        count=20, seen_ids=seen_ids, cookies=cookies, proxy=proxy,
        extra_query=extra_q, history_records=records,
    )
    if not candidates:
        print("   ! No fresh Viceprint candidates found after filtering.", flush=True)
        return []

    print(f"\n{len(candidates)} Viceprint candidates ranked. Top 5:")
    for i, c in enumerate(candidates[:5], 1):
        mins = int(c["duration"] // 60) if c.get("duration") else "?"
        print(f"  {i:>2}. {c.get('views', 0):>9,} views  {mins:>3} min  {c.get('channel', '')[:20]:<20} | {c.get('title', '')[:58]}")

    if list_only:
        return []

    yt_blocked = False
    idx = 0
    while idx < len(candidates):
        cand = candidates[idx]
        idx += 1
        is_youtube = cand.get("platform") == "youtube"
        if yt_blocked and is_youtube:
            print(f"   ⏩ Skipping {cand['id']} (YouTube bot-blocks this runner IP; trying Twitch sources)", flush=True)
            continue

        cand_dir = out_dir / f"cand_{idx:02d}_{cand['id'].replace(':', '_')}"
        cand_dir.mkdir(parents=True, exist_ok=True)
        piece = cand_dir / "piece.mp4"
        print(f"\n🎬 [Viceprint Candidate {idx}/{len(candidates)}] {cand['title']}\n   {cand['url']}", flush=True)

        try:
            is_twitch = cand.get("platform") == "twitch"
            expected_game = cand.get("game") or (
                (viceprint.detect_game(cand.get("title", "")) or {}).get("key", "gta6")
            )
            game_profile = viceprint.detect_game(cand.get("title", ""), preferred_key=expected_game)
            game_hashtag = game_profile["hashtag"] if game_profile else "#Gaming"
            out_short = out_dir / f"viceprint_{cand['id'].replace(':', '_')}.mp4"
            use_path_a = False
            burst_clips: List[Path] = []
            words: List[Dict[str, Any]] = []
            raw_dur = 0.0
            egg_plan: Dict[str, Any] = {"chapter_title": "", "window_cues": [], "source": "twitch"}

            if not is_twitch:
                egg_plan = viceprint.plan_easter_egg_window(
                    cand["url"], cand.get("duration", 0), cand_dir,
                    title=cand.get("title", ""), target_len=52.0, cookies=cookies, proxy=proxy
                )
                start_s, end_s = egg_plan["start_s"], egg_plan["end_s"]
                ch_note = f" ({egg_plan['chapter_title']})" if egg_plan.get("chapter_title") else ""
                print(f"   🎯 Locked {egg_plan['source']} window {start_s:.1f}s -> {end_s:.1f}s{ch_note}", flush=True)
                print(f"   Downloading segment {start_s:.1f}s -> {end_s:.1f}s via cascading HD tiers...", flush=True)
                downloaded = sources.download_section(cand["url"], start_s, end_s, piece, cookies=cookies, proxy=proxy, tdl=tdl)
                ok_seg, reason, _ = viceprint.validate_gameplay_segment(downloaded)
                if not ok_seg:
                    raise RuntimeError(f"Segment rejected: {reason}")
                ok_game, game_reason = gamecheck.verify_clip(downloaded, expected_game=expected_game)
                if not ok_game:
                    raise RuntimeError(f"Segment rejected: {game_reason}")
                _, _, raw_dur = render.probe(downloaded)
                words = captions.transcribe(downloaded, model_size=whisper_model)
                print(f"   Transcribed {len(words)} spoken words in segment.", flush=True)
                use_path_a = _is_dense_guide_speech(words, raw_dur)
                burst_clips = [downloaded]
            else:
                windows = viceprint.pick_twitch_peak_segments(
                    cand["url"], cand.get("duration", 0), cand_dir, tdl=tdl, n_segments=8, seg_len=16.0
                )
                print(f"   Sampling {len(windows)} Twitch peak gameplay windows...", flush=True)
                cam_rejects = 0
                for b_i, (start_s, end_s) in enumerate(windows):
                    if len(burst_clips) >= 4:
                        break
                    burst_target = cand_dir / f"burst_{b_i:02d}.mp4"
                    print(f"   Downloading burst {b_i + 1}: {start_s:.1f}s -> {end_s:.1f}s...", flush=True)
                    dl_path = sources.download_section(cand["url"], start_s, end_s, burst_target, cookies=cookies, proxy=proxy, tdl=tdl)
                    ok_seg, reason, _ = viceprint.validate_gameplay_segment(dl_path)
                    if not ok_seg:
                        print(f"   ⚠️ Rejecting burst {b_i + 1}: {reason}", flush=True)
                        dl_path.unlink(missing_ok=True)
                        if any(tok in reason.lower() for tok in ("webcam", "facecam", "overlay")):
                            cam_rejects += 1
                            if cam_rejects >= 2:
                                for prev_clip in burst_clips:
                                    prev_clip.unlink(missing_ok=True)
                                burst_clips.clear()
                                raise RuntimeError("Persistent streamer webcam/overlay detected across multiple bursts; skipping VOD for clean Viceprint gameplay")
                        continue
                    ok_game, game_reason = gamecheck.verify_clip(dl_path, expected_game=expected_game)
                    if not ok_game:
                        print(f"   ⚠️ Rejecting burst {b_i + 1}: {game_reason}", flush=True)
                        dl_path.unlink(missing_ok=True)
                        continue
                    burst_clips.append(dl_path)

                if not burst_clips:
                    raise RuntimeError("No valid gameplay bursts passed validation")
                if len(windows) > 1 and len(burst_clips) < 2:
                    for prev_clip in burst_clips:
                        prev_clip.unlink(missing_ok=True)
                    burst_clips.clear()
                    raise RuntimeError("Insufficient distinct gameplay bursts (< 2 valid bursts); skipping to avoid repetitive 1-clip Short")
                words = []
                for bp in burst_clips:
                    try:
                        words.extend(captions.transcribe(bp, model_size=whisper_model))
                    except Exception:
                        continue
                try:
                    _, _, raw_dur = render.probe(burst_clips[0])
                except Exception:
                    raw_dur = 0.0

            if use_path_a:
                # Path A: Creator's own voice explaining that exact Easter egg on screen
                dur = captions.snap_speech_boundaries(words, min(raw_dur, 57.0), min_duration=26.0)
                focus_title = egg_plan.get("chapter_title") or cand["title"]
                print(f"   [Path A] Keeping synced creator voice ({len(words)} words) for '{focus_title}'; rendering {dur:.1f}s...", flush=True)
                render.render(
                    burst_clips[0], out_short, layout="viceprint", words=words,
                    hook="", credit="", progress_bar=True, require_cam=False,
                    duration=dur, caption_style="viceprint"
                )
                title = viceprint._clean_viceprint_title(focus_title, game_key=expected_game)
                desc = f"{title}\n\n{CREATOR_DISCLOSURE}\nSource: {cand['url']}\n\n#Shorts {game_hashtag} #EasterEggs #Gaming"
                tags = viceprint.build_viceprint_tags(title, game_key=expected_game)
                wc = len(words)
            else:
                # Path B: Studio AI voice strictly grounded in THIS chapter + transcript (no fabricated topics)
                if not viceprint.has_grounded_egg_context(
                    egg_plan.get("chapter_title", ""),
                    egg_plan.get("window_cues"),
                    words,
                    cand.get("title", ""),
                ):
                    raise RuntimeError("No chapter title or transcript context matching this clip; skipping to keep narration synced to visuals")
                budget_sec = max(24.0, min(46.0, raw_dur - 1.5)) if (len(burst_clips) == 1 and raw_dur > 0) else 42.0
                max_words = max(35, int(budget_sec * 2.2))
                grounded = viceprint.build_grounded_narration(
                    cand.get("title", ""),
                    cand.get("channel", ""),
                    words,
                    len(burst_clips),
                    is_muted=is_twitch,
                    history_records=records,
                    chapter_title=egg_plan.get("chapter_title", ""),
                    window_cues=egg_plan.get("window_cues"),
                    game_key=expected_game,
                    max_words=max_words,
                )
                print(f"   [Path B] Applying synced Viceprint narration for: '{grounded['title']}'", flush=True)
                narration_mp3 = cand_dir / "narration.mp3"
                n_words, dur = viceprint.synthesize_narration(grounded["script"], narration_mp3)
                jumpcut_vid = cand_dir / "jumpcut.mp4"
                keep_game_aud = not is_twitch  # mute Twitch chat/mic; keep clean game SFX when non-vocal
                cut_len = 0.0 if len(burst_clips) == 1 else 3.2
                viceprint.build_viceprint_jumpcuts(
                    burst_clips, dur + 0.5, jumpcut_vid, cut_sec=cut_len, keep_audio=keep_game_aud
                )
                try:
                    _, _, jc_dur = render.probe(jumpcut_vid)
                    if jc_dur > 1.0:
                        dur = min(dur, jc_dur)
                except Exception:
                    pass

                mixed_input = cand_dir / "mixed_input.mp4"
                viceprint.mix_viceprint_audio(
                    jumpcut_vid, narration_mp3, mixed_input, duration=dur, keep_game_audio=keep_game_aud
                )
                render.render(
                    mixed_input, out_short, layout="viceprint", words=n_words,
                    hook="", credit="", progress_bar=True, require_cam=False,
                    duration=dur, caption_style="viceprint"
                )
                title = grounded["title"]
                desc = f"{grounded['script']}\n\n{DISCLOSURE}\nSource: {cand['url']}\n\n#Shorts {game_hashtag} #EasterEggs #Gaming"
                tags = grounded["tags"]
                wc = len(n_words)

            state[cand["id"]] = {
                "title": cand["title"], "channel": cand.get("channel", ""),
                "url": cand["url"], "at": int(time.time()), "ok": True, "mode": "viceprint"
            }
            save_state(state)
            shutil.rmtree(cand_dir, ignore_errors=True)
            post = viceprint.create_viceprint_post(
                out_short, title=title, description=desc, tags=tags,
                words_count=wc, duration=dur, source_url=cand["url"]
            )
            (out_dir / "posts.json").write_text(json.dumps([post], indent=2, ensure_ascii=False), encoding="utf-8")
            return [post]
        except Exception as exc:
            err_str = str(exc)
            if is_youtube and discover.is_youtube_bot_block(err_str):
                # Viceprint is only made when YouTube fetching works. On a
                # bot-block, stop: never substitute a different kind of clip.
                print("   🛡️ YouTube bot-block on this runner IP; Viceprint stops here (no substitute clip).", flush=True)
                state[cand["id"]] = {"title": cand["title"], "url": cand["url"], "at": int(time.time()), "ok": False}
                save_state(state)
                shutil.rmtree(cand_dir, ignore_errors=True)
                return []
            print(f"   ! Candidate failed ({exc}); trying next candidate...", flush=True)
            state[cand["id"]] = {"title": cand["title"], "url": cand["url"], "at": int(time.time()), "ok": False}
            save_state(state)
            shutil.rmtree(cand_dir, ignore_errors=True)

    return []


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    passthru = []
    if "--" in argv:
        i = argv.index("--")
        argv, passthru = argv[:i], argv[i + 1:]
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--game", default="auto", help='"auto" = 3:1 GTA6 vs other games (default). Or set a specific game name.')
    p.add_argument("--count", type=int, default=1, help="how many new streams/videos to clip (default 1)")
    p.add_argument("--top", type=int, default=1, help="Shorts per stream/video (default 1)")
    p.add_argument("--min-views", type=int, default=1000)
    p.add_argument("--min-minutes", type=int, default=10)
    p.add_argument("--streamers", default="streamers.txt")
    p.add_argument("--out", default="clips")
    p.add_argument("--cookies")
    p.add_argument("--proxy")
    p.add_argument("--tdl", default="TwitchDownloaderCLI")
    p.add_argument("--mode", default="auto", choices=["auto", "stream", "viceprint"],
                   help="Dual Mode: 'auto' (alternates & falls back), 'stream' (facecam stack), 'viceprint' (unbranded secrets/gameplay)")
    p.add_argument("--topic", default=None, help="Viceprint topic id override (e.g. 'secret_workout')")
    p.add_argument("--whisper-model", default="small")
    p.add_argument("--list", action="store_true", help="only print what would be picked")
    a = p.parse_args(argv)

    # 3:1 mix by default: GTA 6 three turns in four, other games the fourth. Only followed/popular streamers from streamers.txt are clipped.
    original_game = a.game
    a.game = resolve_game(a.game)
    if str(original_game).lower() in ("auto",""):
        print(f"🎯 [Game mix] 3:1 GTA 6 mix selected game: {a.game}", flush=True)

    cookies = sources.find_cookies(a.cookies)
    proxy = a.proxy or os.environ.get("YOUTUBE_PROXY")
    state = load_state()

    out_root = Path(a.out)
    out_root.mkdir(parents=True, exist_ok=True)

    selected_mode = resolve_mode(a.mode)
    if a.mode == "auto":
        print(f"🔄 [Dual Mode] Auto-selected '{selected_mode}' based on upload history.", flush=True)

    if selected_mode == "viceprint":
        sub = out_root / "01_viceprint"
        posts = produce_viceprint_short(
            sub, state=state, topic_id=a.topic, proxy=proxy, cookies=cookies,
            whisper_model=a.whisper_model, list_only=a.list, tdl=a.tdl,
            game=a.game, count=a.count, top=a.top, min_views=a.min_views,
            streamers_file=a.streamers, passthru=passthru,
        )
        if a.list:
            return 0
        if not posts:
            # Viceprint only: never substitute a streamer clip in this path.
            print("\n⚠️ Viceprint produced nothing; no substitute clip is made in Viceprint mode.", flush=True)
        if posts:
            (out_root / "posts.json").write_text(json.dumps(posts, indent=2, ensure_ascii=False), encoding="utf-8")
            print(f"\n🎉 {len(posts)} Short rendered successfully. Saved to {out_root}/posts.json", flush=True)
            return 0
        print("\n⚠️ No eligible Short could be rendered.", flush=True)
        return EXIT_NO_CLIPS

    print(f"🔎 Looking for today's top {'GTA 6' if a.game == 'gta6' else a.game} streams and videos...", flush=True)
    stream_seen = _seen_success_ids(state)
    picks, ranked = discover.discover(a.game, a.count, a.min_minutes, a.min_views, stream_seen,
                                      cookies, proxy, a.streamers)
    if not picks and str(a.game).lower() == "other":
        # An "other" turn with no verified-game VOD from the saved streamers
        # must not cost the day: fall back to verified GTA 6 streams.
        print("   ⚠️ No verified other-game VOD today; falling back to GTA 6 streams.", flush=True)
        a.game = "gta6"
        picks, ranked = discover.discover(a.game, a.count, a.min_minutes, a.min_views, stream_seen,
                                          cookies, proxy, a.streamers)
    fallback_game = a.game
    print(f"\n{len(ranked)} new candidates passed the filters. Top 10:")
    for i, c in enumerate(ranked[:10], 1):
        mins = int(c["duration"] // 60) if c["duration"] else "?"
        tag = "ended stream" if c["live_status"] == "was_live" else "video"
        print(f"  {i:>2}. {(format(c['views'], ',') if c.get('views_known', True) else '?'):>9} views  {mins:>4} min  {tag:<12} {c['channel'][:22]:<22} | {c['title'][:60]}")

    if a.list:
        if not picks:
            print("\nNothing new in Stream mode; checking Dual Mode Viceprint fallback list:")
            produce_viceprint_short(out_root / "01_viceprint_preview", state=state, topic_id=a.topic,
                                    proxy=proxy, cookies=cookies, list_only=True)
        return 0

    all_posts, done = [], 0
    attempted = set()  # VODs already tried this run are not retried by the fallback
    if picks:
        candidates = ranked if ranked else picks
        yt_fail_streak = 0
        for n, c in enumerate(candidates, 1):
            if done >= a.count:
                break
            if yt_fail_streak >= 2 and c.get("platform") == "youtube":
                continue
            attempted.add(c["id"])
            sub = out_root / f"{done + 1:02d}_{c['id'].replace(':', '_')}"
            print(f"\n🎬 [Short {done + 1}/{a.count} - Candidate {n}/{len(candidates)}] {c['channel']} | {c['title']}\n   {c['url']}", flush=True)
            cmd = stream_clip_command(c, sub, a.game, a.top, a.whisper_model,
                                      cookies, proxy, a.tdl, require_cam=True, passthru=passthru)
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
            tail: List[str] = []
            assert proc.stdout is not None
            for line in proc.stdout:
                print(line, end="", flush=True)
                tail.append(line)
                if len(tail) > 200:  # keep a short tail; enough to spot a block at the end
                    del tail[:100]
            rc = proc.wait()
            output = "".join(tail)
            posts_file = sub / "posts.json"
            new = []
            if rc == 0 and posts_file.exists():
                new = [p for p in json.loads(posts_file.read_text(encoding="utf-8")) if quality.post_ok(p)]
            state[c["id"]] = {"title": c["title"], "channel": c["channel"], "url": c["url"],
                              "at": int(time.time()), "ok": bool(new), "mode": "stream"}
            save_state(state)
            if new:
                for post in new:
                    post["source_url"] = c["url"]
                    post["source_title"] = c["title"]
                    post["mode"] = "stream"
                    post["game"] = "gta6" if str(a.game).lower() == "gta6" else (c.get("game") or "other")
                all_posts += new
                done += 1
            else:
                if rc == 0:
                    print("   ! candidate failed quality gate, trying next...", flush=True)
                if rc != 0 and c.get("platform") == "youtube":
                    blocked = discover.is_youtube_bot_block(output)
                    yt_fail_streak = 2 if blocked else yt_fail_streak + 1
                    if yt_fail_streak >= 2:
                        print("   🛡️ YouTube bot-block in stream mode; fast-forwarding past YouTube candidates to Twitch.", flush=True)
                elif c.get("platform") == "youtube":
                    yt_fail_streak = 0
                print(f"   ! skipped (exit {rc}), trying next candidate...", flush=True)

    if not all_posts:
        # Last resort, never skip a day: fresh Twitch streamer clips (no Viceprint).
        print("\n⚠️ Still nothing; forcing a Twitch streamer clip so today still has a Short...", flush=True)
        fallback_seen = _seen_success_ids(state) | attempted
        all_posts = produce_streamer_fallback(
            out_root / "01_streamer_fallback", state, fallback_seen,
            game=a.game, count=a.count, top=a.top, min_views=a.min_views,
            cookies=cookies, proxy=proxy, whisper_model=a.whisper_model,
            tdl=a.tdl, streamers_file=a.streamers, require_cam=True, passthru=passthru,
        )
        if not all_posts and str(a.game).lower() != "gta6":
            # No facecam-stack clip from another game today: try GTA 6 streams
            # (still facecam + gameplay). The gameplay-only layout is never
            # used -- it produced the silent, cam-less 16 Dec Short.
            print("\n⚠️ No proper other-game clip; trying GTA 6 streams (facecam layout).", flush=True)
            all_posts = produce_streamer_fallback(
                out_root / "02_streamer_fallback_gta6", state, _seen_success_ids(state) | attempted,
                game="gta6", count=a.count, top=a.top, min_views=a.min_views,
                cookies=cookies, proxy=proxy, whisper_model=a.whisper_model,
                tdl=a.tdl, streamers_file=a.streamers, require_cam=True, passthru=passthru,
            )
        elif not all_posts:
            # A GTA 6 turn with no moment PROVEN to be GTA 6 must not cost the
            # day (23 Dec: zero uploads). Post a verified other-game clip instead.
            print("\n⚠️ No proven GTA 6 clip today; making a verified other-game Short so the day still gets one.", flush=True)
            all_posts = produce_streamer_fallback(
                out_root / "02_streamer_fallback_other", state, _seen_success_ids(state) | attempted,
                game="other", count=a.count, top=a.top, min_views=a.min_views,
                cookies=cookies, proxy=proxy, whisper_model=a.whisper_model,
                tdl=a.tdl, streamers_file=a.streamers, require_cam=True, passthru=passthru,
            )

    if not all_posts:
        # Final pass so the day is never empty: stream title/category may confirm
        # GTA 6, but footage that names another game on screen is still rejected.
        print("\n⚠️ Nothing passed the strict check; last pass with metadata-confirmed GTA 6.", flush=True)
        os.environ["CCF_RELAX_GAMECHECK"] = "1"
        try:
            all_posts = produce_streamer_fallback(
                out_root / "03_streamer_fallback_relaxed", state, _seen_success_ids(state) | attempted,
                game="gta6", count=a.count, top=a.top, min_views=a.min_views,
                cookies=cookies, proxy=proxy, whisper_model=a.whisper_model,
                tdl=a.tdl, streamers_file=a.streamers, require_cam=True, passthru=passthru,
            )
        finally:
            os.environ.pop("CCF_RELAX_GAMECHECK", None)

    if not all_posts:
        print("\n⚠️ No usable Shorts could be generated today.", flush=True)
        return EXIT_NO_CLIPS

    (out_root / "posts.json").write_text(json.dumps(all_posts, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n🎉 {len(all_posts)} Shorts saved. Titles in {out_root}/posts.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
