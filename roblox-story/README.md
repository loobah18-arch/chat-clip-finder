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

## Story used for the first test video

Original mini story (about 33 seconds): "In this town, there is one strange rule.
If you blink too loud, the street lamps blink right back. Nobody believed it,
until last Tuesday, when Milo blinked twice at breakfast... That night, he
practiced the quietest blink ever... Then he walked to the biggest lamp in
town, took a deep breath, and whispered, watch this!"
