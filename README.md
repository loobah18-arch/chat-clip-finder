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
- Safety gates stay on: fixed 1:00 PM ET slot window, spacing/same-day guards, candle gate.
- **Best upload time (self-tuning)**: passive tuner added (`upload_time_tuner.py`). It keeps the normal fixed 1:00 PM ET slot by default and only changes the slot when confidently locked with enough evidence; any error / not enough data / `DISABLE_BEST_UPLOAD_TIME=true` => default slot (so regular uploads are not disturbed).

## Workflow
- Workflow: `.github/workflows/auto_clip.yml`
- Manual run: Actions → **Auto-Clip Top Game Streams** → Run workflow
  - `upload_to_youtube`: set `true` to publish (default false)
  - `list_only`: `true` to only list candidates (no render)

## Required secrets (for real runs/uploads)
| Secret | Purpose |
|---|---|
| `TWITCH_CLIENT_ID` | Twitch Helix API client id |
| `TWITCH_CLIENT_SECRET` | Twitch Helix API client secret |
| `CLIENT_ID` | YouTube OAuth client ID (upload) |
| `CLIENT_SECRET` | YouTube OAuth client secret (upload) |
| `REFRESH_TOKEN` | YouTube OAuth refresh token (upload) |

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
