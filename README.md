# Chat Clip Finder

[![Auto-Clip](https://github.com/loobah18-arch/chat-clip-finder/actions/workflows/auto_clip.yml/badge.svg)](https://github.com/loobah18-arch/chat-clip-finder/actions/workflows/auto_clip.yml)

Automated **Twitch-only** stream clipper. It finds high-reaction moments from **popular/followed streamers'** Twitch streams/VODs and renders vertical Shorts in GitHub Actions (no local hardware needed).

## What it does now (current behavior)
- **Source: Twitch only** (stream/VOD discovery). YouTube is not used as a source.
- Clips **only popular/followed streamers** (from `streamers.txt`). Default is `auto` = **50/50 mix**: half GTA 6, half “other” (non-GTA6) games — meaning clips of those same streamers when they play games other than GTA 6. You can also force a specific game via `--game` / workflow `game` input.
- Finds chat-reaction moments, cuts a short clip, renders a 9:16 Short.
- **No extra background music added by the repo** (original clip audio is kept).
- Runs on schedule in GitHub Actions and can be run manually.
- Uploads to YouTube only when upload is enabled and YouTube OAuth secrets are valid.
- Safety gates stay on: 23h minimum spacing (strict 24h dropped), Candle Gate Layer 1/2, quality gate (no silent / cam-less / intro-screen clips).
- **Best-time finder**: each upload aims at a target slot (New York half-hour). While scanning, the target is the previous target + 30 minutes, so a late cron or slow render cannot push the chain later. Rendering starts 90 min before the slot and the Short is held until the slot. The preflight reads each upload's views at 24h (scaled back to 24h if read late). Uploads with 2,000+ views at 24h (the Candle Gate Layer 1 trigger) are marked. When all 48 slots are covered, the best marked slot is locked. A locked-slot upload under 1,500 views at 24h restarts the scan. State: `upload_catalogue.json` + `upload_time_tuner.json`.
- **Other games**: the saved streamers' own Twitch clips (last 14 days) name the game of each VOD; only verified real games count. If no proper other-game clip is found, it tries GTA 6 streams. The gameplay-only layout is never used.
- Manual "Run workflow" does not upload unless you tick `upload_to_youtube`.
- For on-time uploads, set up the external trigger: see `EXTERNAL_TRIGGER.md`.

## Workflow
- Workflow: `.github/workflows/auto_clip.yml`
- Manual run: Actions → **Auto-Clip Top Game Streams** → Run workflow
  - `upload_to_youtube`: set `true` to publish right now (default false)
  - `slot_run`: behave exactly like a scheduled tick (for the external trigger)
  - `list_only`: `true` to only list candidates (no render)

## Required secrets (for real runs/uploads)
| Secret | Purpose |
|---|---|
| `TWITCH_CLIENT_ID` | Twitch Helix API client id |
| `TWITCH_CLIENT_SECRET` | Twitch Helix API client secret |
| `CLIENT_ID` | YouTube OAuth client ID (upload) |
| `CLIENT_SECRET` | YouTube OAuth client secret (upload) |
| `REFRESH_TOKEN` | YouTube OAuth refresh token (upload) |
| `GROQ_API_KEY` | Groq key for clip-specific titles (without it titles fall back to templates) |

Optional: `YOUTUBE_PROXY`, repo vars like `AUTO_UPLOAD`/privacy as configured in workflow.

## Local CLI
```bash
# list candidates (Twitch-only)
python3 auto_clips.py --list --game gta6 --count 1 --top 5

# render (Twitch-only)
python3 auto_clips.py --game gta6 --count 1 --top 5
```

## Notes
- The pipeline is streamer-clip (Twitch) focused; no extra BGM is mixed in.
- `streamers.txt` can pin Twitch channels (`twitch:channelname`).
