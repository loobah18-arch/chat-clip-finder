#!/usr/bin/env python3
"""Verify YouTube cookies actually work (not just structurally valid).

Runs a tiny yt-dlp metadata probe. Exits 0 if cookies work, 1 if blocked/failed.
Prints a clear verdict for CI logs.
"""
import argparse
import os
import subprocess
from pathlib import Path

TEST_URL = "https://www.youtube.com/watch?v=jNQXAC9IVRw"  # "Me at the zoo" (stable, tiny)
BLOCKED_MARKERS = [
    "sign in to confirm",
    "not a bot",
    "login_required",
    "cookies are no longer valid",
    "account has been terminated",
]


def main() -> int:
    ap = argparse.ArgumentParser(description="Check whether YouTube cookies work.")
    ap.add_argument("--cookies", default=None, help="Path to cookies file (defaults to auto-detect)")
    ap.add_argument("--url", default=TEST_URL, help="Video URL to probe")
    args = ap.parse_args()

    from ccf.sources import find_cookies, _ytdlp_base, _subprocess_env

    cookies = find_cookies(args.cookies)
    if not cookies:
        print("COOKIE_CHECK: NO_COOKIES (no cookies file found)")
        return 2

    print(f"COOKIE_CHECK: using cookies file: {cookies}")

    # Structural check
    try:
        from ccf.cookie_manager import CookieManager

        raw = Path(cookies).read_text(encoding="utf-8", errors="ignore")
        info = CookieManager.validate_cookies_content(raw)
        print(
            "COOKIE_CHECK: structure "
            f"valid={info['valid']} youtube={info['has_youtube']} "
            f"expired={info['expired_count']} critical={info['critical_found']}"
        )
    except Exception as e:
        print(f"COOKIE_CHECK: structure check error: {e}")

    proxy = os.environ.get("YOUTUBE_PROXY") or None
    cmd = _ytdlp_base(
        cookies=cookies,
        proxy=proxy,
        client="tv,web_safari",
        pot=True,
        no_cookies=False,
    )
    cmd += ["--skip-download", "--no-playlist", "--print", "%(id)s\t%(title)s", args.url]
    env = _subprocess_env(proxy)

    print(f"COOKIE_CHECK: probing YouTube metadata: {args.url}")
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=120, env=env)
    except subprocess.TimeoutExpired:
        print("COOKIE_CHECK: BLOCKED_OR_ERROR (probe timed out)")
        return 1

    combined = ((res.stdout or "") + "\n" + (res.stderr or "")).strip()
    print(f"COOKIE_CHECK: yt-dlp exit={res.returncode}")

    # Print only relevant lines to keep logs readable.
    for line in combined.splitlines():
        low = line.lower()
        if any(k in low for k in ["sign in to confirm", "not a bot", "403", "login_required", "cookies", "error", "warning"]):
            print("  " + line[:500])

    vid = (args.url.split("v=")[-1].split("&")[0]) if "v=" in args.url else ""
    if res.returncode == 0 and (not vid or vid in (res.stdout or "")):
        print("COOKIE_CHECK: OK (cookies working, YouTube accessible)")
        return 0

    if any(m in combined.lower() for m in BLOCKED_MARKERS):
        print("COOKIE_CHECK: BLOCKED (YouTube bot-check / cookies rejected)")
        return 1

    print("COOKIE_CHECK: FAILED (probe failed; see output above)")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
