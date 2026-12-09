# Project Memory & Constraints

## Active Directives
- **Game Priority:** Focus Viceprint on **Easter eggs and hidden secrets across popular open-world & story games** (GTA 5, Red Dead Redemption 2, Cyberpunk 2077, Elden Ring, Skyrim, Spider-Man, and GTA 6) — the 1 December 2026 GTA 6-only lock has passed.
- **Shorts Layout:** Stream mode enforces `stack` layout (`1080x700` top corner streamer webcam, `1080x1220` bottom gameplay, `--require-cam` active by default).
- **Upload Target:** Automated uploads publish to the connected YouTube channel (`grandtheftclipper`).
- **Quick Check-Up Auto-Restart:** Never park a job in a long sleep (GitHub's 6h limit and the external backup dispatcher skips a repo with an "in progress" run). Frequent cheap cron check-ups re-run the pre-flight gate; when spacing holds or the slot is still far off, the check exits in seconds and a later check starts the pipeline.
- **YouTube Bot-Block Fallback:** On the first runner-wide YouTube refusal (bot wall, 403/429, throttled "Video unavailable"), stop trying YouTube candidates and switch to Twitch for the rest of the run. Genuinely removed/private videos do not count as blocks.
- **Dual Mode (Streamer Stack + Viceprint Formula):** Supports both Mode A (Streamer Stack with required facecam) and Mode B (Viceprint formula: unbranded 1:1 square centered in 9:16 blurred background, no channel watermark or HUD badges, 1-2 word bold kinetic popping captions, covering **game Easter eggs & hidden secrets** where visuals match narration 1-to-1: keep creator voice when clear on screen, or use AI voice grounded strictly in the clip's real chapter/transcript without fabricated topics).
- **Network / YouTube Downloads:** Route YouTube downloads through the user's phone via Tailscale (`TS_OAUTH_CLIENT_ID` / `TS_OAUTH_SECRET`), falling back cleanly to `bgutil` + `YOUTUBE_COOKIES` when the phone exit node is offline.

- **High-Intelligence Token Optimization (ALWAYS ON):** Permanently enforce token saving protocols across all sessions and turns (~/.agents/rules/token-saving.md). Eliminate pleasantries, filler, and trailing summaries; enforce surgical diffs, line-scoped reads, aggressive batching, and /handoff compaction.
