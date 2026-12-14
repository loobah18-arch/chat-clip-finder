"""Where the stream comes from: Twitch VODs, YouTube videos / past live streams, or a local file.

YouTube needs a cookies file to get past "Sign in to confirm you're not a bot" (always on GitHub's
servers). The file is found the ClipKaro way: --cookies, then $YOUTUBE_COOKIES_FILE, then
youtube_cookies.txt / cookies.txt / any *cookies*.txt in the working folder (newest first).
An optional proxy (--proxy or $YOUTUBE_PROXY) helps when the runner's IP is blocked anyway.
"""
import glob
import html
import os
import re
import shutil
import subprocess
import sys
import uuid
from pathlib import Path
from typing import Any, Dict, List, Optional

YT_RE = re.compile(r"(youtube\.com|youtu\.be)/", re.I)
TWITCH_RE = re.compile(r"(twitch\.tv/videos/|^\d{6,}$)", re.I)
_tdl_video_broken = False


def kind_of(url):
    if not url:
        return None
    if YT_RE.search(url):
        return "youtube"
    if TWITCH_RE.search(url.strip()):
        return "twitch"
    if Path(url).exists():
        return "file"
    return "ytdlp"  # anything else yt-dlp understands (Kick, X, ...)


def find_cookies(explicit=None):
    for p in (explicit, os.environ.get("YOUTUBE_COOKIES_FILE")):
        if p and Path(p).is_file():
            return str(p)
    named = [p for p in ("youtube_cookies.txt", "cookies.txt") if Path(p).is_file()]
    if named:
        return named[0]
    found = sorted((p for p in glob.glob("*cookies*.txt") if Path(p).is_file()),
                   key=lambda p: -Path(p).stat().st_mtime)
    return found[0] if found else None


def _subprocess_env(use_proxy: Optional[str] = None):
    env = os.environ.copy()
    existing_no = env.get("NO_PROXY", "")
    local_bypass = "127.0.0.1,localhost"
    env["NO_PROXY"] = f"{existing_no},{local_bypass}" if existing_no else local_bypass
    env["no_proxy"] = env["NO_PROXY"]
    if use_proxy and use_proxy.startswith("http"):
        env["http_proxy"] = use_proxy
        env["https_proxy"] = use_proxy
    return env


def _ytdlp_base(cookies=None, proxy=None, client=None, pot=True, no_cookies=False):
    exe = shutil.which("yt-dlp")
    cmd = [exe] if exe else [sys.executable, "-m", "yt_dlp"]
    cmd += ["-v", "--no-warnings", "--no-playlist", "--retries", "3", "--fragment-retries", "5", "--socket-timeout", "45"]
    if shutil.which("node"):
        cmd += ["--js-runtimes", "node", "--remote-components", "ejs:github"]

    yt_args = []
    if client:
        yt_args.append(f"player_client={client}")

    is_web_client = any(k in (client or "web") for k in ("web", "tv", "safari"))
    po_token = os.environ.get("YT_PO_TOKEN")
    visitor_data = os.environ.get("YT_VISITOR_DATA")
    if pot and is_web_client:
        if po_token and visitor_data:
            yt_args.append(f"po_token=web.gvs+{po_token}")
            yt_args.append(f"visitor_data={visitor_data}")
        else:
            bgutil_url = os.environ.get("BGUTIL_BASE_URL", "http://127.0.0.1:4416")
            cmd += ["--extractor-args", f"youtubepot-bgutilhttp:base_url={bgutil_url}"]

    if yt_args:
        cmd += ["--extractor-args", f"youtube:{';'.join(yt_args)}"]

    if not no_cookies:
        cookies_file = find_cookies(cookies)
        if cookies_file:
            cmd += ["--cookies", cookies_file]
    else:
        cmd += ["--no-cookies"]

    proxy = proxy or os.environ.get("YOUTUBE_PROXY")
    if proxy:
        cmd += ["--proxy", proxy]

    return cmd


def _run(cmd, what, timeout=300, env=None):
    def _redact(c):
        if c.startswith("--cookies"):
            return "--cookies [REDACTED]"
        c = re.sub(r"(po_token=)[^;\s]+", r"\1[REDACTED]", c)
        return re.sub(r"(visitor_data=)[^;\s]+", r"\1[REDACTED]", c)
    logged_cmd = [_redact(c) for c in cmd]
    print(f"   $ {' '.join(logged_cmd)} ... ({what})", flush=True)
    try:
        res = subprocess.run(cmd, timeout=timeout, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"{what} timed out after {timeout}s.")
    if res.returncode != 0:
        err_lines = [line for line in (res.stdout or "").splitlines() if line.strip()]
        err_msg = next((line for line in err_lines if "ERROR:" in line), err_lines[-1] if err_lines else f"exit {res.returncode}")
        print(f"   ❌ Output snippet from failed {what} (exit {res.returncode}):\n      {err_msg}", flush=True)
        raise RuntimeError(f"{what} failed (exit {res.returncode}): {err_msg}")


def fetch_chat(url, out_dir, cookies=None, proxy=None, tdl="TwitchDownloaderCLI", timeout=300):
    """Download the chat replay. Returns the chat file path, or None if the video has no chat."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    k = kind_of(url)
    if k == "twitch":
        out = out_dir / "chat.json"
        _run([tdl, "chatdownload", "--id", url, "-o", str(out)], "Twitch chat download", timeout=timeout)
        return out
    if k in ("youtube", "ytdlp"):
        tmpl = str(out_dir / "chat")
        for client, use_cookies, use_pot in [
            (None, True, True),
            ("mweb", True, True),
            ("ios", False, False),
        ]:
            cmd = _ytdlp_base(cookies=cookies if use_cookies else None, proxy=proxy, client=client, pot=use_pot, no_cookies=not use_cookies) + [
                "-4", "--skip-download", "--write-subs", "--sub-langs", "live_chat",
                "-o", tmpl, url
            ]
            try:
                res = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
                if res.returncode == 0:
                    hits = sorted(out_dir.glob("chat*.live_chat.json"))
                    if hits:
                        return hits[0]
            except Exception:
                pass
        hits = sorted(out_dir.glob("chat*.live_chat.json"))
        return hits[0] if hits else None
    return None


def parse_timestamp(ts: str) -> float:
    """Parses VTT or chapter timestamp strings (HH:MM:SS.mmm or MM:SS) into seconds."""
    cleaned = str(ts or "").strip().replace(",", ".")
    parts = cleaned.split(":")
    if len(parts) == 3:
        return int(parts[0]) * 3600 + int(parts[1]) * 60 + float(parts[2])
    if len(parts) == 2:
        return int(parts[0]) * 60 + float(parts[1])
    return float(cleaned)


def parse_chapters_from_description(description: str, total_duration: float = 0.0) -> List[Dict[str, Any]]:
    """Extracts timestamped chapters from a YouTube description when structured chapters are absent."""
    if not description:
        return []
    pattern = re.compile(
        r"^\s*(?:[\[\(\-\*•#\d\.\)]*\s*)?(\d{1,2}:\d{2}(?::\d{2})?)(?:[\]\)]*\s*[-–—:|]*\s+)(.+?)\s*$"
    )
    entries = []
    for line in description.splitlines():
        m = pattern.match(line)
        if not m:
            continue
        ts_str, title = m.group(1), m.group(2).strip(" -–—:|")
        if not title or len(title) < 2:
            continue
        try:
            sec = parse_timestamp(ts_str)
        except Exception:
            continue
        entries.append((sec, title))
    if len(entries) < 2:
        return []
    entries.sort(key=lambda x: x[0])
    chapters: List[Dict[str, Any]] = []
    for idx, (start_sec, title) in enumerate(entries):
        end_sec = entries[idx + 1][0] if idx + 1 < len(entries) else float(total_duration or (start_sec + 60.0))
        if end_sec > start_sec:
            chapters.append({
                "start_time": round(start_sec, 2),
                "end_time": round(end_sec, 2),
                "title": title,
            })
    return chapters


def parse_vtt_cues(vtt_text: str) -> List[Dict[str, Any]]:
    """Parses VTT subtitles into deduplicated timestamped speech cues."""
    if not vtt_text:
        return []
    time_re = re.compile(
        r"(\d{1,2}:\d{2}(?::\d{2})?(?:[.,]\d{1,3})?)\s*-->\s*(\d{1,2}:\d{2}(?::\d{2})?(?:[.,]\d{1,3})?)"
    )
    raw_cues: List[Dict[str, Any]] = []
    lines = vtt_text.splitlines()
    i = 0
    while i < len(lines):
        m = time_re.search(lines[i])
        if not m:
            i += 1
            continue
        start_s = parse_timestamp(m.group(1))
        end_s = parse_timestamp(m.group(2))
        i += 1
        text_parts: List[str] = []
        while i < len(lines) and lines[i].strip():
            cleaned_line = re.sub(r"<[^>]+>", "", lines[i]).strip()
            cleaned_line = html.unescape(cleaned_line)
            if cleaned_line and not cleaned_line.startswith("[") and not cleaned_line.endswith("]"):
                text_parts.append(cleaned_line)
            i += 1
        cue_text = re.sub(r"\s+", " ", " ".join(text_parts)).strip()
        if cue_text and end_s > start_s:
            raw_cues.append({"start": round(start_s, 2), "end": round(end_s, 2), "text": cue_text})

    # Deduplicate overlapping rolling lines typical of YouTube auto-generated VTTs
    cues: List[Dict[str, Any]] = []
    prev_tail = ""
    for cue in raw_cues:
        txt = cue["text"]
        if txt == prev_tail:
            continue
        if prev_tail and txt.startswith(prev_tail + " "):
            txt = txt[len(prev_tail):].strip()
        if txt:
            cues.append({"start": cue["start"], "end": cue["end"], "text": txt})
            prev_tail = cue["text"]
    return cues


def fetch_subtitles(url, out_dir, cookies=None, proxy=None, lang="en") -> List[Dict[str, Any]]:
    """Downloads manual or auto-generated VTT subtitles cleanly without video streams."""
    if kind_of(url) not in ("youtube", "ytdlp"):
        return []
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    prefix = f"sub_{uuid.uuid4().hex[:8]}"
    tmpl = str(out_dir / f"{prefix}_%(id)s")
    sub_langs = f"{lang}.*,{lang}" if ("," not in lang and "*" not in lang) else lang

    tiers = [
        ("ios,android_vr", False, False),
        ("tv,web_safari", True, True),
        ("tv,web_safari,mweb,web", False, True),
        ("tv,web_safari,mweb,web", True, True),
    ]
    pattern = f"{prefix}*.vtt"
    from . import phone_route
    try:
        with phone_route.route_scope():
            for client, use_cookies, use_pot in tiers:
                cmd = _ytdlp_base(
                    cookies=cookies if use_cookies else None,
                    proxy=proxy,
                    client=client,
                    pot=use_pot,
                    no_cookies=not use_cookies,
                ) + [
                    "-4", "--ignore-no-formats-error", "--skip-download",
                    "--write-sub", "--write-auto-sub", "--sub-format", "vtt", "--sub-lang", sub_langs,
                    "-o", tmpl, url,
                ]
                try:
                    subprocess.run(cmd, capture_output=True, text=True, timeout=75, env=_subprocess_env(proxy))
                except Exception:
                    continue
                hits = sorted(out_dir.glob(pattern), key=lambda p: p.stat().st_mtime, reverse=True)
                if hits:
                    return parse_vtt_cues(hits[0].read_text(encoding="utf-8", errors="ignore"))
        return []
    finally:
        for leftover in out_dir.glob(f"{prefix}*"):
            try:
                leftover.unlink()
            except OSError:
                pass


def video_info(url, cookies=None, proxy=None):
    """Metadata, chapters, description, heatmap, and duration via yt-dlp."""
    import json

    attempts = [
        ("ios", False, False),
        ("visionos", False, False),
        ("tv,web_safari", True, True),
        ("tv,web_safari,mweb,web", True, True),
        (None, False, False),
    ]
    best: Optional[Dict[str, Any]] = None
    ran_web = False
    from . import phone_route
    with phone_route.route_scope():
        for client, use_cookies, use_pot in attempts:
            if best and (best.get("chapters") or ran_web):
                break
            if use_pot:
                ran_web = True
            cmd = _ytdlp_base(
                cookies=cookies if use_cookies else None,
                proxy=proxy,
                client=client,
                pot=use_pot,
                no_cookies=not use_cookies,
            ) + ["-4", "--ignore-no-formats-error", "-J", "--skip-download", url]
            try:
                out = subprocess.run(cmd, capture_output=True, text=True, timeout=60, env=_subprocess_env(proxy))
                if out.returncode == 0 and (out.stdout or "").strip():
                    d = json.loads(out.stdout)
                    dur = float(d.get("duration") or 0)
                    desc = d.get("description") or ""
                    chapters = d.get("chapters") or parse_chapters_from_description(desc, dur)
                    info = {
                        "title": d.get("title", ""),
                        "channel": d.get("channel") or d.get("uploader") or "",
                        "duration": dur,
                        "was_live": bool(d.get("was_live")),
                        "description": desc,
                        "chapters": chapters,
                        "heatmap": d.get("heatmap") or [],
                        "language": d.get("language") or "",
                        "tags": d.get("tags") or [],
                    }
                    if not best or len(info["chapters"]) > len(best["chapters"]) or info["heatmap"]:
                        best = info
            except Exception:
                continue
    return best or {
        "title": "", "channel": "", "duration": 0.0, "was_live": False,
        "description": "", "chapters": [], "heatmap": [], "language": "", "tags": [],
    }


def _find_media_file(path: Path) -> Optional[Path]:
    path = Path(path)
    if path.is_file() and path.stat().st_size > 10000:
        return path
    base = str(path.with_suffix(""))
    for ext in [".mp4", ".webm", ".mkv"]:
        cand = Path(base + ext)
        if cand.is_file() and cand.stat().st_size > 10000:
            if cand != path:
                cand.rename(path)
                return path
            return cand
        cand2 = Path(str(path) + ext)
        if cand2.is_file() and cand2.stat().st_size > 10000:
            cand2.rename(path)
            return path
    return None


def download_section(url, start, end, out_path, cookies=None, proxy=None, tdl="TwitchDownloaderCLI"):
    """Download only [start, end] seconds of the video, 1080p max."""
    global _tdl_video_broken
    from .timefmt import hms
    out_path = Path(out_path)
    k = kind_of(url)
    if k == "twitch" and not _tdl_video_broken and (shutil.which(tdl) or Path(tdl).exists()):
        tw_id_match = re.search(r"(\d{6,})", url)
        tw_id = tw_id_match.group(1) if tw_id_match else url
        try:
            _run([tdl, "videodownload", "--id", tw_id, "-b", hms(start), "-e", hms(end),
                  "-o", str(out_path)], "Twitch segment download")
            found = _find_media_file(out_path)
            if found:
                return found
        except Exception as e:
            if "exit -" in str(e) or "Program.Main" in str(e):
                _tdl_video_broken = True
            print(f"   ⚠️ TwitchDownloaderCLI failed: {e}; falling back to yt-dlp for Twitch...", flush=True)

    if k == "file":
        _run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(start), "-to", str(end), "-i", url,
              "-c:v", "libx264", "-preset", "ultrafast", "-crf", "16", "-c:a", "aac", "-b:a", "192k",
              str(out_path)], "local segment copy")
        return out_path

    if k != "youtube":
        cmd = _ytdlp_base(cookies, proxy, no_cookies=True) + [
            "-f", "bestvideo[height<=1080]+bestaudio/best[height<=1080]/b[height<=1080]",
            "--add-metadata",
            "--download-sections", f"*{start:.2f}-{end:.2f}", "--force-keyframes-at-cuts",
            "--merge-output-format", "mp4", "-o", str(out_path), url]
        _run(cmd, "segment download")
        found = _find_media_file(out_path)
        return found or out_path

    # YouTube: Multi-tier cascading fallback (prefers 1080p visionos via phone Tailscale, then cookies/bgutil)
    fmt_hd = "bestvideo[height<=1080]+bestaudio/best[height<=1080]/22/b[height>=720]"
    fmt_any = "bestvideo[height<=1080][height>=360]+bestaudio/best[height<=1080][height>=360]/22/18"
    from . import phone_route

    last_err = None
    section_arg = f"*{hms(start)}-{hms(end)}"
    eff_proxy = proxy or os.environ.get("YOUTUBE_PROXY")
    with phone_route.route_scope() as phone_on:
        tiers: List[tuple] = []
        if phone_on:
            tiers.extend([
                ("visionos", fmt_hd, "Phone Tier 0: 1080p visionos (no cookies)", False, 35),
                ("web_safari", fmt_hd, "Phone Tier 0b: 1080p web_safari + bgutil (no cookies)", False, 35),
                ("android", fmt_any, "Phone Tier 0c: mp4 android (no cookies)", False, 45),
                ("android_vr", fmt_hd, "Phone Tier 0d: 1080p android_vr (no cookies)", False, 35),
            ])
        else:
            tiers.extend([
                ("tv,web_safari", fmt_hd, "Tier 1: 1080p tv,web_safari + cookies", True, 45),
                ("tv,web_safari,mweb,web", fmt_hd, "Tier 1b: 1080p tv,web_safari,mweb,web + bgutil/cookies", True, 45),
                ("visionos", fmt_hd, "Tier 2: 1080p visionos (no cookies)", False, 35),
                ("ios", fmt_hd, "Tier 3: 1080p ios HLS (no cookies)", False, 35),
                ("android_vr", fmt_hd, "Tier 4: 1080p android_vr (no cookies)", False, 35),
                ("android", fmt_any, "Tier 5: mp4 android (no cookies)", False, 45),
                ("tv,web_safari,mweb,web", fmt_any, "Tier 6: mp4 fallback tv,web_safari,mweb,web + cookies", True, 45),
                ("web_safari", fmt_any, "Tier 7: web_safari + bgutil fallback (no cookies)", False, 35),
            ])
        for client, fmt, label, use_cookies, step_timeout in tiers:
            try:
                print(f"   🔄 Attempting segment download via {label}...", flush=True)
                cmd = _ytdlp_base(
                    cookies=cookies if use_cookies else None,
                    proxy=eff_proxy,
                    client=client,
                    pot=True,
                    no_cookies=not use_cookies
                ) + [
                    "-4",
                    "-f", fmt,
                    "--add-metadata",
                    "--download-sections", section_arg,
                    "--merge-output-format", "mp4",
                    "-o", str(out_path),
                    url
                ]
                _run(cmd, f"segment download ({client})", timeout=step_timeout, env=_subprocess_env(eff_proxy))
                found = _find_media_file(out_path)
                if found:
                    print(f"   ✅ Segment downloaded successfully via {client}", flush=True)
                    return found
            except Exception as e:
                print(f"   ⚠️ {label} failed: {e}", flush=True)
                last_err = e

    raise RuntimeError(f"segment download failed all tiers. Last error: {last_err}")


def download_audio(url, out_path, cookies=None, proxy=None):
    """Whole-stream audio only (small), used to find moments when there is no chat."""
    out_path = Path(out_path)
    if kind_of(url) == "file":
        _run(["ffmpeg", "-y", "-loglevel", "error", "-i", url, "-vn", "-ac", "1", "-ar", "16000",
              str(out_path)], "audio extract")
        return out_path

    target_m4a = out_path.with_suffix(".m4a")
    tmpl = str(out_path.with_suffix(".%(ext)s"))

    # For Twitch or non-YouTube
    if kind_of(url) != "youtube":
        cmd = _ytdlp_base(cookies, proxy) + ["-f", "ba/b/bestaudio/18/b", "-x", "--audio-format", "m4a",
                                             "-o", tmpl, url]
        _run(cmd, "audio download")
        return target_m4a

    # YouTube audio tiers (prefer cookieless bgutil before potentially stale cookies)
    fmt_audio = "ba/b/bestaudio/18/b"
    tiers = [
        ("visionos", fmt_audio, "Tier 1: visionos audio (no cookies)", False, False),
        ("ios", "best/18/b", "Tier 2: ios audio (no cookies)", False, False),
        ("tv,web_safari,mweb,web", fmt_audio, "Tier 3: tv,web_safari,mweb,web + bgutil audio (no cookies)", False, True),
        ("tv,web_safari,mweb,web", fmt_audio, "Tier 4: tv,web_safari,mweb,web + bgutil/cookies audio", True, True),
        ("android_vr", "best/18/b", "Tier 5: android_vr audio (no cookies)", False, False),
    ]

    last_err = None
    for client, fmt, label, use_cookies, use_pot in tiers:
        try:
            print(f"   🔄 Attempting audio download via {label}...", flush=True)
            cmd = _ytdlp_base(
                cookies=cookies if use_cookies else None,
                proxy=proxy,
                client=client,
                pot=use_pot,
                no_cookies=not use_cookies
            ) + [
                "-4",
                "--downloader", "native",
                "-f", fmt,
                "-x", "--audio-format", "m4a",
                "-o", tmpl,
                url
            ]
            _run(cmd, f"audio download ({client})")
            if target_m4a.exists() and target_m4a.stat().st_size > 1000:
                print(f"   ✅ Audio downloaded successfully via {client}", flush=True)
                return target_m4a
            for cand in out_path.parent.glob(f"{out_path.stem}.*"):
                if cand.is_file() and cand.stat().st_size > 1000:
                    return cand
        except Exception as e:
            print(f"   ⚠️ {label} failed: {e}", flush=True)
            last_err = e

    raise RuntimeError(f"audio download failed all tiers. Last error: {last_err}")
