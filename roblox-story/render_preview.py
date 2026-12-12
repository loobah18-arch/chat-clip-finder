#!/usr/bin/env python3
"""Roblox story short preview renderer (no Blender needed).

Follows the Finn x Blender Roblox 3D workflow design rules:
1080x1920-style vertical (rendered at half size here, 540x960),
R6-style block characters with drawn flat faces, bright flat town,
sky gradient #B8D9FF -> #3378F7, two-tone grass, one-word captions
(Montserrat ExtraBold style, white, thick black outline, key nouns yellow,
middle of the screen at 64% height), camera always pushing/panning,
something moves in every frame. One test frame first, then full render.
Adds a free edge-tts kid narration if the network allows it.
"""
import argparse, math, os, random, subprocess, sys

W, H = 540, 960
FPS = 24
DUR = 33.0  # seconds: full Short-length story; matches the measured voice length for WORDS
WORDS = "In this town there is one strange rule if you blink too loud the street lamps blink right back Nobody believed it until last Tuesday when Milo blinked twice at breakfast and every lamp on his street opened its eyes and stared straight at him His mum whispered do not blink again but Milo was not scared he was curious That night he practiced the quietest blink ever one tiny slow blink without a single sound Then he walked to the biggest lamp in town took a deep breath and whispered watch this".split()
VOICE_TEXT = "In this town, there is one strange rule. If you blink too loud, the street lamps blink right back. Nobody believed it, until last Tuesday, when Milo blinked twice at breakfast, and every lamp on his street opened its eyes and stared straight at him. His mum whispered, do not blink again. But Milo was not scared. He was curious. That night, he practiced the quietest blink ever. One tiny, slow blink, without a single sound. Then he walked to the biggest lamp in town, took a deep breath, and whispered, watch this!"
KEY = {"town", "blink", "lamps", "quietest", "Watch"}
FONT_CANDIDATES = [
    os.path.join(os.path.dirname(__file__), "..", "assets", "fonts", "Montserrat-Black.ttf"),
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]

def font(size):
    from PIL import ImageFont
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def lerp(a, b, t): return a + (b - a) * t

def sky():
    from PIL import Image
    top, bot = (51, 120, 247), (184, 217, 255)
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(int(H * 0.62)):
        t = y / (H * 0.62)
        c = tuple(int(lerp(top[i], bot[i], t)) for i in range(3))
        for x in range(0, W, 4):
            for dx in range(4):
                px[x + dx, y] = c
    return img

def txt(d, x, y, s, fnt, fill="white", anchor="mm"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor, stroke_width=7, stroke_fill=(10, 8, 16))

def rr(d, box, r, **kw): d.rounded_rectangle(box, radius=r, **kw)

def block_kid(d, cx, ground_y, s, expr, walk, flip=False):
    """R6-style block kid, front view, drawn flat face."""
    ink = (42, 27, 61)
    skin = (245, 205, 48)
    shirt = (46, 136, 238)
    pants = (63, 102, 207)
    legw, legh = 20 * s, 52 * s
    torso_h, torso_w = 62 * s, 58 * s
    head_w, head_h = 54 * s, 48 * s
    hip_y = ground_y - legh
    # legs + shoes (walk swing)
    for side in (-1, 1):
        lx = cx + side * 13 * s
        off = math.sin(walk + (0 if side < 0 else math.pi)) * 7 * s
        rr(d, [lx - legw/2, hip_y, lx + legw/2, ground_y - 8*s], 4*s, fill=pants, outline=ink, width=max(2, int(3*s)))
        rr(d, [lx - legw/2 - 3*s, ground_y - 12*s + abs(off)*0.3, lx + legw/2 + 3*s, ground_y], 4*s, fill=(90, 60, 35), outline=ink, width=max(2, int(3*s)))
    torso_y = hip_y - torso_h
    rr(d, [cx - torso_w/2, torso_y, cx + torso_w/2, hip_y + 4*s], 6*s, fill=shirt, outline=ink, width=max(2, int(3*s)))
    # arms: thick lines from shoulders, swing opposite legs; wave in last beat
    for side in (-1, 1):
        shx, shy = cx + side * torso_w/2, torso_y + 10 * s
        if expr == "smug" and side > 0:
            hx, hy = shx + 16 * s, shy - 34 * s
        else:
            swing = math.sin(walk + (math.pi if side < 0 else 0)) * 14 * s
            hx, hy = shx + side * 12 * s, shy + 44 * s + swing * 0.4
        d.line([shx, shy, hx, hy], fill=skin, width=max(6, int(15*s)))
        d.line([shx, shy, hx, hy], fill=ink, width=max(2, int(15*s - 4)), joint="curve")
        d.line([shx, shy, hx, hy], fill=skin, width=max(4, int(11*s)))
    head_y = torso_y - head_h - 4 * s
    rr(d, [cx - head_w/2, head_y, cx + head_w/2, head_y + head_h], 8*s, fill=skin, outline=ink, width=max(2, int(3*s)))
    # cap
    rr(d, [cx - head_w/2 - 2*s, head_y, cx + head_w/2 + 2*s, head_y + 12*s], 5*s, fill=(236, 28, 36), outline=ink, width=max(2, int(3*s)))
    d.rectangle([cx + head_w/2 - 2*s, head_y + 9*s, cx + head_w/2 + 22*s, head_y + 16*s], fill=(236, 28, 36), outline=ink, width=max(2, int(2*s)))
    fx, fy = cx, head_y + head_h * 0.58
    ew = 6 * s
    if expr == "wink":  # left eye dot, right eye wink line
        d.ellipse([fx - 14*s - ew/2, fy - ew/2, fx - 14*s + ew/2, fy + ew/2], fill=ink)
        d.line([fx + 8*s, fy, fx + 20*s, fy], fill=ink, width=max(2, int(3*s)))
    elif expr == "happy":
        for ex in (-14*s, 14*s):
            d.arc([fx + ex - ew, fy - ew, fx + ex + ew, fy + ew], 180, 360, fill=ink, width=max(2, int(3*s)))
    else:
        for ex in (-14*s, 14*s):
            d.ellipse([fx + ex - ew/2, fy - ew/2, fx + ex + ew/2, fy + ew/2], fill=ink)
    # brows
    if expr == "scared":
        for ex, sgn in ((-14*s, -1), (14*s, 1)):
            d.line([fx + ex - 8*s, fy - 16*s, fx + ex + 8*s, fy - 22*s], fill=ink, width=max(2, int(3*s)))
    # mouth
    my = fy + 14 * s
    if expr == "scared":
        d.ellipse([fx - 6*s, my - 7*s, fx + 6*s, my + 7*s], outline=ink, width=max(2, int(3*s)))
    elif expr == "happy" or expr == "smug":
        d.arc([fx - 10*s, my - 8*s, fx + 10*s, my + 8*s], 20, 160, fill=ink, width=max(2, int(3*s)))
    else:
        d.line([fx - 9*s, my, fx + 9*s, my], fill=ink, width=max(2, int(3*s)))
    if expr == "smug":  # sweat drop of effort becomes a star sparkle handled outside
        pass
    return head_y

def lamp(d, x, ground_y, s, eyes_open, glow, look_dx):
    ink = (42, 27, 61)
    top = ground_y - 150 * s
    rr(d, [x - 5*s, top, x + 5*s, ground_y], 3*s, fill=(35, 38, 46), outline=ink, width=max(2, int(2*s)))
    rr(d, [x - 22*s, top - 30*s, x + 22*s, top + 6*s], 7*s, fill=(255, 214, 90), outline=ink, width=max(2, int(3*s)))
    if glow > 0:
        r = 34 * s * glow
        d.ellipse([x - r, top - 12*s - r, x + r, top - 12*s + r], outline=(255, 214, 90), width=3)
    if eyes_open:
        for ex in (-9*s, 9*s):
            exx = x + ex + look_dx * 4 * s
            d.ellipse([exx - 4*s, top - 16*s, exx + 4*s, top - 8*s], fill=ink)
    else:
        for ex in (-9*s, 9*s):
            d.line([x + ex - 5*s, top - 12*s, x + ex + 5*s, top - 12*s], fill=ink, width=max(2, int(3*s)))

def frame(t, seed=7):
    from PIL import Image, ImageDraw
    img = sky(); d = ImageDraw.Draw(img, "RGBA")
    rnd = random.Random(seed)
    dur = DUR; prog = t / dur
    zoom = lerp(1.0, 1.16, prog)
    pan = math.sin(t * 0.35) * 26  # slow camera drift, never still
    horizon = H * 0.60
    # clouds (far layer, slow parallax)
    for i in range(4):
        cx = ((i * 170 + 40 - pan * 0.3) % (W + 160)) - 80
        cy = 70 + i * 52
        for dx, dy, r in ((0, 0, 34), (30, 6, 26), (-30, 7, 24)):
            d.ellipse([cx + dx - r, cy + dy - r*0.6, cx + dx + r, cy + dy + r*0.6], fill=(255, 255, 255, 215))
    # sun
    d.ellipse([W - 110, 46, W - 30, 126], fill=(255, 224, 102))
    # far houses row
    house_cols = [(214, 90, 70), (240, 180, 80), (120, 180, 120), (150, 160, 230), (230, 140, 170)]
    for i in range(5):
        hx = i * 128 - 30 - pan * 0.45
        hw, hh = 96, 120
        d.rectangle([hx, horizon - hh, hx + hw, horizon], fill=house_cols[i])
        d.polygon([(hx - 8, horizon - hh), (hx + hw/2, horizon - hh - 42), (hx + hw + 8, horizon - hh)], fill=(120, 60, 40))
        for wx, wy in ((14, 26), (52, 26), (14, 66), (52, 66)):
            d.rectangle([hx + wx, horizon - hh + wy, hx + wx + 22, horizon - hh + wy + 26], fill=(255, 220, 130), outline=(42, 27, 61), width=2)
        d.rectangle([hx + hw/2 - 13, horizon - 44, hx + hw/2 + 13, horizon], fill=(90, 50, 30))
    # ground: two-tone noisy grass
    d.rectangle([0, horizon, W, H], fill=(61, 140, 33))
    for i in range(260):
        gx, gy = rnd.random() * W, horizon + rnd.random() * (H - horizon)
        c = (79, 163, 43) if rnd.random() < 0.5 else (58, 128, 30)
        d.rectangle([gx, gy, gx + rnd.uniform(14, 44), gy + rnd.uniform(4, 10)], fill=c)
    # road with centre line
    d.polygon([(W*0.22, H), (W*0.42, horizon + 24), (W*0.62, horizon + 24), (W*0.86, H)], fill=(44, 46, 52))
    for i in range(4):
        yy = horizon + 46 + i * 78
        ww = 8 + i * 5
        d.rectangle([W/2 - ww/2 - pan*0.2, yy, W/2 + ww/2 - pan*0.2, yy + 26 + i * 4], fill=(250, 199, 38))
    # trees
    for i, tx in enumerate((18, 522)):
        tx2 = tx - pan * 0.8
        d.rectangle([tx2 - 7, horizon + 60, tx2 + 7, horizon + 150], fill=(110, 70, 35))
        for dx, dy, r in ((0, -20, 52), (-32, 8, 38), (32, 8, 38)):
            d.ellipse([tx2 + dx - r, horizon + 40 + dy - r, tx2 + dx + r, horizon + 40 + dy + r], fill=(46, 130, 50), outline=(42, 27, 61), width=3)
    # story beats
    beat = 0 if prog < 0.30 else (1 if prog < 0.62 else 2)
    kid_x = lerp(W*0.22, W*0.46, min(1, t / (dur * 0.55))) - pan * 0.55
    ground = horizon + 210
    if beat == 2:  # push-in close on the smug kid, head below the caption line
        kid_x = W * 0.5 - pan * 0.3
        ground = horizon + 365
    expr = ["normal", "scared", "smug"][beat]
    ks = zoom * (1.25 if beat == 2 else (1.15 if beat == 1 else 1.0))
    if beat == 1:  # stay below the caption line while the lamps blink back
        ground = horizon + 330
    walk = t * 9
    # lamps blink back in beat 1
    lamp_on = beat == 1
    for lx in (W*0.20 - pan*0.85, W*0.80 - pan*0.85):
        lamp(d, lx, horizon + 190, 1.0, lamp_on, 1.0 if lamp_on else 0.25, 1 if kid_x > lx else -1)
    head_y = block_kid(d, kid_x, ground, ks, expr, walk)
    if beat == 2 and prog > 0.85:  # sparkles: the quiet blink worked
        for ang in (0.4, 2.2, 4.0):
            sx, sy = kid_x + math.cos(ang) * 120, head_y + math.sin(ang) * 30
            pts = []
            for k in range(8):
                r = 16 if k % 2 == 0 else 6
                a = k * math.pi / 4 + t
                pts.append((sx + math.cos(a) * r, sy + math.sin(a) * r))
            d.polygon(pts, fill=(255, 235, 120), outline=(42, 27, 61))
    # sun rays phase text: big rule sign in beat 0 handled by captions only
    # captions: one word at a time, 64% height, key nouns red
    wi = min(len(WORDS) - 1, int(t / dur * len(WORDS)))
    word = WORDS[wi]
    cap_y = H * 0.64
    size = 74
    fnt = font(size)
    while d.textlength(word, font=fnt) > W * 0.88 and size > 30:
        size -= 6; fnt = font(size)
    fill = (255, 204, 0) if word.strip(".,") in KEY else "white"  # yellow key words, like the reference channel
    txt(d, W/2, cap_y, word, fnt, fill=fill)
    return img

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "out"))
    ap.add_argument("--test-frame", type=float, default=28.0, help="seconds: render only this frame (reference check)")
    ap.add_argument("--full", action="store_true", help="render the whole preview video")
    ap.add_argument("--no-voice", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    if not a.full:
        img = frame(a.test_frame)
        p = os.path.join(a.out, "reference.png")
        img.save(p); print(p); return
    fdir = os.path.join(a.out, "frames"); os.makedirs(fdir, exist_ok=True)
    n = int(FPS * DUR)
    for i in range(n):
        frame(i / FPS).save(os.path.join(fdir, f"f{i:04d}.png"))
        if i % 48 == 0: print(f"frame {i}/{n}", flush=True)
    silent = os.path.join(a.out, "roblox_story_silent.mp4")
    subprocess.run(["ffmpeg", "-y", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", silent], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    final = os.path.join(a.out, "roblox_story_preview.mp4")
    made_voice = False
    if not a.no_voice:
        try:
            mp3 = os.path.join(a.out, "voice.mp3")
            subprocess.run([sys.executable, "-m", "edge_tts", "--voice", "en-US-GuyNeural",
                            "--rate=+8%", "--text", VOICE_TEXT,
                            "--write-media", mp3], check=True, timeout=120,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.run(["ffmpeg", "-y", "-i", silent, "-i", mp3, "-c:v", "copy", "-c:a", "aac", "-shortest", final],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            made_voice = os.path.exists(final)
        except Exception as e:
            print(f"voice skipped: {e}", file=sys.stderr)
    if not made_voice:
        subprocess.run(["ffmpeg", "-y", "-i", silent, "-c:v", "copy", final], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(final, "voice=" + str(made_voice))

if __name__ == "__main__":
    main()
