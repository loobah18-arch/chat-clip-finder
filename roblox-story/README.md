# Roblox Story Shorts — Blender way

This folder adds the Finn x Blender Roblox parts to this repo.

## What is inside (plain words)

- `finn-x-blender-mcp.md` — the big instruction book the user attached. Copied here, original left untouched.
- `build_blender_scene.py` — builds one Roblox-style 3D shot from scratch inside Blender:
  block kid with a drawn face, a bright flat town, glowing street lamps, a road,
  two-tone grass, blue sky gradient, warm sun, and a camera that slowly pushes in.
  No Roblox logos or game assets are used.
- `render_preview.py` — a small preview maker that needs no Blender. It follows the
  same picture rules (block kid, flat town, one-word captions) and makes a video
  with `ffmpeg`. It also tries a free narrator voice.
- `out/` — pictures and videos made here. These are not saved into git.

## How the workflow runs

1. Make one test picture first and look at it.
2. Fix that picture if something looks wrong.
3. Only then make the full video.
4. The GitHub workflow named **Roblox Blender Story** does both jobs:
   the fast preview, and the real Blender 3D render on a big computer.

## Run it yourself

Preview (any computer with Python, Pillow and ffmpeg):

```
python3 roblox-story/render_preview.py --test-frame 8.0   # step 1: one picture
python3 roblox-story/render_preview.py --full             # step 2: full video
```

Real 3D (a computer with Blender installed):

```
blender --background --python roblox-story/build_blender_scene.py -- --frames 150 --scale 100 --out roblox-story/out/blender
ffmpeg -framerate 30 -i roblox-story/out/blender/frame_%04d.png -c:v libx264 -pix_fmt yuv420p roblox-story/out/roblox_blender.mp4
```

## Permanent weekly factory (3 videos per week)

Workflow: `.github/workflows/roblox-weekly.yml` on the **main** branch.
It runs automatically every **Monday, Wednesday and Friday at 15:07 UTC**
(schedules only run from the default branch, so this merged to main).

How one video is made, step by step:

1. **Plan** — picks a story from `stories.json` (3 original town-rule
   stories; weekday + week rotation), makes the narrator voice, and
   counts the frames from the voice length (about 33 seconds = ~980 frames).
2. **16 chunk workers in parallel** (5 at a time) — each renders only its
   slice of frames in Blender with Eevee, burns the word-by-word captions
   (yellow key words), and encodes a small video piece.
3. **Assemble** — joins the 16 pieces and the voice into one MP4,
   saved as the run artifact `roblox-weekly-video` for 30 days.

Measured speed (Dec 2026 test runs): Eevee about **15 seconds per frame**
on GitHub's free standard runners, so one full video is about
62 frames per worker ≈ 16 minutes each, roughly **70 minutes wall time**
per video, unattended. Three scheduled runs a week therefore fit easily,
and the public repo's standard runners are free.

To make one by hand: Actions → **Roblox Weekly Videos** → Run workflow.
Leave `test_mode` off for a full video, or on for a fast 3-second proof.
Add new stories by editing `stories.json` (voice text, key words,
`day`/`night` palette, shirt and hair colours).

## Story used for the first test video

Original mini story (about 33 seconds): "In this town, there is one strange rule.
If you blink too loud, the street lamps blink right back. Nobody believed it,
until last Tuesday, when Milo blinked twice at breakfast... That night, he
practiced the quietest blink ever... Then he walked to the biggest lamp in
town, took a deep breath, and whispered, watch this!"
