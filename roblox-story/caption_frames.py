#!/usr/bin/env python3
"""Burn word-by-word captions onto rendered Blender frames, in place.

Word timing is proportional: frame N of the full voice shows word
N / timing_total * len(words). Key words are yellow, the rest white,
short phrases at the bottom like the reference channel. Chunk jobs run
this on their own frames so captions are already in the video segments.
"""
import argparse, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "..", "assets", "fonts", "Montserrat-Black.ttf")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames-dir", required=True)
    ap.add_argument("--story", required=True)
    ap.add_argument("--start", type=int, default=1, help="absolute number of the first frame in this chunk")
    ap.add_argument("--timing-total", type=int, required=True, help="total frames matching the full voice")
    a = ap.parse_args()
    from PIL import Image, ImageDraw, ImageFont
    stories = json.load(open(os.path.join(HERE, "stories.json")))["stories"]
    story = next(s for s in stories if s["id"] == a.story)
    words = "".join(c if c.isalnum() or c.isspace() else " " for c in story["voice_text"]).split()
    keys = {k.lower().strip(".,!") for k in story["key_words"]}
    names = sorted(n for n in os.listdir(a.frames_dir) if n.endswith(".png"))
    for name in names:
        stem = name[:-4]
        try:
            num = int(stem.split("_")[-1])
        except ValueError:
            continue
        path = os.path.join(a.frames_dir, name)
        img = Image.open(path).convert("RGB")
        W, H = img.size
        d = ImageDraw.Draw(img)
        idx = min(len(words) - 1, max(0, int((num - 1) / max(1, a.timing_total) * len(words))))
        word = words[idx]
        # one word, or two short ones, like the reference captions
        if idx + 1 < len(words) and len(word) + len(words[idx + 1]) <= 10:
            word = word + " " + words[idx + 1]
        size = int(H * 0.052)
        fnt = ImageFont.truetype(FONT, size) if os.path.exists(FONT) else ImageFont.load_default()
        while d.textlength(word, font=fnt) > W * 0.9 and size > 18:
            size -= 4
            fnt = ImageFont.truetype(FONT, size) if os.path.exists(FONT) else ImageFont.load_default()
        fill = (255, 210, 0) if any(w.lower().strip(".,!") in keys for w in word.split()) else "white"
        d.text((W / 2, H * 0.80), word.upper(), font=fnt, fill=fill, anchor="mm",
               stroke_width=max(3, size // 12), stroke_fill=(10, 8, 16))
        img.save(path)
    print(f"captioned {len(names)} frames for {a.story} from frame {a.start}")

if __name__ == "__main__":
    main()
