"""Build a Roblox-style 3D story shot from scratch in Blender (headless OK).

Finn x Blender Roblox 3D rules: R6 block characters with drawn flat faces,
built town from plain parts in saturated flat colours, sky gradient
#B8D9FF -> #3378F7, two-tone grass, warm sun strength 3.5 at ~42 degrees,
Standard view transform, 1080x1920 @ 30 fps, camera always moves.
No Roblox logos, catalog faces or assets are used.

Run:  blender --background --python build_blender_scene.py -- \
        --frames 90 --scale 50 --out out/blender
Env:  ROBLOX_FRAMES, ROBLOX_SCALE, ROBLOX_OUT may replace the flags.
Outputs PNG frames + roblox_town.blend; encode with ffmpeg afterwards.
"""
import bpy, math, os, sys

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

INK = None
def box(name, loc, scale, material, parent=None, bevel=0.02):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object; o.name = name; o.scale = scale
    if material: o.data.materials.append(material)
    if bevel:
        mod = o.modifiers.new("bev", 'BEVEL'); mod.width = bevel
    if parent: o.parent = parent
    return o

def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    def arg(flag, env, default):
        if flag in argv: return argv[argv.index(flag) + 1]
        return os.environ.get(env, default)
    frames = int(arg("--frames", "ROBLOX_FRAMES", "150"))
    pct = int(arg("--scale", "ROBLOX_SCALE", "50"))
    out = arg("--out", "ROBLOX_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "blender"))
    os.makedirs(out, exist_ok=True)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.samples = 16; sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = pct
    sc.render.fps = 30
    sc.frame_start, sc.frame_end = 1, frames
    sc.view_settings.view_transform = 'Standard'  # Finn Roblox rule: no Filmic/AgX

    # sky gradient world #B8D9FF (horizon) -> #3378F7 (overhead)
    w = bpy.data.worlds.new("Sky"); sc.world = w; w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes["Background"]; out_n = nt.nodes["World Output"]
    grad = nt.nodes.new("ShaderNodeTexGradient"); grad.gradient_type = 'LINEAR'
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = srgb("#B8D9FF"); ramp.color_ramp.elements[1].color = srgb("#3378F7")
    nt.links.new(tc.outputs["Generated"], grad.inputs["Vector"])
    nt.links.new(grad.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 1.0

    # warm sun, strength 3.5, ~42 degrees up
    sun_data = bpy.data.lights.new("Sun", 'SUN'); sun_data.energy = 3.5
    sun_data.color = srgb("#FFF1D6")[:3]
    sun = bpy.data.objects.new("Sun", sun_data); sc.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(48), 0, math.radians(35))

    grass = mat("GrassA", "#3D8C21"); grass2 = mat("GrassB", "#4FA32B")
    road_m = mat("Road", "#2E2E33"); line_m = mat("Line", "#FAC726")
    skin = mat("Skin", "#F5CD30"); shirt = mat("Shirt", "#2E88EE"); pants = mat("Pants", "#3F66CF")
    dark = mat("Dark", "#1A1428"); lamp_m = mat("LampGlass", "#FFD65A", emit=2.0)
    trunk = mat("Trunk", "#6E4623"); leaf = mat("Leaf", "#2E8232")

    box("Ground", (0, 4, -0.25), (14, 10, 0.25), grass, bevel=0)
    for i in range(26):  # two-tone noisy grass patches
        x, y = -6 + (i * 0.97) % 12, -1 + (i * 0.61) % 8
        box(f"Patch{i}", (x, y, 0.01), (0.7, 0.45, 0.02), grass2, bevel=0)
    box("Road", (0, -0.4, 0.02), (0.85, 7, 0.03), road_m, bevel=0)
    for i in range(5):
        box(f"Centre{i}", (0, -4.5 + i * 2.2, 0.06), (0.09, 0.55, 0.03), line_m, bevel=0)

    def house(x, y, hexcol, s=1.0):
        m = mat(f"House{x}", hexcol)
        box(f"House{x}", (x, y, 0.9 * s), (1.1 * s, 0.8 * s, 0.9 * s), m)
        roof = box(f"Roof{x}", (x, y, 2.1 * s), (1.35 * s, 1.0 * s, 0.18 * s), mat(f"RoofM{x}", "#783C28"))
        roof.rotation_euler = (0, 0, math.radians(45))
        win = mat(f"Win{x}", "#FFDC82", emit=1.2)
        for dx in (-0.55, 0.55):
            box(f"Win{x}{dx}", (x + dx * s, y - 0.82 * s, 1.15 * s), (0.22 * s, 0.05, 0.3 * s), win, bevel=0)

    house(-3.4, 3.6, "#D65A46"); house(3.4, 3.6, "#F0B450"); house(-1.2, 5.2, "#78B478"); house(1.4, 5.4, "#96A0E6")

    def tree(x, y):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=1.4, location=(x, y, 0.7))
        t = bpy.context.object; t.data.materials.append(trunk)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.85, location=(x, y, 1.9))
        c = bpy.context.object; c.scale = (1, 1, 0.85); c.data.materials.append(leaf)

    tree(-2.4, 1.2); tree(2.6, 1.8); tree(-4.6, 0.6)

    def lamp(x, y):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.05, depth=2.2, location=(x, y, 1.1))
        p = bpy.context.object; p.data.materials.append(dark)
        box(f"LampHead{x}", (x, y, 2.35), (0.22, 0.22, 0.18), lamp_m)
        for dx in (-0.08, 0.08):  # glowing eyes that blink back
            box(f"LampEye{x}{dx}", (x + dx, y - 0.24, 2.35), (0.035, 0.02, 0.05), dark, bevel=0)

    lamp(-1.6, 0.4); lamp(1.6, 0.9)

    # R6-style block kid (parented to a root so he can walk/bob)
    root = bpy.data.objects.new("KidRoot", None); sc.collection.objects.link(root)
    root.location = (-0.9, -0.6, 0)
    box("KidTorso", (0, 0, 0.95), (0.32, 0.18, 0.38), shirt, root)
    box("KidHead", (0, 0, 1.62), (0.30, 0.26, 0.28), skin, root)
    box("KidCap", (0, 0, 1.88), (0.32, 0.28, 0.07), mat("Cap", "#EC1C24"), root)
    for sx in (-1, 1):
        box(f"KidLeg{sx}", (sx * 0.16, 0, 0.32), (0.13, 0.16, 0.32), pants, root)
        box(f"KidArm{sx}", (sx * 0.44, 0, 1.0), (0.10, 0.14, 0.34), skin, root)
        box(f"KidEye{sx}", (sx * 0.14, -0.27, 1.66), (0.045, 0.02, 0.06), dark, root, bevel=0)
    box("KidMouth", (0, -0.27, 1.48), (0.10, 0.02, 0.025), dark, root, bevel=0)

    # camera: narrow tall frame, subject closer, slow push-in + pan (never still)
    cam_data = bpy.data.cameras.new("Cam"); cam_data.lens = 35
    cam = bpy.data.objects.new("Camera", cam_data); sc.collection.objects.link(cam)
    sc.camera = cam
    cam.location = (0, -7.5, 1.7); cam.rotation_euler = (math.radians(90), 0, 0)
    cam.keyframe_insert("location", frame=1)
    cam.location = (0.8, -5.6, 1.55); cam.keyframe_insert("location", frame=frames)

    # kid walks in and bobs
    for f in range(1, frames + 1, 10):
        t = f / frames
        root.location = (-0.9 + 1.5 * t, -0.6, abs(math.sin(f * 0.35)) * 0.07)
        root.keyframe_insert("location", frame=f)
    root.keyframe_insert("location", frame=frames)

    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "roblox_town.blend"))
    sc.render.filepath = os.path.join(out, "frame_")
    bpy.ops.render.render(animation=True)
    print("RENDERED", out, frames, "frames")

if __name__ == "__main__":
    main()
