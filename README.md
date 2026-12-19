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
- **Daily slot, GitHub only**: one Short a day at 00:00 IST. GitHub starts scheduled runs late, so eight ticks run from 19:37 to 00:37 IST; the first one that starts renders (from 4.5 h before the slot) and holds the Short inside the job until 00:00 IST, later ticks skip. No external trigger needed. Each upload's views at 24h are logged in `upload_catalogue.json`.
- **Other games, verified per moment**: a VOD's game comes from the saved streamers' own Twitch clips (last 14 days), and the chat spike must sit within 10 min of a viewer clip of that game (`--game-windows`), or show the game on screen. Metadata alone (VOD title/chapters cover the whole stream) is never enough.
- **Real gameplay only**: clips where the stream shows a browser, a social feed or someone else's video (music-video credits) are rejected by OCR, and chat spikes that are about a song or beat are skipped.
- **Honest comment sticker**: the comment card is a real viewer's chat message under their own Twitch name, or no sticker. No invented handles or like counts. Titles come from Groq (`GROQ_API_KEY`) when set.
- Manual "Run workflow" does not upload unless you tick `upload_to_youtube`.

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
