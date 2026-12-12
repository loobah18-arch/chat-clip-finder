"""Roblox-style 3D story shot in Blender, matched to the "In This Town" standard:
big close block kid with spiky hair, striped shirt (canvas texture), jeans,
drawn faces that change (normal / scared / smug), textured brick houses,
busy town props, and hard camera cuts: wide -> face close-up -> lamp eyes
close-up -> hero wave. Sky gradient #B8D9FF -> #3378F7, warm sun 3.5,
Standard view transform, 1080x1920 @ 30 fps. No Roblox logos/assets.

Run:  blender --background --python build_blender_scene.py -- \
        --frames 300 --scale 50 --out out/blender
Env:  ROBLOX_FRAMES / ROBLOX_SCALE / ROBLOX_OUT / ROBLOX_ENGINE=CYCLES
"""
import bpy, json, math, os, random, sys

PALETTES = {
    "day": dict(sky_h="#B8D9FF", sky_z="#3378F7", sun_e=3.5, sun_c="#FFF1D6",
                bulb=2.5, win=1.4, grass=("#3D8C21", "#4FA32B")),
    "night": dict(sky_h="#212B54", sky_z="#060917", sun_e=0.55, sun_c="#9EB8FF",
                  bulb=4.5, win=2.4, grass=("#336B24", "#42802B")),
}

def hex01(hexcol):
    return tuple(int(hexcol[i:i+2], 16) / 255 for i in (1, 3, 5))

def srgb(hexcol):
    return tuple(((int(hexcol[i:i+2], 16) / 255) ** 2.2) for i in (1, 3, 5)) + (1.0,)

def mat(name, hexcol, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bs = m.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = srgb(hexcol)
    if emit:
        bs.inputs["Emission Color"].default_value = srgb(hexcol)
        bs.inputs["Emission Strength"].default_value = emit
    return m

def canvas_mat(name, w, h, fn, repeat=(1, 1), alpha=False):
    """fn(x, y) -> (r,g,b) srgb 0-1, y measured from the bottom of the image."""
    img = bpy.data.images.new(name, w, h, alpha=alpha)
    px = []
    for y in range(h):
        for x in range(w):
            r, g, b = fn(x, y)
            px.extend((r ** 2.2, g ** 2.2, b ** 2.2, 1.0))
    img.pixels = px
    m = bpy.data.materials.new(name + "Mat"); m.use_nodes = True
    nt = m.node_tree
    bs = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (repeat[0], repeat[1], 1)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], bs.inputs["Base Color"])
    if alpha:
        nt.links.new(tex.outputs["Alpha"], bs.inputs["Alpha"])
        try:
            m.blend_method = 'BLEND'; m.shadow_method = 'NONE'
        except Exception:
            pass
    return m

def box(name, loc, scale, material, parent=None, bevel=0.02):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object; o.name = name; o.scale = scale
    if material: o.data.materials.append(material)
    if bevel:
        mod = o.modifiers.new("bev", 'BEVEL'); mod.width = bevel
    if parent: o.parent = parent
    return o

def prism(name, loc, w, d, h, material):
    v = [(-w/2, -d/2, 0), (w/2, -d/2, 0), (w/2, d/2, 0), (-w/2, d/2, 0),
         (0, -d/2, h), (0, d/2, h)]
    f = [(0, 1, 2, 3), (0, 1, 4), (2, 3, 5), (0, 4, 5, 3), (1, 2, 5, 4)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
    o = bpy.data.objects.new(name, me); o.location = loc
    bpy.context.collection.objects.link(o)
    if material: me.materials.append(material)
    return o

def face_material(name, kind):
    """Drawn flat face decal: ink pixels on transparency. y from bottom."""
    ink = set()
    def disc(cx, cy, r):
        for x in range(cx - r, cx + r + 1):
            for y in range(cy - r, cy + r + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r: ink.add((x, y))
    def line(x0, y0, x1, y1, t=3):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
            for dx in range(-t // 2, t // 2 + 1):
                for dy in range(-t // 2, t // 2 + 1):
                    ink.add((x + dx, y + dy))
    def arc(cx, cy, rx, ry):
        for i in range(25):
            a = math.pi * (1 + i / 24)  # lower half ellipse -> smile
            x, y = round(cx + rx * math.cos(a)), round(cy + ry * math.sin(a))
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1): ink.add((x + dx, y + dy))
    if kind == "normal":
        disc(44, 74, 6); disc(84, 74, 6)
        line(34, 90, 54, 92); line(74, 92, 94, 90)
        arc(64, 56, 16, 11)
    elif kind == "scared":
        disc(44, 72, 7); disc(84, 72, 7)
        line(32, 86, 54, 96); line(96, 86, 74, 96)  # worried brows
        for x in range(46, 83):  # wavy worried mouth, like the reference
            y = round(48 + 4 * math.sin((x - 46) / 5.5))
            for dy in (-1, 0, 1): ink.add((x, y + dy))
    else:  # smug: wink + raised brow + smirk
        disc(44, 74, 6)
        line(74, 70, 84, 75); line(84, 75, 94, 70)  # wink curve
        line(34, 90, 54, 94)                        # calm brow
        line(72, 92, 84, 98); line(84, 98, 96, 92)  # raised brow over wink
        line(48, 46, 76, 52, 4)                     # smirk
    def fn(x, y):
        # Opaque skin-colour background (matching the head) instead of alpha:
        # transparent planes made Cycles ~8x slower per frame in measurements.
        return (0.08, 0.06, 0.08) if (x, y) in ink else (0.98, 0.86, 0.32)
    m = canvas_mat(name, 128, 128, fn, alpha=True)
    img = m.node_tree.nodes["Image Texture"].image
    px = list(img.pixels)
    for i in range(128 * 128):
        px[i * 4 + 3] = 1.0
    img.pixels = px
    return m

def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    def arg(flag, env, default):
        if flag in argv: return argv[argv.index(flag) + 1]
        return os.environ.get(env, default)
    frames = int(arg("--frames", "ROBLOX_FRAMES", "300"))  # total story frames (all chunks)
    chunk_start = int(arg("--frame-start", "ROBLOX_FRAME_START", "1"))
    chunk_end = int(arg("--frame-end", "ROBLOX_FRAME_END", str(frames)))
    story_id = arg("--story", "ROBLOX_STORY", "lamps-blink")
    here = os.path.dirname(os.path.abspath(__file__))
    stories = json.load(open(os.path.join(here, "stories.json")))["stories"]
    story = next(s for s in stories if s["id"] == story_id)
    pal = PALETTES[story.get("palette", "day")]
    pct = int(arg("--scale", "ROBLOX_SCALE", "50"))
    out = arg("--out", "ROBLOX_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "blender"))
    engine_env = os.environ.get("ROBLOX_ENGINE", "")
    os.makedirs(out, exist_ok=True)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    engine = 'CYCLES'
    if engine_env != 'CYCLES':
        for cand in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
            try:
                sc.render.engine = cand; engine = cand; break
            except Exception:
                continue
    if engine == 'CYCLES':
        sc.cycles.samples = 6; sc.cycles.use_denoising = True
        # Flat toon scene: deep light bounces only burn CPU (measured ~47s/frame before)
        sc.cycles.max_bounces = 4
        sc.cycles.diffuse_bounces = 2
        sc.cycles.glossy_bounces = 2
        sc.cycles.transmission_bounces = 0
        sc.cycles.volume_bounces = 0
        sc.cycles.transparent_max_bounces = 2
    else:
        try: sc.eevee.taa_render_samples = 32
        except Exception: pass
    print("ENGINE", engine)
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = pct
    sc.render.fps = 30
    sc.frame_start, sc.frame_end = max(1, chunk_start), min(frames, chunk_end)
    sc.view_settings.view_transform = 'Standard'

    # Sky gradient by view height: #B8D9FF horizon -> #3378F7 zenith
    w = bpy.data.worlds.new("Sky"); sc.world = w; w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes["Background"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = -0.05; mr.inputs["From Max"].default_value = 0.55
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = srgb(pal["sky_h"])
    ramp.color_ramp.elements[1].color = srgb(pal["sky_z"])
    nt.links.new(tc.outputs["Normal"], sep.inputs["Vector"])
    nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 0.9

    sun_data = bpy.data.lights.new("Sun", 'SUN'); sun_data.energy = pal["sun_e"]
    sun_data.color = srgb(pal["sun_c"])[:3]
    sun = bpy.data.objects.new("Sun", sun_data); sc.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(48), 0, math.radians(35))

    # ---- textured materials (canvas paintings, like the reference outfits/sets)
    rng = random.Random(42)
    g1, g2 = hex01(pal["grass"][0]), hex01(pal["grass"][1])
    grass_px = []
    for _ in range(256 * 256):
        base = g1 if rng.random() < 0.62 else g2
        j = (rng.random() - 0.5) * 0.05
        grass_px.append(tuple(max(0.0, min(1.0, c + j)) for c in base))
    gi = [0]
    def grass_fn(x, y):
        gi[0] += 1
        return grass_px[gi[0] - 1]
    grass_m = canvas_mat("GrassTex", 256, 256, grass_fn, repeat=(10, 10))
    def asphalt_fn(x, y):
        v = 0.16 + ((x * 7 + y * 13) % 5) * 0.012
        return (v, v, v * 1.08)
    road_m = canvas_mat("AsphaltTex", 128, 128, asphalt_fn, repeat=(2, 8))
    def brick_fn(x, y):
        row = y // 16
        off = 16 if row % 2 else 0
        if y % 16 < 2 or (x + off) % 32 < 2: return (0.82, 0.74, 0.62)  # mortar
        v = 0.62 + ((x // 32 * 3 + row * 7) % 4) * 0.05
        return (v, v * 0.36, v * 0.24)
    brick_m = canvas_mat("BrickTex", 128, 128, brick_fn, repeat=(3, 2))
    shirt_a, shirt_b = hex01(story["shirt"][0]), hex01(story["shirt"][1])
    def stripes_fn(x, y):
        return shirt_a if (y // 18) % 2 == 0 else shirt_b
    shirt_m = canvas_mat("StripeShirt", 128, 128, stripes_fn, repeat=(1, 2))
    def jeans_fn(x, y):
        base = (0.20, 0.32, 0.72)
        if y > 104 and ((18 < x < 44) or (84 < x < 110)): return (0.30, 0.44, 0.86)  # pockets
        if x % 32 == 0: return (0.85, 0.65, 0.25)  # stitch lines
        return base
    jeans_m = canvas_mat("JeansTex", 128, 128, jeans_fn)

    line_m = mat("Line", "#FAC726"); walk_m = mat("Sidewalk", "#B9BDC2")
    skin = mat("Skin", "#F5CD30"); hair_m = mat("Hair", story["hair"])
    dark = mat("Dark", "#1A1428"); bulb_m = mat("Bulb", "#FFD65A", emit=pal["bulb"])
    trunk = mat("Trunk", "#6E4623"); leaf = mat("Leaf", "#2E8232"); roof_m = mat("Roof", "#8A4A2E")

    box("Ground", (0, 4, -0.25), (16, 11, 0.25), grass_m, bevel=0)
    box("Road", (0, -0.6, 0.02), (1.05, 8, 0.03), road_m, bevel=0)
    for sx in (-1, 1):
        box(f"Sidewalk{sx}", (sx * 1.45, -0.6, 0.04), (0.35, 8, 0.05), walk_m, bevel=0)
    for i in range(7):
        box(f"Centre{i}", (0, -5.2 + i * 1.8, 0.06), (0.11, 0.55, 0.03), line_m, bevel=0)
    flower_cols = ["#FF5A8A", "#FFFFFF", "#FFD23F"]
    for i in range(26):
        x, y = -5.5 + (i * 0.83) % 11, -1.6 + (i * 0.47) % 8
        if abs(x) < 1.6: continue
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07, location=(x, y, 0.09))
        fl = bpy.context.object; fl.name = f"Flower{i}"
        fl.data.materials.append(mat(f"FlowerM{i}", flower_cols[i % 3]))

    def house(x, y, wall_mat, s=1.15):
        box(f"House{x}", (x, y, 1.05 * s), (1.25 * s, 0.9 * s, 1.05 * s), wall_mat)
        prism(f"Roof{x}", (x, y, 2.1 * s), 2.9 * s, 2.1 * s, 0.85 * s, roof_m)
        win = mat(f"Win{x}", "#FFDC82", emit=pal["win"])
        for dx in (-0.62, 0.62):
            box(f"Win{x}{dx}", (x + dx * s, y - 0.92 * s, 1.35 * s), (0.24 * s, 0.05, 0.32 * s), win, bevel=0)
        box(f"Door{x}", (x, y - 0.92 * s, 0.55 * s), (0.24 * s, 0.05, 0.55 * s), mat(f"DoorM{x}", "#5A3A22"), bevel=0)
        box(f"Chimney{x}", (x + 0.8 * s, y + 0.3 * s, 3.1 * s), (0.16 * s, 0.16 * s, 0.45 * s), mat(f"Chim{x}", "#7A4A3A"))

    house(-3.8, 3.0, brick_m); house(3.8, 3.0, mat("HouseY", "#F0B450"))
    house(-1.3, 5.2, mat("HouseG", "#78B478")); house(1.5, 5.4, brick_m)

    def tree(x, y, s=1.0):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.10 * s, depth=1.5 * s, location=(x, y, 0.75 * s))
        bpy.context.object.data.materials.append(trunk)
        for dx, dy, dz, r in ((0, 0, 2.0, 0.9), (-0.5, 0.1, 1.6, 0.62), (0.5, -0.1, 1.7, 0.68)):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=r * s, location=(x + dx * s, y + dy * s, dz * s))
            c = bpy.context.object; c.scale = (1, 1, 0.85); c.data.materials.append(leaf)

    tree(-2.9, 0.9, 1.1); tree(3.1, 1.5, 1.2); tree(-5.0, 0.2, 0.9); tree(5.1, 0.6, 1.0)

    # --- playground swings + bench + mailbox + hydrant (busy reference-style props)
    swing_red = mat("SwingRed", "#E03A2E"); swing_metal = mat("SwingMetal", "#8A9098")
    for sx in (-3.4, -1.9):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.05, depth=1.9, location=(sx, 2.6, 0.95))
        bpy.context.object.data.materials.append(swing_red)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.05, depth=1.7, location=(-2.65, 2.6, 1.92))
    top_bar = bpy.context.object; top_bar.rotation_euler = (0, math.radians(90), 0)
    top_bar.data.materials.append(swing_red)
    for sx in (-3.05, -2.25):
        box(f"SwingSeat{sx}", (sx, 2.6, 1.15), (0.22, 0.09, 0.04), swing_metal, bevel=0)
        for dx in (-0.18, 0.18):
            bpy.ops.mesh.primitive_cylinder_add(radius=0.015, depth=0.75, location=(sx + dx, 2.6, 1.55))
            bpy.context.object.data.materials.append(swing_metal)
    box("BenchSeat", (2.6, 1.9, 0.5), (0.85, 0.22, 0.06), mat("BenchWood", "#9A6A3A"), bevel=0)
    box("BenchBack", (2.6, 2.06, 0.85), (0.85, 0.05, 0.28), mat("BenchWood2", "#9A6A3A"), bevel=0)
    box("Mailbox", (-1.95, -0.9, 0.55), (0.26, 0.20, 0.34), mat("MailboxBlue", "#2E5AC8"), bevel=0.04)
    box("MailboxTop", (-1.95, -0.9, 0.95), (0.26, 0.20, 0.08), mat("MailboxRed", "#D63A2E"), bevel=0.03)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.13, depth=0.55, location=(2.05, -1.1, 0.28))
    bpy.context.object.data.materials.append(mat("Hydrant", "#D63A2E"))

    lamp_eyes = []
    def lamp(x, y, name):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.055, depth=2.3, location=(x, y, 1.15))
        bpy.context.object.data.materials.append(dark)
        bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.34, radius2=0.06, depth=0.28, location=(x, y, 2.52))
        bpy.context.object.data.materials.append(dark)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.19, location=(x, y, 2.28))
        bpy.context.object.data.materials.append(bulb_m)
        for si, dx in enumerate((-0.075, 0.075)):
            e = box(f"{name}Eye{si}", (x + dx, y - 0.175, 2.30), (0.035, 0.02, 0.055), dark, bevel=0)
            lamp_eyes.append(e)

    lamp(-1.85, 0.3, "LampL"); lamp(1.85, 0.8, "LampR"); lamp(-2.3, 3.4, "LampL2"); lamp(2.3, 3.8, "LampR2")
    on_at, off_at = int(frames * 0.38), int(frames * 0.80)
    for e in lamp_eyes:
        full = tuple(e.scale); tiny = (full[0] * 0.05, full[1], full[2] * 0.05)
        for f, s in ((1, tiny), (max(2, on_at - 8), tiny), (on_at, full),
                     (off_at, full), (min(frames, off_at + 10), tiny), (frames, tiny)):
            e.scale = s; e.keyframe_insert("scale", frame=f)
        e.scale = tiny

    # --- block kid: striped shirt, jeans, spiky hair, changing drawn faces
    root = bpy.data.objects.new("KidRoot", None); sc.collection.objects.link(root)
    root.location = (-0.9, -0.6, 0)
    box("KidTorso", (0, 0, 0.95), (0.32, 0.18, 0.38), shirt_m, root)
    box("KidHead", (0, 0, 1.62), (0.30, 0.26, 0.28), skin, root)
    # spiky hair: fan of small cones, like the reference hero
    for i, (hx, tilt) in enumerate(((-0.22, -0.5), (-0.12, -0.25), (0.0, 0.0), (0.12, 0.25), (0.22, 0.5))):
        bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=0.10, radius2=0.0, depth=0.36,
                                        location=(hx, 0.06, 1.98))
        sp = bpy.context.object; sp.name = f"HairSpike{i}"
        sp.rotation_euler = (math.radians(-18), 0, tilt)
        sp.data.materials.append(hair_m); sp.parent = root
    bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=0.13, radius2=0.02, depth=0.30,
                                    location=(0.16, -0.20, 1.90))
    fringe = bpy.context.object; fringe.name = "HairFringe"
    fringe.rotation_euler = (math.radians(55), 0, 0.3)
    fringe.data.materials.append(hair_m); fringe.parent = root

    faces = {}
    for kind in ("normal", "scared", "smug"):
        bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, -0.275, 1.62))
        fp = bpy.context.object; fp.name = f"Face_{kind}"
        fp.rotation_euler = (math.radians(90), 0, 0)
        fp.scale = (0.46, 0.40, 1)
        fp.data.materials.append(face_material(f"FaceTex_{kind}", kind))
        fp.parent = root
        faces[kind] = fp
    # faces swap by scale: normal -> scared (lamps stare) -> smug (quiet blink wins)
    f_scared, f_smug = int(frames * 0.34), int(frames * 0.70)
    schedule = {"normal": [(1, 1), (f_scared - 1, 1), (f_scared, 0), (frames, 0)],
                "scared": [(1, 0), (f_scared - 1, 0), (f_scared, 1), (f_smug - 1, 1), (f_smug, 0), (frames, 0)],
                "smug": [(1, 0), (f_smug - 1, 0), (f_smug, 1), (frames, 1)]}
    for kind, keys in schedule.items():
        fp = faces[kind]; full = tuple(fp.scale)
        for f, on in keys:
            fp.scale = full if on else (0.001, 0.001, 1)
            fp.keyframe_insert("scale", frame=max(1, min(frames, f)))
        fp.scale = full if keys[0][1] else (0.001, 0.001, 1)

    arm_r = None
    for sx in (-1, 1):
        box(f"KidLeg{sx}", (sx * 0.16, 0, 0.32), (0.13, 0.16, 0.32), jeans_m, root)
        box(f"KidShoe{sx}", (sx * 0.16, -0.05, 0.05), (0.15, 0.20, 0.06), mat(f"Shoe{sx}", "#4A3220"), root)
        arm = box(f"KidSleeve{sx}", (sx * 0.45, 0, 1.18), (0.10, 0.14, 0.16), shirt_m, root)
        arm.rotation_euler = (0, 0, math.radians(-8 * sx))
        fore = box(f"KidArm{sx}", (sx * 0.50, 0, 0.94), (0.09, 0.13, 0.20), skin, root)
        fore.rotation_euler = (0, 0, math.radians(-8 * sx))
        if sx > 0: arm_r = fore
        box(f"KidHand{sx}", (sx * 0.55, 0, 0.72), (0.10, 0.13, 0.10), skin, root)

    walk_end = int(frames * 0.55)
    for f in range(1, frames + 1, 10):
        t = min(1.0, f / walk_end)
        bob = abs(math.sin(f * 0.35)) * 0.07 if f <= walk_end else 0.0
        root.location = (-0.9 + 1.4 * t, -0.6, bob)
        root.keyframe_insert("location", frame=f)
    root.keyframe_insert("location", frame=frames)
    base_z = arm_r.rotation_euler.z
    for f, dz in ((1, 0), (int(frames * 0.72), 0), (int(frames * 0.78), -0.9),
                  (int(frames * 0.86), -0.3), (int(frames * 0.94), -0.9), (frames, -0.5)):
        arm_r.rotation_euler.z = base_z + dz
        arm_r.keyframe_insert("rotation_euler", frame=max(1, min(frames, f)))

    # --- camera cuts like the reference: wide -> face close -> lamps -> hero
    cam_data = bpy.data.cameras.new("Cam"); cam_data.lens = 42
    cam = bpy.data.objects.new("Camera", cam_data); sc.collection.objects.link(cam)
    sc.camera = cam
    cam.rotation_euler = (math.radians(89), 0, 0)
    # (frame, location) pairs; a 1-frame jump = a hard cut.
    # Segments: wide 0-25% -> face close-up 25-55% -> lamp eyes 55-78% -> hero 78-100%.
    # Camera x tracks the kid (he walks x -0.9 -> 0.5 during the first 55%).
    def fr(x):
        return max(1, min(frames, int(frames * x)))
    shots = [
        (1, (-0.2, -9.0, 1.90)), (fr(0.25), (0.1, -8.2, 1.70)),              # wide town
        (fr(0.25) + 1, (0.0, -2.9, 1.66)), (fr(0.55), (0.45, -2.6, 1.60)),    # face close-up (tracks kid)
        (fr(0.55) + 1, (-1.85, -1.7, 2.30)), (fr(0.78), (-1.70, -1.9, 2.24)),  # lamp eyes close-up
        (fr(0.78) + 1, (0.55, -3.7, 1.48)), (frames, (0.52, -3.2, 1.42)),    # hero wave close
    ]
    for f, loc in shots:
        cam.location = loc
        cam.keyframe_insert("location", frame=max(1, min(frames, f)))

    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "roblox_town.blend"))
    sc.render.filepath = os.path.join(out, "frame_")
    bpy.ops.render.render(animation=True)
    print("RENDERED", out, frames, "frames engine", engine)

if __name__ == "__main__":
    main()
