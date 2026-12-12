---
name: finn-x-blender-mcp
description: Builds 4K 3D animations, motion-graphic widgets, Ricks Clips 2.5D/3D story shorts, Roblox/Minecraft Blender stories, and viral code animations using Blender MCP, Three.js/Remotion, and Claude. Use when the user types /finn-x-blender-mcp or asks to build a 3D animation, Ricks Clips style short, Roblox/Minecraft Blender story, 4K cutaway/x-ray/map/chart shot, UI widget, or Kurzgesagt/Infographics/Stickman coded animation. Do not use for editing existing footage, writing standalone scripts, one-off image generation, or ordinary chat.
---

# Blender MCP — single-file skill

One file, nothing to unzip. It is the whole kit: the router, the shot library, the studio engine docs, the workflows, and the hooks kit at the end.

Drop it in as `SKILL.md` in a skill folder, or attach it to a session, then call `/finn-x-blender-mcp`. Read `R` first; it sends you to the right module by name. Every module is a numbered section (`G` guide, `W` workflow, `S` studio, `F` studio references, `L` library, `C` code readme, `K` code). Where the text says § `G03`, jump to section G03.

## Contents

R · FINN-X-BLENDER-MCP.md
G01 · guide/build-manual.md
G02 · guide/shots-archive-and-era.md
G03 · guide/shots-dossier-series.md
G04 · guide/shots-drift-and-marionette.md
G05 · guide/shots-geo-and-numbers.md
G06 · guide/shots-goods-and-marks.md
G07 · guide/shots-interface-cards.md
G08 · guide/shots-object-forensics.md
G09 · guide/shots-worlds-and-figures.md
G10 · guide/technique-handbook.md
G11 · guide/triage-guide.md
W01 · guide/workflow-infographics-show.md
W02 · guide/workflow-kurzgesagt.md
W03 · guide/workflow-map-explainers.md
W04 · guide/workflow-minecraft-3d-blender.md
W05 · guide/workflow-ricks-clips-prompt.md
W06 · guide/workflow-roblox-1shot.md
W07 · guide/workflow-roblox-2d-what-if.md
W08 · guide/workflow-roblox-3d-blender.md
W09 · guide/workflow-stickman.md
S · ricks-clips-studio/SKILL.md
F01 · ricks-clips-studio/references/01_WORKFLOW.md
F02 · ricks-clips-studio/references/02_STORY_FORMULA.md
F03 · ricks-clips-studio/references/03_CAMERA_GRAMMAR.md
F04 · ricks-clips-studio/references/04_SHAPE_GUIDE.md
F05 · ricks-clips-studio/references/05_AGENT_TEAM.md
F06 · ricks-clips-studio/references/06_CHECKS.md
F07 · ricks-clips-studio/references/07_BASIC_LIGHT.md
F08 · ricks-clips-studio/references/08_PREMIUM_LIGHT.md
L01 · ricks-clips-studio/library/characters/CHARACTERS.md
L02 · ricks-clips-studio/library/characters/characters.json
L03 · ricks-clips-studio/library/environments/ENVIRONMENTS.md
C · ricks-clips-studio/code/CODE_README.md
K01 · ricks-clips-studio/code/package-lock.json
K02 · ricks-clips-studio/code/package.json
K03 · ricks-clips-studio/code/remotion.config.ts
K04 · ricks-clips-studio/code/render.bat
K05 · ricks-clips-studio/code/render.command
K06 · ricks-clips-studio/code/src/Root.tsx
K07 · ricks-clips-studio/code/src/engine/VERSION
K08 · ricks-clips-studio/code/src/engine/camera/camera.ts
K09 · ricks-clips-studio/code/src/engine/camera/takes_api.ts
K10 · ricks-clips-studio/code/src/engine/chars/charparts.ts
K11 · ricks-clips-studio/code/src/engine/chars/faceLight.ts
K12 · ricks-clips-studio/code/src/engine/chars/rig.tsx
K13 · ricks-clips-studio/code/src/engine/chars_full/charparts.ts
K14 · ricks-clips-studio/code/src/engine/chars_full/faceLight.ts
K15 · ricks-clips-studio/code/src/engine/chars_full/rig.tsx
K16 · ricks-clips-studio/code/src/engine/check/check_framing.ts
K17 · ricks-clips-studio/code/src/engine/check/check_logic.ts
K18 · ricks-clips-studio/code/src/engine/check/gates.ts
K19 · ricks-clips-studio/code/src/engine/core/clock.ts
K20 · ricks-clips-studio/code/src/engine/core/staging.ts
K21 · ricks-clips-studio/code/src/engine/kits/downtown/street.tsx
K22 · ricks-clips-studio/code/src/engine/kits/downtown/town.tsx
K23 · ricks-clips-studio/code/src/engine/kits/downtown/townData.ts
K24 · ricks-clips-studio/code/src/engine/kits/grocery/store.tsx
K25 · ricks-clips-studio/code/src/engine/kits/streetcar/streetcar.tsx
K26 · ricks-clips-studio/code/src/engine/look/draw.ts
K27 · ricks-clips-studio/code/src/engine/look/ink.ts
K28 · ricks-clips-studio/code/src/engine/look/look.ts
K29 · ricks-clips-studio/code/src/engine/look/premium.ts
K30 · ricks-clips-studio/code/src/engine/render/Video.tsx
K31 · ricks-clips-studio/code/src/engine/tools/align.py
K32 · ricks-clips-studio/code/src/engine/tools/camdbg.ts
K33 · ricks-clips-studio/code/src/engine/tools/estimate_timeline.py
K34 · ricks-clips-studio/code/src/engine/tools/sbs.py
K35 · ricks-clips-studio/code/src/engine/tools/sheet.py
K36 · ricks-clips-studio/code/src/engine/tools/stills.mjs
K37 · ricks-clips-studio/code/src/engine/tools/stills.sh
K38 · ricks-clips-studio/code/src/engine/tools/timeline.py
K39 · ricks-clips-studio/code/src/index.ts
K40 · ricks-clips-studio/code/src/videos/01_example/ENGINE
K41 · ricks-clips-studio/code/src/videos/01_example/VERSION
K42 · ricks-clips-studio/code/src/videos/01_example/look.ts
K43 · ricks-clips-studio/code/src/videos/01_example/set.tsx
K44 · ricks-clips-studio/code/src/videos/01_example/solids.ts
K45 · ricks-clips-studio/code/src/videos/01_example/stage.ts
K46 · ricks-clips-studio/code/src/videos/01_example/takes.ts
K47 · ricks-clips-studio/code/src/videos/01_example/timeline.ts
K48 · ricks-clips-studio/code/src/videos/01_example/tsconfig.json
K49 · ricks-clips-studio/code/src/videos/_template/ENGINE
K50 · ricks-clips-studio/code/src/videos/_template/VERSION
K51 · ricks-clips-studio/code/src/videos/_template/look.ts
K52 · ricks-clips-studio/code/src/videos/_template/set.tsx
K53 · ricks-clips-studio/code/src/videos/_template/solids.ts
K54 · ricks-clips-studio/code/src/videos/_template/stage.ts
K55 · ricks-clips-studio/code/src/videos/_template/takes.ts
K56 · ricks-clips-studio/code/src/videos/_template/timeline.ts
K57 · ricks-clips-studio/code/src/videos/_template/tsconfig.json
K58 · ricks-clips-studio/code/tsconfig.json

---

## R — FINN-X-BLENDER-MCP.md

````md
# Finn × Blender MCP

Turn a short idea plus a reference image into a finished, high-budget-looking animated shot. The skill encodes one creator's working method and every fix learned while making about twenty shots, so a new shot lands close on the first try instead of repeating the same mistakes.

The method in one line: **agree on a picture first, build to that picture, prove it with one frame, then render.**

## What the user gives you

- A short prompt describing the shot ("a 4-second shot of ...").
- Usually a reference image or screenshots of the look they want. Start, middle and end screenshots are best, because they show the motion as well as the look.
- Sometimes their own 3D models, footage or text.

If the prompt is missing something the shot cannot be built without (on-screen text, or a model for a hero character), ask for it once, alongside the reference frame. Otherwise make a sensible choice and state it.

## Step 1: Check what is connected

Look at the tools in the session before doing anything else. This decides the route, and it is done silently.

| Connected | Route |
|---|---|
| Higgsfield image generation and Blender | Full route: reference frame, approval, Blender build. Best results. |
| Blender only | Skip the generated frame. Work from the user's prompt and screenshots, and lean harder on the test frame in Step 5. |
| Higgsfield only | Generate and approve the frame, then build with the best animation tool the session has (see "Without Blender"). |
| Neither | Write the full shot brief (Step 3) and tell the user which connection gets them the rest. |

"Blender connected" means a tool that runs Python inside the user's Blender. "Higgsfield image generation" means a tool that actually creates images; a Higgsfield connector that can only browse models or past generations does not count.

## Step 2: Reference first

The approved frame is the contract for the whole build. Fixing a still costs seconds; discovering a wrong look after a three-hour render costs the evening. So nothing gets built until the user has said yes to a picture.

1. Study whatever the user attached: layout, palette, type, lighting, how much is in focus.
2. Expand their short prompt into a full frame prompt. Pick the nearest recipe from the library (Step 3 table) and borrow its structure. Describe **one moment**: the frame where the most elements are visible and the idea reads at a glance. Spell out every piece of on-screen text in quotes, the lighting, the depth of field and the finish.
3. Generate it with Higgsfield:
   - Model: **GPT Image 2.6 Sunburst** (id `gpt_image_2_6`). If the user's Higgsfield does not offer it, list the models and use the highest-quality general image model, and say which one.
   - Resolution: **4K**. Quality: high. Aspect 16:9 unless the user asked for vertical.
   - Pass the user's reference image in as an image reference so the frame follows it.
   - One image per generation. Each one spends the user's credits, so offer variations only if they ask.
4. Show the frame and ask for a yes or for changes. Regenerate until they confirm.

No Higgsfield: say plainly that there is no generated reference this time, describe the planned frame in a few lines, and get a yes on that instead.

Higgsfield is also useful **inside** a shot: printed artwork, photos, labels, card art, backdrop plates. Generate those as images and use them as textures.

## Step 3: Write the shot brief

Before touching Blender, write the brief in the layout the proven prompts use. It keeps the build honest and gives the user one last cheap place to correct course.

```
Shot: <name>, <seconds> s (<frames> frames), 3840x2160, 30 fps, Cycles
Design: what is in frame, where, all on-screen text in quotes
Animation: each move as a bullet, with timing (seconds or frames)
Lighting: key, rim, fill, practicals, haze
Finish: grade, bloom, grain, vignette
Assets: which supplied models and images are used, and for what
Output: where files are saved, what is delivered
```

Read the matching recipe file before writing the brief. Each recipe holds the prompt that worked and what went wrong before it did.

| The user wants | Read |
|---|---|
| A hero object with callout lines and labels, a see-through anatomy shot, a globe or map highlight | `§ G08` |
| A desk or evidence board, a page reveal, a character with floating displays, a giant set with tiny figures, a price or auction callout, magazines or comics, a light table collage, a title card | `§ G03` |
| A drifting figure with glowing text, a collectible card reveal, a hand with puppet strings, a callout card that follows a subject | `§ G04` |
| A 3-second UI widget (scan, map, code entry, lock), or rendering a set of clips together | `§ G07` |
| A route traced on a map, a bar chart, a line graph, a timeline, a statistic shown as people, a side-by-side comparison | `§ G05` |
| A product hero shot, an exploded view, a logo reveal, moving type or a quote, a lower third or other overlay for footage, a phone screen | `§ G06` |
| An old photo given depth, a newspaper headline, the user's footage on a period TV, a strategy or battle table, a flight over terrain | `§ G02` |
| A city at night, a network of glowing nodes, DNA or another science subject, a domino chain, stacks of money, a miniature room, a looping background | `§ G09` |
| **Ricks Clips style** (2D white-head character inside 3D Blender/Three.js world, full Remotion studio with 20 characters, downtown/grocery sets, Lite/Full lighting) | `§ S` + `§ W05` |
| **Roblox 3D Blender stories** or **2D Roblox "What If"** animated Shorts ($0 Claude × Blender) | `§ W08`, `§ W06`, or `§ W07` |
| **Minecraft 3D Blender story Shorts** ($0 Claude × Blender) | `§ W04` |
| **Viral full-code animations** (Kurzgesagt, The Infographics Show, Stickman, Map Explainers) | `§ W02`, `§ W01`, `§ W09`, or `§ W03` |

The first four files are the original library: prompts that were rendered and fixed until they worked. The last four are the extended library: prompts written to the same method to cover more kinds of shot, not yet rendered. Use both the same way, but with an extended recipe expect one more round of fixes at the test frame, and tell the user when a recipe is untested if they ask how sure the result is.

Nothing matches: use the closest recipe for structure and the house rules below for everything else. The recipes are examples of the method, not a fixed menu. `§ G11` has a table for matching any shot to a structure, and seven questions to answer before writing the brief.

## Step 4: Build in Blender

Read `§ G01` before the first Blender call. It covers scene setup, the technical fixes behind the house rules, and how to check your own work.

Read `§ G10` as well when the shot needs anything beyond that: writing a stronger reference-frame prompt, lens and lighting choices, timing, changes between Blender versions, transparent backgrounds, loops, physics, crowds of objects, footage or photos inside a shot, maps, data, or vertical video.

Build in this order: assets and layout, materials, lighting, camera move, element animation, finish. Put every move on the Blender timeline so the user can scrub it. Save the project early and often.

## Step 5: One frame before the full render

Render one 4K still at the hero moment (the same moment as the reference frame). Look at it yourself, compare it with the reference point by point, fix what does not match, and only then show the user. For a shot with a big change (a page reveal, a wide opening and a pushed-in ending), render one still of each state.

Do not start the full render until the user approves the still. This step is what makes "close on the first try" true.

If the still does not look good, or the user says something is off and cannot say what, read `§ G11`. It lists what to fix first, the usual cause behind each symptom, and how to simplify a shot that is still not working after two rounds of fixes.

## Step 6: Render and deliver

- Time one frame at final settings and multiply by the frame count. Keep the whole render **under three hours**; lower samples before lowering resolution.
- Render in the background so Blender stays usable, and keep the computer awake for the duration.
- Check the first few finished frames before letting the rest run.
- Deliver a 4K 30 fps MP4 plus the individual frames, saved in the user's Downloads folder (a subfolder per shot) unless they name another place.
- Finish by telling the user exactly where every file is.

## House rules

These apply to every shot. Each exists because the opposite was tried and looked wrong.

**Format and pacing**
- 3840x2160, 30 fps, rendered in Cycles.
- Widgets: 3 seconds (90 frames). Cinematic shots: 4 to 6 seconds (120 to 180 frames). Slow reveals such as a turning globe or a sliding page: 8 seconds (240 frames).
- One idea per shot. Reveal elements one after another, never all at once.
- The camera always moves, slowly: a push-in, a drift, or an orbit of 10 to 40 degrees. Movement with parallax is what separates a shot from a slideshow.
- Widgets pop in with a slight overshoot in the first half second and shrink away in the last quarter second.

**Look**
- It must read as a filmed scene, not a 3D demo on a black background. Give the subject a lit backdrop, haze or mist to sit in, and a clear light direction.
- Very little grain. No heavy specks. A gentle vignette. Heavy grain was the first mistake made and the first one fixed.
- Soft bloom on bright elements. No flat, uniform glow around objects; it looks cheap. Use a thin bright edge with layered haze falling off.
- Spend the effort on texture and light: paper fibres, wood grain, worn metal, smudged glass, dust in the air. Clean, perfect surfaces read as fake.
- Light with a key, a rim and a little fill. Keep dark shots readable: a subject lost in black is not moody, just missing.

**Text, labels and interface elements**
- Callouts are thin white leader lines from a point on the subject to a small label: a bold line with a lighter sub-line beneath.
- Interface text: a clean, medium-weight sans serif. Titles: a light serif with bold sans beneath. Retro game text: a pixel font. Anything described as handwritten must look handwritten, never typed.
- Text stays steady, readable and fully inside the frame for the whole camera move. Check the first, middle and last frame.
- Cards and labels stay square to the camera during orbits.
- Floating displays are real objects at different depths in the scene, not a flat overlay, so they shift against the subject when the camera moves.

**Colour**
- Colour comes from the reference frame. With no reference: a dark, moody base with one accent colour, and a single grade over the whole frame (cool teal, warm sepia, or black and white with one colour).
- A series shares one palette and one finish so the shots cut together.

**Sound**
- These shots are silent. This skill does not make sound; tell the user to add music and effects in their edit if they ask.

**Assets**
- Never model a hero animal, person or hand from scratch. A hand-built shark looked childish. Use the model the user supplies as the outside and build only what goes around or inside it.
- If the user has no model for a hero character, say so before building: ask them to supply one (.blend, .fbx or .glb), or agree a treatment that hides the gap, such as a silhouette or a faceted statue. Hard-surface props, rooms, paper and interface elements are fine to build.
- If an imported scene has missing textures, replace them with a plain fitting material instead of leaving them broken.

**Originality**
- Every logo, cover, title, card and name in a shot is an original design. If the user's reference contains a real logo, name or ID details, take the style and leave the specifics.

## Mistakes already made, so do not repeat them

| What went wrong | Do this instead |
|---|---|
| Far too much grain | Keep grain very low; let the denoiser do its job |
| A dial behind glass rendered dark | Make sure light passes through the glass to what is behind it |
| Hand-built animal looked childish | Use a supplied model for the outside |
| Looked like a 3D demo on black | Lit backdrop, one clear sun or key, mist to blend the subject in |
| Flat outer glow looked cheap | Thin bright edge plus layered haze |
| Page flip with objects resting on the page | Slide the page off instead |
| Interface laid on as a flat overlay | Real panels at different depths |
| Diagonal wireframe on a face | Thin horizontal scan lines following the face |
| Figures walking stiffly | Let them stand and look around; lead with the light, body follows |
| Light beams invisible | Thin haze so beams show as cones |
| Callout drifted off the edge during an orbit | Check the label's position at start, middle and end |
| Pale strip and shadow over an open page | Clean page edges, nothing shadowing the spread |
| Handwritten notes in a typed font | Real handwriting |
| Mist hid the horizon | Keep mist light enough that the curve still reads |
| Planet looked cut off | Soft mist at the edge, densest at the surface |
| Back of a spinning card was a blank slab | Design both sides of anything that turns |
| A planned light burst was missing from the render | Check every listed light is visible in the test frame |
| Files saved to the wrong folder | Downloads, and say exactly where |
| A render that ran too long | Time one frame first; stay under three hours |

## Without Blender

Blender gives the best results, and the skill should say so once, without nagging. When no Blender connector is present, still complete Steps 1 to 3, then:

- If the user has Blender installed but not connected, offer to write the whole build as one Python script they can paste into Blender's Scripting tab and run. Follow the playbook exactly as if you were running it.
- Otherwise build the shot with the best animation or rendering tool the session offers, holding to the approved frame and the house rules. Say which house rules that tool cannot meet (true depth of field, real haze, 4K) so the user knows what they are getting.

## What a good run looks like

**User:** `/finn-x-blender-mcp` a 4-second shot of a vintage pocket watch with labels pointing at its parts, dark and moody. (reference image attached)

**You:**
1. Check tools: Higgsfield and Blender both present.
2. Read `§ G08`, write a frame prompt for the hero moment, generate it at 4K with the reference attached, show it. "Here is the reference frame. Say yes to build it, or tell me what to change."
3. On yes: write the shot brief, read the playbook, build.
4. Render one 4K still, compare with the frame, fix, show.
5. On approval: time a frame, render in the background, deliver the MP4 and frames, and say where they are.
````

## G01 — guide/build-manual.md

````md
# Blender playbook

How to build, check and render a shot so it meets the house rules in § R. Read this before the first Blender call.

## Contents

- Before you start
- Project folder
- Scene setup
- Bringing in the user's models
- Making it look filmed
- Text, callouts and interface panels
- Animation
- Checking your own work
- Render budget
- Background render, staying awake, encoding
- Final report

## Before you start

Blender's Python API changes between versions (the compositor glare node, how animation data is stored, the default colour transform). Check the running version with `bpy.app.version_string` first, and if the connector offers an API or manual search tool, look a call up before relying on memory. A short lookup is cheaper than a failed build.

Work in small steps through the connector: one call to set up, one for assets, one per group of objects. Small calls are easy to check and easy to redo. Never run the full animation render inside a connector call; it blocks Blender and the call will time out (see "Background render").

## Project folder

Everything for a shot lives in one folder so the user can find it and nothing lands in the wrong place:

```
Downloads/<shot-name>/
    <shot-name>.blend
    stills/      test frames shown for approval
    frames/      the rendered image sequence
    <shot-name>_4K.mp4
```

Use Downloads unless the user names another folder. Save the .blend as soon as the scene exists, and again before every render.

## Scene setup

```python
import bpy
s = bpy.context.scene
s.render.engine = 'CYCLES'
s.render.resolution_x, s.render.resolution_y = 3840, 2160
s.render.resolution_percentage = 100
s.render.fps = 30
s.frame_start, s.frame_end = 1, 120          # seconds x 30
s.cycles.use_denoising = True
s.cycles.use_adaptive_sampling = True
s.render.image_settings.file_format = 'PNG'  # render frames, encode after
```

Frame counts: 3 s = 90, 4 s = 120, 5 s = 150, 6 s = 180, 8 s = 240.

Use the GPU when the machine has one (Cycles render devices are set in the Cycles add-on preferences, then `s.cycles.device = 'GPU'`). Fall back to CPU without comment if there is none.

Render an image sequence, not a movie file. If a render is interrupted the finished frames survive, and single bad frames can be redone.

Vertical requests: swap to 2160x3840 and recompose; do not crop a horizontal shot.

## Bringing in the user's models

- Append from a .blend with `bpy.data.libraries.load(path, link=False)`, then link the objects into the scene. Import .fbx and .glb with their importers.
- Models often arrive with missing textures. Look for a textures folder or zip next to the model, unpack it into the project folder and relink. Anything still missing gets a plain material that fits the object (dark wood for furniture, for example), never the pink "missing" look.
- Check for a skeleton before planning a pose. No skeleton means the model moves as one piece: tilt, rotate, drift. Do not try to bend limbs.
- Pose rigged characters out of the default arms-out pose before anything else, and set an expression if the face has controls.
- A faceted statue look: duplicate the model, apply a Decimate modifier down to roughly 2,000 faces, shade flat, give it a mirror-bright metal.
- Tiny background figures: a decimated copy is enough, and it renders faster.

## Making it look filmed

These are the fixes behind the "do not repeat" table in § R.

**Something behind glass is too dark.** In Cycles, glass casts a near-solid shadow, so a watch dial or anything inside a glass shell goes black. Fix it in the glass material: mix the Glass shader with a Transparent shader, using the Light Path node's "Is Shadow Ray" output as the mix factor, so shadow rays pass straight through. A small hidden light inside the object also works. Confirm in the test frame that the thing behind the glass is readable.

**See-through bodies (the x-ray look).** Tinted glass for the shell with the same shadow fix, and raise the transparent and transmission bounce limits in the light path settings, otherwise the inside renders as black patches where rays run out.

**Not a 3D demo on black.** Never leave the world pure black behind a hero object. Use a dark but lit backdrop (a large curved plane or a dim gradient world), one clear key direction, and a thin haze so the subject sits in air.

**Haze and visible beams.** Put a large cube around the set with a volume material at very low density. Start low and raise it until light cones from spot lights just read; too much greys out the whole frame and slows the render badly. For mist around a planet or floor, drive density by height so it is thickest at the surface and gone a short way up, and keep it thin enough that the outline behind still shows.

**Edge glow that does not look cheap.** No uniform emissive halo. Use a thin bright rim on the lit side (a slightly larger shell with a fresnel-driven emission, or a real rim light) and let layered haze carry the falloff.

**Bloom.** Cycles has no bloom setting. Add it in the compositor with a Glare node (fog glow or bloom for soft glow, streaks for a horizontal streak), mixed in gently. Bright text and bulbs should glow; the whole frame should not go milky.

**Grain and specks.** Rely on the denoiser and enough samples for a clean image. If the reference has grain, add a very light amount in the compositor at the end. Fireflies (stray bright pixels) are not film grain: clamp indirect light or raise samples to remove them.

**Depth of field.** Turn on depth of field on the camera, focus on an empty placed at the subject, and animate the empty if focus should travel. Shallow focus sells scale, but check that everything the brief says must be sharp actually is.

**Texture.** Flat colour reads as fake. Layer procedural noise into roughness and bump for paper, wood, concrete, metal and glass (smudges and dust on glass especially). Where a surface needs real artwork (a magazine cover, a photo, a printed film), use an image texture; Higgsfield can generate it.

**Top-down paper and page scenes.** Give sheets a little thickness, curl and offset so they catch light. When a page with objects resting on it must go, slide it out; do not flip it. After any page move, look at the spread for stray strips, gaps and shadows falling across it.

**Light list.** Build every light named in the brief and give each a clear job (key, rim, fill, kicker, practical). In the test frame, confirm each one is visibly doing that job. A missing burst or rim is easy to overlook until the final render.

## Text, callouts and interface panels

- Build text as real text objects with a font that fits the role (see house rules), converted to mesh only if needed. Use fonts already on the user's machine; if a handwriting font is not available, make the handwriting as an image texture instead of falling back to a typed font.
- A callout is: a small marker on the subject, a thin emissive line, and a label (bold line, lighter sub-line). Make the line a curve so it can draw on by animating the curve's end bevel factor from 0 to 1.
- Labels that must face the camera during an orbit get a Copy Rotation constraint from the camera (or a track constraint). Labels that follow a moving subject are parented to an empty that follows the subject, not to the camera.
- Interface panels are planes or thin slabs placed at different distances from the camera, some in front of the subject and some behind, so the camera move produces parallax. Do not composite them as a 2D overlay.
- Scan lines on a face are thin lines projected onto or shrink-wrapped to the surface, horizontal, so they follow its shape.

**Keep it in frame.** After the camera is animated, test every label and card at the first, middle and last frame:

```python
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

problems = []
for f in (s.frame_start, (s.frame_start + s.frame_end) // 2, s.frame_end):
    s.frame_set(f)
    for ob in labels:                       # your label and card objects
        for corner in ob.bound_box:
            x, y, z = world_to_camera_view(s, s.camera, ob.matrix_world @ Vector(corner))
            if not (0.03 < x < 0.97 and 0.03 < y < 0.97 and z > 0):
                problems.append((ob.name, f, round(x, 2), round(y, 2)))
print(problems or "all labels inside the frame")
```

If anything fails, move the label or tighten the orbit and test again.

## Animation

- Put every move on the timeline as keyframes so the user can scrub it in Blender.
- Camera orbits: parent the camera to an empty at the subject and rotate the empty; add the push-in on the camera's local axis. Keep moves slow and eased.
- Pop-in with overshoot: scale 0, then slightly past full size, then settle (three keyframes over about half a second). Exit by scaling to 0 over the last quarter second.
- Stagger reveals a few frames apart in the order the brief lists them. Write the frame number of each beat in the brief and build to those numbers.
- Flicker-on for lights and text: a few on/off keyframes with constant interpolation, then hold on.
- Human-feeling motion (a figure looking around, a flashlight sweeping): slow drifts, small irregular jitter, and one quick move, each offset in time per figure. Let the light lead and the body follow a few frames later. Identical timing on every figure looks mechanical.
- Things that stay attached (threads, cables, leader lines to a moving subject) need their ends driven by the objects they join, with hooks or constraints. Check attachment at several frames, not just the first.
- A turning object shows its back. Design both sides.

## Checking your own work

Look before you show. After each stage, render a still or a viewport image to the stills folder and open it. Compare against the reference frame point by point:

1. Layout: is each element where it is in the reference, and the same size?
2. Text: is every word present, spelled right, readable, in the right font role?
3. Light: direction, contrast, colour. Is the subject readable? Is each named light visible?
4. Finish: grain low, bloom soft, vignette gentle, no fireflies, no stray strips or gaps.
5. Pitfalls: go through the recipe's "what went wrong" list and the table in § R.

Fix what fails, re-render, and only then show the user the 4K still.

## Render budget

Time one frame at final settings, then:

| Clip | Frames | Longest time per frame to stay under 3 hours |
|---|---|---|
| 3 s | 90 | 120 s |
| 4 s | 120 | 90 s |
| 5 s | 150 | 72 s |
| 6 s | 180 | 60 s |
| 8 s | 240 | 45 s |

Over budget: lower samples and let the denoiser cover it, reduce light bounces, thin or simplify volumes, and hide what the camera never sees. Lower resolution last, and only with the user's agreement. Tell the user the estimated render time before starting.

## Background render, staying awake, encoding

Save the .blend, then start a separate Blender process so the open Blender stays usable:

```python
import bpy, subprocess
blend = bpy.data.filepath
cmd = [bpy.app.binary_path, "-b", blend, "-o", "//frames/frame_####", "-a"]
# macOS: prefix with ["caffeinate", "-i"] to keep the computer awake while it runs
subprocess.Popen(cmd)
```

On Windows and Linux, ask the user to turn sleep off for the length of the render, since there is no single built-in command that is safe to run for them.

After the first three or four frames exist, open them. If they are right, let it run. If not, stop the process, fix, restart.

Encode when the sequence is complete. With ffmpeg:

```
ffmpeg -framerate 30 -i frames/frame_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 14 <shot-name>_4K.mp4
```

No ffmpeg on the machine: load the image sequence into Blender's video sequencer and render it out as an H.264 MP4. To join several clips, encode each one first and then concatenate them into one more MP4.

Do not report a render as finished until the last frame exists and the MP4 opens.

## Final report

End with a short list: the MP4, the frames folder, the .blend, each with its full path, plus the render time and anything that differs from the approved frame.
````

## G02 — guide/shots-archive-and-era.md

````md
# Archive and history shots

Old photographs given depth, newspaper headlines, footage on a period screen, strategy tables and flights over terrain.

**Status of this file: extended library.** These prompts were written from the house rules and the structure of the original prompts, to cover shots the original library does not. They have not been rendered yet. Use them the same way as the originals, but treat the test frame in Step 5 as essential, and expect one more round of fixes than a proven recipe needs.

History shots carry a duty the others do not: what is on screen will be taken as fact. Real photographs are shown as they are, real positions and dates come from the user, and anything invented for atmosphere (a masthead, a set, a prop) is clearly generic.

## Contents

- Photo Parallax
- Newspaper Headline
- Retro TV with Footage
- War Room Table
- Terrain Flyover

## Photo Parallax

**Use it for:** Bringing a still photograph to life: historical photos, portraits, family archives, any image the user already has.

**Needs from the user:** The photograph, at the highest resolution they have, which they own or which is free to use.

**Tools:** Blender with Cycles. Higgsfield is optional and useful here for filling in the background hidden behind a cut-out subject.

**Length:** 6 seconds (180 frames).

**Pitfalls planned for:**

- Stretched or smeared edges where the subject was cut out, because nothing was painted behind it. Fill the hidden background before moving the camera.
- A camera move so large it reveals the trick. Keep it small.
- Faces warp when a photo is pushed into relief. Keep people as flat layers.
- Layers spaced so far apart they look like cardboard cut-outs.
- Changing what the photograph shows. Add depth and atmosphere, not content.

**The prompt** (new, not yet render-tested):

```text
Make a 6-second shot that brings a still photograph to life with depth. Use the photograph I supply exactly as it is; do not change what it shows, add people or objects, or alter faces.

Separate the photo into three or four layers by distance: the main subject in front, anything in the middle ground, and the background. Place them at slightly different depths so they shift against each other when the camera moves. Where the subject has been lifted off the background, fill in the hidden area behind it so no stretched or smeared edge shows. Keep people as flat layers; do not push faces into relief.

Present it as a physical photographic print: a slightly glossy surface with fine paper grain, a thin white border, soft edge wear and one small crease in a corner. The print sits in dark space with a faint warm glow behind it.

Add life in front of the image, not in it: fine dust drifting slowly between the layers, a soft flicker in the light as if from an old projector, and a very slight gate weave.

Animation:
• The camera pushes in slowly toward the subject's face or the centre of interest, and drifts a small distance to one side, just enough for the layers to separate.
• Dust drifts across at two depths and speeds.
• The light breathes very gently.
• Focus starts soft on the border of the print and settles onto the subject in the first second.

Keep the camera move small. If any edge stretches or doubles, reduce the move rather than hiding it. Finish with a grade that respects the original photograph (leave black and white as black and white), very light grain and a soft vignette.

Show me the first and last frames side by side so I can check the edges before rendering.
```

## Newspaper Headline

**Use it for:** 'It made the news', dated events, public reaction, turning points in a story.

**Needs from the user:** The headline, the date, and a subheading. A photograph for the front page is optional.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame and for the front-page photograph.

**Length:** 4 seconds (120 frames).

**Pitfalls planned for:**

- Using a real newspaper's name or design. The masthead is invented and generic.
- Body text made of garbled letters. Use real, plain filler sentences, small and soft enough not to be read as the story.
- Print that looks like a clean digital font on white. Newsprint is grey, absorbent and slightly out of register.
- A perfectly flat sheet. Papers sag, fold and curl.
- A headline presented as a real historical front page when it is a recreation.

**The prompt** (new, not yet render-tested):

```text
Make a 4-second shot of a freshly printed newspaper landing on a stack, with the camera pushing in on the headline. The newspaper is an original, generic design: do not use any real newspaper's name or layout.

The front page: a masthead reading "THE HARBOUR COURIER" in a classic serif, a thin rule beneath it with the date "MONDAY, 13 NOVEMBER 1961" and "PRICE 4d". A large bold headline across the full width: "LIGHTHOUSE LAMP BURNS AGAIN AFTER NINE YEARS". A subheading beneath: "Keeper's post empty since 1952; harbour board to investigate". One halftone photograph of a lighthouse, and columns of small body text that are real, plain sentences, small enough that they are texture and not the story.

Make it real newsprint: slightly grey, soft paper with visible fibres; ink that has bled a little into the page; halftone dots in the photograph; a horizontal centre fold; corners that lift slightly. The stack beneath is a dozen identical copies, slightly offset, tied with twine, on a worn wooden counter.

Animation:
• The top copy drops onto the stack from just above frame, lands with a small slide and a slight bounce of its corners, and settles in the first second.
• The camera starts wide enough to see the stack and counter, then pushes in and tilts down until the headline fills the frame.
• Focus racks from the masthead to the headline as the camera arrives.
• In the last second, a red grease-pencil circle draws itself around the words "BURNS AGAIN".

Lighting: one warm practical lamp from the upper right raking low across the paper so the fold and fibres show, a cool dim fill from a window, and dust in the lamp beam. Shallow depth of field. Finish with a warm, slightly faded grade, very light grain and a vignette.
```

## Retro TV with Footage

**Use it for:** Presenting the user's own clip or image as archive: news reports, old ads, memories, 'as seen on TV'. Also a transition into footage.

**Needs from the user:** The video clip or image to show on the screen.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames).

**Pitfalls planned for:**

- The clip is stretched to fit the screen. Crop it to the screen's shape instead.
- The clip sits frozen on its first frame, or plays at the wrong speed, in the final render.
- The screen is too dark next to the room, or reflections hide the picture.
- Brand logos on the television. The set is a generic design.
- The effects (scan lines, curvature, glow) are so strong the footage cannot be seen.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second shot of an old cathode-ray television in a dark living room, playing the clip I supply on its screen. The television is a generic 1980s design with no brand marks: a wood-effect cabinet, a curved glass screen, two dials, a speaker grille and a telescopic aerial.

Play my clip on the screen at its real speed. Crop it to fit the screen's shape; do not stretch it. Treat the picture like a real tube: gently curved glass, fine horizontal scan lines, slightly soft focus, a little colour fringing at the edges, and a faint reflection of the room on the glass that never hides the picture.

The room: dark, lived-in, mostly out of focus. A patterned carpet, the corner of an armchair, a side table with a lamp that is switched off. The television is the main light source, and its changing picture throws shifting coloured light onto the carpet, the chair and the dust in the air.

Animation:
• The shot opens wide and low, with the television small in the room.
• The camera pushes steadily toward the screen for the whole shot, until the screen nearly fills the frame at the end, so I can cut straight into the footage.
• In the first half second the picture rolls once and steadies, as if the set had just been switched on.
• The light the screen casts on the room changes in step with the clip.
• A very slight flicker runs through the picture throughout.

Lighting: the screen as key, a faint cool glow from a curtained window, deep shadows elsewhere. Finish with a warm, slightly soft grade, bloom on the screen and a vignette. Keep the scan lines and curvature subtle enough that the clip is clearly visible.

Check that the clip is actually playing, not frozen, in the first rendered frames.
```

## War Room Table

**Use it for:** Battles, campaigns, strategy, competition between companies, any plan with moving pieces.

**Needs from the user:** A map image of the area, the starting positions, and the moves in order. For real events, the user's own sourced positions.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 6 seconds (180 frames).

**Pitfalls planned for:**

- Positions or movements made up for a real event. Only show what the user supplies.
- Arrows so thick they hide the map.
- Blocks sliding through each other.
- Pieces out of scale with the map.
- A flat top-down view that looks like a board game screenshot. Go low, with depth of field.

**The prompt** (new, not yet render-tested):

```text
Make a 6-second shot of a planning table in a dim operations room, with a large map spread across it and wooden blocks being moved to show a plan unfolding. Use the map image I supply as the surface of the map, and place and move the pieces only as I describe; do not invent positions.

The table: a large paper map under a sheet of scratched clear acetate, pinned at the corners, with grease-pencil notes on the acetate in real handwriting. On it: a group of blue wooden blocks in the south, a group of red wooden blocks along a ridge in the north, small flag pins on key points, a wooden pointer stick, a ruler and a mug at the table's edge. The blocks are painted wood with chipped edges and unit markings.

The plan: the blue blocks advance north in two groups. One group moves straight toward the ridge and stops short of it. The other swings wide to the east, around the end of the ridge, and arrives behind the red blocks.

Animation:
• The camera starts low at the southern edge of the table, looking across the map, and glides forward and slightly upward.
• The first blue group slides north and stops, each block easing to rest, none touching another.
• A thin blue grease-pencil arrow draws itself along the wide eastern route, and the second blue group follows it around the ridge.
• As the second group arrives, the red blocks turn to face it and one small red flag pin tips over.
• The pointer stick's shadow moves across the map as an overhead lamp sways very slightly.

Lighting: one hooded lamp hanging low over the table, warm and tight, with the room beyond falling to black; faint cigarette-smoke haze in the beam; a cool dim fill from a doorway. Shallow depth of field focused on the moving blocks. Finish with a warm, desaturated grade, very light grain and a strong vignette.

Keep the arrow thin so the map stays readable.
```

## Terrain Flyover

**Use it for:** Landscapes, borders, expeditions, where something is, the scale of a place.

**Needs from the user:** For a real place, elevation data or a height map of it, and the points to mark. For an invented place, just a description.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 6 seconds (180 frames).

**Pitfalls planned for:**

- A real mountain or valley made up from memory. Real places need real elevation data.
- Terrain that looks like smooth plastic. It needs fine surface detail and colour that changes with height and slope.
- No sense of scale. Haze over distance and small details supply it.
- A camera that flies too fast, or skims so low it clips through a ridge.
- Location pins sunk into the ground or hidden behind hills.

**The prompt** (new, not yet render-tested):

```text
Make a 6-second flight over a mountain landscape at dawn, ending on a marked location in the valley beyond. If I give you elevation data for a real place, build the terrain from it exactly. If I do not, build an invented range and do not label it as a real place.

The terrain must not look like smooth plastic. Give it fine detail on top of the large shapes: rock faces on steep slopes, scree below them, snow on the highest ground and in shaded gullies, dark forest in the lower valleys, and a pale river on the valley floor. Colour and roughness change with height and with how steep the ground is.

Atmosphere gives it scale: thin mist lying in the valleys, haze that makes distant ridges paler and bluer than near ones, and a few low clouds below the peaks. The sun is low and to one side, so every ridge throws a long shadow and the slopes facing it glow warm.

Three location markers, each a thin vertical line of light rising from the ground with a small label at its top, a bold name with a lighter line under it: "Base camp / 2,150 m", "The col / 3,480 m", "Summit / 4,206 m". Labels always face the camera and stay clear of the terrain.

Animation:
• The camera starts low behind a near ridge, with the valley hidden.
• It rises and flies forward over the ridge, and the valley and far peaks are revealed.
• It continues in a slow, gentle arc toward the summit marker, descending slightly.
• Each marker's line draws upward and its label fades on as it comes into clear view.
• Mist drifts very slowly along the valley.

Use a moderately wide lens for scale, light motion blur, and a steady, eased flight with no sudden turns. Finish with a natural grade, cool shadows and warm highlights, very little grain and a gentle vignette.
```
````

## G03 — guide/shots-dossier-series.md

````md
# Case file series

Desk and evidence shots, a character with floating displays, a giant maze set, a statue for sale, pulp magazines, a light table, and a title card. All from one detective story, so they also show how to keep a series consistent.

Each recipe has: what it is for, what the user must supply, the tools, the length, what went wrong before it worked, and the prompt that worked, copied word for word.

How to use a recipe: keep its structure and its fixes, and swap in the new user's subject, text and assets. File names such as `Shark.blend` or `Survival_Character.blend` are the author's own files; the person using this skill will not have them, so ask for their own model or follow the asset rule in § R. Story details (case numbers, names, captions) are examples, not content to reuse.

## Contents

- Case File: desk and page reveal
- Detective HUD: character with floating displays
- Maze Searchers: huge set with tiny figures
- Statue Price Band: object for sale
- Pulp Magazines: the story as print
- Light Table: layered evidence from above
- Shattered Glass: title card

## Case File: desk and page reveal

**Use it for:** A top-down desk covered in evidence, where one page slides away to reveal the next. Good for investigations, research, history, 'here is the paper trail'.

**Needs from the user:** The case or topic, what is on page one and page two, and the title text. Photos on the pages can be generated or supplied.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: reference frame, and it can make the photos, clippings and diagrams printed on the pages.

**Length:** 8 seconds (240 frames).

**What went wrong before it worked:**

- Do not flip the page: objects sit on it, so a flip looks wrong. Slide the top page off the desk instead.
- Heavy specks and grain cheapen it. Very light grain, gentle vignette only.
- Approve still frames of both pages before animating.

**The prompt that worked** (source heading: "Case File"):

```text
File: Case File 4K.mp4. Length: 8 seconds.
Prompt
Make an 8-second top-down shot of a vintage detective's desk in warm sepia light. On the dark wooden desk lies an aged paper case page laid out like an evidence board: pinned photographs of a lighthouse, a house and a pier, a newspaper clipping, a small survey map and a fingerprint card, joined by red string between pins, with handwritten ink notes. Objects rest on and around the pages: a brass magnifier, an old skeleton key, a fountain pen and an ink bottle.
The case is "The Point Light, Case 0152": a lighthouse lamp, dark for nine years, that lit itself one night.
Spend the time on texture and light: paper fibres, creases, stains and curled corners, wood grain, worn brass, soft lamp shadows. Very light grain, a gentle vignette, and no heavy specks.
Animation:
• Because objects sit on the pages, do not flip the page. The top page slides smoothly off the desk and reveals a second page beneath it.
• The second page is similar in style but different: an ink technical diagram of the lighthouse lantern with notes.
• The camera drifts very slightly, and a title fades across as the new page settles.
Show me still frames of both pages for approval, then set the slide up on the Blender timeline before rendering.
```

## Detective HUD: character with floating displays

**Use it for:** A person studied through floating interface panels: scans, ID tags, match results. Good for 'analysing the suspect', profiles, tech and sci-fi beats.

**Needs from the user:** A rigged character model with textures (the prompt uses the author's Survival_Character.blend and Textures.zip). The text for each panel.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: it makes the reference frame the user approves before the build.

**Length:** 4 seconds (120 frames).

**What went wrong before it worked:**

- Displays laid on as a flat overlay look fake. Build them as real objects at different distances so they shift against the character as the camera moves.
- A diagonal wireframe mesh on the face looked wrong. Use thin horizontal scan lines that follow the surface of the face.
- The default pose has the arms out. Lower them and set an expression.
- Glitch bars belong at the frame edges only, never over the face or text.

**The prompt that worked** (source heading: "Detective HUD"):

```text
File: Detective HUD 4K.mp4. Length: 4 seconds.
Prompt
Make a 4-second shot of a detective in the future studying a crime scene through floating interface displays. Use my Survival_Character.blend (load its textures from Textures.zip). Frame him chest-up, right of centre, turned three-quarters toward the displays on the left and leaning slightly forward. Lower his arms from the default pose and give him a focused expression: brows down, slight squint, mouth set. Super cinematic dark lighting: a cool rim light from behind, dim face, out-of-focus lights in a dark room behind him. Grungy, high-budget feel.
The displays must be real objects fixed in the room at different distances, not a flat overlay, so they shift against him when the camera moves:
• A "Scene Reconstruction" text block with a progress bar and a button (Case 0152, The Point Light).
• A nine-tile evidence grid, with a curved line running from its fingerprint tile over his head to a fingerprint panel that reads "No Match" in amber.
• A small live-feed window, a radar ring behind the text, and a title low in frame: "The Point Light".
• Tracking brackets around his whole face with an ID tag.
• About 40 thin horizontal scan lines that follow the surface of his face, like a 3D scanner. No diagonal wireframe mesh on the face.
• Two crosshair markers pinned to his jacket chest and shoulder strap, each with a leader line to a small readout.
Animation:
• The camera arcs about 11 degrees around his head and pushes in slightly.
• He starts as a dark silhouette. The face brackets snap on, then a thin beam of light sweeps down his face while the scan lines appear from the forehead down, in step with the beam.
• The text prints top to bottom, the grid and title wipe on, the line draws to the match panel, and "No Match" blinks amber three times as the last readouts appear.
• The light on his face steps up as each panel switches on.
Finish with a cold, desaturated grade, faint scan lines and a dot grid, and black glitch bars that jump around at the frame edges only.
```

## Maze Searchers: huge set with tiny figures

**Use it for:** A big idea shown as a giant physical set with small people searching it. Good for 'lost in the problem', investigations, complexity, scale.

**Needs from the user:** What the rooms hold (the story pieces), any wall text, and a character model for the tiny figures (the prompt uses a low-detail copy of the author's Survival_Character.blend).

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: it makes the reference frame the user approves before the build.

**Length:** 4 seconds (120 frames).

**What went wrong before it worked:**

- The searchers should not walk. They stand and look around, and the flashlight leads: slow drifts, small jitters, one quick glance each at a different time, with the body turning a little after the light.
- Flashlight beams are invisible without haze. Add a thin haze so each beam shows as a cone.
- This is the heaviest shot in the library: about 51 seconds a frame even at reduced samples. Time one frame before committing to the full render.

**The prompt that worked** (source heading: "Maze Searchers"):

```text
File: Maze Searchers 4K.mp4. Length: 4 seconds.
Prompt
Make a 4-second shot of the lighthouse case shown as a huge concrete maze seen straight on, like a wall of thick grey channels (about 10 m wide, walls about 0.6 m deep). The walls are rough, stained concrete with lighter worn edges and a bolt at every junction; the back wall is dark, grimy plaster. Grungy, extremely high-budget movie look with a lot of detail.
Set eight rooms into the maze, each holding a piece of the case: a centre room with a rusted clockwork lamp mechanism (layered gears, bridge bars, bright steel levers, copper wires); the detective's jacket on a hook; a clippings wall of pinned photos joined by red string; a wooden chair; a lit lantern on crates; a stack of books; a brass key on a string; and a wall lamp raking light down a corridor. Add warm bare bulbs on wires in the rooms and corridors, tiny white pin lights, pipes along the floor, sagging cables, stencilled marks on the back wall ("0152", "LAMP ROOM", "KEEPER", "NO EXIT", arrows), and a little rubble.
Put nine tiny searchers in the corridors, seen from above, each holding a flashlight. Use a low-detail faceted copy of my Survival_Character.blend. Add a thin haze so every beam shows as a cone in the air and lands on the walls and floor.
Animation:
• A slow pan across while the camera pushes forward about a quarter closer.
• The searchers are not walking; they look around. Each flashlight sweeps back and forth with human movement: slow drifts, small jitters, and one quick glance to the side at a different moment for each, with the body turning a little after the light.
Lighting: one cool key light raking from the upper left, warm bulbs in the rooms, cool-white flashlights. Finish with a slightly desaturated warm grade, soft blur toward the corners, bloom on the bulbs and a vignette. This is the heaviest shot to render (about 51 seconds a frame at reduced samples).
```

## Statue Price Band: object for sale

**Use it for:** A subject on a pedestal with a glowing price band and a callout card. Good for value, price, auctions, 'what this is worth', product hero shots.

**Needs from the user:** A model of the subject (the prompt builds the statue from the author's Survival_Character.blend), the price text, and the card fields.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: it makes the reference frame the user approves before the build.

**Length:** 4 seconds (120 frames).

**What went wrong before it worked:**

- The callout card drifted partly off the right edge during the orbit. Check it stays fully inside the frame at the start, middle and end of the move.
- The card must stay square to the camera for the whole orbit.
- Lighting is the point of this shot; do not settle for flat light.

**The prompt that worked** (source heading: "Statue Price Band"):

```text
File: Statue Price Band 4K.mp4. Length: 4 seconds.
Prompt
Make a 4-second shot of a polished silver, faceted (low-polygon) statue of a detective standing on a pedestal, as if he is a lot for sale in the future. Build the statue from my Survival_Character.blend: raise his right forearm so he holds a small faceted lantern at chest height, then turn the whole figure into a flat-faceted statue of about 2,000 faces in mirror-bright steel.
The pedestal is a glossy black drum with chrome hoops and lugs, a thin white ring on its top and a larger white ring on the glossy dark floor around it. Place two more pedestals out of focus: one behind with a faceted lighthouse, one in front with a faceted gear. The whole image is black and white except for red.
Around him:
• A red LED dot-matrix band circling his chest, tilted slightly, reading "$2600 · LOT 07" repeated around the ring. The far side shows through dimmer.
• A smaller red band at his knees and two thin red rings, one at head height and one wide.
• A callout card to his right, always square to the camera, with a thin line to his shoulder: "LOT 07 / SILVER", "THE INVESTIGATOR", material "Faceted steel, polished", origin "Harbour Div. Case 0152", and "Reserve $2600" in red.
Animation:
• The camera circles the statue about 40 degrees.
• The main band lights up progressively around the ring, then spins slowly; the lower band lights a moment later and spins the other way.
• The thin rings flicker on and grow to size, the line draws out to the card, and the card wipes on.
Lighting is the point of this shot: one large soft source from above, a hard rim from behind, a low kicker, a shallow depth of field, and red reflections sliding over the facets and the floor. Keep the callout fully inside the frame for the whole orbit; in my render it drifted partly off the right edge.
```

## Pulp Magazines: the story as print

**Use it for:** Magazines on a line where one opens to reveal a comic spread. Good for telling a story as headlines, covers, or a comic; retro and newsstand looks.

**Needs from the user:** The story, cover titles and lines, and the comic panels' captions. A character model if a cover should show the user's own character.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: reference frame, and it can paint the cover and comic artwork used as textures.

**Length:** 4 seconds (120 frames).

**What went wrong before it worked:**

- The render had a thin pale strip over the right-hand page. Keep page edges clean and check the open spread closely.
- Nothing should cast a shadow over the opened pages.
- All covers are original designs. No real magazine titles or artwork.

**The prompt that worked** (source heading: "Pulp Magazines"):

```text
File: Pulp Magazines 4K.mp4. Length: 4 seconds.
Prompt
Make a 4-second shot of old pulp magazines pegged to a sagging line of twine in a warm back room, as if a newsstand is telling the story of the lighthouse case. The look is slightly illustrated but still realistic, with a warm orange hue: one warm spotlight from the upper left with deep falloff, a dark plank wall, a faded lamp-oil advertising poster behind ("Keeper's Lamp Oil: a steady light in every storm!"), a hanging "All issues 10c" tag, a second row of magazines on a lower line, more leaning along a shelf at the bottom, wooden clothes pegs with springs, warm haze in the light and floating dust.
Draw original pulp covers with aged paper, creases, halftone dots and worn edges. No real magazine titles or artwork. The four hanging covers:
• "True HARBOUR Stories": a painted, posterised portrait of my detective (render a lit bust of Survival_Character.blend and paint over it), with "The lamp that lit itself" and "25c".
• "Today's KEEPER": a lighthouse with beams, "Who wound the clockwork?"
• "FIXING Things": flat-colour gears and a wrench.
• "NIGHT WATCH": a moonlit pier, "No boat was missing".
The back rows are simpler covers: "Salt & Steel Weekly", "Lantern Fiction", "The Fog Review", "Tide Tables", "Signal! Monthly", "Wreckers Stories".
Animation:
• The camera slowly pushes forward toward the centre issue.
• The centre issue ("True Harbour Stories") opens: its cover swings out toward the camera and over to the left, revealing a two-page comic about the case with seven panels, yellow caption boxes, speech balloons ("Somebody wound the clockwork.", "One print. No match.") and sound effects ("CLICK!", "TICK", "KA-CHUNK").
• Focus follows the open spread.
Make sure nothing casts a shadow over the opened pages, and keep the page edges clean; my render had a thin pale strip over the right-hand page.
```

## Light Table: layered evidence from above

**Use it for:** Black-and-white films, cards and objects on a glowing light table. Good for archives, evidence, research montages, 'piecing it together'.

**Needs from the user:** The case or topic and the text printed on the films and cards. No models needed.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: reference frame, and it can make the negatives and printed films.

**Length:** 4 seconds (120 frames).

**What went wrong before it worked:**

- Notes meant to be handwritten came out in a typed font. Draw handwriting as real handwriting.
- Without halation, a side sheen on the films and shallow depth of field it looks fake.

**The prompt that worked** (source heading: "Light Table"):

```text
File: Light Table 4K.mp4. Length: 4 seconds.
Prompt
Make a 4-second black-and-white, photoreal shot looking down at evidence spread over a lit light table. The table itself is the light source, glowing up through overlapping see-through films, so stacked layers get darker where they overlap.
Layers and objects:
• A large clear sheet printed as an "Exhibit Index, Case 0152": columns of codes with small black tags and grids of punched blocks.
• A dark film negative of the lighthouse with a big "C0152" and a dot matrix.
• Two or three smoked acetate sheets with grids and perforations, laid at angles.
• A fingerprint film, an "ARCHIVE" pass card with hazard stripes, an "EVIDENCE KEY" label, two strips of 35mm negatives with sprocket holes, and a clear sheet of grease-pencil circles, arrows and a question mark.
• Pieces of tape, a dark optical disc in a translucent sleeve, a black tablet, a film canister on its side, a small black drive, a glass tumbler with dark liquid, wire paper clips, and a magnifying loupe with a real glass lens that enlarges what is under it.
• Dust specks and stray fibres on the glass, plus fine dust hanging in the air.
It must not look fake: add a soft glow where the table shines through the films (halation), a faint sheen on the films from a low side light, shallow depth of field so tall objects blur, and a light vignette.
Animation:
• A spiral zoom: the camera rotates about 38 degrees around the centre while pushing about a third closer.
• The films slide and turn very slightly, each in its own direction, and the disc rotates slowly.
If any note is meant to be handwritten, draw it as real handwriting; mine came out in a typed font.
```

## Shattered Glass: title card

**Use it for:** A title card with glass breaking in front of a detailed mechanism. Good for episode titles, part openers, thumbnails.

**Needs from the user:** The title lines and what sits behind the glass. No models needed.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: it makes the reference frame the user approves before the build.

**Length:** Still only. Never animated; the suggested move is 4 seconds (120 frames).

**What went wrong before it worked:**

- This exists only as a 4K still. If the user wants it animated, say the move is untested and follow the suggestion at the end of the prompt.
- Clean glass reads as fake. It needs smudges and dust specks.

**The prompt that worked** (source heading: "Shattered-glass title card (still only, never animated)"):

```text
File: 05_shattered_glass_4K.jpg. This one exists only as a 4K still; no move was ever chosen for it.
Prompt
Make a title-card shot of a glass pane shattering in front of a rusted lighthouse lamp mechanism. The mechanism fills the right two-thirds of the frame: a rusty back plate with layered gears in iron, steel and brass at several depths, bridge bars with screws, bright curved steel levers, a spring coil, rivets and copper wires dropping in from the top, framed by rough concrete above and to the left with a warm bare bulb hanging nearby.
The glass: an impact point right of centre with radial and ring cracks. Shards near the impact are blown toward the camera and tumbling, some missing to reveal the gears; far shards stay in place with long cracks. Small fragments fly toward the lens and blur out of focus, and glittering dust hangs in the air. The glass has smudges and dust specks so it reads as real.
Lighting: a cool key from the upper right on the mechanism, a teal rim from the left, soft panels reflected in the glass, a dark teal haze. Shallow depth of field focused on the mechanism.
Title on the left: "THE POINT LIGHT" in a light serif, "PART ONE" and "CASE 0152" in bold sans beneath, with a soft glow. Finish with a desaturated green-teal grade, bloom with a horizontal streak, dust specks and a vignette.
If you animate it, I suggest 4 seconds: the shards drift and tumble outward in slow motion while the camera pushes in and the title fades up.
```
````

## G04 — guide/shots-drift-and-marionette.md

````md
# Astronaut and puppet shots

A drifting figure with a game menu, a collectible card reveal, and a hand controlling a mannequin.

Each recipe has: what it is for, what the user must supply, the tools, the length, what went wrong before it worked, and the prompt that worked, copied word for word.

How to use a recipe: keep its structure and its fixes, and swap in the new user's subject, text and assets. File names such as `Shark.blend` or `Survival_Character.blend` are the author's own files; the person using this skill will not have them, so ask for their own model or follow the asset rule in § R. Story details (case numbers, names, captions) are examples, not content to reuse.

## Contents

- Astronaut, Game Over: figure adrift with a menu
- Astronaut Card: collectible card reveal
- Puppet Master: hand, strings and a callout card

## Astronaut, Game Over: figure adrift with a menu

**Use it for:** A lone figure sinking under a glowing retro game menu. Good for failure, endings, 'try again', burnout, choices.

**Needs from the user:** A model of the figure (the prompt uses the author's astronaut_3d_model.blend, which has no skeleton) and the menu text.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: it makes the reference frame the user approves before the build.

**Length:** 5 seconds (150 frames).

**What went wrong before it worked:**

- In the final render the mist hid the planet's horizon. Keep the mist light enough that the curve stays visible.
- The planet looked cut off like a 3D object. Wrap its edge in soft mist that is densest at the surface.
- The model has no skeleton, so move it as one piece; do not try to pose limbs.
- Lighting should be balanced, not harsh, with a little fill so the underside does not go black.

**The prompt that worked** (source heading: "Astronaut, Game Over"):

```text
File: Astronaut Game Over 4K.mp4. Length: 5 seconds.
Prompt
Make a 5-second shot of an astronaut adrift, seen from behind, as if sinking underwater, with a glowing retro game menu hanging above him. Use my astronaut_3d_model.blend, tinted so the suit is orange. The model has no skeleton, so tilt and rotate him as one piece.
Composition: astronaut in the lower centre, about half the frame height; pixel-font text in the upper centre, set back in the haze: "GAME OVER" large, then "CONTINUE?", then "YES" and "NO" with a ">" cursor. Cyan-white, glowing.
Lighting: world-class and balanced, not harsh. A wide, soft glow falls from above through dark teal haze and fades out gradually, catching his helmet and shoulders; a little cool fill keeps his underside from going black. The sides of the frame are very dark for high contrast. Fine dust drifts in the light.
Beneath him, a small rocky planet: clearly curved, with raised ridges and craters lit from behind so the relief reads. Do not let it look cut off like a 3D object: wrap its edge in a soft glowing mist that is densest at the surface and fades with height. Keep the mist light enough that the curved horizon stays visible; in my final render the mist hid the horizon.
Animation:
• He rotates slowly and sinks a little over the whole shot.
• "GAME OVER" flickers on at about 0.6 s, "CONTINUE?" at about 1.9 s, "YES" and "NO" at about 2.7 s, then the cursor at about 2.9 s.
• The cursor moves Yes, No, Yes, No every half second, and the selected option is brighter.
• The dust floats upward in two layers at different speeds, and the light shimmers gently.
• The camera drifts in very slightly.
Finish with a teal grade, strong soft bloom on the text and a deep vignette.
```

## Astronaut Card: collectible card reveal

**Use it for:** A collectible card that rises, spins and settles among ribbons and crystals. Good for reveals, rankings, 'unlocked', character or product cards.

**Needs from the user:** The artwork for the card face (the prompt uses a still from the Game Over shot) and the name plate text.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: reference frame, and it can make the card artwork.

**Length:** 5 seconds (150 frames).

**What went wrong before it worked:**

- The back of the card was a plain dark slab. It shows during the spin, so design it properly.
- The bright light burst above and behind the card was missing from the render. Check it is there in the test frame.
- Ribbons must never cross the artwork.
- Treat rise, spin, settle and hover as one cohesive movement.

**The prompt that worked** (source heading: "Astronaut Card"):

```text
File: Astronaut Card 4K.mp4. Length: 5 seconds.
Prompt
Make a 5-second shot of a sci-fi collectible card floating in dark violet-blue space, surrounded by swirling glass ribbons and crystal shards. The card's artwork is a still from my astronaut "Game Over" shot, cropped tall.
The card: a blue-steel metal frame with corner brackets, the astronaut art in the upper part, a dark name plate below reading "ADRIFT", "GAME OVER / CONTINUE?" and "NO.000152", three small white lights at the top, thin glowing cyan rails along the edges, and a thin cyan light frame hovering just in front of it. Give the back of the card a proper design too; mine was a plain dark slab.
Around it:
• Four or five long glossy ribbons in violet and blue, of different widths, swirling around and behind the card, with one sweeping in front below the card. They must never cross the artwork.
• About 70 small violet crystal shards drifting in the air, and a cluster of larger crystals rising from the bottom of frame.
• A dark backdrop with a few small red marker crosses and a thin haze.
Lighting: a cool key from the front, violet and blue rim lights from the sides, a low violet fill, and a bright light burst above and behind the card with rays in the haze. My render was missing that burst.
Animation, as one cohesive movement:
• The card starts lying flat, low among the crystals. It rises while spinning about one and a half turns, settles facing the camera at around 2.8 s, then hovers with a slow bob and sway.
• As the face is revealed, the cyan rails flicker on and the light above surges, then eases back.
• The ribbons orbit the card at different speeds and in different directions; every shard drifts and tumbles slowly.
• The camera pushes in slowly.
Finish with a violet-blue grade, strong bloom with a slight horizontal streak, and a vignette.
```

## Puppet Master: hand, strings and a callout card

**Use it for:** A hand controlling a mannequin on strings, with an ID card that pops in and follows it. Good for control, manipulation, debt, influence, 'who is really in charge'.

**Needs from the user:** A reference image for the hand pose, a detailed arm or hand model, a background room scene, and the card text (the prompt uses the author's 'Fps Arms Pack' and 'Wooden_Scne'). An ID card style reference is optional.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: reference frame, and the portrait photo on the card.

**Length:** 4 seconds (120 frames).

**What went wrong before it worked:**

- Do not model the hand. Use a detailed supplied arm with its skin textures.
- Renders were going to Documents. Save to Downloads and say where every file is.
- If the room scene has missing textures, replace them with dark wood finishes instead of leaving them broken.
- The threads must stay attached to the fingers and the mannequin all the way through.
- Only the room is blurred. Hand, mannequin and card all stay sharp.
- The ID card borrows a style only. No real name, logo or details from the reference.

**The prompt that worked** (source heading: "Puppet master shot"):

```text
Using my Blender, build a 4-second cinematic shot at 3840x2160, 30 fps (120 frames), rendered in Cycles. I've attached a reference illustration of a hand controlling a wooden mannequin with strings. Match the hand position in it: back of the hand to camera, fingers spread and hanging down, thumb out to the side.

Assets in my Downloads folder: "Fps Arms Pack [Updated] Blend" (use the bare right arm, high-detail version, with its skin and normal textures) and "Wooden_Scne" (a wooden study to use as the background). Do not model the hand yourself.

Scene: the hand reaches down from the top of frame. A dark red thread is tied in a loop with a small knot around each fingertip. Below hangs a wooden artist's mannequin with wood grain, ball joints, steel pins and small brass screw eyes. Threads run from thumb and pinky to its wrists, index and ring fingers to its shoulders, middle finger to the top of its head. Add fine hair to the back of the hand and forearm and visible skin texture so nothing looks like fake 3D. Put the study behind them, out of focus: desk, chair, carpet, bookshelves, a warm lamp. If any room textures are missing, replace them with dark wood finishes.

Lighting: very dark and cinematic. Cool blue light from the window side with light haze in the air, a warm lamp glow in the background, a warm side light on the mannequin so half of it falls into shadow, and a teal light on the top of the hand.

Animation: the mannequin starts slumped with its head bowed. The fingers lift one after another and its head and arms rise as if it is being brought to life, then it sways gently. The threads stay attached the whole time. The camera starts wide and low, showing the whole mannequin and the room, and pushes slowly forward, holding focus on the mannequin.

ID card: after one second, a small target ring appears on the mannequin's chest, a thin white line draws out from it, and a laminated vintage ID card pops in beside him and follows him as he moves. Style it like the ID card reference I attached (mint green security paper, clear plastic sleeve, typed fields, ink stamp) but do not copy any real name, logo or details from it. The photo is an eerie flash portrait of the mannequin itself with its strings attached. The card says "DEBT" in large letters at the top and "-$24,000" typed in red underneath, with small supporting fields: holder "MANNEQUIN, A.", status "OWNED", an account number, a signature scribble and a red "PAST DUE" stamp.

Quality: everything sharp and detailed, with the hand, mannequin and card all in focus and only the room blurred.

Output: save renders to my Downloads folder, not Documents, and tell me exactly where every file is. First render one 4K frame of the pushed-in view with the card and one of the wide opening, check them yourself, and show me. Then render the full animation in the background with settings chosen so it finishes in under three hours, keep my Mac awake while it runs, and deliver a 4K 30 fps MP4 plus the individual frames.
```
````

## G05 — guide/shots-geo-and-numbers.md

````md
# Maps and data shots

Routes on maps, charts, timelines, statistics and side-by-side comparisons.

**Status of this file: extended library.** These prompts were written from the house rules and the structure of the original prompts, to cover shots the original library does not. They have not been rendered yet. Use them the same way as the originals, but treat the test frame in Step 5 as essential, and expect one more round of fixes than a proven recipe needs.

Numbers, dates and place names in the examples are placeholders. Every figure in a data shot comes from the user; never invent or round a number.

## Contents

- Map Route Trace
- Bar Chart Rise
- Line Graph Draw
- Timeline Rail
- Crowd Statistic
- Versus Comparison

## Map Route Trace

**Use it for:** Journeys, invasions, trade and supply routes, road trips, migrations, 'how it got from A to B'.

**Needs from the user:** A map image of the area (so the geography is right), the stops in order, and the label text for each stop.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame; do not rely on a generated map for real geography.

**Length:** 6 seconds (180 frames).

**Pitfalls planned for:**

- Coastlines drawn by hand or by an image model are wrong. Real places need a real map image.
- The route line comes out too thick, or changes thickness as the camera moves. Keep it thin and constant.
- The line draws behind the camera or races ahead of it. The tip of the line stays just ahead of centre frame.
- Labels sit on top of the route or each other.
- A flat, evenly lit map looks like a screenshot. Raking light and paper texture make it an object.

**The prompt** (new, not yet render-tested):

```text
Make a 6-second shot of a route being traced across an old paper map lying on a dark wooden table, as if someone is planning a voyage by lamplight. Use the map image I supply as the surface of the map so the geography is correct; do not draw the coastlines yourself.

Give the paper real texture: visible fibres, fold creases that catch the light, slightly curled corners and a few faint stains. Around the map, partly out of frame: a brass compass, a pencil and a pair of dividers.

The route is a thin glowing red line from Lisbon, down the coast of Africa, around the Cape of Good Hope and up to Calicut. A small pin stands at each stop with an ink-style label beside it, a bold place name with a lighter line under it: "Lisbon / July 1497", "Cape of Good Hope", "Malindi", "Calicut / May 1498". Labels sit clear of the line and of each other.

Animation:
• The camera starts close and low over Lisbon and travels along the route, slowly rising and widening so the whole voyage is in frame by the end.
• The red line draws on just ahead of the camera, never behind it, following the path smoothly with no kinks.
• Each pin drops in with a tiny bounce as the line reaches it, and its label fades up a few frames later.
• In the last second the line arrives at Calicut and the final pin gives one soft pulse.

Lighting: one warm lamp from the upper left raking across the paper so the creases and fibres show, a faint cool fill, and shallow depth of field that follows the tip of the line. Finish with a warm grade, very light grain and a gentle vignette.

Keep the line the same thickness from start to finish. Show me a still from the halfway point before rendering.
```

## Bar Chart Rise

**Use it for:** Growth, revenue, subscribers, rankings by size, 'look how much bigger this one is'.

**Needs from the user:** The exact numbers, their labels, the unit, and which bar is the point of the shot.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames).

**Pitfalls planned for:**

- Bar heights that do not match the numbers. Heights are calculated from the data, with the baseline at zero.
- A wide lens makes near bars look taller than far ones. Use a long lens so the comparison stays honest.
- Count-up numbers that land on the wrong final value, or that work in the viewport but not in the background render.
- Every bar highlighted, so nothing is. One accent colour, on one bar.
- Bars that all rise at once. The eye needs an order to follow.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second shot of a bar chart built as real objects: five tall glass bars standing in a row on a glossy black floor in a dark studio, like a product shot of a statistic.

The bars show yearly values, left to right: 2021 = 12, 2022 = 18, 2023 = 31, 2024 = 47, 2025 = 82 (thousand subscribers). Each bar's height must be exactly proportional to its number, measured from the floor. Under each bar, a small year label on the floor; above each bar, its value in a clean medium-weight sans serif. The first four bars are smoked grey glass with a faint inner glow. The 2025 bar is the point of the shot: warm gold, brighter, with light spilling onto the floor around it.

A thin grid of faint lines on the back wall gives the heights something to read against. Title low on the left: "Subscribers by year", with a lighter line under it: "thousands".

Animation:
• The bars rise from the floor one after another, left to right, each taking about half a second and settling with a very slight overshoot.
• The number above each bar counts up as it rises and stops on the exact value.
• The gold bar rises last and tallest; as it settles, its glow surges once and then holds.
• The camera pushes in slowly and drifts a few degrees to the right, ending with the gold bar slightly off centre.

Lighting: one large soft source from above, a cool rim from behind so the glass edges catch, and soft reflections of the bars in the floor. Use a long lens so the bars do not distort. Finish with a cool grade, soft bloom on the gold bar and a light vignette.

Check the heights against the numbers before you show me a still of the final frame.
```

## Line Graph Draw

**Use it for:** Stock prices, trends, crashes and recoveries, 'then this happened'.

**Needs from the user:** The data points (or a file of them), the axis labels, and the moments to call out.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames).

**Pitfalls planned for:**

- An invented or smoothed curve. The line passes through the user's real points.
- So much glow that the shape of the line is lost.
- A steep camera angle that changes how big the rise or fall looks.
- Callouts for every wiggle. Two at most.
- A line that draws at a constant speed through the important moment. Slow down at the drop.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second shot of a line graph drawing itself in dark space, like a market chart hanging in the air of a trading room at night. Use the data points I give you and plot them exactly; do not invent or smooth the curve.

The chart: a faint grid of thin lines receding slightly into the dark, with small axis labels in grey. The line itself is a thin, bright cyan stroke with a soft glow, and a faint translucent fill beneath it that fades toward the floor. A small bright dot leads the tip of the line. The data climbs steadily, drops sharply about two-thirds of the way across, then recovers to a new high.

Two callouts only, each a thin leader line to a small label with a bold line and a lighter line under it: at the bottom of the drop, "Low / -38% in six weeks"; at the final point, "New high / +112% overall". Title top left: "Halden Index".

Out-of-focus points of light and a few dim screens sit far behind the chart so it does not float on black.

Animation:
• The line draws left to right, led by the dot. It moves quickly through the steady climb, slows as it reaches the drop so the fall can be felt, then speeds up again through the recovery.
• The fill beneath follows a few frames behind the line.
• The "Low" callout snaps on as the dot reaches the bottom, and the line colour dips briefly to red there before returning to cyan.
• The "New high" callout appears as the line finishes, and the dot pulses once.
• The camera drifts slightly to the right and pushes in a little, staying nearly square to the chart.

Finish with a cool teal grade, soft bloom on the line only, and a gentle vignette. Keep the glow light enough that the shape of the line stays crisp.
```

## Timeline Rail

**Use it for:** Histories, company stories, 'how we got here', any sequence of dated events.

**Needs from the user:** The dates and a short headline for each, plus an image per milestone if they have them.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame and for milestone images.

**Length:** 6 seconds (180 frames) for four milestones. Add about a second per extra milestone.

**Pitfalls planned for:**

- The camera travels too fast to read anything. Each card needs about a second in clear view.
- Cards that face the rail instead of the camera.
- Too many milestones for the length. Four or five, or make the shot longer.
- Uneven spacing that implies wrong gaps between dates. Say whether spacing is even or to scale.
- Travel shots strobe without motion blur.

**The prompt** (new, not yet render-tested):

```text
Make a 6-second shot of a timeline built as a physical object: a long brushed-steel rail running left to right through a dark room, with engraved tick marks along it and four milestones standing on it. The camera travels along the rail from the first milestone to the last.

Each milestone is a small upright card of frosted glass on a thin metal stem, lit from within: a large year at the top, a bold headline under it and one lighter line beneath. The four cards: "1969 / Founded in a garage / Two people, one workbench"; "1984 / First product ships / 400 units, all by hand"; "2007 / Goes global / Offices in nine countries"; "2025 / One million customers / And still counting". Space the cards evenly along the rail and turn each one to face the camera as it passes.

Between the cards the rail carries small engraved year ticks. A thin line of light runs inside the rail and fills from left to right as the camera moves, so the path already travelled glows. The floor is dark and glossy and reflects the cards; a soft haze hangs in the room.

Animation:
• The camera tracks sideways along the rail at an eased, steady pace, pausing very slightly at each card so it can be read.
• Each card lights up as the camera arrives, its text fading up over a few frames, and dims a little once passed.
• The light in the rail fills in step with the camera.
• The move ends on the last card, slightly closer, as it brightens fully.

Lighting: dark and moody, with the cards as the main light sources, a cool rim along the top of the rail and a warm glow far behind. Shallow depth of field so the next card is soft until the camera reaches it. Add light motion blur for the travel. Finish with a cool grade, soft bloom on the cards and a gentle vignette.

Every card must be fully readable for about a second.
```

## Crowd Statistic

**Use it for:** 'One in ten', percentages of people, survey results, population comparisons.

**Needs from the user:** The exact statistic and its wording. A low-detail figure model is optional; simple faceted figures can be built.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames).

**Pitfalls planned for:**

- The count is wrong. Count the figures and the highlighted ones in code, and make the text match.
- Highlighted figures clumped in one corner, which reads as a group rather than a rate. Scatter them unless the user wants a block.
- A hundred detailed figures make the render crawl. Use one low-detail figure, instanced.
- Identical poses in perfect rows look like a spreadsheet. Small turns and height differences help.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second shot of a statistic shown as people: exactly 100 small figures standing in a ten-by-ten grid on a dark floor, seen from a high three-quarter angle, where 10 of them light up.

The figures are simple, faceted, matte grey statues, all the same model, each turned a few degrees differently and varying slightly in height so the crowd does not look copied. They cast soft shadows on a dark, slightly glossy floor that fades into black haze at the edges.

Ten figures, scattered across the grid and not grouped together, turn a warm glowing amber and light the floor and their neighbours around them. Count the figures: there must be exactly 100, and exactly 10 lit.

Text, upper left, in a clean sans serif: a very large "1 in 10", and under it a lighter line, "people in this room".

Animation:
• The shot opens on the grey crowd in dim light.
• The ten amber figures switch on one after another over about a second and a half, each with a quick flicker before holding.
• As each one lights, the big number counts: 1, 2, 3 up to 10, then the text settles to "1 in 10".
• The camera pushes in slowly and drifts a few degrees around the crowd.

Lighting: a large soft cool source from above, a faint rim from behind to separate the heads from the floor, and the amber figures as real light sources. Shallow depth of field, focused a third of the way into the crowd. Finish with a cool desaturated grade, soft bloom on the amber and a vignette.
```

## Versus Comparison

**Use it for:** A versus B: two products, two options, two eras, before and after.

**Needs from the user:** The two subjects (models, or simple objects that can be built), the stats to compare, and which side wins, if either.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames).

**Pitfalls planned for:**

- One side lit or framed better than the other, which rigs the comparison. Mirror the setup exactly.
- Stat bars that are not proportional to the numbers.
- Copying real branded product designs. Use the user's own models or original designs.
- Too many stats. Three rows read; six do not.
- Both objects at different scales.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second shot comparing two phones side by side, like the title card of a head-to-head review. Both are original designs with no real brand marks.

Layout: the frame is split down the middle by a thin vertical line of white light. On the left, a phone on a low black pedestal, lit cool blue. On the right, a second phone on a matching pedestal, lit warm orange. Both phones are the same size in frame, at the same angle, mirrored toward the centre, with identical lighting setups apart from the colour.

Names above each: "AURA 5" on the left, "NOVA X" on the right, in a bold sans serif. Between them, three rows of stats, each a label in the centre with a value and a thin horizontal bar on each side, growing outward from the centre line: "Battery: 4,900 mAh / 5,200 mAh", "Weight: 187 g / 201 g", "Price: $799 / $899". Each bar's length is proportional to its value. In each row the better value is brighter.

The floor is dark and glossy with soft reflections; a faint haze carries the two colours toward the middle where they meet.

Animation:
• The centre line draws from top to bottom, then the two phones rise into the light on their pedestals at the same moment, each turning a few degrees.
• The names fade up, then the three stat rows appear one after another, bars growing outward and numbers counting up to their exact values.
• As each row finishes, the better side's value brightens.
• The camera pushes in slowly, staying centred on the dividing line.

Finish with a clean, high-contrast grade, soft bloom on the centre line and a light vignette. Keep both sides equally sharp and equally well lit.
```
````

## G06 — guide/shots-goods-and-marks.md

````md
# Product and brand shots

Product heroes, exploded views, logo reveals, moving type, overlays for footage, and phone screens.

**Status of this file: extended library.** These prompts were written from the house rules and the structure of the original prompts, to cover shots the original library does not. They have not been rendered yet. Use them the same way as the originals, but treat the test frame in Step 5 as essential, and expect one more round of fixes than a proven recipe needs.

Brand names, product names and text in the examples are invented placeholders. A user's real logo, label and brand colours come from the files they supply, used exactly as given.

## Contents

- Product Turntable
- Exploded View
- Logo Reveal
- Kinetic Quote
- Lower Third Overlay
- Phone Screen Mockup

## Product Turntable

**Use it for:** A hero shot of a product: bottle, can, box, device, shoe, watch. Ads, launches, sponsor segments.

**Needs from the user:** A 3D model of the product, or for simple shapes (bottle, can, box) the label artwork as an image plus the dimensions. Brand colours if exact colour matters.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames).

**Pitfalls planned for:**

- The label comes out stretched, mirrored or unreadable. Check it in the test frame.
- A glossy product in an empty black room has nothing to reflect and looks dead. Reflections come from large soft lights placed to be seen in the surface.
- A wide lens bulges the product. Use a long lens.
- The product floats. It needs a contact shadow and a reflection.
- Too many water droplets, all the same size.
- Brand colours shift under a filmic colour transform.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second hero shot of a product: a matte black glass bottle of cold brew coffee standing on a dark wet stone surface in a studio. Use the label artwork I supply and wrap it around the bottle exactly as designed, the right way round and not stretched. The brand on the label is "NORTH".

Make it look like a high-end drinks commercial. The bottle has a brushed metal cap, fine condensation on the glass with a few larger drops that have run down and left trails, and a slightly rough matte finish that catches light along its edges. The stone beneath is dark slate with a thin film of water, so the bottle reflects in it softly.

Lighting is the point of this shot: two tall, narrow soft lights, one each side and slightly behind, to draw long clean highlights down the edges of the bottle; a large dim soft source overhead for the cap and shoulders; a faint warm glow low in the background so it is not black. Nothing in the frame is flatly lit.

Animation:
• The bottle turns slowly, about 30 degrees over the shot, while the camera drifts a few degrees the other way and pushes in slightly.
• A narrow band of light sweeps once across the label from left to right, between about 1.5 and 3 seconds, making the print catch.
• One drop of condensation breaks free and runs down the glass.
• Focus stays on the label throughout.

Use a long lens, like a product photographer would, so the bottle does not distort. Shallow depth of field with a soft, dark, out-of-focus background. Finish with a rich, slightly warm grade, very little grain and a gentle vignette.

Show me a still with the label facing camera so I can check it reads correctly.
```

## Exploded View

**Use it for:** Showing what something is made of: devices, tools, machines, layered materials, 'here is how it works inside'.

**Needs from the user:** A model with separate parts, or a simple hard-surface object that can be built part by part. The part names for the labels.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 6 seconds (180 frames).

**Pitfalls planned for:**

- Parts pass through each other as they separate. Move them along one axis, outermost first.
- Hollow shells with nothing inside. Every part needs thickness and a believable inner face.
- Uneven gaps between parts.
- Labels and leader lines crossing the parts or each other.
- Separating too quickly to follow.
- A single supplied mesh cannot be exploded. Say so and ask for a model with parts.

**The prompt** (new, not yet render-tested):

```text
Make a 6-second shot of a handheld flashlight separating into its parts in mid-air, like a technical drawing brought to life. Build each part as a proper solid object with thickness, so it holds up when seen from the inside.

The parts, front to back along one straight axis: a knurled lens ring, a glass lens, a polished reflector cone, an LED module on a small circuit board, a spring, a battery, the anodised aluminium body tube, and a tail cap with a rubber button. Materials should be distinct and real: brushed and knurled metal, clear glass, mirror reflector, green circuit board with tiny components, matte battery wrap.

Setting: a dark workshop, out of focus, with a soft pool of light on a workbench below so the object is not floating on black. Fine dust hangs in the light.

Animation:
• The flashlight starts fully assembled, turned three-quarters to camera, hovering just above the bench.
• Over about two seconds the parts slide apart along the axis, front parts first, each easing to a stop with even gaps between them. Nothing passes through anything else.
• As each part settles, a thin white leader line draws out to a small label, a bold name with a lighter line under it: "Lens ring / knurled aluminium", "Reflector / polished cone", "LED module / 1,200 lumens", "Battery / rechargeable", "Body / anodised tube", "Tail cap / switch".
• The whole exploded assembly rotates slowly, about 15 degrees, and the camera pushes in a little.
• In the final half second the LED glows on and light passes through the lens.

Lighting: a soft key from the upper left, a cool rim from behind to outline every edge, a low warm kicker. Labels stay square to the camera and never cross the parts. Finish with a neutral, slightly cool grade, soft bloom on the LED and a light vignette.
```

## Logo Reveal

**Use it for:** Channel intros, brand stings, sponsor cards, end cards.

**Needs from the user:** Their own logo as a vector file (SVG) or a clean high-resolution image, their brand colours, and a tagline if wanted.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame; it must not redraw the logo.

**Length:** 4 seconds (120 frames).

**Pitfalls planned for:**

- The logo gets redrawn, approximated or distorted. Import the user's file and leave its shape alone.
- A heavy bevel swallows thin strokes and small text.
- Brand colours shift under a filmic colour transform. Match the given colour values.
- The reveal is all build-up and the finished logo is on screen for a few frames. Hold the final logo for at least a second.
- The logo touches the frame edge.
- Using a logo the user does not own.

**The prompt** (new, not yet render-tested):

```text
Make a 4-second logo reveal. Import my logo from the file I supply and use its exact shape; do not redraw or restyle it. Use my brand colours exactly as given.

The logo is built as a real object: extruded slightly, in brushed dark metal with thin polished edges, standing upright in a dark space above a glossy black floor. Keep the bevel small so thin lines and small details in the logo stay crisp.

Animation:
• The shot opens in near darkness with only faint haze visible.
• A narrow beam of light sweeps across from left to right, catching the polished edges of the logo so its outline appears as a moving line of highlights before the face is seen.
• Behind the sweep, the face of the logo warms up to its brand colour, as if it were powering on, and reflects in the floor.
• A handful of fine sparks or dust motes drift up past it and fade.
• The logo is fully revealed by 2.5 seconds and then holds, perfectly still and readable, while the camera pushes in very slightly.
• The tagline fades up beneath it in a clean, light sans serif at about 2.8 seconds: "Stories worth the watch".

Lighting: a cool rim from behind to separate the logo from the dark, the sweeping key light, and a soft low fill so the face is never black. Keep the logo centred with generous space on every side. Finish with soft bloom on the brightest edges, very little grain and a gentle vignette.

Show me the final held frame first so I can check the logo is exact.
```

## Kinetic Quote

**Use it for:** A quote, a hook line, a key sentence from the voiceover, chapter statements.

**Needs from the user:** The exact words. A voiceover file or word timings if the words should land on the speech.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames) for about ten words. Longer lines need longer shots.

**Pitfalls planned for:**

- Words arrive faster than they can be read, or leave before the sentence is finished.
- Awkward line breaks that split a phrase.
- Depth of field blurs part of the sentence.
- Text runs to the frame edge.
- Every word emphasised. One word carries the accent.
- If there is a voiceover, timing guessed instead of taken from it.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second shot of a sentence arriving word by word as large, solid letters, like a title sequence. The words are: "Nobody notices the edit. Everybody feels it."

Set the type in a heavy, clean sans serif as real objects with a little thickness, in a matte off-white material, standing on a dark floor that picks up soft shadows and a faint reflection. Lay it out on two lines, broken at the full stop: "Nobody notices the edit." above, "Everybody feels it." below. The word "feels" is the point of the sentence: give it a warm amber colour and a soft glow of its own.

Background: deep charcoal, with a soft pool of light behind the text and fine dust in the air, so the words sit in a space and not on a flat colour.

Animation:
• The first line arrives word by word over about 1.4 seconds. Each word drops into place from slightly above with a small settle, a few frames after the one before.
• A short beat of stillness, about a third of a second.
• The second line arrives the same way, and "feels" lands last with a slightly stronger settle as its glow comes up.
• Everything then holds, fully readable, for the final second and a half.
• The camera pushes in slowly for the whole shot and drifts a few degrees, enough to feel the depth of the letters.

If I give you a voiceover, land each word on the moment it is spoken instead of using these timings.

Lighting: a soft key from the upper left so the letters cast gentle shadows, a cool rim on their top edges, and the amber word lighting the floor around it. Keep every letter sharp: no shallow focus across the text. Keep the text well inside the frame. Finish with a light vignette and very little grain.
```

## Lower Third Overlay

**Use it for:** Name tags, location tags, subscribe prompts, source credits: anything laid over existing footage.

**Needs from the user:** The text lines, the brand colour, and which corner it sits in.

**Tools:** Blender with Cycles. No Higgsfield needed.

**Length:** 4 seconds (120 frames).

**Pitfalls planned for:**

- Delivered as an MP4, which cannot carry transparency, so the background is black. Deliver an image sequence with an alpha channel.
- A backdrop, vignette, grain or haze baked in. An overlay has nothing behind it.
- Glow and soft shadows cut off hard at their edges, or leave a dark fringe on bright footage.
- Text too small to read on a phone.
- Placed too close to the frame edge, where platforms crop or cover it.

**The prompt** (new, not yet render-tested):

```text
Make a 4-second lower-third name tag that I can lay over my own footage. Render it with a transparent background, with nothing behind the graphic at all: no backdrop, no floor, no haze, no vignette and no grain.

Design: in the lower left of the frame, a slim horizontal bar of dark frosted glass with softly rounded corners and a thin light edge. At its left end, a short vertical accent line in my brand colour. On the bar, two lines of text in a clean sans serif: the name in bold white, "Maya Okafor", and under it in lighter grey, "Marine Biologist". Keep it inside the safe area, well away from the left and bottom edges, and large enough to read on a phone.

Give it real depth and light so it does not look like a flat sticker: a soft highlight along the top edge of the glass, a faint glow from the accent line, and a gentle sheen that moves across the bar once.

Animation:
• The accent line draws upward first, over a few frames.
• The glass bar slides out from behind it to the right, with a slight overshoot, and settles.
• The name fades and slides up into place, then the title a few frames later.
• A soft sheen passes across the bar once at about 1.5 seconds.
• It holds until 3.3 seconds, then exits in reverse order, quicker than it arrived.

Deliver it as a PNG image sequence with an alpha channel, plus a video file with alpha if you can make one. Do not deliver it as a normal MP4, because that cannot hold transparency. Before the full render, show me one frame placed over a bright image and over a dark image so I can check the edges are clean on both.
```

## Phone Screen Mockup

**Use it for:** Text conversations, notifications, a post going viral, an app demo, vertical short-form hooks.

**Needs from the user:** The messages or notifications in order, or a screen recording to play on the screen.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames). Works in vertical (2160x3840) as well as horizontal.

**Pitfalls planned for:**

- Copying a real app's interface or a real phone's design. Use an original, generic interface and device.
- The screen is washed out by reflections, or so bright it blows out.
- Text too small once the phone is tilted.
- Every message appears at once.
- A supplied screen recording plays at the wrong speed, starts on the wrong frame, or is stretched.
- Fine screen detail shimmers in motion.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second shot of a phone floating upright in a dark room while a text conversation appears on its screen, one message at a time. The phone is an original, generic design with no logos, and the messaging screen is an original, simple interface, not a copy of any real app.

The phone: thin dark metal frame, glass front with a faint fingerprint smudge and a soft reflection of a window, tilted a few degrees back and turned slightly so it has depth. The screen is the brightest thing in the frame and lights the air around it.

On screen: a plain dark chat view with a contact name at the top, "Sam", and messages in rounded bubbles, grey on the left for Sam and blue on the right for the reply. The messages, in order: "you up?" (left), "barely. why" (right), "check the news" (left), "which news" (right), "all of it." (left). Text is large enough to read easily.

Background: a dark bedroom, far out of focus, with one warm lamp and a cool glow from a window, and a little dust in the air.

Animation:
• The screen wakes from black in the first few frames.
• Each message pops in from the bottom with a small bounce, pushing the earlier ones up, about 0.7 seconds apart. Before each of Sam's messages, a typing indicator of three dots shows for a moment.
• The phone drifts and sways very slightly, as if held by an unseen hand.
• The camera pushes in slowly; by the last message the screen fills most of the frame.
• On the final message the screen light flickers once.

Lighting: the screen as the key light, a cool rim along one edge of the phone, the warm lamp as a soft background glow. Keep reflections on the glass faint so the text is never hidden. Finish with a cool grade, soft bloom on the screen and a vignette.

If I give you a screen recording instead, play it on the screen at its real speed, uncropped and unstretched.
```
````

## G07 — guide/shots-interface-cards.md

````md
# UI widget motion graphics

Three-second interface cards that pop in, play one idea and shrink away, plus the batch render step for a set.

Each recipe has: what it is for, what the user must supply, the tools, the length, what went wrong before it worked, and the prompt that worked, copied word for word.

How to use a recipe: keep its structure and its fixes, and swap in the new user's subject, text and assets. File names such as `Shark.blend` or `Survival_Character.blend` are the author's own files; the person using this skill will not have them, so ask for their own model or follow the asset rule in § R. Story details (case numbers, names, captions) are examples, not content to reuse.

## Contents

- Fingerprint scan widget
- Map scan widget
- Six-digit code widget
- Rendering a set of clips

## Fingerprint scan widget

**Use it for:** A 3-second UI card for identity, security, login, verification or 'access granted' moments.

**Needs from the user:** A reference image of the widget to match, and the text for the tags.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: it makes the reference image if the user has none.

**Length:** 3 seconds (90 frames).

**What went wrong before it worked:**

- Render one 4K frame first, compare it with the reference, fix anything that does not match, and show the user before the full clip.
- Save the project and renders in Downloads and say where they are.

**The prompt that worked** (source heading: "Fingerprint scan widget"):

```text
Using my Blender, build a 3-second motion graphic at 3840x2160, 30 fps (90 frames), rendered in Cycles. I've attached a reference image; match its look closely.

Design: a dark navy background with soft blue glows, faint binary code top right and bracket glyphs bottom left, and a few out-of-focus blue light dots. In the centre, a dark glossy rounded-square device card with a recessed screen. The screen glows deep blue, brightest in the middle, with a faint grid. On it, a fingerprint made of glowing blue ridges with small gaps, a bright horizontal scan line with tick marks at each end, and three small white ring markers on the ridges. Three floating dark-glass tags with thin light borders overlap the card edges: "Identity Check / Ridge match 99.8%", "Encrypted Session / AES-256 active", "Access Granted / Level 4 clearance", each with a small arrow. A thin line connects the first tag to a marker. Under the screen: "Scanning..." and "Verifying your identity". Ridges above the scan line are bright, ridges below are dimmer.

Animation: the card pops in with a slight overshoot and tilt (first half second), the screen powers on, the ridges grow outward from the centre, the scan line slides out from under the top bezel and sweeps down then back to the middle, the markers pop as the line passes, the tags pop in one after another ending with "Access Granted", and the whole card shrinks away in the last quarter second.

Make it high quality 3D with soft bloom and premium lighting. Save the project and renders in my Downloads folder. Render one 4K frame first, compare it with my reference, fix anything that doesn't match, then show me before rendering the full clip.
```

## Map scan widget

**Use it for:** A 3-second UI card for global reach, locations, network scans, 'verified from anywhere'.

**Needs from the user:** A reference image, the pin locations, and the title and subtitle.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: it makes the reference image if the user has none.

**Length:** 3 seconds (90 frames).

**What went wrong before it worked:**

- Keep it in the same style as the other widgets so a set looks like one family.
- Render one 4K frame first, compare it with the reference, fix, then show.

**The prompt that worked** (source heading: "Map scan widget"):

```text
Using my Blender, build a 3-second motion graphic at 3840x2160, 30 fps (90 frames), rendered in Cycles, in the same style as the fingerprint widget. I've attached a reference image; match it closely.

Design: a near-black background with a faint teal tint and a few soft teal light dots. A dark charcoal rounded card with a fine diagonal texture, a thin light border and a soft sheen in the top right. In the upper part, a dot-matrix world map made of small grey dots. A translucent teal rectangle covers the scanned part of the map, ending in a solid white horizontal bar; dots inside the rectangle are bright cyan, dots outside stay grey. Three glowing location pins: north-east Canada, central China, and Peru (the Peru pin sits below the bar and glows greener). Bottom left: the title "Global Network Scan" in a clean medium-weight sans serif, and under it in grey "Sign-in location verified against trusted regions in real time".

Animation: the card pops in with overshoot, the map dots ripple in from the centre, the title and subtitle fade and slide up, the white bar appears at the top of the map and sweeps down to about 60% of the map height turning dots cyan as it passes, the pins pop in as the bar reaches them, then the card shrinks away in the last quarter second.

Save the project and renders in my Downloads folder. Render one 4K frame, compare it with my reference, fix anything that doesn't match, then show me before rendering the full clip.
```

## Six-digit code widget

**Use it for:** A 3-second UI card for verification codes, two-factor login, passwords and locks.

**Needs from the user:** A reference image, the digits, and the text lines.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: it makes the reference image if the user has none.

**Length:** 3 seconds (90 frames).

**What went wrong before it worked:**

- Do not copy a logo that appears in the reference. Use an original emblem.
- Pick the moment the test frame must match (here, the frame showing '6 3 1') and render that exact moment for the comparison.

**The prompt that worked** (source heading: "Six-digit code widget"):

```text
Using my Blender, build a 3-second motion graphic at 3840x2160, 30 fps (90 frames), rendered in Cycles, in the same style as the other two widgets. I've attached a reference image; match it closely.

Design: a dark navy background with soft blue glows left and right. A dark navy rounded card with fine horizontal lines and blue glow at its right edge and bottom. At the top, a real 3D padlock: glossy black shackle with long light reflections, matte black textured body with an embossed keyhole emblem (do not copy the logo in my reference), the bottom of the body fading into the card. Below it, the bold white title "6 digit code", then in grey "Please enter the 6 digit verification code sent to +1 (555) 123-4567". Then six rounded-square dark glass input boxes in a row; the active box has a white border and a blue text cursor. Below: "Having trouble? Resend code in 30 sec".

Animation: the card pops in, the padlock spins in and the shackle snaps shut, the title and text fade up, the boxes pop in one by one, then the digits 6, 3, 1, 4, 8, 2 type in one at a time with the white active border sliding from box to box. The frame at "6 3 1" should match my reference. The lock gives a small pulse when the code is complete, then the card shrinks away.

Save the project and renders in my Downloads folder. Render one 4K frame at the "6 3 1" moment, compare it with my reference, fix anything that doesn't match, then show me before rendering the full clip.
```

## Rendering a set of clips

**Use it for:** Rendering several finished clips in one go and joining them.

**Needs from the user:** The finished Blender projects.

**Tools:** Blender with Cycles (needed to build and render). A video encoder such as ffmpeg for the MP4s and the joined file.

**Length:** Not a shot. Applies to any batch.

**What went wrong before it worked:**

- Run the render in the background so Blender stays usable.
- Keep the computer awake for the whole render.
- Check the first few finished frames before letting it run on.
- Say exactly where every file is at the end.

**The prompt that worked** (source heading: "Rendering the three widgets"):

```text
Render all three widget clips at 3840x2160, 30 fps. Run the render in the background so Blender stays usable, keep my Mac awake while it runs, and check the first few finished frames before letting it continue. When done, put an MP4 of each clip and one joined MP4 of all three in my Downloads folder, and tell me exactly where every file is.
```
````

## G08 — guide/shots-object-forensics.md

````md
# Documentary object shots

Hero objects with callouts, see-through anatomy, and the globe.

Each recipe has: what it is for, what the user must supply, the tools, the length, what went wrong before it worked, and the prompt that worked, copied word for word.

How to use a recipe: keep its structure and its fixes, and swap in the new user's subject, text and assets. File names such as `Shark.blend` or `Survival_Character.blend` are the author's own files; the person using this skill will not have them, so ask for their own model or follow the asset rule in § R. Story details (case numbers, names, captions) are examples, not content to reuse.

## Contents

- Station Nine: labelled hero objects
- Shark X-Ray: see-through anatomy
- Globe: highlighted region

## Station Nine: labelled hero objects

**Use it for:** A documentary chapter built from single hero objects, each with thin callout lines, small labels and a chapter title. Good for mysteries, museum exhibits, evidence, product anatomy, 'five objects that tell the story'.

**Needs from the user:** A topic, the objects, and the on-screen text (labels, title, narration lines, footer). No footage or models needed for simple hard-surface objects.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: it makes the reference frame the user approves before the build.

**Length:** Not recorded. Use a slow push-in or drift and agree the length with the user (4 to 6 seconds each fits the rest of the library).

**What went wrong before it worked:**

- The first version had far too much grain. Keep grain very low.
- The chronometer dial came out too dark because the glass blocked the light. Make sure light reaches anything that sits behind glass.
- Shot lengths and camera paths were never written down, so they cannot be copied. Choose the move and confirm it.

**The prompt that worked** (source heading: "Station Nine (five shots)"):

```text
These were the first shots, and the only notes I still hold are the on-screen text and the look, so the scene descriptions are shorter than later sections. Shot lengths and exact camera paths were not kept; the prompts ask for a slow move and leave the length to you.
Shared look for all five
A cinematic documentary about a remote mountain listening station in 1961 where the keeper vanished. Each shot is one hero object in a dark, moody setting with movie-quality materials and lighting. Thin white leader lines run from points on the object to small labels (a bold label with a lighter sub-line). A chapter title sits low in the frame: a Roman numeral, the shot name, and two lines of narration. A small footer line names the location. Slow, immersive camera move on every shot (gentle push-in or drift with parallax). Very little grain; the first version had far too much.
1a. The Sky
A star field with a dark, uncatalogued body crossing it, visible only by the stars it hides, with first light burning along its far edge. Labels: "Limb, first light / 01:41, the far edge begins to burn"; "Uncatalogued Body / no light of its own, seen only by what it hides"; "Terminator / the line where its night ends". Title: I, The Sky, "On the first night, something dark crossed the field, and began to answer."
1b. The Chronometer
A keeper's pocket chronometer in close-up, stopped, with a fractured crystal. Labels: "Stopped 01:52 / the minute the signal went quiet"; "Crown, unwound / no hand had touched it in days"; "Crystal, fractured / struck from the inside"; "Seconds / arrested at thirty-seven". Title: II, The Chronometer, "Every clock on the mountain stopped at the same minute." Footer: "STATION NINE · KEEPER'S EFFECTS". Make sure light reaches the dial through the glass; my first render left the dial too dark.
1c. The Valve
A glowing radio receiver valve (vacuum tube) in the dark receiver hall, its anode running red. Labels: "Getter Flash / mirror of spent barium"; "Filament / 1,900 K, and holding"; "Anode / running red, driven far past its rating"; "Type 314 / receiver valve, three of nine". Title (right side): III, The Valve, "Eight had burned out by the ninth night. One was still listening." Footer: "STATION NINE · RECEIVER HALL".
1d. The Fragment
A recovered meteorite fragment on a dark surface: a burnt outer crust with a broken face that still glows faintly inside. Labels: "Fusion Crust / ablated on entry, 1,600 °C"; "Interior / still emitting, nine days after recovery"; "Mass 412 g / denser than any catalogued iron". Title: IV, The Fragment, "Recovered forty metres from the dome, on the morning the signal stopped." Footer: "STATION NINE · EXHIBIT B".
1e. The Chair
The keeper's empty chair at the receiver desk: a lamp left burning, a headset still plugged in, an open logbook. Labels: "Lamp, left burning / forty watts, eleven nights"; "Headset / still plugged in, still carrying a tone"; "Logbook / last entry, 01:52, 'It is answering.'" Title (right side): V, The Chair, "No one came down the mountain. The line is still open." Footer: "STATION NINE · RECEIVER HALL, 12 NOV 1961".
```

## Shark X-Ray: see-through anatomy

**Use it for:** A living x-ray of an animal, body, machine or product: a transparent outer shell with the inside visible, labels, and one part that lights up on cue.

**Needs from the user:** A 3D model of the subject to use as the outer shell (the prompt uses the author's Shark.blend). Which part should light up, and when.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: it makes the reference frame the user approves before the build.

**Length:** 6 seconds (180 frames).

**What went wrong before it worked:**

- A shark modelled by hand from scratch looked childish. Use a supplied model for the outside and only build the inside.
- Approve a few rendered frames before the full render, and put the camera move on the Blender timeline so the user can scrub it.

**The prompt that worked** (source heading: "Shark X-Ray"):

```text
File: Shark X-Ray 4K.mp4. Length: 6 seconds.
Prompt
Make a 6-second underwater shot of a shark seen like a living x-ray. Use my Shark.blend as the outer body and make it transparent, like tinted glass, so the inside shows through. Build a skeleton inside it (a clear spine, ribs, skull and jaw) and a set of organs. Do not model the shark's outside from scratch; an earlier hand-built shark looked childish.
Setting: deep blue water with soft light from above, a sandy sea floor with real texture (ripples, grain, small stones), and seaweed swaying in the background. Add thin label lines and small text naming parts of the shark, in a clean documentary style.
Animation:
• The camera slowly pans around the shark for the whole shot.
• About halfway through, the liver lights up red and stays glowing, with its label highlighted.
Make it look like a million-dollar nature documentary: rich texture on the sand, depth in the water, and very little grain. Render a few frames for me to approve first, and put the move on the Blender timeline.
```

## Globe: highlighted region

**Use it for:** Geography beats: a continent, country or region highlighted on a glass globe in space. Works for 'where this happened', markets, empires, routes.

**Needs from the user:** Which region to highlight and its colour. Any labels. No models needed.

**Tools:** Blender with Cycles (needed to build and render). Higgsfield is optional: it makes the reference frame the user approves before the build.

**Length:** About 8 seconds (240 frames).

**What went wrong before it worked:**

- It looked like a 3D demo on a black background. Light it with one sun, give it a lit teal backdrop, and blend it into the space with faint mist.
- A flat, uniform outer glow looked cheap. Use a thin bright atmosphere line on the sunlit edge with layered haze fading outward.
- Text has to stay steady and readable while the globe turns.
- Keep the full render under three hours; test one frame first.

**The prompt that worked** (source heading: "Globe, North America"):

```text
File: Globe North America 4K.mp4. Length: about 8 seconds (240 frames).
Prompt
Make a shot of a polished, highly detailed glass globe floating in outer space. The oceans are clear glass; the land is matte and raised slightly, with small labels on it. One continent, North America, is highlighted in a different colour and its edges glow softly.
It must look real, not like a 3D demo on a black background. Light it with a single sun so there is a clear day side and night side with a soft line between them. Put a lit, deep teal backdrop behind it (not pure black), add a thin bright atmosphere line on the sunlit edge with layered haze fading outward, and add a faint mist so the globe blends into the space around it. No flat, uniform outer glow; that looked cheap.
Animation:
• The globe rotates slowly throughout.
• The camera slowly pushes forward and drifts around it at the same time.
• North America starts white and warms to a gold-yellow, reaching full gold within the first 2 to 3 seconds.
Keep text positions steady and readable. Render a test frame first; keep the full render under three hours.
```
````

## G09 — guide/shots-worlds-and-figures.md

````md
# Worlds and metaphor shots

Cities, networks, science subjects, chain reactions, money, miniature rooms and looping backgrounds.

**Status of this file: extended library.** These prompts were written from the house rules and the structure of the original prompts, to cover shots the original library does not. They have not been rendered yet. Use them the same way as the originals, but treat the test frame in Step 5 as essential, and expect one more round of fixes than a proven recipe needs.

Several of these rely on simulation or on many repeated objects, which are the two things most likely to make a render slow or unpredictable. Read "Physics", "Many objects" and "Seamless loops" in `§ G10` before building them.

## Contents

- City at Night
- Neural Network
- DNA Helix
- Domino Chain
- Money Stacks
- Miniature Room
- Abstract Loop Background

## City at Night

**Use it for:** Economy, technology, scale, 'the city never sleeps', establishing shots, one company among many.

**Needs from the user:** The mood, and the label for the highlighted building if there is one. No models needed.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames).

**Pitfalls planned for:**

- Identical boxes in a grid. Vary height, width, setbacks and rooftop detail.
- Every window lit the same. Windows are on and off at random, in a few different warmths.
- Thousands of small lights cause stray bright pixels and long renders. Light windows with a texture, not with thousands of lamps.
- A black sky. Cities glow at the horizon.
- Copying a real skyline or landmark.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second shot gliding over an invented city at night toward one tower that stands out from the rest. Do not copy any real skyline or landmark.

Build the city so it does not look like boxes on a grid: buildings of many heights and widths, some stepped back as they rise, with rooftop detail (water tanks, plant rooms, aerials, parapets, a few red warning lights). Windows are lit at random, most dark, the lit ones in a mix of warm white, cool white and a few amber, some with blinds half down. Far below, streets carry soft streaks of white and red light. Thin low cloud drifts between the taller buildings and catches the glow from below.

The sky is not black: a deep blue above, with a band of warm sodium glow at the horizon and haze that makes distant buildings paler.

One tower near the centre is the subject: taller than its neighbours, darker glass, with a thin vertical line of cyan light up one corner. A small label floats beside its top, connected by a thin leader line, a bold name with a lighter line under it: "Halden Tower / 61 floors, one tenant".

Animation:
• The camera glides forward over the rooftops, slightly descending, with near rooftops passing close underneath for a strong sense of speed and depth.
• It curves gently so the tower moves to the centre of frame.
• The cyan line on the tower draws upward from street to roof between 1.5 and 3 seconds, and the label fades on as it finishes.
• Red rooftop lights blink slowly, out of step with each other.
• Cloud drifts slowly across.

Use a moderately wide lens, light motion blur, and depth of field that keeps the tower sharp. Finish with a cool blue and warm amber grade, soft bloom on the brightest lights, very little grain and a vignette.
```

## Neural Network

**Use it for:** Artificial intelligence, the brain, ideas connecting, the internet, how information spreads.

**Needs from the user:** The idea to show, and one label if wanted. No models needed.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames).

**Pitfalls planned for:**

- It looks like a screensaver: flat, even, everything the same size and brightness. Depth, focus falloff and variation fix that.
- Too many pulses moving at once, so the eye follows none. About four at a time.
- Connection lines too thick.
- A uniform glow over everything.
- The label lost among the nodes.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second shot drifting through a network of glowing points joined by fine threads, like the inside of a thinking mind. It must feel like a real, deep space photographed with a macro lens, not a flat screensaver.

The network: several hundred small nodes of different sizes scattered through deep space in loose clusters, joined by very fine threads to their nearest neighbours. Most nodes are dim blue-white beads of frosted glass. The threads are hair-thin and catch light only faintly. Fine dust and a thin haze fill the space, so depth is visible: near nodes are large and blurred, a middle band is sharp, far ones fade into the dark.

Pulses of brighter light travel along the threads from node to node, starting at the left and spreading right, each node flaring briefly as a pulse arrives. Keep it readable: no more than about four pulses moving at any moment, each one followable by eye.

One cluster right of centre is the destination. When the pulses reach it, the whole cluster warms from blue-white to gold, and a small label appears beside it on a thin leader line, a bold word with a lighter line under it: "Recognition / 0.3 seconds".

Animation:
• The camera drifts slowly forward and to the right through the network, with near nodes sliding past out of focus.
• Pulses begin at the left edge in the first half second and work their way across.
• The gold cluster lights at about 3.2 seconds, in a quick ripple from its centre outward, and holds.
• Focus eases from a near node to the gold cluster as it lights.
• Every node has a slow, slight breathing glow, out of step with its neighbours.

Lighting comes from the nodes themselves plus a faint cool backlight through the haze. Finish with a deep blue grade, soft bloom on the brightest nodes only, very little grain and a vignette.
```

## DNA Helix

**Use it for:** Genetics, biology, medicine, heredity, 'it is in our code'. The same approach suits molecules and cells.

**Needs from the user:** What to highlight and the label wording, from their own source.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames).

**Pitfalls planned for:**

- The structure is wrong. A double helix has two strands and rungs between them, twisting right-handed, about ten rungs to a full turn.
- It looks like a plastic toy. Translucent material, depth haze and tiny drifting particles make it microscopic.
- Oversaturated rainbow colours.
- Science labels written from memory. The wording comes from the user.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second macro shot of a strand of DNA turning slowly in dark fluid, as if seen through an impossible microscope. Build it correctly: two strands winding around each other in a right-handed double helix, joined by rungs of paired bases, about ten rungs for each full turn.

Make it feel organic and tiny, not like a plastic model. The two backbones are smooth, slightly translucent, pearly strands that glow softly from within where light passes through them. The rungs are paired half-rods in two muted colour pairs (soft teal with coral, pale gold with violet), meeting in the middle. Surfaces have a faint wet sheen.

The helix runs diagonally through the frame, from lower left in the foreground to upper right in the distance, so it passes through the plane of focus: the near end is large and blurred, the middle is sharp, the far end dissolves into the haze.

The fluid: deep teal-black, with a soft glow from behind, fine particles drifting slowly at several depths, and a few larger out-of-focus specks close to the lens.

One rung in the sharp middle section is the subject. It brightens to a warm white, and a thin leader line draws out to a small label, a bold line with a lighter line under it: "One base pair / of three billion".

Animation:
• The helix rotates slowly about its own axis for the whole shot, about a third of a turn.
• The camera drifts very slightly along the strand toward the highlighted rung.
• The rung brightens at about 2 seconds and the label follows.
• Particles drift past at different speeds, the nearest ones fastest.
• The inner glow of the strands shimmers faintly.

Lighting: a soft backlight through the fluid so the strands glow at their edges, a gentle cool key from the upper left, no hard shadows. Very shallow depth of field. Finish with a teal grade, soft bloom on the highlighted rung and a vignette.
```

## Domino Chain

**Use it for:** Cause and effect, one decision leading to another, collapse, momentum, 'it only took one'.

**Needs from the user:** What the last domino stands for (a word or number), and how long the fall should take.

**Tools:** Blender with Cycles and its rigid body physics. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames).

**Pitfalls planned for:**

- The simulation is not baked, so the background render differs from what was approved, or the dominoes do not move at all.
- Spacing is wrong and the chain stalls. Start with gaps of about half a domino's height.
- Dominoes slide, jitter or fly apart before anything touches them.
- The fall finishes too early or too late for the clip. Adjust count and spacing, then re-bake.
- The camera does not keep up with the falling front.
- Fast-falling pieces strobe without motion blur.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second shot of a line of dominoes falling in a chain along a dark surface, ending on one large final domino. Use real physics for the fall, and bake the simulation before rendering so the render matches exactly what I approve.

The dominoes: about sixty tall, thin tiles of matte black stone with slightly rounded edges and fine surface scratches, standing in a line that curves in a long gentle S across a dark, polished concrete floor. Space them evenly, close enough that each one reliably knocks down the next. They must stand perfectly still until struck.

The final domino is three times the size of the others, in brushed gold, with one word engraved on its face in a clean bold sans serif: "TRUST". It stands a little apart, at the end of the line.

Animation:
• The first domino tips in the first few frames, pushed by nothing we see.
• The fall travels along the whole line at a steady, satisfying pace, timed so the last small domino strikes the gold one at about 4 seconds.
• The gold domino rocks, hangs for a moment, and falls forward toward the camera in the final second, landing with a small bounce.
• The camera travels low alongside the line, keeping pace with the falling front, and swings around at the end to face the gold domino as it comes down.
• Fine dust lifts from the floor where the tiles land.

Lighting: one long soft light from the side, raking low so each tile throws a shadow and the falling edge catches a highlight; a cool rim from behind; the gold domino lit a little warmer than the rest. The floor reflects softly. Shallow depth of field following the falling front, with light motion blur.

Finish with a dark, high-contrast grade, very little grain and a vignette. Show me the simulation playing on the timeline before you render.
```

## Money Stacks

**Use it for:** Wealth, costs, budgets, debt, salaries, 'where the money went'.

**Needs from the user:** The amounts and their labels.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 5 seconds (150 frames).

**Pitfalls planned for:**

- Reproducing real banknotes. Use an invented currency design with no real country's notes, portraits or symbols.
- Stacks that grow by stretching one tall block. Build each stack out of individual notes.
- Perfectly aligned stacks look computer-made. Offset notes slightly, add paper bands and worn corners.
- Stack heights that do not match the amounts.
- A flat green cast over everything.

**The prompt** (new, not yet render-tested):

```text
Make a 5-second shot of stacks of banknotes rising on a dark desk, each stack a different height, like a bar chart made of cash. The banknotes are an invented currency: an original design with abstract patterns and a plain number, not a copy of any real country's notes, with no real portraits, seals or symbols.

Three stacks stand in a row, and their heights are exactly proportional to three amounts: "Rent: 14,400", "Food: 6,200", "Savings: 900". Each stack is built from individual notes, not one stretched block. The notes are slightly uneven: a few turned a degree or two, some corners lifted or worn, and a paper band around every hundredth note. The third stack is so short it is only a few notes high, and that is the point of the shot.

Under each stack a small label lies on the desk like a typed card, with the name in bold and the amount beneath. The desk is dark walnut with a visible grain and a soft reflection. A brass desk lamp sits out of focus behind, and a pen and a pair of reading glasses lie at the edge of frame.

Animation:
• The three stacks grow upward at the same time, note by note, each stopping at its own height: the tall one keeps climbing after the others have stopped.
• As each stack stops, its amount counts up to the exact figure on its card.
• The camera starts level with the desk, looking along the row, and rises slowly so the difference in heights becomes clear, then pushes gently toward the smallest stack.
• In the last second the light narrows slightly onto the smallest stack.

Lighting: one warm lamp from the upper left raking across the notes so their edges and bands show, a cool dim fill, deep shadows behind. Shallow depth of field. Finish with a warm, slightly muted grade, very little grain and a vignette.

Check the stack heights against the amounts before showing me the final frame.
```

## Miniature Room

**Use it for:** A workspace, a studio tour, a 'day in the life', a story set in one room, a cosy establishing shot.

**Needs from the user:** What kind of room, and the objects that matter in it.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 6 seconds (180 frames).

**Pitfalls planned for:**

- It looks like a video game asset: razor-sharp edges, flat colours, even lighting. Round every edge slightly, add wear and warm practical lights.
- Bare walls and an empty floor. A room is made of small things.
- Objects at inconsistent scale.
- A true orthographic camera makes depth effects harder. A very long lens gives the same look and keeps shallow focus.
- All the lights already on, so nothing happens.

**The prompt** (new, not yet render-tested):

```text
Make a 6-second shot of a miniature room seen from outside, like a handmade model on a table: a small creator's studio with two walls and the floor, the other two walls cut away so we look in from a high corner.

The room is full of small, specific things: a desk with a monitor, keyboard and a tiny mug; a microphone on an arm; a camera on a tripod; shelves with books, plants and a few figures; a small sofa with a blanket; a rug; a pinboard with notes; cables along the skirting board; a window with a blind and a street lamp outside. Everything is to the same scale.

Make it feel handmade, not like a video game. Every edge is very slightly rounded. Materials have small imperfections: wood grain, fabric weave, a scuff on the floor, dust on a shelf. The cut edges of the walls and floor are thick and painted, like a model base, and the whole room sits on a plain dark surface that falls away into shadow.

Animation:
• The shot opens with the room in blue evening light from the window only.
• The lights come on one at a time, about half a second apart: the desk lamp, a strip of warm light behind the monitor, the monitor itself, a small lamp by the sofa, a string of tiny lights along the shelf.
• With each one, the room gets warmer and the shadows shift.
• The camera circles the room slowly, about 25 degrees, and pushes in slightly toward the desk.
• The blind stirs very slightly, and the monitor's picture changes once.

Use a very long lens from far away so the room looks like a miniature with almost no perspective distortion, and a shallow band of focus across the desk so the near and far corners go soft, like a photograph of a small model.

Lighting: cool window light as the base, warm practical lamps as they switch on, a faint rim on the cut edges. Finish with a warm, gentle grade, very little grain and a soft vignette.
```

## Abstract Loop Background

**Use it for:** A moving background behind titles, text, a talking head or a screen recording; intros, outros and waiting screens.

**Needs from the user:** The colour, and how busy or calm it should be.

**Tools:** Blender with Cycles. Higgsfield is optional for the reference frame.

**Length:** 6 seconds (180 frames), made to loop without a visible join.

**Pitfalls planned for:**

- A visible jump where the loop restarts. Every moving thing must return exactly to where it began.
- Too busy or too bright to put text over. Low contrast, with a calm centre.
- Banding (visible steps) in dark, smooth gradients.
- Rendering the join frame twice, which makes a tiny stutter each loop.

**The prompt** (new, not yet render-tested):

```text
Make a 6-second moving background that loops perfectly: slow folds of dark, glossy material, like heavy silk or liquid glass, with soft light sliding over them. I will put text over it, so it must stay calm and never compete.

The surface: broad, smooth, overlapping folds filling the whole frame, in a deep navy that is almost black in the hollows, with long soft highlights along the crests in a slightly lighter blue and one faint accent of violet. No sharp detail, no small busy patterns, no bright spots. The middle of the frame is the calmest and darkest part; the brighter highlights stay toward the edges.

Fine, barely visible dust floats in front of the surface, at two depths.

Animation:
• The folds move in a slow, continuous rolling motion, like a very gentle swell.
• The highlights slide along the crests as the folds move.
• The dust drifts slowly upward.
• The camera does not move.

The loop is the whole point. Every motion in the shot must complete a whole number of cycles in exactly 180 frames, so that the frame after the last one would be identical to the first. Do not render that repeated frame. Before the full render, show me the first and last frames next to each other and play the join on the timeline so I can see there is no jump.

Lighting: two large soft sources from opposite sides, low and raking, and nothing from the front. Keep contrast low overall. Add the faintest grain to prevent visible steps in the dark gradients. No vignette, so the edges still work when cropped.
```
````

## G10 — guide/technique-handbook.md

````md
# Craft and techniques

Background knowledge for building shots well: how to write the reference-frame prompt, camera and lighting craft, motion timing, and the Blender techniques the extended library needs. `§ G01` covers the core build and render steps; this file adds to it and does not replace it.

## Contents

- Writing the reference-frame prompt
- Camera and lens
- Lighting
- Motion and timing
- Blender version traps
- Colour management
- Clean renders in less time
- Transparent backgrounds (overlays)
- Seamless loops
- Physics
- Many objects
- Images and video inside a shot
- Photographs with depth
- Maps and terrain
- Data shots
- Vertical video

## Writing the reference-frame prompt

The reference frame is a target for the build, so two things matter: the image model must follow the prompt, and Blender must be able to build what comes back.

**Order.** Work from wide to narrow: the setting and backdrop, then the subject, then the details, then the constraints. State what the image is for at the start ("a single frame from a cinematic 3D animation, 16:9") because that sets the level of polish.

**Be concrete.** Name materials, textures, light direction and colour: "brushed aluminium with fine scratches, soft light from the upper left" works; "premium" and "cinematic" on their own do not. For low-light and atmospheric scenes, describe scale, atmosphere and colour instead of mood words.

**Text.** Put every word that must appear in quotes, and say where it sits and what kind of type it is. Ask for no other text. Dense or small text needs the higher quality setting. Read every word in the result; image models misspell.

**Reference images.** When passing more than one, number them and give each a job: "Image 1: layout to follow. Image 2: colour and lighting only." Say how they combine.

**Constraints.** Say what must not appear: real logos, brand names, watermarks, extra labels.

**Changes.** To revise, feed the last result back in and ask for one change at a time, in the form "change only X; keep everything else the same". Restate anything critical if it starts to drift.

**Keep it buildable.** A frame that shows realistic crowds, flowing hair, splashing liquid or a detailed creature promises something the build may not deliver in the render budget. If the approved frame contains something like that, say so before building and agree how it will be handled (a supplied model, a simpler treatment, or leaving it out).

**Images made to be used inside the shot** (labels, covers, photos, screens) are different from the reference frame: ask for them flat-on, evenly lit, with no perspective and no cast shadows, and filling the frame, so they work as textures. For a cut-out, set the transparent background option on the tool; asking in words alone can produce a drawn checkerboard instead of real transparency.

## Camera and lens

Focal length changes how a subject feels, not only how big it is.

| Lens | Look | Use it for |
|---|---|---|
| 18 to 28 mm (wide) | Deep space, strong perspective, near things loom | Landscapes, cities, large sets, a sense of scale |
| 35 to 50 mm (normal) | Close to how the eye sees | Rooms, desks, people in a space |
| 85 to 135 mm (long) | Flattened perspective, soft backgrounds, true proportions | Products, objects, faces, charts, anything whose shape must not distort |
| 200 mm and up, from far away | Almost no perspective | Miniature and isometric looks, while keeping shallow focus |

- Wide lenses close to a subject bulge it. Products and charts want a long lens.
- Camera height carries meaning: low looks up and makes a subject imposing; high looks down and makes it small or observed; eye level is neutral.
- Compose with the text in mind. Leave clear, quiet space where labels and titles will go, and put the subject off-centre when a title shares the frame.
- One move per shot, with a reason: push in to say "this matters", orbit to show form, travel sideways for a journey or a sequence, rise to reveal scale. Combining a push with a slight drift is fine; three moves at once is restless.
- Ease every camera move in and out. A move that starts and stops at full speed looks mechanical.
- Foreground objects passing close to the lens are the cheapest way to get depth.

## Lighting

- Start with a key light that has a clear direction, add a rim or backlight to separate the subject from the background, then just enough fill that shadows hold detail. Add practical lights (lamps, screens, bulbs) that appear in frame and justify the light.
- Size of the source sets the mood: large and soft for products, faces and calm; small and hard for drama, texture and long shadows.
- Raking light (low, from the side) is what reveals texture on paper, stone, fabric and terrain. Front light flattens it.
- Glossy and metal objects show what surrounds them. Light them by placing large soft shapes where the surface will reflect them, not by pointing lamps at them.
- Warm against cool gives depth with no extra geometry: a warm key with cool shadows, or the reverse.
- Dark is not the same as unlit. In a dark shot, the subject's edges and its key features still read clearly.

## Motion and timing

At 30 frames a second:

| Move | Frames | Notes |
|---|---|---|
| Pop-in or pop-out of a small element | 8 to 12 | Exits a little quicker than entrances |
| Overshoot | Past the target by 5 to 10 percent | Then settle in 4 to 6 frames |
| Stagger between items in a group | 3 to 6 | Cap the whole group at about a second |
| Flicker-on | 3 or 4 on/off steps over 6 to 10 frames | Then hold |
| A line drawing on | 15 to 30 | Longer for long routes |
| Hold for readable text | About 1 second for a short label, longer for a sentence | Text should be readable twice over |

- Nothing starts or stops instantly unless it is meant to snap. Ease in and out.
- A small counter-move before a big one (anticipation) and a little carry-on after it (follow-through) make motion feel physical.
- People can follow about four moving things at once. Past that, motion becomes texture. Decide what the eye should follow at each moment and keep the rest still or slow.
- Give every shot a moment of stillness at the end. The edit needs somewhere to cut.

## Blender version traps

Code written from memory often targets an older Blender. As of late 2026 the current release is 5.3, with 5.2 as the long-term support version, and several things changed on the way there. Check `bpy.app.version` and look calls up when unsure.

- **Animation curves.** From 5.0, an action no longer has `fcurves` directly; curves live in a channelbag for the action's slot. Setting keyframes with `keyframe_insert` works everywhere. To reach the curves (to change interpolation, for example):

```python
def fcurves_of(obj):
    ad = obj.animation_data
    if not ad or not ad.action:
        return []
    if hasattr(ad.action, "fcurves"):                 # Blender 4.x
        return list(ad.action.fcurves)
    from bpy_extras import anim_utils                 # Blender 5.x
    bag = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
    return list(bag.fcurves) if bag else []
```

- **Compositor.** From 5.0 the compositor tree is no longer `scene.node_tree`; it is a node group assigned to `scene.compositing_node_group`, and the output node changed with it. Look up the current setup before adding bloom or a grade.
- **Material sockets.** The Principled shader's inputs were renamed in 4.0 (for example "Emission" became "Emission Color", "Transmission" became "Transmission Weight"). Read the socket names from the node instead of assuming them.
- **Colour.** AgX replaced Filmic as the default view transform in 4.0.

When a call fails with an attribute error, it is usually one of these. Look it up; do not guess a second spelling.

## Colour management

- AgX is the right view transform for photoreal scenes: it handles very bright light gracefully and gives a filmed look. Pick one of its contrast looks if the frame feels flat.
- AgX also shifts colours, and desaturates very bright ones. When an exact colour matters (a brand colour, a logo, interface elements that must match a reference), use the Standard view transform, or check the rendered colour against the target value and adjust.
- Images that carry data instead of colour (bump, roughness, height maps) must be set to non-colour, or they will be read wrongly.

## Clean renders in less time

- Use adaptive sampling with a noise threshold and let the denoiser finish the job. A threshold around 0.01 is clean; 0.03 to 0.05 with denoising is a sensible place to start when the budget is tight.
- Give the denoiser the albedo and normal passes; it keeps far more detail than with colour alone.
- If denoised frames shimmer or crawl from frame to frame, the samples are too low for animation. Raise them a step.
- Cap light bounces at what the scene needs. Dark, moody scenes rarely need many diffuse bounces; glass needs enough transmission and transparent bounces to see through every layer.
- Clamp indirect light to remove stray bright pixels.
- Turn on persistent data for animations where the scene does not change much between frames, so Blender does not rebuild everything each frame.
- Volumes are the most expensive thing in most of these shots. Keep haze thin and confined to where the camera sees it.

## Transparent backgrounds (overlays)

For anything meant to sit over other footage:

- Turn on transparent film in the render settings, and save frames as PNG with the colour mode set to RGBA.
- A normal H.264 MP4 cannot hold transparency. Deliver the PNG sequence, and if a single file is wanted, encode one that can, for example ProRes 4444:

```
ffmpeg -framerate 30 -i frames/frame_%04d.png -c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le overlay.mov
```

- Leave out everything that belongs to a scene: backdrop, floor, haze, vignette, grain.
- Glow added in the compositor often stops dead at the edge of the object's transparency. Build soft glow as real geometry or check that it carries into the transparent area.
- Always test one frame over a bright image and over a dark one. Dark fringes show on bright footage, light fringes on dark.

## Seamless loops

A loop works when frame N+1 would be identical to frame 1.

- Every animated value completes a whole number of cycles in exactly N frames: whole turns for rotations, sine waves whose period divides N.
- Use linear interpolation for anything cycling. Eased keyframes slow down at the join and give the loop away.
- To loop a moving texture, move its coordinates around a circle so they return to the start, instead of sliding them in a straight line.
- Render frames 1 to N only. Rendering frame N+1 as well doubles the join frame and causes a stutter.
- Check by rendering frame 1 and frame N+1 as stills and comparing them; they should match.

## Physics

Simulations (falling, colliding, cloth, particles) are the least predictable part of a build.

- Apply scale to every object before simulating; unapplied scale is the usual cause of objects that jitter or fly apart.
- Things that should stay still until hit need to start deactivated.
- Bake the simulation to its cache, then save the file. Bake before rendering: an unbaked simulation can come out differently each time, and a separate background render will not match what was approved, or will not move at all.
- If the timing is wrong for the clip, change the setup (count, spacing, mass, start time), clear the bake, and bake again. Do not try to retime a bake by hand.
- Raise simulation steps if fast objects pass through each other.
- When a simulation will not behave after two attempts, fake it with keyframes. A staggered, eased, hand-keyed fall often looks better than a bad simulation and always renders the same.

## Many objects

Crowds, cities, crystals, notes in a stack, nodes in a network.

- Make one object and instance it; do not make thousands of separate copies. Instances share their mesh, so memory and render time stay low.
- Vary instances by rotation, scale and a random value fed into the material, so they do not look cloned.
- Use a low-detail version for anything small in frame.
- Light many small things (windows, screens, nodes) with emissive materials or textures, not with one lamp each. Thousands of lamps make noise and long renders.
- When a count matters ("exactly 100, exactly 10 lit"), count in code and print the result before rendering.

## Images and video inside a shot

- Put the user's image on a plane or screen as an emissive texture when it should glow (a screen, a light box), or as an ordinary surface when it should take the scene's light (a print, a poster).
- Never stretch artwork to fit. Fit by cropping, and keep the aspect ratio.
- For video on a screen, use a movie texture with auto-refresh on, and set its frame range and offset so it starts where the shot starts. Check the first rendered frames to confirm it is playing.
- Blender plays a clip one clip-frame per scene-frame. A 24 or 25 fps clip in a 30 fps scene runs fast. Convert the clip to 30 fps first if speed matters.
- Balance a screen's brightness against the room: bright enough to be the key light, not so bright the picture clips to white.

**Numbers that count up.** Text contents cannot be keyframed, and a script that updates text every frame will not run in a separate background render unless it is saved in the file and allowed to auto-run, which is off by default for safety. The dependable way: make one text object per displayed value (ten to fifteen steps is enough to read as counting), and keyframe which one is visible. The last one shows the exact final figure.

## Photographs with depth

- Cut the photo into layers by distance, each on its own plane with transparency.
- Fill in what the front layers were hiding. An image edit with "remove the subject and fill in the background; change nothing else" does this well. Without it, edges smear the moment the camera moves.
- Place layers at different distances and scale each so that, from the starting camera position, the stack looks exactly like the original photo.
- Keep the move small: a slow push and a slight sideways drift. The effect breaks long before it stops looking good.
- People stay flat. Depth-mapping a face distorts it.

## Maps and terrain

- Real geography comes from a real source: a map image or elevation data the user supplies. Never draw a real coastline, border or mountain from memory, and do not trust a generated map to be accurate.
- A route is a curve lying on the map surface, drawn on by animating how much of it is revealed. Keep its width constant in screen terms; a route that fattens as the camera nears looks wrong.
- Move the camera along a path with eased speed, and keep the route's leading end a little ahead of frame centre.
- Place labels after the camera move is set, then check for overlaps with the route and with each other at several frames.
- Terrain needs detail at more than one scale (large forms, medium ridges, fine surface) and materials that change with height and slope.
- Distance haze is what makes terrain read as large. Without it, mountains look like a tabletop model.

## Data shots

- Geometry is calculated from the numbers, in code, with the baseline at zero. After building, print each value next to its measured height or length and confirm the ratios.
- Use a long lens and a camera close to square-on, so perspective does not exaggerate one value.
- One accent colour for the single thing the shot is about.
- Reveal in the order the viewer should read. Slow down or pause at the moment that matters.
- Label directly on or beside the data. Avoid legends the eye has to travel to.
- Every number shown is the user's number, unrounded unless they rounded it.

## Vertical video

For 9:16, set the resolution to 2160x3840 and recompose the shot for a tall frame; do not crop a horizontal one. Stack elements vertically, keep text in the middle band of the frame (platform interfaces cover the top and bottom), and bring the subject closer, since the frame is narrow.
````

## G11 — guide/triage-guide.md

```md
# Rescue guide

What to do when a shot is not in the library, when a test frame does not look good, and when it still does not after fixing. Thousands of people will ask for shots nobody planned for; this file is the plan for those.

## Contents

- A shot that is not in the library
- Reading a test frame: fix in this order
- Symptoms and fixes: the picture
- Symptoms and fixes: the motion
- Symptoms and fixes: the render
- Problems with what the user supplied
- When two rounds of fixes have not worked
- Telling the user the truth

## A shot that is not in the library

Every shot in the library is one of a small number of structures. Find the structure, borrow the nearest recipe for layout and pitfalls, and write the brief as usual.

| Structure | What defines it | Borrow from |
|---|---|---|
| Hero object with callouts | One object, dark setting, labels on leader lines | Station Nine, Shark X-Ray, Exploded View, Product Turntable |
| Surface seen from above | Things laid on a table, map or light box | Case File, Light Table, Map Route Trace, War Room Table |
| Character with graphics | A figure plus panels, text or a card | Detective HUD, Astronaut Game Over, Puppet Master |
| Large set, small subjects | Scale, many repeated things, travelling camera | Maze Searchers, City at Night, Terrain Flyover, Crowd Statistic |
| Card or screen | A flat designed thing presented as an object | UI widgets, Astronaut Card, Phone Screen Mockup, Retro TV |
| Data made physical | Numbers as bars, lines, stacks, people | Bar Chart Rise, Line Graph Draw, Money Stacks |
| Type as the subject | Words or a logo are the shot | Kinetic Quote, Logo Reveal, Shattered Glass |
| Abstract or atmospheric | No subject; mood, texture, motion | Neural Network, Abstract Loop Background |

Then answer seven questions before writing the brief. If the user's prompt does not answer one, choose and say what was chosen.

1. What is the single idea the viewer should get in the first second?
2. What is the subject, and is there a model for it?
3. What is the hero moment: the one frame that would work as a still?
4. Where is it: what is behind and around the subject so it is not floating on black?
5. Where does the light come from, and what colour is the shot?
6. What is the one camera move, and why?
7. What text appears, word for word, and when?

A shot that needs something the method avoids (a realistic human performance, a large fluid or fire simulation, a long take with many events) should be reshaped before building: suggest the nearest version that will look good, and say why.

## Reading a test frame: fix in this order

When a still looks wrong, the cause is usually earlier in this list than it seems. Fix one thing, render again, and compare. Changing five things at once hides which one mattered.

1. **Composition.** Is the subject the right size and in the right place? Is there a clear place for the eye to land? Does the text have room?
2. **Light.** Is there one clear direction? Is the subject separated from the background? Can its form be read?
3. **Materials.** Do surfaces have texture and variation? Does anything look like plain plastic?
4. **Atmosphere.** Is there air in the scene: haze, dust, depth falloff, a background that is not black?
5. **Finish.** Bloom, grade, grain, vignette. These polish a good frame; they cannot rescue a bad one.

## Symptoms and fixes: the picture

| It looks like | Likely cause | Fix |
|---|---|---|
| A video game or a 3D demo | Razor-sharp edges, even lighting, clean surfaces, black background | Round edges slightly; one strong key with shadow; add wear, dust and smudges; add a lit backdrop and haze |
| Flat, no depth | Front lighting, everything in focus, no foreground | Move the key to the side or behind; add a rim; shallow focus; put something close to the lens |
| Plastic | One flat colour and one roughness value per object | Break up colour and roughness with texture; add bump; add edge wear |
| Too dark to read | Key too weak, or no fill at all | Raise exposure first, then add a small soft fill; keep the subject's edges lit |
| Grey and washed out | Too much haze, or bloom over the whole frame | Thin the haze; restrict bloom to bright elements; add contrast in the grade |
| A miniature when it should be huge | No distance haze, lens too long, focus too shallow | Add haze with distance; use a wider lens; deepen focus; add small details for scale |
| Huge when it should be a miniature | The reverse | Long lens from far away, narrow band of focus |
| Floating objects | No contact shadow or reflection | Make sure objects touch the ground; add a soft shadow or a reflective floor |
| Cheap glow | A uniform halo around objects | Thin bright edge plus haze falloff; limit bloom |
| Busy, nowhere to look | Too many elements at equal brightness | Dim everything except the subject; remove elements; simplify the background |
| Unreadable text | Too small, too thin, low contrast, blurred by focus, or glowing | Enlarge; use a heavier weight; put a darker area behind it; keep it in the focus band; reduce bloom on text |
| Text misspelled or garbled | It came from a generated image used as a texture | Rebuild the text as real text objects |
| Wrong colours for a brand | The filmic colour transform shifted them | Use the Standard view transform for that shot, or correct the material until the render matches |
| Black patches inside glass | Rays ran out of bounces | Raise transmission and transparent bounces |
| Something behind glass is dark | Glass is blocking the light | Let shadow rays pass through the glass (see the playbook) |
| Not like the reference frame | The build drifted | Put the two side by side and list differences in order: layout, light, colour, detail. Fix in that order |

## Symptoms and fixes: the motion

| It looks like | Likely cause | Fix |
|---|---|---|
| Robotic movement | Linear keyframes; everything starts and stops together | Ease in and out; stagger; add a small overshoot or settle |
| Too fast to follow | Too many events for the length | Cut events or lengthen the shot; give each beat its own half second |
| Nothing happens | Only the camera moves, and slowly | Add one clear change in the scene: a light coming on, a part moving, a line drawing |
| Strobing or stutter | Fast motion with no motion blur; or a doubled frame at a loop join | Turn on motion blur; slow the move; fix the loop range |
| Camera feels seasick | Several moves at once, or a move with no ease | One move; ease it; shorten the distance |
| Elements pop in harshly | No transition | A short fade, scale or draw-on of 8 to 12 frames |
| Shimmering between frames | Too few samples for the denoiser to be stable | Raise samples one step |
| Fine detail crawls or flickers | Very thin lines or tight patterns | Thicken lines slightly; soften the pattern; add a little motion blur |
| Label slides off or gets covered mid-move | Only checked at one frame | Run the in-frame check at start, middle and end; adjust the label or the move |

## Symptoms and fixes: the render

| Problem | Likely cause | Fix |
|---|---|---|
| Estimate is over three hours | Volumes, too many samples, too many bounces, too many lights | Thin or shrink volumes; lower samples and rely on the denoiser; cut bounces; replace many lamps with emissive textures. Lower resolution last, and only with the user's agreement |
| Out of memory or a crash | Huge textures, very dense models, or too many separate objects | Reduce texture sizes; decimate distant models; instance repeated objects; render on CPU if the graphics card is the limit |
| The background render looks different from the test frame | Unsaved changes, an unbaked simulation, a script that only ran in the open session, or textures with broken paths | Save before launching; bake simulations; avoid per-frame scripts; pack or relink textures |
| Pink surfaces | Missing texture files | Relink, or replace with a fitting plain material |
| Black frames | No camera set, everything hidden from render, or lights hidden | Check the scene camera and what is enabled for rendering |
| The background is black in an overlay | Saved in a format without transparency | Transparent film on; PNG with RGBA |
| A simulation explodes or stalls | Unapplied scale, overlapping starting positions, or spacing | Apply scale; separate objects; adjust spacing; re-bake |
| Video on a screen is frozen | Auto-refresh off, or the frame offset is wrong | Turn on auto-refresh; set the start frame and offset; check early frames |
| A Blender call fails with an attribute error | The code targets an older version | See "Blender version traps" in `§ G10` and look the call up |
| The render stopped partway | Computer slept, or Blender was closed | Keep the computer awake; restart from the first missing frame, since finished frames are kept |

## Problems with what the user supplied

- **A model with no textures.** Look for a texture folder or archive beside it. If there is none, say so, and either apply fitting materials or agree a treatment that does not need them (a statue, a silhouette, clay).
- **A model that is extremely dense.** Make a reduced copy for the shot. Keep the original untouched.
- **A model at the wrong scale or facing the wrong way.** Fix it once at import and apply the change, before lighting or animating.
- **One solid mesh when parts are needed.** It cannot be exploded or opened. Say so and ask for a version with parts, or change the shot.
- **A low-resolution image that must fill a 4K frame.** Keep it smaller in frame, behind glass, in soft focus, or presented as a physical print with a border. Do not blow it up and hope.
- **A reference that contains a real logo, real person or real document.** Take the style and layout; replace the specifics with original ones.
- **A request to show a real event, place or statistic without a source.** Ask for the source. Do not fill gaps with invention.
- **No model for a hero character or animal.** Do not model it. Ask for one, or reshape the shot around something that can be built well.

## When two rounds of fixes have not worked

Stop adding. Simplify until it is good, in this order:

1. **Remove elements.** A strong shot of three things beats a weak shot of ten.
2. **Shrink the camera move.** A small move hides weak areas and shows less of the set.
3. **Go darker and shallower.** Let the background fall into shadow and soft focus, and keep light on the one thing that works.
4. **Change the treatment of the weak part.** A silhouette, a faceted statue, frosted glass or an out-of-focus shape instead of a detailed thing that is not convincing.
5. **Shorten the shot.** Three good seconds are more useful in an edit than six uneven ones.
6. **Swap the structure.** If the idea is not working as this kind of shot, propose the nearest structure from the table above that will.

Each step is a change to what was approved, so tell the user what is being simplified and why before doing it.

## Telling the user the truth

When a shot is limited by something outside the build, say which thing, plainly, and offer the choice:

- **The asset.** "The character model is the weak point. With a better model this shot works as planned; without one, I suggest a silhouette."
- **The hardware.** "At full quality this would take about nine hours on this computer. I can get it under three by thinning the haze and lowering samples, and it will look slightly softer."
- **The scope.** "This is three shots' worth of events in four seconds. I suggest splitting it, or keeping only the reveal."
- **The reference.** "The approved frame shows flowing water. I can do a still surface with ripples well; real flowing water would take much longer and may not match."

Never deliver a full render of a frame that was not good as a still. A weak test frame becomes a weak clip, only slower.
```

## W01 — guide/workflow-infographics-show.md

```md
# The Infographics Show 1-Prompt Automation

Origin: @finnardley (114,923 views on X)

---

i just killed the infographics show with 1 claude opus prompt

they have 15M subs, a full team of writers, animators and voice actors behind every video

mine cost $0 and 20 minutes to make

im giving out the prompt for free, enjoy

<inputs>
Ask me for my topic (a what-if, a "why does X happen", a true story, or how something works), or pitch 3 with one shocking true angle each. Ask which image model I have (GPT Image 2, or another that takes reference images at 4K) and which voice service (ElevenLabs, or Kokoro for free). Then write a 55-65 s script and a shot plan, and show me both before you spend anything.
</inputs>

<direction>
A 1920x1080 flat vector explainer in the style of the big infographic animation channels. Every scene is a full illustrated place (a lab, a street, a classroom, a stage) with characters acting the line out.
Flat colour shapes, no outlines, one slightly darker flat shade for form, a muted palette (dusty blue-grey, slate teal, warm beige, navy, soft purple), salmon-pink skin, big heads, dot eyes.
A new scene every 2-4 s and a hard cut on every sentence that changes the idea. A white splat wipe (0.2 s in, 0.2 s out) between big sections. The camera always drifts 2-4% or pans.
Text lives only on things in the world: signs on posts, hanging boards, chalkboards, building panels and screens.
- It is typed in Montserrat 800 at 26-34 letters a second. Each letter arrives 1.45x big and 0.7 em to the right, then settles in 0.18 s.
- Ink is #2b2d42 on white boards.
- A red X (#d62828, 30 px round strokes, two strokes of 0.11 s each) goes over every wrong idea.
- Every date gets a white 330x120 card top left with an orange #f4a261 calendar.
- Headlines are white 92-96 px caps on a flat colour (#e2552f with drifting lighter puffs, or #5b3fa6 with slowly turning #6a4cb6 gears).
Banned: outlines, motion-design UI floating over the art (code editors, glass cards, checklists), emoji, burned-in subtitles, any channel's logo, a still frame longer than 1 s, and a character who doesn't move.
</direction>

<structure>
Length: the voice decides, 55-65 s at about 190 words per minute.
0 s a second-person hook that flips what the viewer assumes, acted out literally, then a red X on the denial line → 3-8 s the stakes in one shocking true line, with icons popping in one per word → 8-11 s the subject revealed under a spotlight, its name typed on a sign → 11-18 s the origin: the real place with its name --- TRUNCATED --- 6,488 chars
```

## W02 — guide/workflow-kurzgesagt.md

```md
# Kurzgesagt Full-Code Animation Workflow

Origin: @finnardley (268,484 views on X)

---

i just re created kurzgesagt's entire channel in 10 minutes with claude opus

they have 0 competition because every video takes a full team of animators and 1200+ hours to make

i turned it into a claude prompt that im giving out for free

open claude code, paste the prompt, pick an idea, and your video is fully automated

thank me later ↓

<inputs>
Ask me for: one topic as a "what if" question (default: "What if the Sun vanished?"), the length (default 30 seconds), and whether I have an ElevenLabs key (if not, use a free local voice).
</inputs>

<direction>
A Kurzgesagt-style animated explainer at 1920x1080, 30fps, drawn entirely in code: one 2D canvas plus one WebGL canvas for planets.
Space: a vertical gradient #081d2c to #102348, five huge parallax nebula blobs (teal rgb 24,150,160 at 20%, blue 40,95,195 at 16%, coral 220,95,110 at 10%, indigo 60,70,175 at 15%), three star layers at parallax depths .12/.35/.6 that twinkle, 40% of the near stars drawn as 4-point sparkles.
The Sun: radius 300px, half off the left edge. A radial gradient #fff7dc to #ffc857 to #ff8f4a with an offset highlight, additive halo rings at 1.23/1.48/1.76/2.1x the radius, 18 faint rotating ray wedges, 28 drifting glowing granules on its surface.
Earth: an orthographic sphere in a fragment shader, 4x supersampled, from a 2048x1024 map painted from longitude/latitude polygons: land #5fc47a, forest #48ad6b, desert #f5c75f, rainforest #3a9d62, ice #f1f8ff, ocean gradient #4dc7eb to #1a66b8, white capsule clouds. Tilt .26 rad, spin .55 degrees per second. Day/night uses smoothstep(-.12, .24, N·L) with the light direction recomputed from Sun to Earth every frame. Navy night side with ~380 warm city lights, a coral band on the terminator, a cyan rim, ocean specular, an atmosphere halo that is stronger on the lit side.
A small astronaut mascot (~180px) built from rounded rectangles: suit #f3f7fb, orange #ff8f4a boots, a visor gradient #1f5a73 to #0a1c2c with glowing cyan eyes that look at whatever matters, a blinking antenna light, an idle bob, squash and stretch on every pose.
Type: Fredoka 600/700 only. Captions in caps with 3-6px letter spacing in teal #8fd8e6, gold #ffd98a or white, sitting in rounded pills of rgb(6,20,40) at 62%. Every line of text rises 1.3x its own height through a clip on an ease-out-quint.
Finish: a vignette to rgba(4,4,20,.45) and a 6% film grain re-randomized 24 times per second.
Banned: outlines, flares or l --- TRUNCATED --- 6,549 chars
```

## W03 — guide/workflow-map-explainers.md

```md
# Viral Map Explainer Automation Workflow

Origin: @finnardley (27,287 views on X)

---

map explainers have been going viral for 4 years straight

they still had 0 competition because they needed an animator team and a lot of costs

i made this video with claude opus in full code with 1 prompt im giving for free

$0 spent on editor
$0 spent on ai videos

steal my prompt ↓

<inputs>
Ask me for: my map story in one line (a place, border, island, route or line on the map with one surprising fact) and the length (30-45 s). If I have no idea, pitch me 3 with a hook line each and let me pick. Check every fact on Wikipedia before you write a word.
</inputs>

<direction>
A 1920x1080 30 fps map explainer in the Johnny Harris / RealLifeLore look, made 100% in code as one HTML canvas page. Real satellite imagery for the close-ups, a vintage paper map for everything wider, red marker drawn on top.
Satellite: Sentinel-2 cloudless 2016 tiles from EOX (CC BY 4.0, credit "Imagery: Sentinel-2 cloudless 2016 by EOX, contains modified Copernicus Sentinel data" small in the corner). Cut the land out and lay it over a drawn navy sea (#14304A centre to #0B1E31 edges) with a soft teal shallow-water halo (#2A6274).
Paper map: ocean #A9C2C4, land #ECE2CA, countries in muted pastels (#E6C1A7, #EEDAA4, #D2DEB8), coast dark brown 1.25px over 3 soft water-lining strokes (30, 19, 10px), dashed brown borders, a 10° graticule at 26% opacity, labels in Cormorant Garamond 700 letter-spaced 8-16px.
A paper texture multiplied over everything (85% on paper, 22% on satellite), 7% film grain, warm vignette. Red marker #D9291D, 7-10px, round caps, wobbling and re-drawn at 8 fps so it boils like ink. Handwriting in Permanent Marker.
Callouts are physical paper: cream tags with a colour bar and a strip of tape (Oswald 700 54px title, Special Elite 28px subtitle typed in), torn strips with a yellow highlighter swipe, tear-off calendar pages, a red rubber stamp. A live lat/long readout in Special Elite bottom left on satellite shots.
Banned: AI video or image generation, stock footage, word-by-word captions, hard cuts (one continuous camera only), any frame where nothing moves, icon packs, glossy gradients or glass UI.
</direction>

<structure>
Length: 30-45 s at about 175 wpm, one continuous camera, no hard cuts.
0 s open tight on satellite of the subject with the hook line ("From this ___, you can ___"), a red marker circle draws around it on the key word with a handwritten word beside it → name the places: a paper tag slaps ont --- TRUNCATED --- 7,156 chars
```

## W04 — guide/workflow-minecraft-3d-blender.md

```md
# Minecraft 3D Story Shorts (Claude x Blender)

Origin: @finnardley (33,614 views on X)

---

minecraft story shorts are doing 10M+ views right now on brand new channels

i made this one with claude opus x blender

$0 spent on ai video gens

send this prompt to your claude code to re create this

<inputs>
Ask me for my story in one line: who the mean character is, the danger he's in, and the 2-3 people he wronged. If I have no idea, pitch me 3 and let me pick. Length 25-60 s. Every character, skin and block is mine, drawn in code: never JJ, Mikey, Maizen characters or Mojang textures.
</inputs>

<direction>
A 1080x1920 30 fps Minecraft-style story Short, built entirely in Blender from code, $0, with no game assets and no AI video.
Split screen:
- The top 640 px is the talking avatar of whoever speaks: that character sitting in a dark gaming room with a headset. It sits behind a 14 px border in the speaker's colour, with an 8 px dark divider under it.
- The bottom 1080x1280 is the block animation.
Each character owns one colour (purple 176,90,255 / orange 255,160,40 / pink 255,100,170) for the border, the headset cups, the room LEDs and their key caption words.
The world is 16x16 pixel blocks with hard nearest-neighbour pixels: grass, dirt, stone, logs, leaves, planks, water and ore. The sky runs from 178,214,255 at the horizon to 96,156,245 overhead, with flat white box clouds. Light comes from a warm sun, using the Standard view transform.
Captions show one word at a time in UPPERCASE, Montserrat Black at 96 px: white, with a 12 px black outline and a soft black shadow 4 px right and 7 px down. Key words (help, the wronged thing, bye, like, subscribe) are in the speaker's colour. The caption sits just under the divider.
Pure dialogue, no narrator. Flashbacks are sepia with a FLASHBACK tag.
Banned: JJ/Mikey/Maizen look-alikes, Mojang skins or textures, smooth interpolation, motion blur, depth of field, the Filmic or AgX look, any shot over 2.5 s, and any frame where nothing moves.
</direction>

<structure>
Length: 25-60 s, about 13 lines per 25 s. Cut every 0.7-2.3 s (median 1.3 s), about 18 shots per 25 s, at least 3 different places.
0 s: the mean character is already in danger (hanging off a cliff, trapped, sinking) and screams for help, wide then close → helper 1 walks in, low angle looking up at them, and their line hints at what he did → FLASHBACK in a new place, 2-3 shots: he does the mean thing, laughs, and it lands with a big physical payoff (something blows apart, smashes or splats); it  --- TRUNCATED --- 12,718 chars
```

## W05 — guide/workflow-ricks-clips-prompt.md

```md
# Ricks Clips 2.5D/3D Master Story Prompt

Origin: @finnardley (51,186 views on X)

---

time to drop a fucking BOMB for free

i just recreated ricks clips with claude opus for $0

ive spent almost a week trying to get here and im giving the prompt away for free

his last 20 shorts average 8M views each

so how does it work? a mix of threejs 3d worlds + 2d characters, all coded and automatable by claude

my prompt includes all of it including script training, paste it into your claude and it builds the whole thing

(theres an improved version im posting tomorrow as well btw)

thank me later ↓

<inputs>
Ask me for my story, or pitch 3.
- A good one is true and little known. Someone does something that looks ridiculous, someone laughs at them, and the reveal flips who was smart: a trick, a scheme, a bluff, a loophole, revenge.
- Give each pitch with its first line, the mocker, the twist, and a title that hides the ending.
Ask which voice I want:
- Free, the default: Kokoro, run locally on the CPU.
- Optional upgrade: ElevenLabs eleven_v4 with a stock library voice. It costs about 1,150-1,500 credits (roughly $0.22-0.28) per Short.
Ask what GPU I have. Any GPU works, and a gaming GPU renders a minute of video in about 4 minutes.
Tell me everything else is free: Three.js, Playwright with a headless browser, FFmpeg, faster-whisper, Pixabay music and Mixkit sound effects. No image, video or 3D model generator is used anywhere.
Then write the script and the beat list with seconds, and show me both before you build anything.
</inputs>

<direction>
A 1080x1920, 30 fps, 55-75 s vertical Short in the style of the biggest narrated "true story with a twist" Shorts: flat 2D cartoon people acting inside lit, dressed 3D toon sets, one storyteller voice, captions of 1-2 words, and one camera that keeps travelling.

Sets (Three.js 0.170):
- Build one connected world per story from boxes, cylinders, lathes, extrusions and instanced clumps, never a downloaded model. Every place in the story lives in it, joined so the camera can travel between them.
- Materials: MeshToonMaterial on a soft 4-step ramp (168, 206, 236, 255 out of 255), so shadows never go black.
- Ink outlines in #2a2230: a back-faced shell 3.5 cm bigger than each box, or back faces pushed out along the normals for round shapes.
- Draw surfaces on canvas and use them as textures: planks, stone courses, brick, rivets, signs, gravel, rock strata.
- Dress every corner with props. Scatter about 2,000 small clumps of dry grass or small stones --- TRUNCATED --- 21,387 chars
```

## W06 — guide/workflow-roblox-1shot.md

```md
# 1-Shot Roblox Story Video Workflow ($0)

Origin: @finnardley (25,264 views on X)

---

just 1 shot this roblox video with 1 claude prompt

this has 0 ai video generations btw and cost me $0

roblox story channels are going insanely viral on YT rn, the biggest one has 400m+ views

enjoy the free prompt:

<inputs>
Ask me for: my story idea in one line ("in this town, [one strange rule]") and the length (30-60 s). If I have no idea, pitch me 3 rules and let me pick. Every story is mine, never a copy of an existing video.
</inputs>

<direction>
A 1080x1920 30 fps Short that looks like a Roblox story animation, built entirely in Blender from code, with no Roblox assets. The characters are R6 block characters with flat cartoon face decals that you draw. Sets are plain parts built for whatever world the story needs (a suburb, a school, a castle, a sky), in saturated flat colours like a screen recording. Use two-tone noisy grass (#3D8C21 to #4FA32B) and a sky gradient from #B8D9FF at the horizon to #3378F7 overhead. Light it with a warm sun of strength 3.5 at 42°, using the Standard view transform.
Captions show one word at a time in Title Case, in Montserrat ExtraBold at 104px: white, with a 13px black outline and a black shadow 4px right and 7px down at 60% opacity. Key nouns are red #EC1C24. Captions are centred, with their middle at 64% of the screen height.
A kid narrates in first person, fast, and says sound words out loud ("Pop!", "Swoosh!", "Clang!").
Banned: Roblox logos, catalog faces or assets, motion blur, depth of field, the Filmic or AgX look, full stops in captions, any shot longer than 2.5 s, and any frame where nothing moves.
</direction>

<structure>
Length: 30-60 s at about 210 wpm. Cut every 0.6-2.5 s (median 1.2 s), about 27 shots per 30 s.
0 s the rule in one line ("In this town, if you ___, you ___") over a wide of someone already paying for it, then a close of the cause and a close of the victim → 2-3 quick examples of how the town lives with the rule, 1-2 shots each → "Me? I'm the ___": the narrator is introduced in a close and snaps into a pose on his word → the incident: he breaks or tests the rule in 3 fast shots, and the consequence lands on its word with a white puff and a pop → it escalates in 3 cuts 1-2 s apart, each bigger than the last → at about 60-70% of the way through, a new place or a crowd reveal with one slow slide along it → the music cuts for 1-2 s and one sound lands on its word → the twist: a new character or fact arrives through a puff → the payo --- TRUNCATED --- 7,449 chars
```

## W07 — guide/workflow-roblox-2d-what-if.md

```md
# 2D Roblox 'What If' Animation Workflow

Origin: @finnardley (87,399 views on X)

---

ACTUAL GENIUS... i turned "what if" into 2d roblox style

500K views and monetized on my first video

i built the whole thing in full code with claude opus for $0, the version on the left is mine

im giving out the prompt for free, this format has 0 competiton as well, start this ASAP

thank me later ↓

<inputs>
Ask me for my story idea: a "What if" that crosses a kid's real-life pain (screen time, Mom, chores, school, the dentist, a little brother) with one Roblox rule. Or pitch 3 different ones. Ask which voice tool I have: free first (Kokoro or Piper, run locally), or ElevenLabs (about $0.15 a Short). Ask if I have an image or video model, and tell me this method needs neither, because every frame is drawn in code. Then write the script and a shot list with seconds, and show me both before anything costs money.
</inputs>

<direction>
A 1080x1920, 60 fps, 40-45 s vertical Short in the style of the big 2D "What if" kid Roblox story channels: flat 2D cartoon cut-outs animated like motion graphics, drawn entirely on an HTML canvas in code. Not 3D, not AI images.
Characters: one blocky game-avatar rig shared by the whole cast.
- At scale 1: square head 216x200 px with 56 px round corners, body 152x154, arms 62x132 with 56x46 hands, legs 72x142, shoes 84x42. Draw them at scale 1.0-2.4.
- Every shape has an 8 px #2a1b3d outline and one darker flat shade on one side.
- One look each. The kid hero ("you"): backwards blue cap #2e88ee, orange hair #f27b2c, yellow shirt #ffc934 with a pixel heart, blue pants #3f66cf. Mom: red-brown ponytail, round glasses, gold hoops, teal cardigan #2bb3a3, purple pants #6b3fa0. One or two side characters (a dentist, a teacher, a little brother).
- Faces carry the comedy. Eyes: normal, happy arcs, huge, star, spiral, closed, narrow. Brows: up, worry, angry, flat. Mouths: smile, grin, o, scream, wavy, flat, smirk, tongue, chew, wide. Plus blush, sweat drops and sunglasses that drop in. Blink for 0.1 s about every 1.6 s.
Sets: bright flat places (bedroom, classroom, dentist, a boss office, a game world with floating blocks over a checkered baseplate) in saturated colours with thick outlines, nothing photographic.
Motion: something moves on every line, and the picture changes every 1-3 s.
- Things arrive with a squash (0.72, 1.12, 0.95, 1 over 0.3 s), an overshoot ease or a white poof cloud, never a plain fade.
- The camera pushes in 5-15% per shot and shakes (decaying over --- TRUNCATED --- 11,083 chars
```

## W08 — guide/workflow-roblox-3d-blender.md

```md
# Roblox 3D Blender Stories (Claude Code x Blender)

Origin: @finnardley (192,624 views on X)

---

claude code is animating roblox stories now

i made this video in 20 minutes for 0 cost

idk shit about blender nor roblox
and i havent opened capcut in 3 months

im giving the prompt away for free
steal it 👇

<inputs>
Ask me for: my story in one line ("in this town, [a rule everyone obeys]", plus the real reason the rule exists, which is the twist) and the length (40-50 s). If I have no idea, pitch me 3 rules with their twists and let me pick. Every story is mine, never a copy of an existing video.
</inputs>

<direction>
A 1080x1920 30 fps Short that looks like a Roblox horror story, built entirely in Blender from code with no Roblox assets. The characters are R6 block characters with flat cartoon face decals that you draw. The world is a town at night made of plain parts in saturated flat colours like a screen recording:
- the sky is a gradient from #212B54 at the horizon to #060917 overhead, with tiny stars
- a cold moon (#9EB8FF, strength 0.55)
- grass in two noisy tones (#336B24 to #42802B)
- the road is asphalt #212126 to #2E2E33 with a #FAC726 centre line
- warm practical lights do all the real lighting: streetlamps, lit windows (#FCC773), porch lights and a flashlight
The threat is one thing that is far too tall (about twice the kids' height) and thin, matte black #0D0D0F, with long arms and three long fingers. It has a white glowing face: hollow tilted eyes with no pupils, and a grin far too wide with gaps between the teeth.
Captions show one word at a time in Title Case, in Montserrat ExtraBold at 104px: white, with a 13px black outline and a black shadow 4px right and 7px down at 60% opacity. Key nouns are red #EC1C24. Captions are centred, with their middle at 64% of the screen height.
A deep, firm adult narrator tells it in third person, fast and serious.
Banned: Roblox logos, catalog faces or assets, AI video, motion blur, depth of field, the Filmic or AgX look, full stops in captions, the narrator saying sound words ("clunk", "bang", "creak"), pitching the narrator's voice, glitch, footstep or heartbeat SFX loops, any shot longer than 2.5 s, and any frame where nothing moves.
</direction>

<structure>
Length: 40-50 s at about 210 wpm, about 36 shots, cut every 0.5-2.5 s (median 1.25 s).
0 s the rule in one line over a wide of the town already obeying it → the cost on screen: someone gets caught, vanishes, and only an object is left behind, still moving (a cap rocking o --- TRUNCATED --- 10,298 chars
```

## W09 — guide/workflow-stickman.md

```md
# Stickman Code Animation Skill Workflow

Origin: @finnardley (69,884 views on X)

---

i just made this stickman animation in full code with claude opus 5.5

took me 20 mins and spent $0 on videos or images

promised you guys id give a free claude skill to re create any code format so here it is

hand this prompt to your claude code and thank me later ↓

<inputs>
Ask me for: my video idea (one line is fine), the setting, the length (60-90 s) and the narrator (an ElevenLabs voice, or "free" for a local text-to-speech). Everything is built in code: no AI images, no AI video. Make it MY story, not a copy of an example.
</inputs>

<format>
The style is a second-person survival thriller with stickmen, built as a series:
- "Imagine you…" hook with a time stamp in the first 3 s
- a HUD with the DAY number and a clock that moves forward through the episode
- 3-4 RULES, each one paid off on screen
- a threat that escalates and is mostly shown, not told
- a twist that makes one rule impossible
- a two-choice ending ("DO YOU OPEN IT?" style, a green and a red option, "COMMENT BELOW") and "FOLLOW FOR DAY 2"
Around 20-30 voice lines, 60-90 s, a new shot every 1.5-3 s.
</format>

<story>
Write a beat sheet and the script first and show me both before building anything.
- One line = one visual. Rules are short commands.
- Open a new question every ~10 s and only answer it with a bigger one.
- Put the viewer in POV for the scary parts: what you see through a door, a window, a phone, a peephole.
- The ending is a choice where both options look bad.
- Write numbers twice: the caption form ("11:58 PM") and the spoken form ("eleven fifty-eight P M") for the text-to-speech.
- Rotate settings between episodes (apartment, subway, school at night, hospital, cabin, plane, office, motel) and fit the threat to the setting.
</story>

<look>
Pick a palette per story, but keep the language:
- real 3D low-poly sets with real lights and shadows; the mood comes from light (one warm practical, one cold fill, one strong accent such as a door gap, a screen or a siren)
- the stickman is flat and 2D-looking: a light body with a thick dark outline, round strokes, dot eyes, no mouth; give the main character one mark (a scar, a cap, a colour) so doubles and callbacks read
- the overlay: a monospace HUD top-left, chunky captions (1-3 words, key words in an accent colour), a tilted rule sticker with a big condensed title, phone screens drawn in 2D
- banned: AI frames, glossy 3D characters, emojis, music --- TRUNCATED --- 6,904 chars
```

## S — ricks-clips-studio/SKILL.md

```md
# Animated Shorts Kit

A starter kit from a real 2-video project (a 1930s shopping-cart story and a parking-meter story).
It gets you to roughly 80% of a finished short on day one; your own taste and the last round of fixes do the rest.

## What is inside
| Folder | What | Read it when |
|---|---|---|
| `§ F01` | The 4-step method + versions, render, checks | Always first |
| `§ F02` | Hook, story arc, details, ending, captions, sound | Writing the script |
| `§ F03` | Measured camera rules (push-ins, travel instead of cutting, framing) | Planning shots |
| `§ F04` | Character shapes, proportions, line weight | Building/editing characters |
| `§ F05` | Ready prompts for the agent team, the director and the judge | Improving a version |
| `§ F06` | Logic + framing checklists and hard gates | Before every render |
| `§ F07` | Simple light rules | Lighting a scene |
| `§ F08` | Premium light: the measure → compare → prompt method, the two light tiers (Lite / Full) and every prompt we used | Making it look premium (always, after v1) |
| `library/characters/` | 20 characters (JSON + description) | Casting |
| `library/environments/` | Grocery store, workshop, downtown street, cars, props, base palette | Building the set |
| `code/` | A working mini studio (tested): characters/rig, sets, camera, checkers, premium render with two light tiers (Lite / Full), `§ K05` | Building the video — read `§ C` |

## How to work with the user
1. Ask what the story is (or help pick one). Fact-check it, and check nobody has already made the same short.
2. Write the script with `§ F02` (45–65 s, one-sentence hook, no year/"once upon a time" opening).
3. Plan shots with `§ F03`. Reuse what the kit already has as much as possible: cast from the 20 characters in `library/characters`, build sets from `library/environments` and the code kits (grocery store, 1930s downtown street, cars, parking meters, props). Only build something new when the story really goes somewhere the kit doesn't cover — and build it in the same style.
4. Build with `code/` (see `§ C`): copy `src/videos/01_example`, edit timeline/stage/takes/set. Missing pieces: write them in the same style (flat toon materials, dark ink outlines, white ball heads).
5. Run the checks in `§ F06` with code, not by eye. Ask the user where to render: on their own computer (recommended — much faster: `§ K05`) or in your cloud sandbox (slow; previews and stills only). Ask which light: Lite, Full, or both to compare (`§ F08`).
6. Watch the WHOLE preview (contact sheets every ~0.5 s), fix, and keep every version (v1, v2, v3…) in an archive.
7. The user is the final judge: an agent checks everything word for word; cartoon magic (a chair becoming a cart) is fine.

## Light
Version 2 of this kit includes the premium light from our second video: two tiers, **Lite** (premium light + colour) and **Full** (Lite + sun-following face shading + brush line weight). Recommend trying both on the first preview. After v1, use the method in `§ F08`: measure against the reference, fix the biggest difference, measure again.
```

## F01 — ricks-clips-studio/references/01_WORKFLOW.md

```md
# Workflow — the 4 steps

## Step 1 · Give Claude eyes (references)
Claude has no taste of its own — its taste is the reference you give it.
- Collect 5–10 of the most viewed shorts in the style you want (your own downloads).
- Ask Claude to MEASURE them with its own tools, not to describe them: every frame (contact sheets), cuts vs camera moves, camera motion per second, colour/brightness, caption size and position, loudness (LUFS), words per second, where the hook ends.
- Numbers can be wrong too: a cut detector counts fast camera moves as cuts. Check a few by eye before you trust a number.
- Turn the measurements into written rules (see 02/03/04). Every second of a great short has a rule behind it.

## Step 2 · A team of agents, one job each
- One agent per problem: characters, world, light & colour, logic (who walks through what), camera/director.
- Each agent: own files only (no two agents editing the same file); the main session merges.
- Cost: an agent round can use 100–180k tokens. Simple jobs → a lighter model (e.g. Sonnet); hard, precise jobs → the strongest model (e.g. Opus).

## Step 3 · Hire a director
- Before any camera work, a director agent writes the shot list: who stands where, where the camera goes, which word the camera pushes in on, where the camera TRAVELS instead of cutting.
- Then measure the result (e.g. camera shake: px moved between frames) and compare versions with numbers.
- Check with code: logic + framing checkers on every frame (§ F06). No render until they pass.

## Step 4 · You are the judge
- Run a judge agent each round (score characters, world, light, camera, logic, overall /10 vs the reference) — but decide yourself. Reject "logic" complaints that are just cartoon magic; fix only what a viewer would really notice.
- Claude must watch the WHOLE video (contact sheets of every ~0.5 s) before saying "done" — a few stills hide problems (props sinking into the floor, camera inside faces).

## Time savers
- Render on your own computer: a double-click render script (§ K05 / .bat) is ~30 s for a preview vs ~1.5 h for 15 s on a cloud machine.
- Never delete a version: v1, v2, v3… each archived; one day the new version is worse and you go back in one click.
- Put every improvement INTO the shared engine (characters, sets, camera, checkers) — not into one video's copy — so the next video starts better.
```

## F02 — ricks-clips-studio/references/02_STORY_FORMULA.md

```md
# Story formula for 45–65 s animated story shorts

(From measuring several top story-short channels: 16–35 M views per short. Rules, not copies.)

## Hook (first 1.7–5 s)
- ONE sentence, no intro, no year, no "once upon a time".
- Built on a contradiction. Three types:
  - Strange action by "He/She": *"He paid strangers to push empty carts around his store."*
  - Paradox fact: *"X is illegal here, yet there is one on every street."*
  - Conditional promise: *"If you do X, you might Y."*
- Strange-action + underdog hooks performed best.

## Story arc
1. Someone does something that looks stupid.
2. People laugh at him — short quoted lines ("You're ruining my store!").
3. It gets worse.
4. He was right all along — the turn ("You see, …").
5. The people who laughed pay for it (karma) or are left speechless.

## Details
- Small exact numbers, not statistics: "every 12 feet", "three years", "until six o'clock".
- Grow things in threes: "One dropped. Then another. Then all eight."
- Show the result FIRST, then the reason, in 1–3 sentences with an everyday analogy.

## Ending
- Last line = twist, punchline or callback. End 0.1–0.5 s after the last word. No goodbye, no "subscribe".

## Pace & length
- 145–250 words, 3.3–3.8 words/s, very few pauses (longest ≈ 0.4 s).
- 3rd person for historical tales; 2nd person ("Imagine you…") for explainers.

## Captions
- 1–3 words at a time, word-synced, bold white with dark outline, centred at ~70 % of frame height, ~3 % of frame height.
- Extra text lives INSIDE the world: newspaper headline, a sign on a door, a label on a jar.

## Picture
- 3D toon world + flat 2D characters; simple characters, detailed hero object.
- Something moves in ~90 % of frames; scene change every 1–3.5 s (cuts or travelling camera).

## Sound
- −14 LUFS master. One narrator. A music/ambience bed that never stops, 10–15 dB under the voice; SFX tucked under the voice.
```

## F03 — ricks-clips-studio/references/03_CAMERA_GRAMMAR.md

```md
# Ricks Clips camera grammar: measured

Study only. The frames in this folder are contact sheets made for analysis. None of them go into the project.
(1080x1920, 30 fps). Deep study of **01 (Ancient Jar, 64.9 s), 02 (Perfect Railroads, 65.2 s), 04 (Storm Oil, 64.6 s)**.
For 03, 05 and 06 there are only automatic counts (see the end).

## 1. Method (why the old numbers were wrong)
The old detector (median shot 0.85-3.6 s) treated every big frame-to-frame difference as a cut. In these shorts that difference
is almost always one of two other things:
* **fast camera moves**: push-ins, whip pull-backs and arcs reach 250-1000 % of the frame width per second at their peak.
  SSIM stays below 0.5 for **5-25 frames in a row** (video 01 alone has 266 such frames).
* **3-6 frame cross-dissolves**: each one makes 2-3 frames of medium difference.

New pipeline (scripts in `tools/`):
1. `analyze.py`: per-frame HSV histogram correlation, SSIM, MAD, and global motion. The global motion is LK features plus a
   RANSAC similarity transform, giving pan x/y, zoom scale and roll.
2. `cuts.py` and `mcres.py`: a **hard cut** is a single-frame spike. It needs a MAD spike more than 2x the median of the 3 frames
   on each side, AND low SSIM or low histogram correlation, AND a dense-flow motion-compensated residual that the flow cannot
   explain. A fast move has a sustained plateau of difference, not a single-frame spike.
3. `dissolve.py`: a **dissolve** is a frame that is a linear blend `a*F(f-3) + (1-a)*F(f+3)`, with 0.2 < a < 0.8. The two ends
   must differ strongly, and the blend residual must be less than half the difference to either end.
4. `gaphist.py`: a palette jump between f-5 and f+5. This catches transitions the other detectors miss.
5. **Every candidate checked by eye** on strips around it (`verify_*.jpg`, plus the 1-fps timelines `timeline_NN.jpg`).
   Lightning flashes, explosions, character pops and objects entering the frame were rejected.
6. `motion.py`: camera motion statistics come only from frames that are not near an edit. Speed is measured as global image
   motion: |translation| + |zoom| x half-height, in % of frame width per second, smoothed with a 5-frame median.
   Thresholds: moving > 10 %/s, any drift > 2 %/s, fast/whip > 60 %/s. Each move is classified by its dominant integrated
   component: zoom-in = push-in, zoom-out = pull-back, x = pan/truck/arc, y = tilt/crane.

## 2. Results

| | 01 Jar | 02 Railroads | 04 Storm oil | mean |
|---|---|---|---|---|
| duration | 64.9 s | 65.2 s | 64.6 s | |
| **true hard cuts** | **1** (3.07 s) | **1** (10.6 s) | **1** (26.67 s) | **1** |
| hidden cuts (whip / foreground wipe) | 0 | 2 (3.7 s: locomotive passes the lens; 9.0 s: whip-tilt sky to desert) | 0 | 0.7 |
| short cross-dissolves (3-6 fr) | 17 | 11 | 11 | 13 |
| **all edits / shots** | 18 / 19 | 14 / 15 | 12 / 13 | 14.7 / 15.7 |
| **average shot length** | **3.4 s** | **4.3 s** | **5.0 s** | **4.2 s** |
| camera moving > 10 %/s | 74 % | 83 % | 73 % | **77 %** |
| any drift > 2 %/s | 96 % | 96 % | 99.8 % | 97 % |
| fast > 60 %/s (whips, fast push) | 19 % | 49 %* | 28 % | 32 % |
| distinct moves (> 10 %/s, >= 0.2 s) | 32 | 25 | 29 | 29 (one every 2.2 s) |
| push-in | 15 | 15 | 16 | **53 %** |
| pull-back | 10 | 5 | 4 | **22 %** |
| tilt / crane | 6 | 1 | 4 | 13 % |
| pan / truck / arc (lateral) | 1 | 4 | 5 | 12 % |
| median move length | 1.1 s | 1.3 s | 1.5 s | 1.3 s |
| median hold between moves | 0.37 s | 0.43 s | 0.45 s | 0.4 s |
| move speed (median of per-move mean / peak) | 38 / 80 %/s | 93 / 246 %/s* | 45 / 89 %/s | |
| velocity peak position in the move | 40 % | 41 % | 43 % | **~40 %** |
| ease-in / ease-out (speed in the first / last 20 % vs the peak) | 0.51 / 0.39 | 0.38 / 0.24 | 0.59 / 0.52 | soft start, longer settle |

\* Railroads has many shots looking along moving trains, so world motion inflates the numbers.

**The user's observation is right.** There is about one hard cut per video. The other edits are almost all 0.1-0.2 s
cross-dissolves, placed at **location or time changes** (next day, inside the jar, back at the palace, "Meanwhile").
Between two edits, one camera runs for **3.4-5 s** and is almost never still: it moves 77 % of the time. It travels from
subject to subject with a push-in, a pull-back, a tilt or an arc, about every 2 s. Pure holds last about 0.4 s, and even
then the camera keeps creeping in.

### Notes on the moves
* **Push-in is the default move** (53 %). Moves land ON the narration word, so the subject is reached on its noun or verb.
  Examples: "ball in its mouth" lands on the dragon head, "purple" lands on the face, "the emperor" lands on the throne.
* **Pull-back as a reveal** (22 %). It is often fast, like a whip, and swings onto the next subject:
  01 at 1.7-2.7 s, from the dragon head to the whole throne room. 01 at 21.0-21.3 s, from the cup to the emperor holding it.
* **Subject-to-subject travel** is a push or pull combined with an arc or pan. It is never a cut. In 02 at 15.5-17.2 s the
  camera is on the boss CU, pulls back to show the worker, arcs round the boss and pushes in as he turns purple.
* **Follow the action**: tilt down with the poured oil to the splash, then pan or pull back to the next ship (04 at 0-3 s).
* **Ease**: the move ramps up in about 0.3 s, peaks at about 40 % of its length, then settles more slowly. There are no linear
  moves and no hard stops. Fast moves carry real motion blur.
* **Hidden-cut tricks** appear only when they are needed: a whip-tilt through the sky, or a locomotive passing the lens.
* **Hard cuts** are rare: 3.07 s in 01 (the setup's last word, cutting to the emperor's reaction), 10.6 s in 02 (into the
  station banner, end of a dolly), 26.67 s in 04 (the captain's close-up to the stormy sea, a mood switch).

## 3. Example sequences (contact sheets next to this file)
1. **01, 0.0-3.1 s** (`ex1_v01_0.0-3.1.jpg`). Emperor MS for 0.7 s, then a fast push-in and pan onto the golden dragon head on
   "ball in" (0.7-1.0 s, peak about 840 %/s). Slow creep on the head through "a dragon's mouth". Then a whip pull-back with tilt
   up (2.0-2.5 s, blurred) lands on the wide throne room on "told the emperor". **Hard cut** at 3.07 to the emperor's MS reaction.
   One camera visits three subjects in 3 s.
2. **02, 14.4-18.2 s** (`ex2_v02_14.4-18.0.jpg`). Low-angle CU of the boss looking down at the gap ("a finger wide gap").
   On "every" (15.5 s) a quick pull-back reveals the small worker at the left edge. The camera keeps pulling back and arcs right
   (15.7-16.6 s) so the worker leaves the frame and the canyon wall comes in. Push-in to MCU on "face" (16.9-17.3 s), then hold
   with a creep while the face turns purple. No cut.
3. **04, 0.0-5.1 s** (`ex3_v04_0.0-6.0.jpg`). Chef pours oil. Tilt down following the oil stream along the hull (0.7-1.4 s)
   to the splash. Pan and pull-back to the pirate ship on the horizon (2.2-2.6 s). Long fast **push-in** to the ship's
   figurehead and crew (2.9-3.8 s, ease-out). Then a hold with creep: "he could hear the pirates laughing". One take of more
   than 5 s with 4 moves.
4. **01, 8.0-13.0 s and 20.2-22.6 s** (`ex4_v01_8.0-13.5.jpg`). Row 1: a 5 s slow creep-in on the jar of eight dragons that
   speeds up into a push and crane down to the frog's open mouth on "open mouth" (11.8-13.0 s). Row 3: a dissolve
   (frog to wine cup, 20.4 s), a push-out from the ripple, then a fast pull-back and tilt up that reveals the emperor holding the
   cup (21.0-21.3 s). This is a reveal by camera move, not a cut.

## 4. Automatic-only counts (not checked by eye)
* 03 Japan job (60.6 s): about 18 dissolve candidates, 0-2 hard-cut spikes. ASL about 3.2 s; this is the most
  dissolve-driven of the six.
* 05 Brain idea zone (39.1 s): about 4 dissolves, 0 hard cuts. ASL about 7.8 s, the longest takes.
* 06 Gambling window (45.1 s): about 11 dissolves, 1-2 hard-cut spikes. ASL about 3.8 s.

## 5. Rules for our camera (applied in `src/meter/§ K08`, TAKES)
* Aim for an average shot of about 4 s. Edit only at a location or time change or a punchline. Use a whip only to hide an
  unavoidable staging change.
* Inside a take, travel between people on the word: push-in on the speaker, pull-back plus arc or pan to the next.
  Move length 0.6-1.0 s, ease with the velocity peak at about 40 %.
* Never hold still: creep or drift the camera all the time, at roughly 10-40 % of the frame per second.
* Edits in the reference are 3-6 frame dissolves. We still use hard cuts and whip-cuts (see the remaining issues).

## 6. Applied to the parking-meter short (v4 takes)
* Before (v3): 42 setups, **41 hard cuts**, ASL **1.53 s**.
* After (v4): 19 takes and 42 subject keys: **18 hard cuts**, plus 1 whip-pan that hides a staging change (busy to begging),
  plus 1 ordinary whip-pan inside a beat. ASL is **3.39 s** counting hard cuts only, or **3.22 s** counting the hidden
  whip too. That is in the reference range (3.4-5.0 s) but below the 4.2 s mean.
* Camera moving more than 10 %/s: **about 50 %** of the time (reference 77 %). Drifting more than 2 %/s: 93 % (reference 97 %).
* Staging nudges needed for the takes, with logic still at 0 errors:
  - The hated / un-American / tax crowd now persists across the three beats. The man stands at (-1.0, 7.4) and the woman at
    (3.3, 7.45) from the start, there is one placard set, and the parked cars are the same in all three.
  - In the play beat, the young woman stays at the meter.
  - The parked beat keeps the meter flags of hour 3 and hour 4.
* Contact sheet: `/home/claude/proj/review_camera/takes_v4_sheet.jpg`. Label = take:key; `~move` = mid-move; `beat-edge` =
  the frames on either side of a staging-beat change inside a take, which must look identical (they do).
* Checkers: logic 0. The framing checker reports 356 issues against 372 before. The categories are the same as before
  (begging walk-in crop, gesture hands, background-walker FGBLOCK, EDGE); during moves only the camera-position checks run.
* Remaining issues:
  - No dissolves yet. The reference's 3-6 frame cross-dissolves would need a two-scene render.
  - Moving 50 % vs the reference's 77 %.
  - Cuts that remain because the staging differs:
    - hook / war: the crowd pops in;
    - creative / cards: the chairs and the people's positions change;
    - allday / shoppers: traffic and the shopper's car;
    - strange / hour: the flags and cars change.

    Each needs staging continuity work before it can merge, which would bring the ASL to about 4 s.
  - The ticket-to-preacher pan passes behind a meter. The meter is a short soft green foreground wipe at 59.6 s.
```

## F04 — ricks-clips-studio/references/04_SHAPE_GUIDE.md

```md
# SHAPE GUIDE - cut-out characters + toon set (reference: Ricks Clips shorts)

Scope: silhouettes, angles, proportions, line weight. NOT colour/light, NOT detail level.
Rule zero (user): keep things simple and stylised. Change the *shape* of a part, never add parts. Box-like cars without doors stay.

Reference studied: videos 02 (railroad), 04 (storm oil), 06 (pachinko window); 12 frames, crops in `compare_sheet.jpg` (top band).
Numbers below are measured on 1080x1920 frames scaled to 540x960, relative to head width (HW).

## 1. What the reference actually does (measured)
| feature | Ricks Clips | ours before | gap |
|---|---|---|---|
| head | near-round to egg, h:w 1.0-1.15, widest just BELOW centre (cheeks/jaw), often sheared/tilted 3-8 deg | ellipse, h:w 0.92 (wider than tall), perfectly symmetric | read as "circles" |
| head : body | body width 0.75-0.9 HW, body height 1.3-1.9 head heights, no neck, head overlaps body | 0.73 HW, 1.35 | ok |
| torso | long capsule/bean, firm shoulders, belly side rounder than back, slight lean | symmetric barrel | asymmetry missing |
| outline | 2.5-3.2 % HW, dark warm brown, a little heavier on the lower/shadow edge, round ends | 2.3 % HW, uniform | slightly thin, mechanical |
| brows | heavy wedges: 6-7 % HW at the inner end, tapering to a point; angle carries the mood | uniform 3 % HW strokes | biggest "designed" cue |
| eyes | black ovals / lidded half-ovals, spacing ~0.3 HW | same | ok |
| mouth | small (10-15 % HW), often off-level / off-centre | centred, uniform line | small fix |
| hair | helmet/bowl shapes with a sharp part notch, asymmetric side patches, pointed locks | rounded symmetric scallops | needs points + asymmetry |
| hats | oversized, tilted 5-15 deg, brims with pointed upturned tips, crowns tapered/pinched | level, elliptical brims, domed crowns | needs tilt + points |
| limbs | thin dark sticks ~5 % HW, slight taper, knees can bend sharply | uniform sticks | taper |
| hands / feet | ball hands ~12 % HW; feet tiny hooks / wedges | balls / ellipse shoes | wedge shoes |
| props | chunky simplified solids; posts taper, bases flare; ink outlines on everything; objects "lean" forward | straight cylinders, level car | taper/flare/rake |

## 2. Rules (character)
1. **Head = egg with a jaw, never a circle.** Superellipse exponent 2.0-2.8 (2 = round, 2.8 = square jaw); jaw widening -0.13..+0.21 (negative = egg narrowing to the chin); h:w 0.97-1.08; shear 0-0.05 (sign varies per character). Side view: chin pushed 7 % rx forward, skull 3 % back.
2. **Every character gets a shape signature** (table `SHAPES` in § K10): dumpling (goldman), egg (woman, youngwoman), square jaw (man, cop, rancher, shopper2), pear (grandma), long bean (magee, preacher, youngman), round (kid, shopper). Two neighbours in a shot should not share the same head family.
3. **Torso = one sack per outfit family**: suit = trapezoid, firm shoulders (corner r = 0.2 body h), squared hem corners (r 0.07); dress = A-line, narrow rounded shoulders, sharp flared hem (r 0.03) with a 16 mm bow; overalls = broad barrel, widest at 45 %; vest = long capsule; kid = round pod. Front view: per-character lean 1-2 cm at the shoulders. Side view: belly +10 %, back -7 %.
4. **Outline**: 13.5 mm (~2.8 % HW) on head/body/hats; limbs 10.5 mm. Brush weight: ink shape offset (5, 7) mm down/back under the fill -> lower/back edge ~2x the top edge. Never thinner than 0.8x, never a uniform "vector" line on big shapes.
5. **Tapers**: brows, smiles/frowns, closed/happy eyes, hair strands are brush strokes thick in the middle or inner end, pointed at the ends. Brow inner end 24 mm (28 mm angry), mid 18, tip 3. Limbs taper to the extremity: thigh 32->28, shin 28->23, upper arm 27->23, forearm 23->19 mm; widths equal at joints.
6. **Points and notches over scallops**: hair parts are sharp V notches placed off-centre (x = -0.3 rx), fringes end in pointed locks, sideburns and napes are pointed, bob ends flick outward to a point.
7. **Hats sit askew** (front tilt per character, 0 to +-0.22 rad; side view brim snapped 0.07 rad down at the front). Brims are lenses with pointed tips lifted 1-3 cm; crowns taper inward (fedora: pinched with a centre dent; boater: trapezoid); caps puff forward over a pointed peak.
8. **Asymmetry budget**: at most 3 asymmetric cues per character (e.g. head shear + hat tilt + side part). Cops/preachers stay more upright (stiff = symmetric is characterisation too).
9. **Shoes**: wedge - square heel, tapered toe tipping up (side); small trapezoid widening to the toe (front).
10. Faces: features stay small and high-contrast; no nose (reference has none); mouth may sit 2-4 mm off-level.

## 3. Rules (props / set) - shape only, same part count
1. Posts never straight: cylinder top/bottom radius 0.55-0.6; add a flared foot (radius 2x post, top/bottom 0.4-0.45) only where a base already exists or replaces a straight base.
2. Containers read as objects with attitude: hydrant barrel tapers up, bins flare out (bucket), mailbox stays boxy.
3. Vehicles lean forward: raked windshield (~35 deg from vertical), roof crowned toward the back, hood dipping 4-6 cm to the grille, rounded tail. Still one extruded silhouette, no doors.
4. Corners: big set boxes keep hard edges (the toon ink pass outlines them); small hero props get bevel/round >= 6 % of their size.
5. Do NOT add trim, panels, bolts or extra meshes to make something "designed" - change the silhouette instead.

## 4. Where it lives (src/meter_shape)
* `§ K10`: `SHAPES` table, `brush()`, `inkUnder()`, `poly()`, `headPts()`, `sackPts()` + `sackFor()`, `LIMB_W`, prim types `t`/`p`, `limbTex` (kinds `shin`, `fore`), `footTex`, `hairFront2` (part/slick/kid + bob/wave), `hairSideBack` (pointed nape, forelock), `headTex`, `bodyTex`, `hatTex`, `browsTex`, `mouthTex` (line/smile/frown/smirk), `eyesTex` (happy/closed).
* `§ K12`: shin uses `limbTex('shin')`, forearm `limbTex('fore')` (one line).
* `§ K21`: car silhouette points `P`, meter post (`taper`, `flare` geometries).
* `§ K22`: `TAPER`/`FLARE`/`BUCKET` geometries for lamps, hydrants, bins, street-clock post.
* Review tools: `tools/lineup.tsx` (13-character line-up, own registerRoot), `tools/lineup_o§ K12` + `tools/orig/` (frozen originals for before/after).

## 5. Line weight (variable ink) - measured on Ricks Clips frames 02/04/06 (1080 px wide, head width HW ~ 250 px)
Reference findings (hand-inked look; every line varies, nothing is a uniform vector stroke):
| line | min | max | where thick / thin |
|---|---|---|---|
| head / body outline | 2 % HW | 5 % HW (ratio ~2.3-2.6) | thick on the lower and left (shadow) side, under hat brims and hair edges (occlusion), at the belly of curves; thin on the upper-right (light) side and at sharp corners; slow wobble +-10 % |
| hat brim | 1.5 % | 4.5 % | lower edge of the brim heavy, top edge thin; brim tips pointed |
| brows | 0.5 % (tip) | 3 % (inner third) | blunt thick start, taper to a point over the outer 60 % |
| eyelid bars / mouth | 0.4 % (tips) | 2.4 % (belly, ~40 % along) | both ends taper to points, belly slightly toward the start |
| clothing folds, buttons, seams | 0.6 % | 1.2 % | thin, tapered ends, never as heavy as the silhouette |
| limbs | ~ uniform thin sticks | | slight taper only |
Rules implemented (§ K10, `installInk`/`inkRibbon`):
1. Every `g.stroke()` on a part texture is replaced by a filled ribbon built from the recorded path (resampled every 2.2 mm). Strokes used as geometry (open lines > 9.5 mm, dashed, `rawInk` sections such as limb prims) are left alone.
2. Closed outlines: width = lw x 1.08 x f, f = 1 - 0.46 x (n . L) (+0.12 if the normal points down), L = towards-light (0.5, -0.87), clamp >= 0.52, so 0.54 .. 1.58 x lw (ratio ~2.9 max, ~2.3 typical); wobble 9 % (period 0.31 m) + 5 % (0.12 m); corners with >1.2 rad turn slim by 14 %; ribbon centre shifted outward by 0.14 w. Interior closed shapes vary less (strength = (lw-3 mm)/9 mm, min 0.3). Base lw: 13.5 mm silhouettes, thinner for details, so outer lines are automatically the heaviest.
3. Open thin lines (<= 9.5 mm): width = lw x (0.22 + sin(pi u')^0.75), peak at u = 0.4, ends 22 % of lw (pointed).
4. `brush()` (brows, mouths, happy eyes, strands) peaks at 42 % instead of 50 %; brows 29 mm inner / 21 mm mid / 2.5 mm tip.
5. Limbs, hands, shoes: ink layer = shape grown 0.58 x ink on the upper-right plus the same shape shifted (-0.38, +0.6) x ink grown 0.6 x ink -> lower-left edge ~1.1 x ink, upper-right 0.58 x.

## 6. Faces + proportions v2 (judge findings vs Ricks Clips, measured at equal head width) - src/meter_face
| rule | value | where |
|---|---|---|
| head colour | every head `FACE` #fdf9f6 (RC #fcf7f4); cel band only #ebe7ee; face materials take 20 % of the scene tint, `toneMapped: false` -> faces stay white in every light. `Look.skin` is no longer used for heads/hands | charparts `FACE`, `headTex`; rig `tintOf`/`isFace` |
| head shape | white ball, h:w 0.95-1.0 (`SK.RX/RY` 0.258/0.252, SHAPES w 0.98-1.05, h 0.96-1.0, sq 2.0-2.45, jaw -0.06..+0.14) | `SK`, `SHAPES` |
| head : body | body front width x0.84 (`bodyDims`), shoulders `SX` 0.135, hips `HX` 0.06 -> head ~1.15-1.25x body | `bodyDims`, `SK` |
| legs | `SK.T`/`SK.S` 0.18/0.18 (was 0.30/0.29) -> ~0.8 head heights; arms 0.215/0.20 (hands at hip line). `LEG_DROP` = 0.23 m exported for seats/props | `SK`, `LEG_DROP` |
| brows | ALWAYS drawn, blunt slabs 0.029->0.026->0.011 m thick (5-6 % HW), 0.112 m long (~22 % HW), 0.066 m above the face centre (close to the eyes, under hat brims); `flat` is tilted inner-end-down (deadpan attitude) | `browsTex` (key `brows3`), rig face group |
| eyes | default `lid`: tall black oval, flat upper lid bar cutting the top third, tilted down to the nose. Eyes with whites take a pupil step `eyesTex(k, q)` (q -2..2) | `eyesTex` |
| gaze | `PersonP.gaze` = world point or `'cam'`. -> look (pupils/eye block shift 0.024 m), turn 0.55 g (features slide 0.16 m x turn = up to ~15 % HW, compress 22 %), head roll -0.13 g rad (~7 deg). No gaze -> seeded resting 3/4 turn (0.22) + roll (0.05) so faces are never dead-front. Camera only while addressing the viewer (talking, wink, final present) | rig `computePose`; stage per-shot `gaze` + `autoGaze` (nearest partner <= 4 m, else meter <= 2.5 m) |
| mouths | defaults small + asymmetric (50-70 mm = 10-14 % HW, one corner higher): line, smile, smirk, frown, wavy, o; talking visemes A/E/O 0.07 m wide. Teeth grid / big open D only in peak exprs `rage`, `fake`, `shock`, `grin` | `EXPR`, `mouthTex` (key `mouth2`) |
| hair | under a hat the side hair stops high (short pointed sideburn, no low flaps); preacher hair darkened to #2a2024. Back view: dark cap down to ~0.4 ry with a rounded hairline + short nape point, white ears and nape below (no full black mask); bob/wave keep long hair with a pointed hem | `hairFront2`, `hairSideBack`, `headTex` |
| staging | in-car seat y = -0.07 + LEG_DROP (head stays in the window, exit steps down smoothly); sit = hips fixed at 0.5 m (chair) with dangling legs; placards / bulb lowered by LEG_DROP; table carry lift 0.1 | stage `seatOf`, `walk`, rig `SEAT_HIP` |
Review: `src/meter_face/tools/lineup_faces.tsx` (front / side / back / close-ups / expression rows), sheet `review_faces/compare.jpg`.
```

## F05 — ricks-clips-studio/references/05_AGENT_TEAM.md

```md
# Agent team — copy-paste prompts

Run them in parallel. Each agent edits ONLY its own files. Always start with "Answer in English only."

## Research round (read-only)
> Answer in English only. Spawn 4 agents in parallel using a lighter model: one reads § F04, one reads § F03, one reads § F02, one reads § L03. Each returns the 3 most important rules for THIS video, one line each. Then show all 12 rules in one table.

## Fix round (one problem each)
- **Characters agent** — "Compare our characters to the reference frames. Fix proportions, outlines, poses and joints. Edit only code/src/engine/chars/*."
- **World agent** — "Make the set rich and specific (props, signs, textures) so the main object is the most detailed thing. Edit only the kit files."
- **Logic agent** — "List every frame where a person walks through a person/wall/shelf/car, a hand is not on the handle it should hold, or something floats/sinks. Fix staging only (§ K45)."
- **Camera agent / director** — see below.

## Director (strongest model)
> Read the script and § F03. Write a shot list: for every line — who stands where, the camera position and size, which word the camera pushes in on, and where the camera travels from subject to subject instead of cutting. No heads cut off, no subject blocked, no camera inside walls. Then implement it in § K46 and run the framing checker.

## Judge (every round)
> Spawn one judge agent. It reads the reference rules and our shot list / contact sheets and scores our video 1–10 for characters, world, light, camera, logic and overall, with one short reason each. Show it as a table.
Then YOU decide which points to fix. Cartoon magic is allowed.
```

## F06 — ricks-clips-studio/references/06_CHECKS.md

```md
# Checks — run with code, every frame, before every render

Reference implementation: `code/src/engine/check/` (§ K17, § K16, § K18).

## Logic (hard gates)
- Person walking into / through another person, a car, a wall, a shelf, a table.
- Hand inside a shelf; hand not on the cart handle it is pushing; cart through cart.
- People, carts, cars not standing on the floor; baskets sinking into the floor.

## Framing (hard gates)
- Subject's face/head cut by the frame edge.
- Camera inside geometry (walls, cars, carts, under the floor) or < 0.5 m from a head in view.
- Subject hidden for ≥ 5 frames, or a foreground person covering the subject.
## Framing (warnings)
- Subject off-centre, too small/too big, feet cut, no headroom, face under the caption, signs unreadable.

## Rule
No render while a hard gate fails. A waiver only with a written reason you (the human) accepted.
Measured example: version 2 of our first video had 7,906 framing errors on 1,511 frames; version 3 had 0.
```

## F07 — ricks-clips-studio/references/07_BASIC_LIGHT.md

```md
# Basic light rules (the premium light is in § F08 and in the code: Lite / Full)

- One key light (the sun) from the front-side, ~40° up; keep its direction the same in every shot.
- Warm key, cool fill: warm white sun + soft blue sky fill → shadows read slightly blue.
- Medium brightness overall; never crush blacks; faces stay white and readable.
- The main story object gets the most light and the most detail.
- Indoors: same rule, softer key through the windows + a little ambient.
Code: `§ K28` (all light/colour values).
```

## F08 — ricks-clips-studio/references/08_PREMIUM_LIGHT.md

```md
# Premium light — what turned "cheap" into "premium" (Version 6, video 2)

The characters were close to the reference and the story was fine. The thing that was way off was **light**.
Everything here is already built into the code: pick **Lite** or **Full** when you render (`§ K05`).

## The method (every step works the same way)
**A number → a comparison → a prompt.** Never ask Claude "what do you think is missing?" — it has no taste.
1. Take ~20 frames of the reference channel and ~20 frames of yours.
2. Ask Claude to MEASURE both with code (no opinions): brightness, shadow area, colour saturation, contrast, line thickness, character shapes. One table, and name the column with the biggest difference.
3. Fix only that column, render, measure again. Keep every version.

What we found (reference vs ours at the start): brightness 62 vs 78 (/100), shadow area 23 % vs 8 %, saturation ~45 % vs 48 % (close).

## The two light tiers in the code
| Tier | What you get | Use it when |
|---|---|---|
| **Lite** (default) | Premium light + colour only: sun shadows across the whole frame, darker mids + soft highlight roll-off, no milky glow, colours that don't burn in the sun, rich sunsets, soft shadow edges, warm asphalt + paving texture, no purple "AO" on faces | Calm stories, lots of daylight, simpler look |
| **Full** | Lite + ball-shaped face shading that follows the sun every frame (soft chin, hat-brim shadow, warm-grey shade), brush-like line weight (thick bottom-right), wedge eyebrows, solid black glasses | Character-heavy stories, close-ups, when you want the most "premium" feel |
Our advice: render a preview in **both** and pick the one that fits your story. `§ K05` → LIGHT → 3) Both.
Code: Lite = `code/src/engine/look/*` + `code/src/engine/chars/*`; Full swaps in `code/src/engine/chars_full/*` (see `§ K03`).

## The steps (the prompts we used — copy them)
**Light 1 · Let the whole city cast shadows.** In the reference, buildings throw long shadows across the street: the bottom of the frame falls into shade, the middle is lit like a stage, your eye goes to the character. Ours: the whole street flat in the sun. Cause: the sun's shadow box only covered ~11 m around the character (`§ K28 → shadow.extent`).
> Only 8% of my frame is in shadow; the reference is around 23%. Make the sun's shadows cover the whole frame, not just the area around the character. The bottom of the frame should fall into shade, the middle stays lit. Measure again after every change.

**Light 2 · No milky haze, no burnt sun.** A glow (bloom) effect put a white halo on anything slightly bright; sunny areas burnt out (sidewalk almost white, sign text fading). In the reference only real lights glow (a lamp, a window) and brick stays red, wood stays orange.
> There is a milky haze over the whole picture. Let only the brightest highlights glow, nothing else. Sunny areas must keep their colour: brick stays red, wood stays orange, sign text stays readable. Bring the average brightness close to the reference and measure again.

**Light 3 · The faces.** Flat white discs vs faces like a ball: middle white, the edge — especially the chin — falls off softly into shade. Not half light / half dark, just a little depth. A painted-on crescent looks fake when the camera moves.
> The face shadow is painted on: when the camera moves, it stays in the same place. Every frame, work out where the sun is relative to the camera and each character, and put the soft shade on the side away from the sun. Faces should look like a ball: white in the middle, softly darker toward the edge and the chin.

**Two bugs (cost a whole day) — lesson: ask for the CAUSE, not just the fix.**
- Some characters had no face shading at all: characters facing left are a separate mirrored copy, and the shading code didn't recognise that copy (fixed in `chars_full/§ K12`, the `(\|inkM)?` part).
> Some characters get no face shading at all (e.g. the one at 38 s). Don't change any values. Find out WHY the shading never reaches them, show me the exact cause, then fix it.
- Half of some faces turned purple in crowds: not the face shading — the contact-shadow (AO) effect darkened faces of people standing behind each other (fixed: AO skips paper-white faces).
> In the crowd scenes, half of some faces turns dark purple. Check whether this really comes from the face shading or from another effect. If it's the contact-shadow (AO) pass, keep that effect off the white faces.
- Shade colour: purple looked ugly on a warm street → soft warm grey.
> The face shade is purple and it looks ugly in our warm street. Make it a soft warm grey that matches the street light. Warm, not purple. Keep the same softness.

**Light 4 · The sunset.** Ours was washed-out pink and pastel, far brighter than the reference. Three causes: haze too close, sun too pale, sky light turning everything pink. Reference sunsets: deep orange, dark violet, an energetic sky.
> Our sunset scenes look washed-out, pink and pastel, like a milky fog. The reference sunsets are rich: deep orange, dark violet, an energetic sky. Push the haze back, make the sun a deeper orange, stop the sky light turning everything pink. Match the reference brightness and measure again.

**The lines.** Same thickness everywhere looks like computer art. In the reference the outline is thick in one place, thin in another — and the thick part is almost always bottom-right (34 of 38 heads we checked, day, night and indoors).
> Our outlines have the same thickness everywhere, like vector art. Measure the outlines in the reference frames at equal head size: where are they thick, where thin? Then copy it: thick at the bottom-right, thin at the top-left, with a warm brown-black ink.

**Eyebrows + glasses.** Two simple lines → heavy wedges that taper to a sharp point (the angle carries the expression). Grey, faint glasses → bold and black.
> Our eyebrows are two simple lines. In the reference they are heavy wedges that taper to a sharp point, and the angle carries the expression. Make our eyebrows like wedges.

## Checks after every light change
- Compare 20 frames of yours vs the reference again (same table). Day and sunset scenes separately.
- Look at close-ups, crowds (purple halves?), left-facing characters (shading missing?), signs (readable?), sidewalks (white?).
- Before/after: render the same shot twice and compare side by side — same moment on both sides.
```

## L01 — ricks-clips-studio/library/characters/CHARACTERS.md

```md
# Character bank — 20 characters

All share one style: white ball head (#fdf9f6), dot eyes, line mouth, thin dark stick limbs, ball hands, dark warm ink outline (#241726) heavier on the lower edge, body ~1.5–2 heads, costume = identity. Exact colours/shapes live in `§ K10` (LOOKS + SHAPES); the rig (walk, grip a cart, carry a basket, gaze, 16 expressions, mouth shapes) is `§ K12`.

| #   | id           | role                        | age           | costume                                                       | shape                              |
| --- | ------------ | --------------------------- | ------------- | ------------------------------------------------------------- | ---------------------------------- |
| 1   | `goldman`    | Store owner / inventor hero | adult man     | fedora, round glasses, navy suit, apron, red tie              | proud dumpling-shaped ball head    |
| 2   | `woman`      | Shopper                     | adult woman   | teal cloche hat, orange dress with cream dots                 | round egg head, pert hat           |
| 3   | `man`        | Strong worker               | adult man     | grey flat cap, cream shirt, blue overalls, big arms, mustache | square ball head, wide             |
| 4   | `grandma`    | Grandma                     | elderly woman | white bun, glasses, purple dress with lace                    | soft pear, a bit smaller           |
| 5   | `youngman`   | Young man                   | young man     | straw boater, slick hair, mustard vest, navy trousers         | ball head, rakish hat              |
| 6   | `youngwoman` | Young woman                 | young woman   | wavy blond hair, teal dress with light dots                   | round egg                          |
| 7   | `shopper`    | Tired shopper               | adult woman   | orange cloche, blue dress with dots                           | round                              |
| 8   | `shopper2`   | Gentleman shopper           | adult man     | grey fedora, brick-red suit, mustache                         | squarish                           |
| 9   | `kid`        | Kid                         | child         | teal cap, mustard shirt, blue shorts                          | round, big head, small body        |
| 10  | `magee`      | Old inventor                | elderly man   | tan fedora, grey hair, brown suit, glasses, mustache          | ball head, slight forward lean     |
| 11  | `preacher`   | Stern preacher              | adult man     | black fedora, black suit, white collar                        | narrow, stiff                      |
| 12  | `rancher`    | Rancher                     | adult man     | wide tan hat, brown vest, blue trousers, mustache             | wide square jaw                    |
| 13  | `cop`        | Policeman                   | adult man     | navy police cap, navy uniform, gold buttons, mustache         | square jaw, upright                |
| 14  | `nurse`      | Nurse                       | adult woman   | white cloche with teal band, white dress, teal trim           | round egg                          |
| 15  | `teacher`    | Teacher                     | adult woman   | hair bun, glasses, mustard dress                              | soft round                         |
| 16  | `banker`     | Banker                      | adult man     | black fedora, grey suit, red tie, mustache                    | squarish, leans back               |
| 17  | `oldman`     | Old man                     | elderly man   | brown flat cap, white hair, glasses, brown vest               | soft, leans forward, a bit smaller |
| 18  | `paperboy`   | Paperboy                    | child         | red cap, cream shirt, grey shorts                             | round, big head                    |
| 19  | `mechanic`   | Mechanic                    | adult man     | blue cap, blue overalls over cream shirt, big arms            | wide square jaw                    |
| 20  | `baker`      | Baker                       | adult woman   | wavy hair, pink dress with dots, apron                        | round                              |

## Make your own
Copy any entry in LOOKS/SHAPES and change: hat (fedora/cloche/cap/boater), hairStyle (part/bob/bun/slick/kid/wave), outfit (suit/vest/overalls/dress/kid), main/second/accent colours, glasses, mustache, apron, dots, scale (kids ~0.65), wide (big men ~1.1–1.2). Add the new id to the `Who` type.

Expressions (`Expr` in § K10): neutral, happy, fake, sad, smirk, worried, surprised, closed, wink, angry, smug, tired, proud, rage, grin, shock — plus talking mouth shapes.
```

## L02 — ricks-clips-studio/library/characters/characters.json

```text
[
  {
    "id": "goldman",
    "role": "Store owner / inventor hero",
    "age": "adult man",
    "costume": "fedora, round glasses, navy suit, apron, red tie",
    "shape": "proud dumpling-shaped ball head",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['goldman'], SHAPES['goldman']"
  },
  {
    "id": "woman",
    "role": "Shopper",
    "age": "adult woman",
    "costume": "teal cloche hat, orange dress with cream dots",
    "shape": "round egg head, pert hat",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['woman'], SHAPES['woman']"
  },
  {
    "id": "man",
    "role": "Strong worker",
    "age": "adult man",
    "costume": "grey flat cap, cream shirt, blue overalls, big arms, mustache",
    "shape": "square ball head, wide",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['man'], SHAPES['man']"
  },
  {
    "id": "grandma",
    "role": "Grandma",
    "age": "elderly woman",
    "costume": "white bun, glasses, purple dress with lace",
    "shape": "soft pear, a bit smaller",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['grandma'], SHAPES['grandma']"
  },
  {
    "id": "youngman",
    "role": "Young man",
    "age": "young man",
    "costume": "straw boater, slick hair, mustard vest, navy trousers",
    "shape": "ball head, rakish hat",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['youngman'], SHAPES['youngman']"
  },
  {
    "id": "youngwoman",
    "role": "Young woman",
    "age": "young woman",
    "costume": "wavy blond hair, teal dress with light dots",
    "shape": "round egg",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['youngwoman'], SHAPES['youngwoman']"
  },
  {
    "id": "shopper",
    "role": "Tired shopper",
    "age": "adult woman",
    "costume": "orange cloche, blue dress with dots",
    "shape": "round",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['shopper'], SHAPES['shopper']"
  },
  {
    "id": "shopper2",
    "role": "Gentleman shopper",
    "age": "adult man",
    "costume": "grey fedora, brick-red suit, mustache",
    "shape": "squarish",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['shopper2'], SHAPES['shopper2']"
  },
  {
    "id": "kid",
    "role": "Kid",
    "age": "child",
    "costume": "teal cap, mustard shirt, blue shorts",
    "shape": "round, big head, small body",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['kid'], SHAPES['kid']"
  },
  {
    "id": "magee",
    "role": "Old inventor",
    "age": "elderly man",
    "costume": "tan fedora, grey hair, brown suit, glasses, mustache",
    "shape": "ball head, slight forward lean",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['magee'], SHAPES['magee']"
  },
  {
    "id": "preacher",
    "role": "Stern preacher",
    "age": "adult man",
    "costume": "black fedora, black suit, white collar",
    "shape": "narrow, stiff",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['preacher'], SHAPES['preacher']"
  },
  {
    "id": "rancher",
    "role": "Rancher",
    "age": "adult man",
    "costume": "wide tan hat, brown vest, blue trousers, mustache",
    "shape": "wide square jaw",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['rancher'], SHAPES['rancher']"
  },
  {
    "id": "cop",
    "role": "Policeman",
    "age": "adult man",
    "costume": "navy police cap, navy uniform, gold buttons, mustache",
    "shape": "square jaw, upright",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['cop'], SHAPES['cop']"
  },
  {
    "id": "nurse",
    "role": "Nurse",
    "age": "adult woman",
    "costume": "white cloche with teal band, white dress, teal trim",
    "shape": "round egg",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['nurse'], SHAPES['nurse']"
  },
  {
    "id": "teacher",
    "role": "Teacher",
    "age": "adult woman",
    "costume": "hair bun, glasses, mustard dress",
    "shape": "soft round",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['teacher'], SHAPES['teacher']"
  },
  {
    "id": "banker",
    "role": "Banker",
    "age": "adult man",
    "costume": "black fedora, grey suit, red tie, mustache",
    "shape": "squarish, leans back",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['banker'], SHAPES['banker']"
  },
  {
    "id": "oldman",
    "role": "Old man",
    "age": "elderly man",
    "costume": "brown flat cap, white hair, glasses, brown vest",
    "shape": "soft, leans forward, a bit smaller",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['oldman'], SHAPES['oldman']"
  },
  {
    "id": "paperboy",
    "role": "Paperboy",
    "age": "child",
    "costume": "red cap, cream shirt, grey shorts",
    "shape": "round, big head",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['paperboy'], SHAPES['paperboy']"
  },
  {
    "id": "mechanic",
    "role": "Mechanic",
    "age": "adult man",
    "costume": "blue cap, blue overalls over cream shirt, big arms",
    "shape": "wide square jaw",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['mechanic'], SHAPES['mechanic']"
  },
  {
    "id": "baker",
    "role": "Baker",
    "age": "adult woman",
    "costume": "wavy hair, pink dress with dots, apron",
    "shape": "round",
    "code": "code/engine/chars/§ K10 \u2192 LOOKS['baker'], SHAPES['baker']"
  }
]
```

## L03 — ricks-clips-studio/library/environments/ENVIRONMENTS.md

```md
# Environment & prop bank

Reference code: `code/src/engine/kits/`. All sets are low-poly 3D with flat toon materials, procedural canvas textures (`§ K26`) and dark ink outlines.

## 1 · Corner grocery, 1930s (`kits/grocery/§ K24`)
- Interior: striped wallpaper, wooden shelves full of cans/boxes/jars with labels, checkerboard tile floor (teal/cream), counter with cash register, pendant lamps, wall calendar ("DAY 1/2/3"), price tags, chalkboard, sacks (burlap), barrels, display window with the street behind.
- Front: awning with stripes, big shop sign ("GROCERY"), valance, door, display windows.
- Props: **shopping cart** (`Cart`: wire baskets, wheels, handle; sized to the cast with `CART_K`), wicker baskets with fruit, coins, light bulb ("idea"), workshop pegboard with tools, folding chair → cart build sequence, clock.
- Workshop corner: pegboard wall, workbench, tools, wood floor.

## 2 · 1930s downtown street (`kits/downtown/§ K22`, `§ K23`, `§ K21`)
- A full block, both sides: 28 shop fronts with signs — bakery, hardware, barber shop, five & dime, cinema (RIALTO), tailor, hotels, bank, newspaper office, drug store, shoes, cafe, diner, laundry, books, music, toys, florist, insurance, garage… (brick red/yellow/dark or painted walls, awnings, blade signs, water tanks on roofs).
- Street: asphalt lanes, sidewalks, curbs, parking lanes, cross streets, end towers.
- Street furniture: lamp posts, fire hydrants, mailbox, bins, a street clock (`StreetClock`, settable hours).
- **Cars** (`Car`: colour, doors, driver, wheel spin) and **parking meters** (`Meter`: coin slot, flag, rise) + extras (table & chairs, light bulb, placards).
- Sky: day sky backdrop and a time-of-day switch (day / evening / night / indoor) in the original — basic version only in this kit.

## Palette (base, flat — not the premium light/grade)
| use | colours |
|---|---|
| ink (all outlines) | `#241726` |
| faces | `#fdf9f6` |
| warm oranges / reds | `#d0532f` `#c8432a` `#b2391f` `#f2992a` `#f2b234` |
| teals / blues | `#2f6f73` `#3f9a8c` `#3f8a86` `#2a5f9a` `#5b7fb5` `#3d4a66` |
| creams / neutrals | `#f4ead6` `#f2e3c0` `#fbf3e0` `#e8d8b0` `#efe0c0` |
| browns / wood | `#7a3b22` `#8a5a32` `#6b5240` `#4a2418` |
Rule: orange/warm vs teal/blue complementary scheme; medium brightness; never crushed blacks; the main story object is the most detailed and brightest thing.
```

## C — ricks-clips-studio/code/CODE_README.md

```md
# Reference code — a working mini studio (Three.js + @react-three/fiber + Remotion, TypeScript)

Tested: installs, type-checks, passes the checkers and renders the example video.

## Run it
1. Install Node.js (LTS) from nodejs.org.
2. Mac: double-click `§ K05` (installs once, runs the checks, asks LIGHT: Lite / Full / Both, renders to `out/`).
   Any OS: `npm install` → `npm run gates` → `npm run still` (one frame, Lite) / `npm run still:full` → `npm run preview` / `npm run preview:full`.
   Windows: set the light with `set REMOTION_LOOK=full` before the npx command.
3. Edit live: `npm run studio`.
Rendering happens on your own computer (fast). Don't render on a cloud machine.

## Make your own video
Copy `src/videos/01_example` to `src/videos/02_my_story`, then edit:
§ K47 (words + shots; generated from your voice with `src/engine/tools/§ K38`), § K45 (who stands where),
§ K46 (camera), § K43 (which sets/props), § K28 (story mood). Then run § K05 and pick it.

| path | what |
|---|---|
| src/engine/chars/§ K10 | 20 characters (LOOKS, SHAPES), body parts, faces, 16 expressions |
| src/engine/chars/§ K12 | character rig: poses, walk, grips (cart handle), carrying, gaze, mouth |
| src/engine/kits/grocery/§ K24 | grocery interior + shop front + shopping cart + extras |
| src/engine/kits/downtown/* | 1930s street block (28 shops), cars, parking meters, street clock |
| src/engine/look/§ K26 | procedural textures (brick, tiles, wallpaper, signs, labels, coins, clock…) |
| src/engine/look/§ K28, § K29, § K27 | Premium light + colour (Lite): sun shadows over the whole frame, grade, sunsets, AO (off on faces), outlines |
| src/engine/chars_full/* | Full light: sun-following ball face shading, brush line weight, wedge brows, black glasses (swapped in when REMOTION_LOOK=full) |
| src/engine/render/§ K30 | Render: lights, post chain (AO > bloom > ink > lens > tone > colour > grade > grain), captions |
| src/engine/core/* | clock (shots/words → frames), staging (paths, cars, seats, auto-gaze) |
| src/engine/camera/* | framing solver + continuous camera "takes" |
| src/engine/check/* | logic checker, framing checker, hard gates |
| src/engine/tools/* | § K38 (voice words → timeline), § K35 (contact sheets), § K31, § K34 |

Light tiers: see `../§ F08`.
```

## K01 — ricks-clips-studio/code/package-lock.json

```text
{
  "name": "animated-shorts-kit",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "animated-shorts-kit",
      "dependencies": {
        "@fontsource/archivo-black": "^5.3.0",
        "@react-three/fiber": "^8.18.0",
        "@react-three/postprocessing": "^2.19.1",
        "@remotion/cli": "^4.0.545",
        "@remotion/three": "^4.0.545",
        "postprocessing": "^6.39.6",
        "react": "^18.3.1",
        "react-dom": "^18.3.1",
        "remotion": "^4.0.545",
        "three": "^0.187.0"
      },
      "devDependencies": {
        "@types/node": "^22.0.0",
        "@types/react": "^19.3.0",
        "@types/three": "^0.187.0",
        "tsx": "^4.23.15",
        "typescript": "^7.0.2"
      }
    },
    "node_modules/@babel/code-frame": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/code-frame/-/code-frame-7.29.17.tgz",
      "integrity": "sha512-IdlVpcDeoDATtN2cfmnVk0A4XJKhu7SlpGuSaiOFdko09YC1MD07WokWUSEdw5R2o4o8VObX2LzViQW6VXnzkA==",
      "license": "MIT",
      "dependencies": {
        "@babel/helper-validator-identifier": "^7.29.17",
        "js-tokens": "^4.0.0",
        "picocolors": "^1.1.1"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/compat-data": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/compat-data/-/compat-data-7.29.17.tgz",
      "integrity": "sha512-pC/HCNB1loXYCLB9S7FDieWKJiXH8LJTUGFvVAm+7hWUKBjL07EcvVITNH9KlXdS/TTSbChZHZCYx/yag6LbRw==",
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/core": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/core/-/core-7.29.17.tgz",
      "integrity": "sha512-dP4g0UpATLviwEEb46bBaeL5MyW3q7LwqGoaQJvjXGS8tdpxckLtDTI9FBwA5ioVHnYoR2nRqCf1BmlMwbZV5A==",
      "license": "MIT",
      "dependencies": {
        "@babel/code-frame": "^7.29.17",
        "@babel/generator": "^7.29.17",
        "@babel/helper-compilation-targets": "^7.29.17",
        "@babel/helper-module-transforms": "^7.29.17",
        "@babel/helpers": "^7.29.17",
        "@babel/parser": "^7.29.17",
        "@babel/template": "^7.29.17",
        "@babel/traverse": "^7.29.17",
        "@babel/types": "^7.29.17",
        "@jridgewell/remapping": "^2.3.5",
        "convert-source-map": "^2.0.0",
        "debug": "^4.1.0",
        "gensync": "^1.0.0-beta.2",
        "json5": "^2.2.3",
        "semver": "^6.3.1"
      },
      "engines": {
        "node": ">=6.9.0"
      },
      "funding": {
        "type": "opencollective",
        "url": "https://opencollective.com/babel"
      }
    },
    "node_modules/@babel/core/node_modules/@babel/parser": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/parser/-/parser-7.29.17.tgz",
      "integrity": "sha512-I+0olVqWMm9bimQJc/5B3jn1nivNDXtnMtDVs07XdHzZLcWa2N/mlCTPmAsQg95QcKoXSuFD2Yz4fwdtoyk7DQ==",
      "license": "MIT",
      "dependencies": {
        "@babel/types": "^7.29.17"
      },
      "bin": {
        "parser": "bin/babel-parser.js"
      },
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/@babel/core/node_modules/@babel/types": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/types/-/types-7.29.17.tgz",
      "integrity": "sha512-kzo3lZUbI0gARA4QvhmOTH/aws2SrZ880ECQRIjPPSrdfBM0bZCkj1U7UN2fB0GNeXayqCiLVXa2+1jAhn377Q==",
      "license": "MIT",
      "dependencies": {
        "@babel/helper-string-parser": "^7.29.17",
        "@babel/helper-validator-identifier": "^7.29.17"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/core/node_modules/semver": {
      "version": "6.3.2",
      "resolved": "https://registry.npmjs.org/semver/-/semver-6.3.2.tgz",
      "integrity": "sha512-GYrCADwpu6yV5OAvchkQ27Z5wwMxWAEMg5NNWjyHh/5DboFFqbdbvYNIvZouQpxXyeMPoTOh0vdPYKlf0ZswdQ==",
      "license": "ISC",
      "bin": {
        "semver": "bin/semver.js"
      }
    },
    "node_modules/@babel/generator": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/generator/-/generator-7.29.17.tgz",
      "integrity": "sha512-xjNUVINWex7s4U0vESYwa8ChCBnmvhCQ6nkAdnhM8WYPlhXvU9D9fPurOSYQLV4FwcNXacDkN/MWIPNHsTI2OA==",
      "license": "MIT",
      "dependencies": {
        "@babel/parser": "^7.29.17",
        "@babel/types": "^7.29.17",
        "@jridgewell/gen-mapping": "^0.3.12",
        "@jridgewell/trace-mapping": "^0.3.28",
        "jsesc": "^3.0.2"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/generator/node_modules/@babel/parser": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/parser/-/parser-7.29.17.tgz",
      "integrity": "sha512-I+0olVqWMm9bimQJc/5B3jn1nivNDXtnMtDVs07XdHzZLcWa2N/mlCTPmAsQg95QcKoXSuFD2Yz4fwdtoyk7DQ==",
      "license": "MIT",
      "dependencies": {
        "@babel/types": "^7.29.17"
      },
      "bin": {
        "parser": "bin/babel-parser.js"
      },
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/@babel/generator/node_modules/@babel/types": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/types/-/types-7.29.17.tgz",
      "integrity": "sha512-kzo3lZUbI0gARA4QvhmOTH/aws2SrZ880ECQRIjPPSrdfBM0bZCkj1U7UN2fB0GNeXayqCiLVXa2+1jAhn377Q==",
      "license": "MIT",
      "dependencies": {
        "@babel/helper-string-parser": "^7.29.17",
        "@babel/helper-validator-identifier": "^7.29.17"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-compilation-targets": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/helper-compilation-targets/-/helper-compilation-targets-7.29.17.tgz",
      "integrity": "sha512-6uFqkZstBw0lSRaEr/7HNuqURHubX4BvnN0FbbIBNFa5/nUcKLp5AFubCcUlbik9mI/Ztsz3mdjjpqoF3dVqrA==",
      "license": "MIT",
      "dependencies": {
        "@babel/compat-data": "^7.29.17",
        "@babel/helper-validator-option": "^7.29.17",
        "browserslist": "^4.24.0",
        "lru-cache": "^5.1.1",
        "semver": "^6.3.1"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-compilation-targets/node_modules/semver": {
      "version": "6.3.2",
      "resolved": "https://registry.npmjs.org/semver/-/semver-6.3.2.tgz",
      "integrity": "sha512-GYrCADwpu6yV5OAvchkQ27Z5wwMxWAEMg5NNWjyHh/5DboFFqbdbvYNIvZouQpxXyeMPoTOh0vdPYKlf0ZswdQ==",
      "license": "ISC",
      "bin": {
        "semver": "bin/semver.js"
      }
    },
    "node_modules/@babel/helper-globals": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/helper-globals/-/helper-globals-7.29.17.tgz",
      "integrity": "sha512-SeQUwFlH8hH1vjUmBFeqwxt6Nsjp01MKEZOtZPJ86lpA4GBdb/o0dShjC+Awf7v74/+84KIL1RiJ4TOJj6gU+A==",
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-module-imports": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/helper-module-imports/-/helper-module-imports-7.29.17.tgz",
      "integrity": "sha512-bLxkfvUEHeWShbadKTm7EfDCkosXZh6PjWEa9bYiCuob24c0nm388ara2Hz6KisGaXe+XCsi6VyfJNSJjeUUwg==",
      "license": "MIT",
      "dependencies": {
        "@babel/traverse": "^7.29.17",
        "@babel/types": "^7.29.17"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-module-imports/node_modules/@babel/types": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/types/-/types-7.29.17.tgz",
      "integrity": "sha512-kzo3lZUbI0gARA4QvhmOTH/aws2SrZ880ECQRIjPPSrdfBM0bZCkj1U7UN2fB0GNeXayqCiLVXa2+1jAhn377Q==",
      "license": "MIT",
      "dependencies": {
        "@babel/helper-string-parser": "^7.29.17",
        "@babel/helper-validator-identifier": "^7.29.17"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-module-transforms": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/helper-module-transforms/-/helper-module-transforms-7.29.17.tgz",
      "integrity": "sha512-eY/pAYlV7pC5biPmW0M7fDqv1D+opqI0Ioa6OQeg0AV3465b8K8g9I9fvZIV11u35f7jU6q5RXYlUD6k4QLC3w==",
      "license": "MIT",
      "dependencies": {
        "@babel/helper-module-imports": "^7.29.17",
        "@babel/helper-validator-identifier": "^7.29.17",
        "@babel/traverse": "^7.29.17"
      },
      "engines": {
        "node": ">=6.9.0"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0"
      }
    },
    "node_modules/@babel/helper-string-parser": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/helper-string-parser/-/helper-string-parser-7.29.17.tgz",
      "integrity": "sha512-iY5lvqFhfgMXp4o4zWads4NvQZXizBxzCoADPOgFMcMwk1XefAdBJbc9i1y94aflY57lokjOjRTa3AOOW9R7BQ==",
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-validator-identifier": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/helper-validator-identifier/-/helper-validator-identifier-7.29.17.tgz",
      "integrity": "sha512-AG+olLB+teKhkQ2WYJeaZqJwNLjtWTz1waQIP/tEYITzVzpdHLP7IXx2c/bH2JTsNCgvWlkqdCv91xcb8lul8Q==",
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-validator-option": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/helper-validator-option/-/helper-validator-option-7.29.17.tgz",
      "integrity": "sha512-Pr+bjfbd4TYVax16KyHVyElTnid5nbWQWQvA/dPlESoKVZ8B4eTAUhoqug/mtD9hWAEgIQIOyvjUBMI9HjdrGw==",
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helpers": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/helpers/-/helpers-7.29.17.tgz",
      "integrity": "sha512-Q7LRJjIiFAiOtfkVBzXe4op1tQ8dXYsRsdojKzLfERndnXcmyyn9RZIBlSJzFo0O3CouXV3Tvb8AGolaDr1M7A==",
      "license": "MIT",
      "dependencies": {
        "@babel/template": "^7.29.17",
        "@babel/types": "^7.29.17"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helpers/node_modules/@babel/types": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/types/-/types-7.29.17.tgz",
      "integrity": "sha512-kzo3lZUbI0gARA4QvhmOTH/aws2SrZ880ECQRIjPPSrdfBM0bZCkj1U7UN2fB0GNeXayqCiLVXa2+1jAhn377Q==",
      "license": "MIT",
      "dependencies": {
        "@babel/helper-string-parser": "^7.29.17",
        "@babel/helper-validator-identifier": "^7.29.17"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/parser": {
      "version": "7.24.1",
      "resolved": "https://registry.npmjs.org/@babel/parser/-/parser-7.24.1.tgz",
      "integrity": "sha512-Zo9c7N3xdOIQrNip7Lc9wvRPzlRtovHVE4lkz8WEDr7uYh/GMQhSiIgFxGIArRHYdJE5kxtZjAf8rT0xhdLCzg==",
      "license": "MIT",
      "bin": {
        "parser": "bin/babel-parser.js"
      },
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/@babel/runtime": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/runtime/-/runtime-7.29.17.tgz",
      "integrity": "sha512-CvlZdpED5dsu21yK0DfpXksJWt1zeW09lY49hp7P9cA5Qedx/QkwEs1PfluSJjijH9i94oT9LmtgGWlPY8ISzw==",
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/template": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/template/-/template-7.29.17.tgz",
      "integrity": "sha512-D4nOLKOzIBwn7/Z78h3UPEwzFObmPVTukBJ9+63BijgMVeLj6mQ77FJb6YCZ4QBo6VjAk/yj4QnpKusTcBy6vA==",
      "license": "MIT",
      "dependencies": {
        "@babel/code-frame": "^7.29.17",
        "@babel/parser": "^7.29.17",
        "@babel/types": "^7.29.17"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/template/node_modules/@babel/parser": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/parser/-/parser-7.29.17.tgz",
      "integrity": "sha512-I+0olVqWMm9bimQJc/5B3jn1nivNDXtnMtDVs07XdHzZLcWa2N/mlCTPmAsQg95QcKoXSuFD2Yz4fwdtoyk7DQ==",
      "license": "MIT",
      "dependencies": {
        "@babel/types": "^7.29.17"
      },
      "bin": {
        "parser": "bin/babel-parser.js"
      },
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/@babel/template/node_modules/@babel/types": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/types/-/types-7.29.17.tgz",
      "integrity": "sha512-kzo3lZUbI0gARA4QvhmOTH/aws2SrZ880ECQRIjPPSrdfBM0bZCkj1U7UN2fB0GNeXayqCiLVXa2+1jAhn377Q==",
      "license": "MIT",
      "dependencies": {
        "@babel/helper-string-parser": "^7.29.17",
        "@babel/helper-validator-identifier": "^7.29.17"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/traverse": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/traverse/-/traverse-7.29.17.tgz",
      "integrity": "sha512-q+CnfQcmNfDdOUARkt9FWtdR0HPOCcyQBj1Z7l2SOpFIfUB/XI3dXS0B5UOlZWwQCun80xVhgcv4ip6w128u9g==",
      "license": "MIT",
      "dependencies": {
        "@babel/code-frame": "^7.29.17",
        "@babel/generator": "^7.29.17",
        "@babel/helper-globals": "^7.29.17",
        "@babel/parser": "^7.29.17",
        "@babel/template": "^7.29.17",
        "@babel/types": "^7.29.17",
        "debug": "^4.3.1"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/traverse/node_modules/@babel/parser": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/parser/-/parser-7.29.17.tgz",
      "integrity": "sha512-I+0olVqWMm9bimQJc/5B3jn1nivNDXtnMtDVs07XdHzZLcWa2N/mlCTPmAsQg95QcKoXSuFD2Yz4fwdtoyk7DQ==",
      "license": "MIT",
      "dependencies": {
        "@babel/types": "^7.29.17"
      },
      "bin": {
        "parser": "bin/babel-parser.js"
      },
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/@babel/traverse/node_modules/@babel/types": {
      "version": "7.29.17",
      "resolved": "https://registry.npmjs.org/@babel/types/-/types-7.29.17.tgz",
      "integrity": "sha512-kzo3lZUbI0gARA4QvhmOTH/aws2SrZ880ECQRIjPPSrdfBM0bZCkj1U7UN2fB0GNeXayqCiLVXa2+1jAhn377Q==",
      "license": "MIT",
      "dependencies": {
        "@babel/helper-string-parser": "^7.29.17",
        "@babel/helper-validator-identifier": "^7.29.17"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/types": {
      "version": "7.24.0",
      "resolved": "https://registry.npmjs.org/@babel/types/-/types-7.24.0.tgz",
      "integrity": "sha512-+j7a5c253RfKh8iABBhywc8NSfP5LURe7Uh4qpsh6jc+aLJguvmIUBdjSdEMQv2bENrCR5MfRdjGo7vzS/ob7w==",
      "license": "MIT",
      "dependencies": {
        "@babel/helper-string-parser": "^7.23.4",
        "@babel/helper-validator-identifier": "^7.22.20",
        "to-fast-properties": "^2.0.0"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@dimforge/rapier3d-compat": {
      "version": "0.12.0",
      "resolved": "https://registry.npmjs.org/@dimforge/rapier3d-compat/-/rapier3d-compat-0.12.0.tgz",
      "integrity": "sha512-uekIGetywIgopfD97oDL5PfeezkFpNhwlzlaEYNOA0N6ghdsOvh/HYjSMek5Q2O1PYvRSDFcqFVJl4r4ZBwOow==",
      "license": "Apache-2.0"
    },
    "node_modules/@emnapi/core": {
      "version": "1.11.3",
      "resolved": "https://registry.npmjs.org/@emnapi/core/-/core-1.11.3.tgz",
      "integrity": "sha512-zLpS5asjEb7lq8jYLq37N6XKaE41DIexlY1rF/z4/tIl3wo13Sqm28fRyfIsKZD+NZ8mM5RoKkpW/rBcuoSZSg==",
      "license": "MIT",
      "optional": true,
      "dependencies": {
        "@emnapi/wasi-threads": "1.2.3",
        "tslib": "^2.4.0"
      }
    },
    "node_modules/@emnapi/runtime": {
      "version": "1.11.3",
      "resolved": "https://registry.npmjs.org/@emnapi/runtime/-/runtime-1.11.3.tgz",
      "integrity": "sha512-Xz4Tpyki7XyrpbUK1jR1AhdAdaXyhhY4lZ3neLodmhpuWfy2PAQN5B46sAiU4liOXGLkHypn/qU+jvfWSCYYLA==",
      "license": "MIT",
      "optional": true,
      "dependencies": {
        "tslib": "^2.4.0"
      }
    },
    "node_modules/@emnapi/wasi-threads": {
      "version": "1.2.3",
      "resolved": "https://registry.npmjs.org/@emnapi/wasi-threads/-/wasi-threads-1.2.3.tgz",
      "integrity": "sha512-ELEBe8PsLvvJ6QMr0zLt8ffvOHW/dc1m3CEzNMg7aJUv3bMaoDtw2TXyDAwkYBuroxxuHEwhRTLJSe5sya547g==",
      "license": "MIT",
      "optional": true,
      "dependencies": {
        "tslib": "^2.4.0"
      }
    },
    "node_modules/@esbuild/aix-ppc64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/aix-ppc64/-/aix-ppc64-0.28.1.tgz",
      "integrity": "sha512-Svl7tq8k/08+p6CXPpRjQ1fKX+1odH/BQbb48fV6fj3CWHhsoIOoY87w1oHXm0qEpkIK3ZfVgp0hed3XBXzXMQ==",
      "cpu": [
        "ppc64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "aix"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/android-arm": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/android-arm/-/android-arm-0.28.1.tgz",
      "integrity": "sha512-0k2F129Xdio1TdJfzJ8sy1Q47vUD2NnwdhiAf7drUN1EBTfPf4hsFCtmMgu/6m8JSzsBrlmVjudMBQqOfG8usQ==",
      "cpu": [
        "arm"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/android-arm64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/android-arm64/-/android-arm64-0.28.1.tgz",
      "integrity": "sha512-34EGEbCIAgosYz6goLcopX6Mo7NyGv9tfwEM2/7Ce2VcVRk568iSvniGWcUXIy7wEDR1wzolcxcriFVrWYcwBg==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/android-x64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/android-x64/-/android-x64-0.28.1.tgz",
      "integrity": "sha512-dbwY7ltSMDWsRatcRpCnES4F+im88OCUgGZjy52shC7GqHRE/cYlxNbB4Z4UpJswpcc4Qxd2oE/ufM0p61IKng==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/darwin-arm64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/darwin-arm64/-/darwin-arm64-0.28.1.tgz",
      "integrity": "sha512-TZbWkQY7kvTAXbXUT7uVACR5cMHsDiSz9z7ZKAX/RTq/WJEk3QyRr0wZpNhBDX+/0CtdqUIJlOiodQcta6tY3Q==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/darwin-x64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/darwin-x64/-/darwin-x64-0.28.1.tgz",
      "integrity": "sha512-zfdzgK9ACBNZLI/CyHTOx81SyNbM6YXn7rxSgX97VjyiPl9W1i4Ka4fgKECEoFCKGpvBj5qArWIGgQjOwkgskQ==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/freebsd-arm64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/freebsd-arm64/-/freebsd-arm64-0.28.1.tgz",
      "integrity": "sha512-wG2EA8ENdEI0qhkSZMjfqrdY+ziCYCPMmtZjjIwOmXFjmyzEHn+UUxk5of+SYsjtfs3VpnlC7QLzSI5hY/rOAw==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/freebsd-x64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/freebsd-x64/-/freebsd-x64-0.28.1.tgz",
      "integrity": "sha512-i7dZ9vQgnvSCzi/rYCXNgtF/U+eKZNJBzu3eTQbRgHnM7tNSizLOkRFAl3qzVc/Op/u5YkHHa4pf/3DOYHthLQ==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-arm": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-arm/-/linux-arm-0.28.1.tgz",
      "integrity": "sha512-qVXBOHQS+d5Y722GwJzJUtOLlX7km3CraOaGormF1pDtPd2C/l1SHRPgjLunLGe51Sh5YYWKMFDyV4SxgMQYTQ==",
      "cpu": [
        "arm"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-arm64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-arm64/-/linux-arm64-0.28.1.tgz",
      "integrity": "sha512-yHs+0uc8+nvEAfAfxrWQKK5peSNzBc4PegcMO0EJ2hT71uA7vB8Ihg2e77R2P7SG5uYjPbHlLLmve4LLLRCf0g==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-ia32": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-ia32/-/linux-ia32-0.28.1.tgz",
      "integrity": "sha512-d1z4ZuP0ajrfz/FhGT4vv278rX8KnPPJx8i5+AtK7TYbx9Le9F1hyzurZpkEyjkGa9dUGhQow4C1NmeGvqxN2w==",
      "cpu": [
        "ia32"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-loong64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-loong64/-/linux-loong64-0.28.1.tgz",
      "integrity": "sha512-M5sRjUVZrkm1OAPR3dlOYzNmN+loZKGVi1VUQGrwuqLcbR6qeAz+famMhjASeH3YVKvZz+zT1jlh/keC3Rj/lg==",
      "cpu": [
        "loong64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-mips64el": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-mips64el/-/linux-mips64el-0.28.1.tgz",
      "integrity": "sha512-mRObBZeHh2OxcBFPWE/FjylkRgZdYuiTR3vaTozquCGOH14iP9oN4x4Ge81CoIDYQrXmIxpFumJBu5MtZpnQJQ==",
      "cpu": [
        "mips64el"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-ppc64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-ppc64/-/linux-ppc64-0.28.1.tgz",
      "integrity": "sha512-slScBsMAb3GFDcdrCgLwZtPYRoH2H/youv10QiZyRjmsP48fznoveWytSgCI/R0ZcUgpc0ZhIUEx6LHts8yrfQ==",
      "cpu": [
        "ppc64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-riscv64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-riscv64/-/linux-riscv64-0.28.1.tgz",
      "integrity": "sha512-kw0owk1o0GFETUJyW0jc0G4Yzs0BHZn0JDZ8JRT088vjJYX777BAs1fDGxAC+q831qOs2DTC96mNsG2opdfyyQ==",
      "cpu": [
        "riscv64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-s390x": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-s390x/-/linux-s390x-0.28.1.tgz",
      "integrity": "sha512-/lAIjX8aYFRByhh6L5rYtPEDRqa9de/4V/juOXcta5frjvzXO4/sqEtyytse0g3zZFuWu5cDN0MkLz2qRDD2Ag==",
      "cpu": [
        "s390x"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-x64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-x64/-/linux-x64-0.28.1.tgz",
      "integrity": "sha512-u/anNYF2mmVOEDwLtnQ1wOr3EZ9sTNGLWrsYGYwHWzGA3Si84IOkHXlbWTD1NB+9/1lcnweYKO54uhxZydNzfA==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/netbsd-arm64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/netbsd-arm64/-/netbsd-arm64-0.28.1.tgz",
      "integrity": "sha512-oks0DYbLwWMmaakTsCb+zL4E+aHRVLom9IJZOAthMQEPiQmydXHkziYEsGYRx0uNV/IjEKGAV941JzH02pflqw==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "netbsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/netbsd-x64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/netbsd-x64/-/netbsd-x64-0.28.1.tgz",
      "integrity": "sha512-aeL6lAnN89Hz43Mlh1G8ARasbuoYvSITDEx0tHh5b7jJnHcssqgjy9Yx430GDpmCa6OyrKoS0aNRjKundRizGg==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "netbsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/openbsd-arm64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/openbsd-arm64/-/openbsd-arm64-0.28.1.tgz",
      "integrity": "sha512-MEFJe5C3R8pwXdZ5Y21oo6m7ePiS0d9pWucn99O/wvyJZChoIQKrQDxKrGeW8F5+T0okTHesAmDeiHDTIq0V/Q==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "openbsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/openbsd-x64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/openbsd-x64/-/openbsd-x64-0.28.1.tgz",
      "integrity": "sha512-i/ZLIOafE0Z8cI/XANJAixoJL/uRAoS2xOA3rb0xN+KK0K177cMAsQYkzHtBrtMXAKuAc7HGgcWiZ/sRC1Nxgw==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "openbsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/openharmony-arm64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/openharmony-arm64/-/openharmony-arm64-0.28.1.tgz",
      "integrity": "sha512-ge+Z7EXFNt2BO1oAMsVpiQ8EwndV9i1xXerAeTIK7AtPs3bKFXQM7nlRxDSIUIMeueR1CNXxqztLzdNeReKBJg==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "openharmony"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/sunos-x64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/sunos-x64/-/sunos-x64-0.28.1.tgz",
      "integrity": "sha512-BEjgtECkL3vY+SaSQ6nzVfiALUeFxpawyp8Jmf5PtYhf1Ug40N1h/hxlhts+f1FvSvarEigdxS3BlSMI2PJLcQ==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "sunos"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/win32-arm64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-arm64/-/win32-arm64-0.28.1.tgz",
      "integrity": "sha512-lCv9eK/H6ZJWbE7bh2nw54CZ9M2nupBxJcTsdk/QQnWkdSjKGuxmmH8/GWrlT1eMmZfn4dGcCjRte397WqfQXA==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/win32-ia32": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-ia32/-/win32-ia32-0.28.1.tgz",
      "integrity": "sha512-zvb/mB2bSCoJOpoCBgYKKpX6YM6mJBlBUVUtVj41DlZJVEB6/0CKlRYxP5wWl1C1ILiCoAU5wZZ4q1P3qeS6Eg==",
      "cpu": [
        "ia32"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/win32-x64": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-x64/-/win32-x64-0.28.1.tgz",
      "integrity": "sha512-bm4Mowrv+GXMlpWX++EcXw/iLyd1o3+bJkC2DkWXYVvgZCqD/bSj9ctZeAMC3cIxgjRVR2Dufaiu4YPxr5gW1A==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@fontsource/archivo-black": {
      "version": "5.3.0",
      "resolved": "https://registry.npmjs.org/@fontsource/archivo-black/-/archivo-black-5.3.0.tgz",
      "integrity": "sha512-7EsTIQ+Blf96ktpzTUpI7msi+u9/AJxM/GZxOSkEubVd1jSTrFSTNxMgfpX/8rQsjZ+19a+qvRbtcTEp5J/72g==",
      "license": "OFL-1.1",
      "funding": {
        "url": "https://github.com/sponsors/ayuhito"
      }
    },
    "node_modules/@jridgewell/gen-mapping": {
      "version": "0.3.13",
      "resolved": "https://registry.npmjs.org/@jridgewell/gen-mapping/-/gen-mapping-0.3.13.tgz",
      "integrity": "sha512-2kkt/7niJ6MgEPxF0bYdQ6etZaA+fQvDcLKckhy1yIQOzaoKjBBjSj63/aLVjYE3qhRt5dvM+uUyfCg6UKCBbA==",
      "license": "MIT",
      "dependencies": {
        "@jridgewell/sourcemap-codec": "^1.5.0",
        "@jridgewell/trace-mapping": "^0.3.24"
      }
    },
    "node_modules/@jridgewell/remapping": {
      "version": "2.3.5",
      "resolved": "https://registry.npmjs.org/@jridgewell/remapping/-/remapping-2.3.5.tgz",
      "integrity": "sha512-LI9u/+laYG4Ds1TDKSJW2YPrIlcVYOwi2fUC6xB43lueCjgxV4lffOCZCtYFiH6TNOX+tQKXx97T4IKHbhyHEQ==",
      "license": "MIT",
      "dependencies": {
        "@jridgewell/gen-mapping": "^0.3.5",
        "@jridgewell/trace-mapping": "^0.3.24"
      }
    },
    "node_modules/@jridgewell/resolve-uri": {
      "version": "3.1.3",
      "resolved": "https://registry.npmjs.org/@jridgewell/resolve-uri/-/resolve-uri-3.1.3.tgz",
      "integrity": "sha512-lhTtjtoEArWBjismtfS761S9Hlyn+nIZqOZVYoZ1Xn82PMNMVnk+jj/NhC4fAXGTs7ydONcJiR5vyQBTMDu27g==",
      "license": "MIT",
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/@jridgewell/source-map": {
      "version": "0.3.11",
      "resolved": "https://registry.npmjs.org/@jridgewell/source-map/-/source-map-0.3.11.tgz",
      "integrity": "sha512-ZMp1V8ZFcPG5dIWnQLr3NSI1MiCU7UETdS/A0G8V/XWHvJv3ZsFqutJn1Y5RPmAPX6F3BiE397OqveU/9NCuIA==",
      "license": "MIT",
      "dependencies": {
        "@jridgewell/gen-mapping": "^0.3.5",
        "@jridgewell/trace-mapping": "^0.3.25"
      }
    },
    "node_modules/@jridgewell/sourcemap-codec": {
      "version": "1.6.0",
      "resolved": "https://registry.npmjs.org/@jridgewell/sourcemap-codec/-/sourcemap-codec-1.6.0.tgz",
      "integrity": "sha512-T7jf+5zgsZHwNJ4lvQ7/aezbyk0nNX+zJVWpmHA7VYsEx7a7qr5Rg5IbtJFqkgze5Y2sruq1RUY8Q837Od7iFw==",
      "license": "MIT"
    },
    "node_modules/@jridgewell/trace-mapping": {
      "version": "0.3.31",
      "resolved": "https://registry.npmjs.org/@jridgewell/trace-mapping/-/trace-mapping-0.3.31.tgz",
      "integrity": "sha512-zzNR+SdQSDJzc8joaeP8QQoCQr8NuYx2dIIytl1QeBEZHJ9uW6hebsrYgbz8hJwUQao3TWCMtmfV8Nu1twOLAw==",
      "license": "MIT",
      "dependencies": {
        "@jridgewell/resolve-uri": "^3.1.0",
        "@jridgewell/sourcemap-codec": "^1.4.14"
      }
    },
    "node_modules/@mediabunny/aac-encoder": {
      "version": "1.66.0",
      "resolved": "https://registry.npmjs.org/@mediabunny/aac-encoder/-/aac-encoder-1.66.0.tgz",
      "integrity": "sha512-46RM06RQGIqC+HQI30e2HR2JTgk6dzyD/ybD23E6zuc7R22/x1XIQHghJDkfKnHF72ztJBZxNbt/NncH7SrvYQ==",
      "license": "MPL-2.0",
      "funding": {
        "type": "individual",
        "url": "https://github.com/sponsors/Vanilagy"
      },
      "peerDependencies": {
        "mediabunny": "^1.0.0"
      }
    },
    "node_modules/@mediabunny/flac-encoder": {
      "version": "1.66.0",
      "resolved": "https://registry.npmjs.org/@mediabunny/flac-encoder/-/flac-encoder-1.66.0.tgz",
      "integrity": "sha512-LbGOF9zz1u4uAsqV9v3RTbTKmfcGHVNKofqCPuJRrCU2PZcQtVd+M0GyZs5bPptauxcGUvWUaZIbUB0mMAa+Mw==",
      "license": "MPL-2.0",
      "funding": {
        "type": "individual",
        "url": "https://github.com/sponsors/Vanilagy"
      },
      "peerDependencies": {
        "mediabunny": "^1.0.0"
      }
    },
    "node_modules/@mediabunny/mp3-encoder": {
      "version": "1.66.0",
      "resolved": "https://registry.npmjs.org/@mediabunny/mp3-encoder/-/mp3-encoder-1.66.0.tgz",
      "integrity": "sha512-Co1ChvNYWdjCAVCbbWRVu1PdpY8A7M85wVypc2rpKV3IFWzc/Y2C211BeAgMrk6rTi9DvluI0KuwxIEfAtFSlg==",
      "license": "MPL-2.0",
      "funding": {
        "type": "individual",
        "url": "https://github.com/sponsors/Vanilagy"
      },
      "peerDependencies": {
        "mediabunny": "^1.0.0"
      }
    },
    "node_modules/@napi-rs/wasm-runtime": {
      "version": "1.1.6",
      "resolved": "https://registry.npmjs.org/@napi-rs/wasm-runtime/-/wasm-runtime-1.1.6.tgz",
      "integrity": "sha512-ZLv/JdUfkvOy9eCnnBaGfiO+XimbjebAeO+MRQqD/B+FR1tnRN0tpKSJHRbE8sFfS6aqsXZ67TQjfwfsxULVbg==",
      "license": "MIT",
      "optional": true,
      "dependencies": {
        "@tybys/wasm-util": "^0.10.3"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/Brooooooklyn"
      },
      "peerDependencies": {
        "@emnapi/core": "^1.7.1",
        "@emnapi/runtime": "^1.7.1"
      }
    },
    "node_modules/@react-three/fiber": {
      "version": "8.18.0",
      "resolved": "https://registry.npmjs.org/@react-three/fiber/-/fiber-8.18.0.tgz",
      "integrity": "sha512-FYZZqD0UUHUswKz3LQl2Z7H24AhD14XGTsIRw3SJaXUxyfVMi+1yiZGmqTcPt/CkPpdU7rrxqcyQ1zJE5DjvIQ==",
      "license": "MIT",
      "dependencies": {
        "@babel/runtime": "^7.17.8",
        "@types/react-reconciler": "^0.26.7",
        "@types/webxr": "*",
        "base64-js": "^1.5.1",
        "buffer": "^6.0.3",
        "its-fine": "^1.0.6",
        "react-reconciler": "^0.27.0",
        "react-use-measure": "^2.1.7",
        "scheduler": "^0.21.0",
        "suspend-react": "^0.1.3",
        "zustand": "^3.7.1"
      },
      "peerDependencies": {
        "expo": ">=43.0",
        "expo-asset": ">=8.4",
        "expo-file-system": ">=11.0",
        "expo-gl": ">=11.0",
        "react": ">=18 <19",
        "react-dom": ">=18 <19",
        "react-native": ">=0.64",
        "three": ">=0.133"
      },
      "peerDependenciesMeta": {
        "expo": {
          "optional": true
        },
        "expo-asset": {
          "optional": true
        },
        "expo-file-system": {
          "optional": true
        },
        "expo-gl": {
          "optional": true
        },
        "react-dom": {
          "optional": true
        },
        "react-native": {
          "optional": true
        }
      }
    },
    "node_modules/@react-three/postprocessing": {
      "version": "2.19.1",
      "resolved": "https://registry.npmjs.org/@react-three/postprocessing/-/postprocessing-2.19.1.tgz",
      "integrity": "sha512-7P25LOSToH/I6b3UipNK17IIFlX4FDUmWcaomfwu82+CzhXTOz8Fcc1ZXEZ7vFA/5Fr/2peNlXgXZJvoa+aCdA==",
      "license": "MIT",
      "dependencies": {
        "buffer": "^6.0.3",
        "maath": "^0.6.0",
        "n8ao": "^1.6.6",
        "postprocessing": "^6.32.1",
        "three-stdlib": "^2.23.4"
      },
      "peerDependencies": {
        "@react-three/fiber": "^8.0",
        "react": "^18.0",
        "three": ">= 0.138.0"
      }
    },
    "node_modules/@remotion/bundler": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/bundler/-/bundler-4.0.548.tgz",
      "integrity": "sha512-fuwDCSJaFEne1cuonzeTZIu6W01qpr2EJgNOfWpVh5tYGMa++814VBQAQbfy7lFQ2fSxw+KywXjXZ0hG4UYLOA==",
      "license": "SEE LICENSE IN LICENSE.md",
      "dependencies": {
        "@remotion/studio": "4.0.548",
        "@remotion/studio-shared": "4.0.548",
        "@remotion/timeline-utils": "4.0.548",
        "@rspack/core": "2.3.0",
        "@rspack/plugin-react-refresh": "2.0.2",
        "css-loader": "7.1.4",
        "esbuild": "0.28.1",
        "react-refresh": "0.18.0",
        "remotion": "4.0.548",
        "style-loader": "4.0.0",
        "webpack": "5.105.0"
      },
      "peerDependencies": {
        "react": ">=16.8.0",
        "react-dom": ">=16.8.0"
      }
    },
    "node_modules/@remotion/captions": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/captions/-/captions-4.0.548.tgz",
      "integrity": "sha512-FdICzkot2pMQO5lr6iDuBpPNNiO+BClUhXF81XKXgxwM61CAzDRydTd8GX6f8xQX/V1HJG8dXieqtsTyzVcisA==",
      "license": "MIT"
    },
    "node_modules/@remotion/cli": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/cli/-/cli-4.0.548.tgz",
      "integrity": "sha512-RxZN2fPA9cez3QbBBlFInEfbzb2w+fwK3aAS2TPrj6wFKKH7E807JVnd/xayIZ9WDgAJb2p+jhuC9sM7B7sPow==",
      "license": "SEE LICENSE IN LICENSE.md",
      "dependencies": {
        "@babel/parser": "7.24.1",
        "@remotion/bundler": "4.0.548",
        "@remotion/codemods": "4.0.548",
        "@remotion/licensing": "4.0.548",
        "@remotion/media-utils": "4.0.548",
        "@remotion/player": "4.0.548",
        "@remotion/renderer": "4.0.548",
        "@remotion/studio": "4.0.548",
        "@remotion/studio-protocol": "4.0.548",
        "@remotion/studio-server": "4.0.548",
        "@remotion/studio-shared": "4.0.548",
        "dotenv": "17.3.1",
        "mediabunny": "1.66.0",
        "minimist": "1.2.6",
        "prompts": "2.4.2",
        "remotion": "4.0.548",
        "semver": "7.5.3"
      },
      "bin": {
        "remotion": "remotion-cli.js",
        "remotionb": "remotionb-cli.js",
        "remotiond": "remotiond-cli.js"
      },
      "peerDependencies": {
        "@remotion/whisper-webgpu": "4.0.548",
        "react": ">=16.8.0",
        "react-dom": ">=16.8.0"
      },
      "peerDependenciesMeta": {
        "@remotion/whisper-webgpu": {
          "optional": true
        }
      }
    },
    "node_modules/@remotion/codemods": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/codemods/-/codemods-4.0.548.tgz",
      "integrity": "sha512-FrDmYLxfjLTEgsX+cSRcV6ZBp5D+jAA3lajENyfxbIflGwg5T8UzBa5/uAOwMmQYR3YNkgjbAx2x31Ffz7xGHg==",
      "license": "MIT",
      "dependencies": {
        "@babel/parser": "7.24.1",
        "@babel/types": "7.24.0",
        "@remotion/studio-protocol": "4.0.548",
        "@remotion/studio-shared": "4.0.548",
        "ast-types": "0.16.1",
        "recast": "0.23.21",
        "remotion": "4.0.548"
      }
    },
    "node_modules/@remotion/compositor-darwin-arm64": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/compositor-darwin-arm64/-/compositor-darwin-arm64-4.0.548.tgz",
      "integrity": "sha512-jFp1jnDhkGdGBhXiXaae6+iBXH5WEarhq26+gUqJGQ6JmGwx3n1fTp/LPWP0zllohlNfIdRvRs9RTONZoVhReQ==",
      "cpu": [
        "arm64"
      ],
      "license": "SEE LICENSE IN LICENSE.md",
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@remotion/compositor-darwin-x64": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/compositor-darwin-x64/-/compositor-darwin-x64-4.0.548.tgz",
      "integrity": "sha512-kNO08CRuAu8O39S6BnwMrVE+HiRnpuVsWaRQMJF1DZEBjFaWHmRc4VEewgxIw9AKHY2ToU3NXBY6Jl7dzQwx6Q==",
      "cpu": [
        "x64"
      ],
      "license": "SEE LICENSE IN LICENSE.md",
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@remotion/compositor-linux-arm64-gnu": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/compositor-linux-arm64-gnu/-/compositor-linux-arm64-gnu-4.0.548.tgz",
      "integrity": "sha512-9F8i364EIlxU0GpFIIQ7PJpqxJer97rNtEV0puxSkD3Z9TpO2ih8p/RURsp+maGNZkMJH4BHww783fuun2YRVw==",
      "cpu": [
        "arm64"
      ],
      "libc": [
        "glibc"
      ],
      "license": "SEE LICENSE IN LICENSE.md",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@remotion/compositor-linux-arm64-musl": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/compositor-linux-arm64-musl/-/compositor-linux-arm64-musl-4.0.548.tgz",
      "integrity": "sha512-aDOKCVfyQdohFNCG0DFShIAEadjU5uInQ4HzONe6/xH6SK7vD+fw/wimTqkyrHisrL2FE4ZNBwz8vC83BzohfQ==",
      "cpu": [
        "arm64"
      ],
      "libc": [
        "musl"
      ],
      "license": "SEE LICENSE IN LICENSE.md",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@remotion/compositor-linux-x64-gnu": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/compositor-linux-x64-gnu/-/compositor-linux-x64-gnu-4.0.548.tgz",
      "integrity": "sha512-5qIp1NQRvg8Asxk5sXtkSGKMWEdTjzsy28V2DmpzXDC3WJxB8SUd7eMEadzZChCDw3L6Ot9LPT8szqaiFGldYQ==",
      "cpu": [
        "x64"
      ],
      "libc": [
        "glibc"
      ],
      "license": "SEE LICENSE IN LICENSE.md",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@remotion/compositor-linux-x64-musl": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/compositor-linux-x64-musl/-/compositor-linux-x64-musl-4.0.548.tgz",
      "integrity": "sha512-PqKPZgvBw3l8EPmsYrd+Deovszsftn0DnkkybZGFpky3iG8rhV5G+Va/Wscz/0bJb9sZUyo6Cs3XVYkIHsmhpA==",
      "cpu": [
        "x64"
      ],
      "libc": [
        "musl"
      ],
      "license": "SEE LICENSE IN LICENSE.md",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@remotion/compositor-win32-x64-msvc": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/compositor-win32-x64-msvc/-/compositor-win32-x64-msvc-4.0.548.tgz",
      "integrity": "sha512-QVeamY7WcMrtW5JGohj7yehrEH7nWU5f2QaViFsDbcQVCn5iRCFbcS0QWFmt8e2D5Bx1g7aKvOnZ7lZL6LSA8w==",
      "cpu": [
        "x64"
      ],
      "license": "SEE LICENSE IN LICENSE.md",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@remotion/effects": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/effects/-/effects-4.0.548.tgz",
      "integrity": "sha512-RIyx0UUePIpGgGiGH6udK20dqDiA4CJlO0RbdOmqRste8Jh1YStCg+OgauXn9+X0MOOWwpy0oRd52UQCXOlebg==",
      "license": "SEE LICENSE IN LICENSE.md",
      "dependencies": {
        "remotion": "4.0.548"
      }
    },
    "node_modules/@remotion/elevenlabs": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/elevenlabs/-/elevenlabs-4.0.548.tgz",
      "integrity": "sha512-V7NQE9Hl6hY8+o7YNMApoAmMpcgubaEKXg5Ek8aIg8x3SO6EV+AF8iJi+obrQ+ZCioyuntHe+VrMDOPHzdcbyg==",
      "license": "MIT",
      "dependencies": {
        "@remotion/captions": "4.0.548",
        "zod": "4.6.7"
      }
    },
    "node_modules/@remotion/licensing": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/licensing/-/licensing-4.0.548.tgz",
      "integrity": "sha512-aVaEnz74SmCrNiUhvkpJfqNsJOCWrcq6owiBcwIvUFmBKkT0+fTFAnf8kxVViDOuO86ovKvrDX49UYCnMaTXLA==",
      "license": "MIT"
    },
    "node_modules/@remotion/media": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/media/-/media-4.0.548.tgz",
      "integrity": "sha512-+YrZHmcDOdABpTO3ypo6K2qKvWWs//lGglWZ00Yy9gXQfk89jQpIaNbE0NKgMzVZP8E4YLmzod4QX9NPL+o9YA==",
      "license": "SEE LICENSE IN LICENSE.md",
      "dependencies": {
        "mediabunny": "1.66.0",
        "remotion": "4.0.548",
        "zod": "4.6.7"
      },
      "peerDependencies": {
        "react": ">=16.8.0",
        "react-dom": ">=16.8.0"
      }
    },
    "node_modules/@remotion/media-utils": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/media-utils/-/media-utils-4.0.548.tgz",
      "integrity": "sha512-cNNoqXZUFhgeEOmiJU5vS5DXN0be4WPZXytMGG/hrG+vIcSDu8ugS5M44bliBt4agCQBhDoQZAO9E+9qFXASUg==",
      "license": "MIT",
      "dependencies": {
        "mediabunny": "1.66.0",
        "remotion": "4.0.548"
      },
      "peerDependencies": {
        "react": ">=16.8.0",
        "react-dom": ">=16.8.0"
      }
    },
    "node_modules/@remotion/openai-whisper": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/openai-whisper/-/openai-whisper-4.0.548.tgz",
      "integrity": "sha512-NxJO9/oeVsSUj5VH2vSH8ozMMVTG2bvien4LNY7v7lGSMeydONKJ+Wv7F8Rd+iPvwNizsRITSF9bIrrKX5/8kQ==",
      "license": "MIT",
      "dependencies": {
        "@remotion/captions": "4.0.548",
        "zod": "4.6.7"
      }
    },
    "node_modules/@remotion/paths": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/paths/-/paths-4.0.548.tgz",
      "integrity": "sha512-+3mUKwcT4uNrz/jWMQi2y7w6A0/R8MGXOPUYaxuaNFV3gqofbi5SlJGJzvCYqCd27Ikb+R+cvRguCuwvtkwVbg==",
      "license": "MIT",
      "dependencies": {
        "remotion": "4.0.548"
      }
    },
    "node_modules/@remotion/player": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/player/-/player-4.0.548.tgz",
      "integrity": "sha512-lfPS2591pULySIyxZQA8S2PVdzglFCHJjj0j03ko2IwjZ1U6pEp9R8LD78fn2MGhEF5ncLSnuDtUfYC5n7Uggg==",
      "license": "SEE LICENSE IN LICENSE.md",
      "dependencies": {
        "remotion": "4.0.548"
      },
      "peerDependencies": {
        "react": ">=16.8.0",
        "react-dom": ">=16.8.0"
      }
    },
    "node_modules/@remotion/renderer": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/renderer/-/renderer-4.0.548.tgz",
      "integrity": "sha512-vyajuOSKIzMET1yRRbEz5yvi082A9gIfNO4KW0oNzjB5SQbG4MjwcOoZ/NEcKSodGIbGHsnBrxgy2ApQTWM6Dw==",
      "license": "SEE LICENSE IN LICENSE.md",
      "dependencies": {
        "@remotion/licensing": "4.0.548",
        "@remotion/streaming": "4.0.548",
        "execa": "5.1.1",
        "remotion": "4.0.548",
        "source-map": "0.8.0",
        "ws": "8.21.0"
      },
      "optionalDependencies": {
        "@remotion/compositor-darwin-arm64": "4.0.548",
        "@remotion/compositor-darwin-x64": "4.0.548",
        "@remotion/compositor-linux-arm64-gnu": "4.0.548",
        "@remotion/compositor-linux-arm64-musl": "4.0.548",
        "@remotion/compositor-linux-x64-gnu": "4.0.548",
        "@remotion/compositor-linux-x64-musl": "4.0.548",
        "@remotion/compositor-win32-x64-msvc": "4.0.548"
      },
      "peerDependencies": {
        "react": ">=16.8.0",
        "react-dom": ">=16.8.0"
      }
    },
    "node_modules/@remotion/sdk": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/sdk/-/sdk-4.0.548.tgz",
      "integrity": "sha512-ySKy8ozFA8MF5Lo1EQ2Dvli0/EzNmDEJ0MMRwZADXqtxNmv6p40a5Iwb+488PzLbd7HPWBBQoWHA7vMXKwqiHQ==",
      "license": "SEE LICENSE IN LICENSE.md",
      "dependencies": {
        "@remotion/player": "4.0.548",
        "@remotion/studio-shared": "4.0.548",
        "remotion": "4.0.548"
      },
      "peerDependencies": {
        "react": ">=16.8.0",
        "react-dom": ">=16.8.0"
      }
    },
    "node_modules/@remotion/streaming": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/streaming/-/streaming-4.0.548.tgz",
      "integrity": "sha512-rYKIxH1xg3+4BrPDykteF29LlF0qJccVUyjX0W4qPdCvh3TPnaI0Ie0C61jeEl7dpyTmg56JtVoUD9pqTyyDMg==",
      "license": "MIT"
    },
    "node_modules/@remotion/studio": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/studio/-/studio-4.0.548.tgz",
      "integrity": "sha512-Q2WV8+IHfDRcgD3Ep3Ho3FvfXbCoACAcBLcC5X3WDlZRcNz01Zm8wNySBrbWoMgTOd852kt72W9snQp7PhghGQ==",
      "license": "MIT",
      "dependencies": {
        "@jridgewell/trace-mapping": "0.3.31",
        "@remotion/captions": "4.0.548",
        "@remotion/codemods": "4.0.548",
        "@remotion/effects": "4.0.548",
        "@remotion/elevenlabs": "4.0.548",
        "@remotion/media": "4.0.548",
        "@remotion/media-utils": "4.0.548",
        "@remotion/openai-whisper": "4.0.548",
        "@remotion/paths": "4.0.548",
        "@remotion/player": "4.0.548",
        "@remotion/renderer": "4.0.548",
        "@remotion/sdk": "4.0.548",
        "@remotion/studio-protocol": "4.0.548",
        "@remotion/studio-shared": "4.0.548",
        "@remotion/timeline-utils": "4.0.548",
        "@remotion/web-renderer": "4.0.548",
        "@remotion/zod-types": "4.0.548",
        "@tanstack/react-virtual": "3.14.9",
        "client-zip": "2.5.1",
        "mediabunny": "1.66.0",
        "memfs": "3.4.3",
        "open": "8.4.2",
        "prismjs": "1.30.0",
        "remotion": "4.0.548",
        "semver": "7.5.3",
        "zod": "4.6.7"
      },
      "peerDependencies": {
        "@remotion/video-matting": "4.0.548",
        "@remotion/whisper-webgpu": "4.0.548",
        "react": ">=16.8.0",
        "react-dom": ">=16.8.0"
      },
      "peerDependenciesMeta": {
        "@remotion/video-matting": {
          "optional": true
        },
        "@remotion/whisper-webgpu": {
          "optional": true
        }
      }
    },
    "node_modules/@remotion/studio-protocol": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/studio-protocol/-/studio-protocol-4.0.548.tgz",
      "integrity": "sha512-zUrOgV0i+VACEc9ujDjaVb5VgpmoiduI1tp9qZmhPreGLFk/+paqWZTPEWWEF7/2Hn3FafW5XyPUT1gUfgwNmw==",
      "license": "SEE LICENSE IN LICENSE.md",
      "dependencies": {
        "zod": "4.6.7"
      }
    },
    "node_modules/@remotion/studio-server": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/studio-server/-/studio-server-4.0.548.tgz",
      "integrity": "sha512-McMFwnQ1eM8BbSvX1tsLkl8wPZiUT4l/u07WRxGO5nhFwooHFTbdQTEddXsnFJULmqSDMf1svRcxQG6L3+L7mw==",
      "license": "MIT",
      "dependencies": {
        "@babel/parser": "7.24.1",
        "@babel/types": "7.24.0",
        "@remotion/bundler": "4.0.548",
        "@remotion/codemods": "4.0.548",
        "@remotion/renderer": "4.0.548",
        "@remotion/studio-protocol": "4.0.548",
        "@remotion/studio-shared": "4.0.548",
        "@svgr/core": "8.1.0",
        "@svgr/plugin-jsx": "8.1.0",
        "kiwi-schema": "0.5.0",
        "memfs": "3.4.3",
        "open": "8.4.2",
        "recast": "0.23.21",
        "remotion": "4.0.548",
        "semver": "7.5.3",
        "zod": "4.6.7"
      }
    },
    "node_modules/@remotion/studio-shared": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/studio-shared/-/studio-shared-4.0.548.tgz",
      "integrity": "sha512-JdXlypP5AK9+9KR9iSXGv+ELksVdSIv3QPB0HqJrhbYpvgLWa7/0YEeMV4xz5e34KTqGzVnkd258XpgqKyizSw==",
      "license": "MIT",
      "dependencies": {
        "remotion": "4.0.548"
      }
    },
    "node_modules/@remotion/three": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/three/-/three-4.0.548.tgz",
      "integrity": "sha512-6svPBJbs2KUJJIKg3s7EKZJhb5Frmy1XbwJYck2LM3BB1nUQKbADMQC0WsqCaisUu5ag1XdkPGqibiU0nu6iiw==",
      "license": "MIT",
      "dependencies": {
        "remotion": "4.0.548"
      },
      "peerDependencies": {
        "@react-three/fiber": ">=8.0.0",
        "react": ">=16.8.0",
        "react-dom": ">=16.8.0",
        "remotion": "4.0.548",
        "three": ">=0.137.0"
      }
    },
    "node_modules/@remotion/timeline-utils": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/timeline-utils/-/timeline-utils-4.0.548.tgz",
      "integrity": "sha512-bc9NTpciek3fLP+wY1XzYUXuFaj3OWGwNWWNQeBG/zbkZezZn65FOf+YbUBMnsZDBN0+ghg3VXC8IaRODT0H+A==",
      "license": "MIT",
      "dependencies": {
        "mediabunny": "1.66.0",
        "remotion": "4.0.548"
      }
    },
    "node_modules/@remotion/web-renderer": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/web-renderer/-/web-renderer-4.0.548.tgz",
      "integrity": "sha512-8HS5+O+zhyE5rKRUobFMGyR2/zDXdnR8+Om7+zwrXFUsVEcNu9Iq+9r1rFJDGJJJjJN2YPznZ+G9inKRx9VsPg==",
      "license": "SEE LICENSE IN LICENSE.md",
      "dependencies": {
        "@mediabunny/aac-encoder": "1.66.0",
        "@mediabunny/flac-encoder": "1.66.0",
        "@mediabunny/mp3-encoder": "1.66.0",
        "@remotion/licensing": "4.0.548",
        "mediabunny": "1.66.0",
        "remotion": "4.0.548"
      },
      "peerDependencies": {
        "react": ">=18.0.0",
        "react-dom": ">=18.0.0"
      }
    },
    "node_modules/@remotion/zod-types": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/@remotion/zod-types/-/zod-types-4.0.548.tgz",
      "integrity": "sha512-xakoYGpxP5f6fAmRC05UEjAFTnhY5AB3L5FeX0K0Od6dM3+9wvH7hw8qSME5m616Hb0C/5JG30gf2EB0yJBScQ==",
      "license": "MIT",
      "dependencies": {
        "remotion": "4.0.548"
      }
    },
    "node_modules/@rspack/binding": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding/-/binding-2.3.0.tgz",
      "integrity": "sha512-rh9S5xvGVs73gdqMDMYXi3SHUfCWIChlL7a8zaYF8+1HLtIgdMyxa100f1ifAKlr8VoyFUv3xrfGLBaoxwjU5g==",
      "license": "MIT",
      "optionalDependencies": {
        "@rspack/binding-darwin-arm64": "2.3.0",
        "@rspack/binding-darwin-x64": "2.3.0",
        "@rspack/binding-linux-arm64-gnu": "2.3.0",
        "@rspack/binding-linux-arm64-musl": "2.3.0",
        "@rspack/binding-linux-ppc64-gnu": "2.3.0",
        "@rspack/binding-linux-riscv64-gnu": "2.3.0",
        "@rspack/binding-linux-riscv64-musl": "2.3.0",
        "@rspack/binding-linux-s390x-gnu": "2.3.0",
        "@rspack/binding-linux-x64-gnu": "2.3.0",
        "@rspack/binding-linux-x64-musl": "2.3.0",
        "@rspack/binding-wasm32-wasi": "2.3.0",
        "@rspack/binding-win32-arm64-msvc": "2.3.0",
        "@rspack/binding-win32-ia32-msvc": "2.3.0",
        "@rspack/binding-win32-x64-msvc": "2.3.0"
      }
    },
    "node_modules/@rspack/binding-darwin-arm64": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-darwin-arm64/-/binding-darwin-arm64-2.3.0.tgz",
      "integrity": "sha512-raUm1V29xRm1fPaS2R2qK4Yw5PGo3xooK6Fz2rt74pjJ+UhEUT4ED/8A9Qyf/YW16aMUl58eS5prtth8+UaJSQ==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@rspack/binding-darwin-x64": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-darwin-x64/-/binding-darwin-x64-2.3.0.tgz",
      "integrity": "sha512-Mi7WUDMvYL14607lzOMkFYiu/NmXIeazVKJd/HmCsPu9H8aUpyf71RcbIY0otCfmpvjX2ZFJ5GrXM1VbYCAxKg==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@rspack/binding-linux-arm64-gnu": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-linux-arm64-gnu/-/binding-linux-arm64-gnu-2.3.0.tgz",
      "integrity": "sha512-4qHSxhLkjz6Y2r8nW72IyW0sVC1TglNz5198YFEvokQ/O356mwVk3bCS/yz3IdwPu6v4sXylLDB8cEudRoeKwg==",
      "cpu": [
        "arm64"
      ],
      "libc": [
        "glibc"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rspack/binding-linux-arm64-musl": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-linux-arm64-musl/-/binding-linux-arm64-musl-2.3.0.tgz",
      "integrity": "sha512-YKbmMCK7RS9YOUKYx2j6hretwv0mPHOQnD2UStDITMAnhsidn63teEyUt5404U53u+tEvyK8toQqqHFbtA/aZQ==",
      "cpu": [
        "arm64"
      ],
      "libc": [
        "musl"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rspack/binding-linux-ppc64-gnu": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-linux-ppc64-gnu/-/binding-linux-ppc64-gnu-2.3.0.tgz",
      "integrity": "sha512-8hI1CiQTQiBxfFevf1jsFoP2PL4jv9Vc4oUG9Q4ryF+xBwqmKSOLgb0MTgiHz0lQ0jg4hbVcb5fR3ZgK0f3lDg==",
      "cpu": [
        "ppc64"
      ],
      "libc": [
        "glibc"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rspack/binding-linux-riscv64-gnu": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-linux-riscv64-gnu/-/binding-linux-riscv64-gnu-2.3.0.tgz",
      "integrity": "sha512-kzXFRjvfQkFd14/zyVG+xNnEurVZPQA1aKL/OcKeIW4niqU13RdIGMbGQ2M8SBfPBbL92ze//CZIiBlz8kZIbg==",
      "cpu": [
        "riscv64"
      ],
      "libc": [
        "glibc"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rspack/binding-linux-riscv64-musl": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-linux-riscv64-musl/-/binding-linux-riscv64-musl-2.3.0.tgz",
      "integrity": "sha512-ATJC0MwQmkC+wFyoUtpklemROUaW1IRpf7M6depLaiZXuVN8bx0IMFr/iCL1YBLf5+38NBAXsGwO3/bqYxmdQQ==",
      "cpu": [
        "riscv64"
      ],
      "libc": [
        "musl"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rspack/binding-linux-s390x-gnu": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-linux-s390x-gnu/-/binding-linux-s390x-gnu-2.3.0.tgz",
      "integrity": "sha512-MWGDa/JKwXNwJiZM/A7Iy4Js7IrEmWExjPefGDFhWmozGJ5BsKdnvD4q3Kb/YfQ+X++LJR5q1o9MkACpdOu/Bw==",
      "cpu": [
        "s390x"
      ],
      "libc": [
        "glibc"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rspack/binding-linux-x64-gnu": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-linux-x64-gnu/-/binding-linux-x64-gnu-2.3.0.tgz",
      "integrity": "sha512-XxyrjQXvIjxWIct9ceKUBZdeBbNfZ6OkyAKU62xKuyLCyKiwg7M9LhXvKKfvVyFkK7n10a6t/KeIV8+k+kREoQ==",
      "cpu": [
        "x64"
      ],
      "libc": [
        "glibc"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rspack/binding-linux-x64-musl": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-linux-x64-musl/-/binding-linux-x64-musl-2.3.0.tgz",
      "integrity": "sha512-XFY3Ayqpb/j9J9npTtOOa8woswCBDZxWfVUkirxxkvHTEk9eAP3/ABd4wxwRuGQuBFf91Emew/g0K/KpFbyH3Q==",
      "cpu": [
        "x64"
      ],
      "libc": [
        "musl"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rspack/binding-wasm32-wasi": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-wasm32-wasi/-/binding-wasm32-wasi-2.3.0.tgz",
      "integrity": "sha512-d24u2ShgaRE2DipdiuVvZMZKjSse1LpLeHqs5wqm1q8S9MW6sjE2GwlIErXSKuNymSqf0YlaN/11jjxLb2x2qA==",
      "cpu": [
        "wasm32"
      ],
      "license": "MIT",
      "optional": true,
      "dependencies": {
        "@emnapi/core": "1.11.3",
        "@emnapi/runtime": "1.11.3",
        "@napi-rs/wasm-runtime": "1.1.6"
      }
    },
    "node_modules/@rspack/binding-win32-arm64-msvc": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-win32-arm64-msvc/-/binding-win32-arm64-msvc-2.3.0.tgz",
      "integrity": "sha512-foalqSBgpsAPCOLd4zxALB7s06uu1YEa7p74rknv2OciF/kd9bGN4tPIpkTTgYPd2Q6KFpae/Vq8zxPSQFDHRA==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rspack/binding-win32-ia32-msvc": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-win32-ia32-msvc/-/binding-win32-ia32-msvc-2.3.0.tgz",
      "integrity": "sha512-RVoGgdW0GsWa0fsrqRYQ4JkCLViS/RGqd8gzqgMDmtdyrhHV/bvGiTPYIRYMJPWk9zBhaxA6RAAip3fjKdga8g==",
      "cpu": [
        "ia32"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rspack/binding-win32-x64-msvc": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/binding-win32-x64-msvc/-/binding-win32-x64-msvc-2.3.0.tgz",
      "integrity": "sha512-gZyb4zPz8WfGbPLMscY7TX8Y1SDBvQdhHF/Gq1nzt3JEHqYFeZJrQHl0C8atH+PrDK5l7d+lY/qRwfuE+qeJ5A==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rspack/core": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/@rspack/core/-/core-2.3.0.tgz",
      "integrity": "sha512-1zylQSMl3xo1f57ZqJMHAoVddRv1BSvpQQVIgWjP51AGhLyeHTAfEf0mphb0wb0bOUf5EujpvvO592X9GMf2qQ==",
      "license": "MIT",
      "dependencies": {
        "@rspack/binding": "2.3.0"
      },
      "engines": {
        "node": "^20.19.0 || >=22.12.0"
      },
      "peerDependencies": {
        "@module-federation/runtime-tools": "^0.24.1 || ^2.0.0",
        "@swc/helpers": "^0.5.23"
      },
      "peerDependenciesMeta": {
        "@module-federation/runtime-tools": {
          "optional": true
        },
        "@swc/helpers": {
          "optional": true
        }
      }
    },
    "node_modules/@rspack/plugin-react-refresh": {
      "version": "2.0.2",
      "resolved": "https://registry.npmjs.org/@rspack/plugin-react-refresh/-/plugin-react-refresh-2.0.2.tgz",
      "integrity": "sha512-dGNZiCxQxgAUI9sah7gd8u+O7OJZRCmqtEJNDOd8xW5RqcieC86F7p5qcShyw6onH5pKf57evpr2VjGbaFGkZg==",
      "license": "MIT",
      "peerDependencies": {
        "@rspack/core": "^2.0.0",
        "react-refresh": ">=0.10.0 <1.0.0"
      },
      "peerDependenciesMeta": {
        "@rspack/core": {
          "optional": true
        }
      }
    },
    "node_modules/@svgr/babel-plugin-add-jsx-attribute": {
      "version": "8.0.0",
      "resolved": "https://registry.npmjs.org/@svgr/babel-plugin-add-jsx-attribute/-/babel-plugin-add-jsx-attribute-8.0.0.tgz",
      "integrity": "sha512-b9MIk7yhdS1pMCZM8VeNfUlSKVRhsHZNMl5O9SfaX0l0t5wjdgu4IDzGB8bpnGBBOjGST3rRFVsaaEtI4W6f7g==",
      "license": "MIT",
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/gregberge"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@svgr/babel-plugin-remove-jsx-attribute": {
      "version": "8.0.0",
      "resolved": "https://registry.npmjs.org/@svgr/babel-plugin-remove-jsx-attribute/-/babel-plugin-remove-jsx-attribute-8.0.0.tgz",
      "integrity": "sha512-BcCkm/STipKvbCl6b7QFrMh/vx00vIP63k2eM66MfHJzPr6O2U0jYEViXkHJWqXqQYjdeA9cuCl5KWmlwjDvbA==",
      "license": "MIT",
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/gregberge"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@svgr/babel-plugin-remove-jsx-empty-expression": {
      "version": "8.0.0",
      "resolved": "https://registry.npmjs.org/@svgr/babel-plugin-remove-jsx-empty-expression/-/babel-plugin-remove-jsx-empty-expression-8.0.0.tgz",
      "integrity": "sha512-5BcGCBfBxB5+XSDSWnhTThfI9jcO5f0Ai2V24gZpG+wXF14BzwxxdDb4g6trdOux0rhibGs385BeFMSmxtS3uA==",
      "license": "MIT",
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/gregberge"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@svgr/babel-plugin-replace-jsx-attribute-value": {
      "version": "8.0.0",
      "resolved": "https://registry.npmjs.org/@svgr/babel-plugin-replace-jsx-attribute-value/-/babel-plugin-replace-jsx-attribute-value-8.0.0.tgz",
      "integrity": "sha512-KVQ+PtIjb1BuYT3ht8M5KbzWBhdAjjUPdlMtpuw/VjT8coTrItWX6Qafl9+ji831JaJcu6PJNKCV0bp01lBNzQ==",
      "license": "MIT",
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/gregberge"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@svgr/babel-plugin-svg-dynamic-title": {
      "version": "8.0.0",
      "resolved": "https://registry.npmjs.org/@svgr/babel-plugin-svg-dynamic-title/-/babel-plugin-svg-dynamic-title-8.0.0.tgz",
      "integrity": "sha512-omNiKqwjNmOQJ2v6ge4SErBbkooV2aAWwaPFs2vUY7p7GhVkzRkJ00kILXQvRhA6miHnNpXv7MRnnSjdRjK8og==",
      "license": "MIT",
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/gregberge"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@svgr/babel-plugin-svg-em-dimensions": {
      "version": "8.0.0",
      "resolved": "https://registry.npmjs.org/@svgr/babel-plugin-svg-em-dimensions/-/babel-plugin-svg-em-dimensions-8.0.0.tgz",
      "integrity": "sha512-mURHYnu6Iw3UBTbhGwE/vsngtCIbHE43xCRK7kCw4t01xyGqb2Pd+WXekRRoFOBIY29ZoOhUCTEweDMdrjfi9g==",
      "license": "MIT",
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/gregberge"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@svgr/babel-plugin-transform-react-native-svg": {
      "version": "8.1.0",
      "resolved": "https://registry.npmjs.org/@svgr/babel-plugin-transform-react-native-svg/-/babel-plugin-transform-react-native-svg-8.1.0.tgz",
      "integrity": "sha512-Tx8T58CHo+7nwJ+EhUwx3LfdNSG9R2OKfaIXXs5soiy5HtgoAEkDay9LIimLOcG8dJQH1wPZp/cnAv6S9CrR1Q==",
      "license": "MIT",
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/gregberge"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@svgr/babel-plugin-transform-svg-component": {
      "version": "8.0.0",
      "resolved": "https://registry.npmjs.org/@svgr/babel-plugin-transform-svg-component/-/babel-plugin-transform-svg-component-8.0.0.tgz",
      "integrity": "sha512-DFx8xa3cZXTdb/k3kfPeaixecQLgKh5NVBMwD0AQxOzcZawK4oo1Jh9LbrcACUivsCA7TLG8eeWgrDXjTMhRmw==",
      "license": "MIT",
      "engines": {
        "node": ">=12"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/gregberge"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@svgr/babel-preset": {
      "version": "8.1.0",
      "resolved": "https://registry.npmjs.org/@svgr/babel-preset/-/babel-preset-8.1.0.tgz",
      "integrity": "sha512-7EYDbHE7MxHpv4sxvnVPngw5fuR6pw79SkcrILHJ/iMpuKySNCl5W1qcwPEpU+LgyRXOaAFgH0KhwD18wwg6ug==",
      "license": "MIT",
      "dependencies": {
        "@svgr/babel-plugin-add-jsx-attribute": "8.0.0",
        "@svgr/babel-plugin-remove-jsx-attribute": "8.0.0",
        "@svgr/babel-plugin-remove-jsx-empty-expression": "8.0.0",
        "@svgr/babel-plugin-replace-jsx-attribute-value": "8.0.0",
        "@svgr/babel-plugin-svg-dynamic-title": "8.0.0",
        "@svgr/babel-plugin-svg-em-dimensions": "8.0.0",
        "@svgr/babel-plugin-transform-react-native-svg": "8.1.0",
        "@svgr/babel-plugin-transform-svg-component": "8.0.0"
      },
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/gregberge"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@svgr/core": {
      "version": "8.1.0",
      "resolved": "https://registry.npmjs.org/@svgr/core/-/core-8.1.0.tgz",
      "integrity": "sha512-8QqtOQT5ACVlmsvKOJNEaWmRPmcojMOzCz4Hs2BGG/toAp/K38LcsMRyLp349glq5AzJbCEeimEoxaX6v/fLrA==",
      "license": "MIT",
      "dependencies": {
        "@babel/core": "^7.21.3",
        "@svgr/babel-preset": "8.1.0",
        "camelcase": "^6.2.0",
        "cosmiconfig": "^8.1.3",
        "snake-case": "^3.0.4"
      },
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/gregberge"
      }
    },
    "node_modules/@svgr/hast-util-to-babel-ast": {
      "version": "8.0.0",
      "resolved": "https://registry.npmjs.org/@svgr/hast-util-to-babel-ast/-/hast-util-to-babel-ast-8.0.0.tgz",
      "integrity": "sha512-EbDKwO9GpfWP4jN9sGdYwPBU0kdomaPIL2Eu4YwmgP+sJeXT+L7bMwJUBnhzfH8Q2qMBqZ4fJwpCyYsAN3mt2Q==",
      "license": "MIT",
      "dependencies": {
        "@babel/types": "^7.21.3",
        "entities": "^4.4.0"
      },
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/gregberge"
      }
    },
    "node_modules/@svgr/plugin-jsx": {
      "version": "8.1.0",
      "resolved": "https://registry.npmjs.org/@svgr/plugin-jsx/-/plugin-jsx-8.1.0.tgz",
      "integrity": "sha512-0xiIyBsLlr8quN+WyuxooNW9RJ0Dpr8uOnH/xrCVO8GLUcwHISwj1AG0k+LFzteTkAA0GbX0kj9q6Dk70PTiPA==",
      "license": "MIT",
      "dependencies": {
        "@babel/core": "^7.21.3",
        "@svgr/babel-preset": "8.1.0",
        "@svgr/hast-util-to-babel-ast": "8.0.0",
        "svg-parser": "^2.0.4"
      },
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/gregberge"
      },
      "peerDependencies": {
        "@svgr/core": "*"
      }
    },
    "node_modules/@tanstack/react-virtual": {
      "version": "3.14.9",
      "resolved": "https://registry.npmjs.org/@tanstack/react-virtual/-/react-virtual-3.14.9.tgz",
      "integrity": "sha512-qZyr0FZDP8rDC4WBhsryIZmAd9bveJvFGUJJtskWaew6/0dTRS6wZxnR6VQ5bY2KwL3LjerrHqQLk3a0GKcPXQ==",
      "license": "MIT",
      "dependencies": {
        "@tanstack/virtual-core": "3.17.7"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/tannerlinsley"
      },
      "peerDependencies": {
        "react": "^16.8.0 || ^17.0.0 || ^18.0.0 || ^19.0.0",
        "react-dom": "^16.8.0 || ^17.0.0 || ^18.0.0 || ^19.0.0"
      }
    },
    "node_modules/@tanstack/virtual-core": {
      "version": "3.17.7",
      "resolved": "https://registry.npmjs.org/@tanstack/virtual-core/-/virtual-core-3.17.7.tgz",
      "integrity": "sha512-bp+v10y65sp2H7WpWfIMyxTNfl8ZVfxFTLRjPIFRryi6FV/J33z4IS53WO4pTk36KlvJ4iLiQz+oaydDC1xbcA==",
      "license": "MIT",
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/tannerlinsley"
      }
    },
    "node_modules/@tweenjs/tween.js": {
      "version": "23.1.3",
      "resolved": "https://registry.npmjs.org/@tweenjs/tween.js/-/tween.js-23.1.3.tgz",
      "integrity": "sha512-vJmvvwFxYuGnF2axRtPYocag6Clbb5YS7kLL+SO/TeVFzHqDIWrNKYtcsPMibjDx9O+bu+psAy9NKfWklassUA==",
      "license": "MIT"
    },
    "node_modules/@tybys/wasm-util": {
      "version": "0.10.5",
      "resolved": "https://registry.npmjs.org/@tybys/wasm-util/-/wasm-util-0.10.5.tgz",
      "integrity": "sha512-dOGOPxlaNV+G046mZzN+9C0dAcQZeSKcXiVaM0TYy/LM4ttTmgSBDxYfovcYI8Em3+eAbiAYpvWLOv8+ZVRJKA==",
      "license": "MIT",
      "optional": true,
      "dependencies": {
        "tslib": "^2.4.0"
      }
    },
    "node_modules/@types/dom-mediacapture-transform": {
      "version": "0.1.12",
      "resolved": "https://registry.npmjs.org/@types/dom-mediacapture-transform/-/dom-mediacapture-transform-0.1.12.tgz",
      "integrity": "sha512-d7/QsLRwF864A5mgIM/YrfiglHoYn7zgCcAoJgW404r+2DwnNr7EBbLnCWpmOMgH8y0te73L1AV6H1bmauaWFw==",
      "license": "MIT",
      "dependencies": {
        "@types/dom-webcodecs": "*"
      }
    },
    "node_modules/@types/dom-webcodecs": {
      "version": "0.1.13",
      "resolved": "https://registry.npmjs.org/@types/dom-webcodecs/-/dom-webcodecs-0.1.13.tgz",
      "integrity": "sha512-O5hkiFIcjjszPIYyUSyvScyvrBoV3NOEEZx/pMlsu44TKzWNkLVBBxnxJz42in5n3QIolYOcBYFCPZZ0h8SkwQ==",
      "license": "MIT"
    },
    "node_modules/@types/draco3d": {
      "version": "1.4.10",
      "resolved": "https://registry.npmjs.org/@types/draco3d/-/draco3d-1.4.10.tgz",
      "integrity": "sha512-AX22jp8Y7wwaBgAixaSvkoG4M/+PlAcm3Qs4OW8yT9DM4xUpWKeFhLueTAyZF39pviAdcDdeJoACapiAceqNcw==",
      "license": "MIT"
    },
    "node_modules/@types/eslint": {
      "version": "9.6.1",
      "resolved": "https://registry.npmjs.org/@types/eslint/-/eslint-9.6.1.tgz",
      "integrity": "sha512-FXx2pKgId/WyYo2jXw63kk7/+TY7u7AziEJxJAnSFzHlqTAS3Ync6SvgYAN/k4/PQpnnVuzoMuVnByKK2qp0ag==",
      "license": "MIT",
      "dependencies": {
        "@types/estree": "*",
        "@types/json-schema": "*"
      }
    },
    "node_modules/@types/eslint-scope": {
      "version": "3.7.7",
      "resolved": "https://registry.npmjs.org/@types/eslint-scope/-/eslint-scope-3.7.7.tgz",
      "integrity": "sha512-MzMFlSLBqNF2gcHWO0G1vP/YQyfvrxZ0bF+u7mzUdZ1/xK4A4sru+nraZz5i3iEIk1l1uyicaDVTB4QbbEkAYg==",
      "license": "MIT",
      "dependencies": {
        "@types/eslint": "*",
        "@types/estree": "*"
      }
    },
    "node_modules/@types/estree": {
      "version": "1.0.11",
      "resolved": "https://registry.npmjs.org/@types/estree/-/estree-1.0.11.tgz",
      "integrity": "sha512-YBdNe5JcjYR0sPhJW1QIeRCmI11YhYvaRuGCs9+WCeTTb+Yhb2BE2XMe5/wAqF10FK5g3+q1PDhQABfT7aX0gg==",
      "license": "MIT"
    },
    "node_modules/@types/json-schema": {
      "version": "7.0.15",
      "resolved": "https://registry.npmjs.org/@types/json-schema/-/json-schema-7.0.15.tgz",
      "integrity": "sha512-5+fP8P8MFNC+AyZCDxrB2pkZFPGzqQWUzpSeuuVLvm8VMcorNYavBqoFcxK8bQz4Qsbn4oUEEem4wDLfcysGHA==",
      "license": "MIT"
    },
    "node_modules/@types/node": {
      "version": "22.20.7",
      "resolved": "https://registry.npmjs.org/@types/node/-/node-22.20.7.tgz",
      "integrity": "sha512-F/Mcc4pD3YwXQCG50hb8BjB5RmrOere6hge7n2XHf0V8tpkZOVEjwYv9Ql7n0MpMn8Bv7+q12P9w6UHsBm0Sfw==",
      "license": "MIT",
      "dependencies": {
        "undici-types": "~6.21.0"
      }
    },
    "node_modules/@types/offscreencanvas": {
      "version": "2019.7.3",
      "resolved": "https://registry.npmjs.org/@types/offscreencanvas/-/offscreencanvas-2019.7.3.tgz",
      "integrity": "sha512-ieXiYmgSRXUDeOntE1InxjWyvEelZGP63M+cGuquuRLuIKKT1osnkXjxev9B7d1nXSug5vpunx+gNlbVxMlC9A==",
      "license": "MIT"
    },
    "node_modules/@types/react": {
      "version": "19.3.3",
      "resolved": "https://registry.npmjs.org/@types/react/-/react-19.3.3.tgz",
      "integrity": "sha512-K8uWpJc4teiuOPdiP1umjeA9rGMgVPiXuoL66fcS1QlwBT1WMqY8PORmub9FadopIs+RCW6siYEs7Lpq+vDlog==",
      "license": "MIT",
      "dependencies": {
        "csstype": "^3.2.2"
      }
    },
    "node_modules/@types/react-reconciler": {
      "version": "0.26.7",
      "resolved": "https://registry.npmjs.org/@types/react-reconciler/-/react-reconciler-0.26.7.tgz",
      "integrity": "sha512-mBDYl8x+oyPX/VBb3E638N0B7xG+SPk/EAMcVPeexqus/5aTpTphQi0curhhshOqRrc9t6OPoJfEUkbymse/lQ==",
      "license": "MIT",
      "dependencies": {
        "@types/react": "*"
      }
    },
    "node_modules/@types/stats.js": {
      "version": "0.17.4",
      "resolved": "https://registry.npmjs.org/@types/stats.js/-/stats.js-0.17.4.tgz",
      "integrity": "sha512-jIBvWWShCvlBqBNIZt0KAshWpvSjhkwkEu4ZUcASoAvhmrgAUI2t1dXrjSL4xXVLB4FznPrIsX3nKXFl/Dt4vA==",
      "license": "MIT"
    },
    "node_modules/@types/three": {
      "version": "0.187.0",
      "resolved": "https://registry.npmjs.org/@types/three/-/three-0.187.0.tgz",
      "integrity": "sha512-v+vKNarUtk4n2QRZ4+CN5ygMM0ARUjXjIQl0R/unMUfmStFeVqGbgqarbrpoGTXRZoulSH16ePrVJVxPJEbMUA==",
      "license": "MIT",
      "dependencies": {
        "@dimforge/rapier3d-compat": "~0.12.0",
        "@tweenjs/tween.js": "~23.1.3",
        "@types/stats.js": "*",
        "@types/webxr": ">=0.5.17",
        "fflate": "~0.8.3",
        "meshoptimizer": "~1.1.1"
      }
    },
    "node_modules/@types/webxr": {
      "version": "0.5.24",
      "resolved": "https://registry.npmjs.org/@types/webxr/-/webxr-0.5.24.tgz",
      "integrity": "sha512-h8fgEd/DpoS9CBrjEQXR+dIDraopAEfu4wYVNY2tEPwk60stPWhvZMf4Foo5FakuQ7HFZoa8WceaWFervK2Ovg==",
      "license": "MIT"
    },
    "node_modules/@typescript/typescript-aix-ppc64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-aix-ppc64/-/typescript-aix-ppc64-7.0.2.tgz",
      "integrity": "sha512-MTKKkWB7p/0E9xi1d1tHtZ5PiLkGEMIq88pK2CubZjOsLtYTLqhgIgi6zepFa+9GHZ6h05NMCkQxGKiPXMxXtQ==",
      "cpu": [
        "ppc64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "aix"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-darwin-arm64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-darwin-arm64/-/typescript-darwin-arm64-7.0.2.tgz",
      "integrity": "sha512-gowzar9MwS/aRWp6f3a4KUqzRjAZjOsmGNCM6LcTgXum+dBfgsBVMN+AgvOCCbguXyick6LJhpBszxMebJ8syA==",
      "cpu": [
        "arm64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-darwin-x64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-darwin-x64/-/typescript-darwin-x64-7.0.2.tgz",
      "integrity": "sha512-SZ9xZInqApNlNGc9s0W1VSsktYSOe9cFqNOIqmN1Gs8SmkjKZYFt017G4VwPxASInODuAdbTW7sXiFUf893RgA==",
      "cpu": [
        "x64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-freebsd-arm64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-freebsd-arm64/-/typescript-freebsd-arm64-7.0.2.tgz",
      "integrity": "sha512-W5NH4y/J0plIIS5b2xvTEkU7JFxyqdMAOgf+Ilhl0vHQXKO5dZoxd+C/jEtq56c4F3wk71RB4BMRQ2XdI+bwYQ==",
      "cpu": [
        "arm64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-freebsd-x64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-freebsd-x64/-/typescript-freebsd-x64-7.0.2.tgz",
      "integrity": "sha512-UMGDx5sTpzNw3WiPebH7l90IWfJggEd+egHt/q6p7/Cm3zqoV7VxkGXt+3DxPIw8CcmvAB0j3sVVfbhX+M4Tpw==",
      "cpu": [
        "x64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-linux-arm": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-linux-arm/-/typescript-linux-arm-7.0.2.tgz",
      "integrity": "sha512-gffT3xPz9sR7j/YJExkyPntrI0P2EP9XbOyWzth2/Gs0RstK+90RBcO0ncXoXy/beYll1SXw846Nf2zdnEz0QQ==",
      "cpu": [
        "arm"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-linux-arm64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-linux-arm64/-/typescript-linux-arm64-7.0.2.tgz",
      "integrity": "sha512-Qh4eU4/y3yDjnfjjyPYihMj5/ODIlmt+Bzu17OI+fiSRDW57QmU5SiN63exPRNJPKUzcc1INa1NXdrJ+MqHjUQ==",
      "cpu": [
        "arm64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-linux-loong64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-linux-loong64/-/typescript-linux-loong64-7.0.2.tgz",
      "integrity": "sha512-uEHck9i8hoAzXPiYRib1O7miOnz23SxIeVl6F4LXox+qov1K35jHcEW6VHKvZI+pyvl7fZEP4MCU5LYvIq1GuQ==",
      "cpu": [
        "loong64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-linux-mips64el": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-linux-mips64el/-/typescript-linux-mips64el-7.0.2.tgz",
      "integrity": "sha512-R4KvAMnE43W5Qeqb0Ly56O3mWMWIAgsMyz36DCaycd5nbg/9kzm0liw3JocfRqyJY0KPmzFjbswozXyW0DnIYA==",
      "cpu": [
        "mips64el"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-linux-ppc64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-linux-ppc64/-/typescript-linux-ppc64-7.0.2.tgz",
      "integrity": "sha512-DORx5b3sd/4S7eayxm4FQv+A7CrkUIGRaHiwI8oiHTAI1fAPWhF4J0vAlkC8biAlHSVVwxMQ3tjZ2/DVbnQiiA==",
      "cpu": [
        "ppc64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-linux-riscv64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-linux-riscv64/-/typescript-linux-riscv64-7.0.2.tgz",
      "integrity": "sha512-wf0jqEDOjrPRnKwYRyyJDRo11KMbvMFrU+q4zqKyChODBzvlkbhNQfKvLxQCcwTpdDaXSHZTVuh0JoCrKCUMHQ==",
      "cpu": [
        "riscv64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-linux-s390x": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-linux-s390x/-/typescript-linux-s390x-7.0.2.tgz",
      "integrity": "sha512-IkwJc3L7yhytWd/ewjyxNDfOmswCm9GWMJT/ue/dU4aZNbwZeYAetq42VyLmsmSjvoX7z74X6ZaYCtzAr0EuGw==",
      "cpu": [
        "s390x"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-linux-x64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-linux-x64/-/typescript-linux-x64-7.0.2.tgz",
      "integrity": "sha512-EYdf2cNg7rgCWJnxCdJ+F3V39O8ihb37eHAu1LK8oAFizgTQbPOK7zHHXbPt8rX24COqODXeI3sIf0fCXG7H/A==",
      "cpu": [
        "x64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-netbsd-arm64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-netbsd-arm64/-/typescript-netbsd-arm64-7.0.2.tgz",
      "integrity": "sha512-+polYF4MF04aPpO5FTkHran9yUQDSXqy5GiSDKpsll5jy3l3+g9QLhpf39T+ePtefhXLOGrLl0QIjkQP6VnelA==",
      "cpu": [
        "arm64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "netbsd"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-netbsd-x64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-netbsd-x64/-/typescript-netbsd-x64-7.0.2.tgz",
      "integrity": "sha512-8YIT0EHM/3dq10ZOVF/A7pc/YSMtbcecct4rWtexrnSCHOPcpC2KTLXfTCR6vDpnSiY12heNb1GiN/wu+T/FyA==",
      "cpu": [
        "x64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "netbsd"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-openbsd-arm64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-openbsd-arm64/-/typescript-openbsd-arm64-7.0.2.tgz",
      "integrity": "sha512-APT8+ClYnuYm1u9+kgGXoMj2VzWzcymwh2gNSQVySHfkRDGOTVkoWLjCmOQSaO+PoqQ57B0flRp9SA+7GnnkzQ==",
      "cpu": [
        "arm64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "openbsd"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-openbsd-x64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-openbsd-x64/-/typescript-openbsd-x64-7.0.2.tgz",
      "integrity": "sha512-yX7s+Q0Dln0Dt9tEzZsAjXXR/+ytBM7AlglaqyeMPxQszJ1JhlJdZ6jLA+IzldHtflX81em7lDao1xXu+aRRkg==",
      "cpu": [
        "x64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "openbsd"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-sunos-x64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-sunos-x64/-/typescript-sunos-x64-7.0.2.tgz",
      "integrity": "sha512-dLJDGaLZ1D4HPQn62u1n8mBDkJREwMsAkCdkwd4Ieqw+x3TUyTsqY0YiBCtE6H6OzzgGk3iuZ3vFWRS+E8/d1g==",
      "cpu": [
        "x64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "sunos"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-win32-arm64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-win32-arm64/-/typescript-win32-arm64-7.0.2.tgz",
      "integrity": "sha512-Gyl1Vy6OsWesLzmq+EP0Fb7b4Nid5232AvcA2SFcdYreldpNtYFFofPjnt62y9hQy7VTaZp65ICJjuAQRaVcIQ==",
      "cpu": [
        "arm64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@typescript/typescript-win32-x64": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/@typescript/typescript-win32-x64/-/typescript-win32-x64-7.0.2.tgz",
      "integrity": "sha512-0BQ3HkAHHlKLSp1qRvf3SUhGpGsDuhB/jgFw75guyqbxJqEaS0Cw/VFO8i2nHglJUzQCRtMMR/IBAKE3ETMC4g==",
      "cpu": [
        "x64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=16.20.0"
      }
    },
    "node_modules/@webassemblyjs/ast": {
      "version": "1.14.1",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/ast/-/ast-1.14.1.tgz",
      "integrity": "sha512-nuBEDgQfm1ccRp/8bCQrx1frohyufl4JlbMMZ4P1wpeOfDhF6FQkxZJ1b/e+PLwr6X1Nhw6OLme5usuBWYBvuQ==",
      "license": "MIT",
      "dependencies": {
        "@webassemblyjs/helper-numbers": "1.13.2",
        "@webassemblyjs/helper-wasm-bytecode": "1.13.2"
      }
    },
    "node_modules/@webassemblyjs/floating-point-hex-parser": {
      "version": "1.13.2",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/floating-point-hex-parser/-/floating-point-hex-parser-1.13.2.tgz",
      "integrity": "sha512-6oXyTOzbKxGH4steLbLNOu71Oj+C8Lg34n6CqRvqfS2O71BxY6ByfMDRhBytzknj9yGUPVJ1qIKhRlAwO1AovA==",
      "license": "MIT"
    },
    "node_modules/@webassemblyjs/helper-api-error": {
      "version": "1.13.2",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/helper-api-error/-/helper-api-error-1.13.2.tgz",
      "integrity": "sha512-U56GMYxy4ZQCbDZd6JuvvNV/WFildOjsaWD3Tzzvmw/mas3cXzRJPMjP83JqEsgSbyrmaGjBfDtV7KDXV9UzFQ==",
      "license": "MIT"
    },
    "node_modules/@webassemblyjs/helper-buffer": {
      "version": "1.14.1",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/helper-buffer/-/helper-buffer-1.14.1.tgz",
      "integrity": "sha512-jyH7wtcHiKssDtFPRB+iQdxlDf96m0E39yb0k5uJVhFGleZFoNw1c4aeIcVUPPbXUVJ94wwnMOAqUHyzoEPVMA==",
      "license": "MIT"
    },
    "node_modules/@webassemblyjs/helper-numbers": {
      "version": "1.13.2",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/helper-numbers/-/helper-numbers-1.13.2.tgz",
      "integrity": "sha512-FE8aCmS5Q6eQYcV3gI35O4J789wlQA+7JrqTTpJqn5emA4U2hvwJmvFRC0HODS+3Ye6WioDklgd6scJ3+PLnEA==",
      "license": "MIT",
      "dependencies": {
        "@webassemblyjs/floating-point-hex-parser": "1.13.2",
        "@webassemblyjs/helper-api-error": "1.13.2",
        "@xtuc/long": "4.2.2"
      }
    },
    "node_modules/@webassemblyjs/helper-wasm-bytecode": {
      "version": "1.13.2",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/helper-wasm-bytecode/-/helper-wasm-bytecode-1.13.2.tgz",
      "integrity": "sha512-3QbLKy93F0EAIXLh0ogEVR6rOubA9AoZ+WRYhNbFyuB70j3dRdwH9g+qXhLAO0kiYGlg3TxDV+I4rQTr/YNXkA==",
      "license": "MIT"
    },
    "node_modules/@webassemblyjs/helper-wasm-section": {
      "version": "1.14.1",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/helper-wasm-section/-/helper-wasm-section-1.14.1.tgz",
      "integrity": "sha512-ds5mXEqTJ6oxRoqjhWDU83OgzAYjwsCV8Lo/N+oRsNDmx/ZDpqalmrtgOMkHwxsG0iI//3BwWAErYRHtgn0dZw==",
      "license": "MIT",
      "dependencies": {
        "@webassemblyjs/ast": "1.14.1",
        "@webassemblyjs/helper-buffer": "1.14.1",
        "@webassemblyjs/helper-wasm-bytecode": "1.13.2",
        "@webassemblyjs/wasm-gen": "1.14.1"
      }
    },
    "node_modules/@webassemblyjs/ieee754": {
      "version": "1.13.2",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/ieee754/-/ieee754-1.13.2.tgz",
      "integrity": "sha512-4LtOzh58S/5lX4ITKxnAK2USuNEvpdVV9AlgGQb8rJDHaLeHciwG4zlGr0j/SNWlr7x3vO1lDEsuePvtcDNCkw==",
      "license": "MIT",
      "dependencies": {
        "@xtuc/ieee754": "^1.2.0"
      }
    },
    "node_modules/@webassemblyjs/leb128": {
      "version": "1.13.2",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/leb128/-/leb128-1.13.2.tgz",
      "integrity": "sha512-Lde1oNoIdzVzdkNEAWZ1dZ5orIbff80YPdHx20mrHwHrVNNTjNr8E3xz9BdpcGqRQbAEa+fkrCb+fRFTl/6sQw==",
      "license": "Apache-2.0",
      "dependencies": {
        "@xtuc/long": "4.2.2"
      }
    },
    "node_modules/@webassemblyjs/utf8": {
      "version": "1.13.2",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/utf8/-/utf8-1.13.2.tgz",
      "integrity": "sha512-3NQWGjKTASY1xV5m7Hr0iPeXD9+RDobLll3T9d2AO+g3my8xy5peVyjSag4I50mR1bBSN/Ct12lo+R9tJk0NZQ==",
      "license": "MIT"
    },
    "node_modules/@webassemblyjs/wasm-edit": {
      "version": "1.14.1",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/wasm-edit/-/wasm-edit-1.14.1.tgz",
      "integrity": "sha512-RNJUIQH/J8iA/1NzlE4N7KtyZNHi3w7at7hDjvRNm5rcUXa00z1vRz3glZoULfJ5mpvYhLybmVcwcjGrC1pRrQ==",
      "license": "MIT",
      "dependencies": {
        "@webassemblyjs/ast": "1.14.1",
        "@webassemblyjs/helper-buffer": "1.14.1",
        "@webassemblyjs/helper-wasm-bytecode": "1.13.2",
        "@webassemblyjs/helper-wasm-section": "1.14.1",
        "@webassemblyjs/wasm-gen": "1.14.1",
        "@webassemblyjs/wasm-opt": "1.14.1",
        "@webassemblyjs/wasm-parser": "1.14.1",
        "@webassemblyjs/wast-printer": "1.14.1"
      }
    },
    "node_modules/@webassemblyjs/wasm-gen": {
      "version": "1.14.1",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/wasm-gen/-/wasm-gen-1.14.1.tgz",
      "integrity": "sha512-AmomSIjP8ZbfGQhumkNvgC33AY7qtMCXnN6bL2u2Js4gVCg8fp735aEiMSBbDR7UQIj90n4wKAFUSEd0QN2Ukg==",
      "license": "MIT",
      "dependencies": {
        "@webassemblyjs/ast": "1.14.1",
        "@webassemblyjs/helper-wasm-bytecode": "1.13.2",
        "@webassemblyjs/ieee754": "1.13.2",
        "@webassemblyjs/leb128": "1.13.2",
        "@webassemblyjs/utf8": "1.13.2"
      }
    },
    "node_modules/@webassemblyjs/wasm-opt": {
      "version": "1.14.1",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/wasm-opt/-/wasm-opt-1.14.1.tgz",
      "integrity": "sha512-PTcKLUNvBqnY2U6E5bdOQcSM+oVP/PmrDY9NzowJjislEjwP/C4an2303MCVS2Mg9d3AJpIGdUFIQQWbPds0Sw==",
      "license": "MIT",
      "dependencies": {
        "@webassemblyjs/ast": "1.14.1",
        "@webassemblyjs/helper-buffer": "1.14.1",
        "@webassemblyjs/wasm-gen": "1.14.1",
        "@webassemblyjs/wasm-parser": "1.14.1"
      }
    },
    "node_modules/@webassemblyjs/wasm-parser": {
      "version": "1.14.1",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/wasm-parser/-/wasm-parser-1.14.1.tgz",
      "integrity": "sha512-JLBl+KZ0R5qB7mCnud/yyX08jWFw5MsoalJ1pQ4EdFlgj9VdXKGuENGsiCIjegI1W7p91rUlcB/LB5yRJKNTcQ==",
      "license": "MIT",
      "dependencies": {
        "@webassemblyjs/ast": "1.14.1",
        "@webassemblyjs/helper-api-error": "1.13.2",
        "@webassemblyjs/helper-wasm-bytecode": "1.13.2",
        "@webassemblyjs/ieee754": "1.13.2",
        "@webassemblyjs/leb128": "1.13.2",
        "@webassemblyjs/utf8": "1.13.2"
      }
    },
    "node_modules/@webassemblyjs/wast-printer": {
      "version": "1.14.1",
      "resolved": "https://registry.npmjs.org/@webassemblyjs/wast-printer/-/wast-printer-1.14.1.tgz",
      "integrity": "sha512-kPSSXE6De1XOR820C90RIo2ogvZG+c3KiHzqUoO/F34Y2shGzesfqv7o57xrxovZJH/MetF5UjroJ/R/3isoiw==",
      "license": "MIT",
      "dependencies": {
        "@webassemblyjs/ast": "1.14.1",
        "@xtuc/long": "4.2.2"
      }
    },
    "node_modules/@xtuc/ieee754": {
      "version": "1.2.0",
      "resolved": "https://registry.npmjs.org/@xtuc/ieee754/-/ieee754-1.2.0.tgz",
      "integrity": "sha512-DX8nKgqcGwsc0eJSqYt5lwP4DH5FlHnmuWWBRy7X0NcaGR0ZtuyeESgMwTYVEtxmsNGY+qit4QYT/MIYTOTPeA==",
      "license": "BSD-3-Clause"
    },
    "node_modules/@xtuc/long": {
      "version": "4.2.2",
      "resolved": "https://registry.npmjs.org/@xtuc/long/-/long-4.2.2.tgz",
      "integrity": "sha512-NuHqBY1PB/D8xU6s/thBgOAiAP7HOYDQ32+BFZILJ8ivkUkAHQnWfn6WhL79Owj1qmUnoN/YPhktdIoucipkAQ==",
      "license": "Apache-2.0"
    },
    "node_modules/acorn": {
      "version": "8.19.0",
      "resolved": "https://registry.npmjs.org/acorn/-/acorn-8.19.0.tgz",
      "integrity": "sha512-oJlA3XiRm7Cyk6qFD2Jn8ak9B7jSy0qy00ADO3+8dpT0LSjFihQYv4C02LFCSYJV3Q37xYwwRy5m+IpIiUzqWw==",
      "license": "MIT",
      "bin": {
        "acorn": "bin/acorn"
      },
      "engines": {
        "node": ">=0.4.0"
      }
    },
    "node_modules/acorn-import-phases": {
      "version": "1.0.4",
      "resolved": "https://registry.npmjs.org/acorn-import-phases/-/acorn-import-phases-1.0.4.tgz",
      "integrity": "sha512-wKmbr/DDiIXzEOiWrTTUcDm24kQ2vGfZQvM2fwg2vXqR5uW6aapr7ObPtj1th32b9u90/Pf4AItvdTh42fBmVQ==",
      "license": "MIT",
      "engines": {
        "node": ">=10.13.0"
      },
      "peerDependencies": {
        "acorn": "^8.14.0"
      }
    },
    "node_modules/ajv": {
      "version": "8.20.0",
      "resolved": "https://registry.npmjs.org/ajv/-/ajv-8.20.0.tgz",
      "integrity": "sha512-Thbli+OlOj+iMPYFBVBfJ3OmCAnaSyNn4M1vz9T6Gka5Jt9ba/HIR56joy65tY6kx/FCF5VXNB819Y7/GUrBGA==",
      "license": "MIT",
      "dependencies": {
        "fast-deep-equal": "^3.1.3",
        "fast-uri": "^3.0.1",
        "json-schema-traverse": "^1.0.0",
        "require-from-string": "^2.0.2"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/epoberezkin"
      }
    },
    "node_modules/ajv-formats": {
      "version": "3.0.1",
      "resolved": "https://registry.npmjs.org/ajv-formats/-/ajv-formats-3.0.1.tgz",
      "integrity": "sha512-8iUql50EUR+uUcdRQ3HDqa6EVyo3docL8g5WJ3FNcWmu62IbkGUue/pEyLBW8VGKKucTPgqeks4fIU1DA4yowQ==",
      "license": "MIT",
      "dependencies": {
        "ajv": "^8.0.0"
      },
      "peerDependencies": {
        "ajv": "^8.0.0"
      },
      "peerDependenciesMeta": {
        "ajv": {
          "optional": true
        }
      }
    },
    "node_modules/ajv-keywords": {
      "version": "5.1.0",
      "resolved": "https://registry.npmjs.org/ajv-keywords/-/ajv-keywords-5.1.0.tgz",
      "integrity": "sha512-YCS/JNFAUyr5vAuhk1DWm1CBxRHW9LbJ2ozWeemrIqpbsqKjHVxYPyi5GC0rjZIT5JxJ3virVTS8wk4i/Z+krw==",
      "license": "MIT",
      "dependencies": {
        "fast-deep-equal": "^3.1.3"
      },
      "peerDependencies": {
        "ajv": "^8.8.2"
      }
    },
    "node_modules/argparse": {
      "version": "2.0.1",
      "resolved": "https://registry.npmjs.org/argparse/-/argparse-2.0.1.tgz",
      "integrity": "sha512-8+9WqebbFzpX9OR+Wa6O29asIogeRMzcGtAINdpMHHyAg10f05aSFVBbcEqGf/PXw1EjAZ+q2/bEBg3DvurK3Q==",
      "license": "Python-2.0"
    },
    "node_modules/ast-types": {
      "version": "0.16.1",
      "resolved": "https://registry.npmjs.org/ast-types/-/ast-types-0.16.1.tgz",
      "integrity": "sha512-6t10qk83GOG8p0vKmaCr8eiilZwO171AvbROMtvvNiwrTly62t+7XkA8RdIIVbpMhCASAsxgAzdRSwh6nw/5Dg==",
      "license": "MIT",
      "dependencies": {
        "tslib": "^2.0.1"
      },
      "engines": {
        "node": ">=4"
      }
    },
    "node_modules/base64-js": {
      "version": "1.5.1",
      "resolved": "https://registry.npmjs.org/base64-js/-/base64-js-1.5.1.tgz",
      "integrity": "sha512-AKpaYlHn8t4SVbOHCy+b5+KKgvR4vrsD8vbvrbiQJps7fKDTkjkDry6ji0rUJjC0kzbNePLwzxq8iypo41qeWA==",
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/feross"
        },
        {
          "type": "patreon",
          "url": "https://www.patreon.com/feross"
        },
        {
          "type": "consulting",
          "url": "https://feross.org/support"
        }
      ],
      "license": "MIT"
    },
    "node_modules/baseline-browser-mapping": {
      "version": "2.11.42",
      "resolved": "https://registry.npmjs.org/baseline-browser-mapping/-/baseline-browser-mapping-2.11.42.tgz",
      "integrity": "sha512-zZavzWoNo65+3gcv5AQetEgQ86Rbsge3QPe3wjQFjl1D4/mYzqreOR6DkE0SMMBqYr95w0mLi+69+V0SSeOStQ==",
      "license": "Apache-2.0",
      "bin": {
        "baseline-browser-mapping": "dist/cli.cjs"
      },
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/browserslist": {
      "version": "4.29.6",
      "resolved": "https://registry.npmjs.org/browserslist/-/browserslist-4.29.6.tgz",
      "integrity": "sha512-CmVVIQ3RVc5HxYEc9X84GvxK/C8C1wH8TlKAiO7uTxF8PDwt7r8t9Qk3J9NkMOVzX5O/HbLv3yzxZg9HPrnI9w==",
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/browserslist"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/browserslist"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "baseline-browser-mapping": "^2.11.37",
        "caniuse-lite": "^1.0.30001826",
        "electron-to-chromium": "^1.5.486",
        "node-releases": "^2.0.64",
        "update-browserslist-db": "^1.4.0"
      },
      "bin": {
        "browserslist": "cli.js"
      },
      "engines": {
        "node": "^6 || ^7 || ^8 || ^9 || ^10 || ^11 || ^12 || >=13.7"
      }
    },
    "node_modules/buffer": {
      "version": "6.0.3",
      "resolved": "https://registry.npmjs.org/buffer/-/buffer-6.0.3.tgz",
      "integrity": "sha512-FTiCpNxtwiZZHEZbcbTIcZjERVICn9yq/pDFkTl95/AxzD1naBctN7YO68riM/gLSDY7sdrMby8hofADYuuqOA==",
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/feross"
        },
        {
          "type": "patreon",
          "url": "https://www.patreon.com/feross"
        },
        {
          "type": "consulting",
          "url": "https://feross.org/support"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "base64-js": "^1.3.1",
        "ieee754": "^1.2.1"
      }
    },
    "node_modules/buffer-from": {
      "version": "1.1.2",
      "resolved": "https://registry.npmjs.org/buffer-from/-/buffer-from-1.1.2.tgz",
      "integrity": "sha512-E+XQCRwSbaaiChtv6k6Dwgc+bx+Bs6vuKJHHl5kox/BaKbhiXzqQOwK4cO22yElGp2OCmjwVhT3HmxgyPGnJfQ==",
      "license": "MIT"
    },
    "node_modules/callsites": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/callsites/-/callsites-3.1.0.tgz",
      "integrity": "sha512-P8BjAsXvZS+VIDUI11hHCQEv74YT67YUi5JJFNWIqL235sBmjX4+qx9Muvls5ivyNENctx46xQLQ3aTuE7ssaQ==",
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/camelcase": {
      "version": "6.3.0",
      "resolved": "https://registry.npmjs.org/camelcase/-/camelcase-6.3.0.tgz",
      "integrity": "sha512-Gmy6FhYlCY7uOElZUSbxo2UCDH8owEk996gkbrpsgGtrJLM3J7jGxl9Ic7Qwwj4ivOE5AWZWRMecDdF7hqGjFA==",
      "license": "MIT",
      "engines": {
        "node": ">=10"
      },
      "funding": {
        "url": "https://github.com/sponsors/sindresorhus"
      }
    },
    "node_modules/caniuse-lite": {
      "version": "1.0.30001830",
      "resolved": "https://registry.npmjs.org/caniuse-lite/-/caniuse-lite-1.0.30001830.tgz",
      "integrity": "sha512-0TFl6VuW52V0JxUPXnqjNNxZ9I8bAH9to34KYZZBUWe/5yD+YBWda/mBXxlwnLLHm5LSoGyyo2KeuNheSJXywA==",
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/browserslist"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/caniuse-lite"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "CC-BY-4.0"
    },
    "node_modules/chrome-trace-event": {
      "version": "1.0.4",
      "resolved": "https://registry.npmjs.org/chrome-trace-event/-/chrome-trace-event-1.0.4.tgz",
      "integrity": "sha512-rNjApaLzuwaOTjCiT8lSDdGN1APCiqkChLMJxJPWLunPAt5fy8xgU9/jNOchV84wfIxrA0lRQB7oCT8jrn/wrQ==",
      "license": "MIT",
      "engines": {
        "node": ">=6.0"
      }
    },
    "node_modules/client-zip": {
      "version": "2.5.1",
      "resolved": "https://registry.npmjs.org/client-zip/-/client-zip-2.5.1.tgz",
      "integrity": "sha512-yOvNSBsQX1B7wtdvIVXJEIIShrlPiX+adhli7sWvQhsx3nX1DjvpSt+AwOxaX+3DCsT/Yx0nRy5hIjRLIYfebw==",
      "license": "MIT"
    },
    "node_modules/commander": {
      "version": "2.20.3",
      "resolved": "https://registry.npmjs.org/commander/-/commander-2.20.3.tgz",
      "integrity": "sha512-GpVkmM8vF2vQUkj2LvZmD35JxeJOLCwJ9cUkugyk2nuhbv3+mJvpLYYt+0+USMxE+oj+ey/lJEnhZw75x/OMcQ==",
      "license": "MIT"
    },
    "node_modules/convert-source-map": {
      "version": "2.0.0",
      "resolved": "https://registry.npmjs.org/convert-source-map/-/convert-source-map-2.0.0.tgz",
      "integrity": "sha512-Kvp459HrV2FEJ1CAsi1Ku+MY3kasH19TFykTz2xWmMeq6bk2NU3XXvfJ+Q61m0xktWwt+1HSYf3JZsTms3aRJg==",
      "license": "MIT"
    },
    "node_modules/cosmiconfig": {
      "version": "8.3.6",
      "resolved": "https://registry.npmjs.org/cosmiconfig/-/cosmiconfig-8.3.6.tgz",
      "integrity": "sha512-kcZ6+W5QzcJ3P1Mt+83OUv/oHFqZHIx8DuxG6eZ5RGMERoLqp4BuGjhHLYGK+Kf5XVkQvqBSmAy/nGWN3qDgEA==",
      "license": "MIT",
      "dependencies": {
        "import-fresh": "^3.3.0",
        "js-yaml": "^4.1.0",
        "parse-json": "^5.2.0",
        "path-type": "^4.0.0"
      },
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "url": "https://github.com/sponsors/d-fischer"
      },
      "peerDependencies": {
        "typescript": ">=4.9.5"
      },
      "peerDependenciesMeta": {
        "typescript": {
          "optional": true
        }
      }
    },
    "node_modules/cross-spawn": {
      "version": "7.1.2",
      "resolved": "https://registry.npmjs.org/cross-spawn/-/cross-spawn-7.1.2.tgz",
      "integrity": "sha512-8BPK2r+sKWC8sDinRwLwrFMq2lXTBBwzYYEB9LiCznfMurOi4FOvQflq3XOLGG+HPdMSVpe+k/s96+AtDEOgPg==",
      "license": "MIT",
      "dependencies": {
        "path-key": "^3.1.0",
        "shebang-command": "^2.0.0",
        "which": "^2.0.1"
      },
      "engines": {
        "node": ">= 8"
      }
    },
    "node_modules/css-loader": {
      "version": "7.1.4",
      "resolved": "https://registry.npmjs.org/css-loader/-/css-loader-7.1.4.tgz",
      "integrity": "sha512-vv3J9tlOl04WjiMvHQI/9tmIrCxVrj6PFbHemBB1iihpeRbi/I4h033eoFIhwxBBqLhI0KYFS7yvynBFhIZfTw==",
      "license": "MIT",
      "dependencies": {
        "icss-utils": "^5.1.0",
        "postcss": "^8.4.40",
        "postcss-modules-extract-imports": "^3.1.0",
        "postcss-modules-local-by-default": "^4.0.5",
        "postcss-modules-scope": "^3.2.0",
        "postcss-modules-values": "^4.0.0",
        "postcss-value-parser": "^4.2.0",
        "semver": "^7.6.3"
      },
      "engines": {
        "node": ">= 18.12.0"
      },
      "funding": {
        "type": "opencollective",
        "url": "https://opencollective.com/webpack"
      },
      "peerDependencies": {
        "@rspack/core": "0.x || ^1.0.0 || ^2.0.0-0",
        "webpack": "^5.27.0"
      },
      "peerDependenciesMeta": {
        "@rspack/core": {
          "optional": true
        },
        "webpack": {
          "optional": true
        }
      }
    },
    "node_modules/css-loader/node_modules/semver": {
      "version": "7.8.6",
      "resolved": "https://registry.npmjs.org/semver/-/semver-7.8.6.tgz",
      "integrity": "sha512-9lpSSU4Mly3mrtruwLs1eLK6+gzbzqeBFwRNjIjE+9LuDpWdYctrQlQ3ej1Ilgi7gknpsTRnPoLP8DpCHqHIJw==",
      "license": "ISC",
      "bin": {
        "semver": "bin/semver.js"
      },
      "engines": {
        "node": ">=10"
      }
    },
    "node_modules/csstype": {
      "version": "3.2.4",
      "resolved": "https://registry.npmjs.org/csstype/-/csstype-3.2.4.tgz",
      "integrity": "sha512-PoKaoPzQapnEoqUSnHx1u6W6ku8CVEgKsnpmmzU3m1nwkidpPBQ8V/Zq2+bWNrsOKoKLwTGdbx6xF7BXP1zLVQ==",
      "license": "MIT"
    },
    "node_modules/debug": {
      "version": "4.4.3",
      "resolved": "https://registry.npmjs.org/debug/-/debug-4.4.3.tgz",
      "integrity": "sha512-RGwwWnwQvkVfavKVt22FGLw+xYSdzARwm0ru6DhTVA3umU5hZc28V3kO4stgYryrTlLpuvgI9GiijltAjNbcqA==",
      "license": "MIT",
      "dependencies": {
        "ms": "^2.1.3"
      },
      "engines": {
        "node": ">=6.0"
      },
      "peerDependenciesMeta": {
        "supports-color": {
          "optional": true
        }
      }
    },
    "node_modules/define-lazy-prop": {
      "version": "2.0.0",
      "resolved": "https://registry.npmjs.org/define-lazy-prop/-/define-lazy-prop-2.0.0.tgz",
      "integrity": "sha512-Ds09qNh8yw3khSjiJjiUInaGX9xlqZDY7JVryGxdxV7NPeuqQfplOpQ66yJFZut3jLa5zOwkXw1g9EI2uKh4Og==",
      "license": "MIT",
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/dot-case": {
      "version": "3.0.4",
      "resolved": "https://registry.npmjs.org/dot-case/-/dot-case-3.0.4.tgz",
      "integrity": "sha512-Kv5nKlh6yRrdrGvxeJ2e5y2eRUpkUosIW4A2AS38zwSz27zu7ufDwQPi5Jhs3XAlGNetl3bmnGhQsMtkKJnj3w==",
      "license": "MIT",
      "dependencies": {
        "no-case": "^3.0.4",
        "tslib": "^2.0.3"
      }
    },
    "node_modules/dotenv": {
      "version": "17.3.1",
      "resolved": "https://registry.npmjs.org/dotenv/-/dotenv-17.3.1.tgz",
      "integrity": "sha512-IO8C/dzEb6O3F9/twg6ZLXz164a2fhTnEWb95H23Dm4OuN+92NmEAlTrupP9VW6Jm3sO26tQlqyvyi4CsnY9GA==",
      "license": "BSD-2-Clause",
      "engines": {
        "node": ">=12"
      },
      "funding": {
        "url": "https://dotenvx.com"
      }
    },
    "node_modules/draco3d": {
      "version": "1.5.9",
      "resolved": "https://registry.npmjs.org/draco3d/-/draco3d-1.5.9.tgz",
      "integrity": "sha512-MqC0eAfW5gPATGY3GABIyFWpHwdDGAyewTdek5R/e+mhI9ZDUMKb2mTDkTMUW0+Vm7an+ThEMUop3+svS72Uug==",
      "license": "Apache-2.0"
    },
    "node_modules/electron-to-chromium": {
      "version": "1.5.501",
      "resolved": "https://registry.npmjs.org/electron-to-chromium/-/electron-to-chromium-1.5.501.tgz",
      "integrity": "sha512-UVcdnFm1UW3UZBBL/Nsi7mLqdxGqUbzW0rO0WsdEqwJr4vnFWrs93MBig2neS0TnQ5MUCwg3y91FhM/+oZE4hg==",
      "license": "ISC"
    },
    "node_modules/enhanced-resolve": {
      "version": "5.27.2",
      "resolved": "https://registry.npmjs.org/enhanced-resolve/-/enhanced-resolve-5.27.2.tgz",
      "integrity": "sha512-Cpp3nuaI7ZdgEsvVP6zzk08uxrfGTSUnDwijv6PZfe8qHjcUYv5X9bJF71WTt5HwOeaeVandf9zACK4jcWroNw==",
      "license": "MIT",
      "dependencies": {
        "graceful-fs": "^4.2.4",
        "tapable": "^2.3.3"
      },
      "engines": {
        "node": ">=10.13.0"
      }
    },
    "node_modules/entities": {
      "version": "4.5.0",
      "resolved": "https://registry.npmjs.org/entities/-/entities-4.5.0.tgz",
      "integrity": "sha512-V0hjH4dGPh9Ao5p0MoRY6BVqtwCjhz6vI5LT8AJ55H+4g9/4vbHx1I54fS0XuclLhDHArPQCiMjDxjaL8fPxhw==",
      "license": "BSD-2-Clause",
      "engines": {
        "node": ">=0.12"
      },
      "funding": {
        "url": "https://github.com/fb55/entities?sponsor=1"
      }
    },
    "node_modules/error-ex": {
      "version": "1.3.4",
      "resolved": "https://registry.npmjs.org/error-ex/-/error-ex-1.3.4.tgz",
      "integrity": "sha512-sqQamAnR14VgCr1A618A3sGrygcpK+HEbenA/HiEAkkUwcZIIB/tgWqHFxWgOyDh4nB4JCRimh79dR5Ywc9MDQ==",
      "license": "MIT",
      "dependencies": {
        "is-arrayish": "^0.2.1"
      }
    },
    "node_modules/es-module-lexer": {
      "version": "2.3.2",
      "resolved": "https://registry.npmjs.org/es-module-lexer/-/es-module-lexer-2.3.2.tgz",
      "integrity": "sha512-poHGpORABojJJucnV9KbOavETW8lBVnphkW77ER5/BQ5Fz7oXSoCNek7IH3vR5nRjdsEz926ibFYX8KtLQmdyw==",
      "license": "MIT"
    },
    "node_modules/esbuild": {
      "version": "0.28.1",
      "resolved": "https://registry.npmjs.org/esbuild/-/esbuild-0.28.1.tgz",
      "integrity": "sha512-HrJrvZv5ayxBzPfwphOoNzkzOIIlifzk0KJrGK2c8R4+LKpMtpYLQeUdjnwjWv/LZlkH2laZk+4w78pi99D4Vw==",
      "hasInstallScript": true,
      "license": "MIT",
      "bin": {
        "esbuild": "bin/esbuild"
      },
      "engines": {
        "node": ">=18"
      },
      "optionalDependencies": {
        "@esbuild/aix-ppc64": "0.28.1",
        "@esbuild/android-arm": "0.28.1",
        "@esbuild/android-arm64": "0.28.1",
        "@esbuild/android-x64": "0.28.1",
        "@esbuild/darwin-arm64": "0.28.1",
        "@esbuild/darwin-x64": "0.28.1",
        "@esbuild/freebsd-arm64": "0.28.1",
        "@esbuild/freebsd-x64": "0.28.1",
        "@esbuild/linux-arm": "0.28.1",
        "@esbuild/linux-arm64": "0.28.1",
        "@esbuild/linux-ia32": "0.28.1",
        "@esbuild/linux-loong64": "0.28.1",
        "@esbuild/linux-mips64el": "0.28.1",
        "@esbuild/linux-ppc64": "0.28.1",
        "@esbuild/linux-riscv64": "0.28.1",
        "@esbuild/linux-s390x": "0.28.1",
        "@esbuild/linux-x64": "0.28.1",
        "@esbuild/netbsd-arm64": "0.28.1",
        "@esbuild/netbsd-x64": "0.28.1",
        "@esbuild/openbsd-arm64": "0.28.1",
        "@esbuild/openbsd-x64": "0.28.1",
        "@esbuild/openharmony-arm64": "0.28.1",
        "@esbuild/sunos-x64": "0.28.1",
        "@esbuild/win32-arm64": "0.28.1",
        "@esbuild/win32-ia32": "0.28.1",
        "@esbuild/win32-x64": "0.28.1"
      }
    },
    "node_modules/escalade": {
      "version": "3.2.0",
      "resolved": "https://registry.npmjs.org/escalade/-/escalade-3.2.0.tgz",
      "integrity": "sha512-WUj2qlxaQtO4g6Pq5c29GTcWGDyd8itL8zTlipgECz3JesAiiOKotd8JU6otB3PACgG6xkJUyVhboMS+bje/jA==",
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/eslint-scope": {
      "version": "5.1.1",
      "resolved": "https://registry.npmjs.org/eslint-scope/-/eslint-scope-5.1.1.tgz",
      "integrity": "sha512-2NxwbF/hZ0KpepYN0cNbo+FN6XoK7GaHlQhgx/hIZl6Va0bF45RQOOwhLIy8lQDbuCiadSLCBnH2CFYquit5bw==",
      "license": "BSD-2-Clause",
      "dependencies": {
        "esrecurse": "^4.3.0",
        "estraverse": "^4.1.1"
      },
      "engines": {
        "node": ">=8.0.0"
      }
    },
    "node_modules/esprima": {
      "version": "4.0.1",
      "resolved": "https://registry.npmjs.org/esprima/-/esprima-4.0.1.tgz",
      "integrity": "sha512-eGuFFw7Upda+g4p+QHvnW0RyTX/SVeJBDM/gCtMARO0cLuT2HcEKnTPvhjV6aGeqrCB/sbNop0Kszm0jsaWU4A==",
      "license": "BSD-2-Clause",
      "bin": {
        "esparse": "bin/esparse.js",
        "esvalidate": "bin/esvalidate.js"
      },
      "engines": {
        "node": ">=4"
      }
    },
    "node_modules/esrecurse": {
      "version": "4.3.0",
      "resolved": "https://registry.npmjs.org/esrecurse/-/esrecurse-4.3.0.tgz",
      "integrity": "sha512-KmfKL3b6G+RXvP8N1vr3Tq1kL/oCFgn2NYXEtqP8/L3pKapUA4G8cFVaoF3SU323CD4XypR/ffioHmkti6/Tag==",
      "license": "BSD-2-Clause",
      "dependencies": {
        "estraverse": "^5.2.0"
      },
      "engines": {
        "node": ">=4.0"
      }
    },
    "node_modules/esrecurse/node_modules/estraverse": {
      "version": "5.3.0",
      "resolved": "https://registry.npmjs.org/estraverse/-/estraverse-5.3.0.tgz",
      "integrity": "sha512-MMdARuVEQziNTeJD8DgMqmhwR11BRQ/cBP+pLtYdSTnf3MIO8fFeiINEbX36ZdNlfU/7A9f3gUw49B3oQsvwBA==",
      "license": "BSD-2-Clause",
      "engines": {
        "node": ">=4.0"
      }
    },
    "node_modules/estraverse": {
      "version": "4.3.0",
      "resolved": "https://registry.npmjs.org/estraverse/-/estraverse-4.3.0.tgz",
      "integrity": "sha512-39nnKffWz8xN1BU/2c79n9nB9HDzo0niYUqx6xyqUnyoAnQyyWpOTdZEeiCch8BBu515t4wp9ZmgVfVhn9EBpw==",
      "license": "BSD-2-Clause",
      "engines": {
        "node": ">=4.0"
      }
    },
    "node_modules/events": {
      "version": "3.3.0",
      "resolved": "https://registry.npmjs.org/events/-/events-3.3.0.tgz",
      "integrity": "sha512-mQw+2fkQbALzQ7V0MY0IqdnXNOeTtP4r0lN9z7AAawCXgqea7bDii20AYrIBrFd/Hx0M2Ocz6S111CaFkUcb0Q==",
      "license": "MIT",
      "engines": {
        "node": ">=0.8.x"
      }
    },
    "node_modules/execa": {
      "version": "5.1.1",
      "resolved": "https://registry.npmjs.org/execa/-/execa-5.1.1.tgz",
      "integrity": "sha512-8uSpZZocAZRBAPIEINJj3Lo9HyGitllczc27Eh5YYojjMFMn8yHMDMaUHE2Jqfq05D/wucwI4JGURyXt1vchyg==",
      "license": "MIT",
      "dependencies": {
        "cross-spawn": "^7.0.3",
        "get-stream": "^6.0.0",
        "human-signals": "^2.1.0",
        "is-stream": "^2.0.0",
        "merge-stream": "^2.0.0",
        "npm-run-path": "^4.0.1",
        "onetime": "^5.1.2",
        "signal-exit": "^3.0.3",
        "strip-final-newline": "^2.0.0"
      },
      "engines": {
        "node": ">=10"
      },
      "funding": {
        "url": "https://github.com/sindresorhus/execa?sponsor=1"
      }
    },
    "node_modules/fast-deep-equal": {
      "version": "3.1.3",
      "resolved": "https://registry.npmjs.org/fast-deep-equal/-/fast-deep-equal-3.1.3.tgz",
      "integrity": "sha512-f3qQ9oQy9j2AhBe/H9VC91wLmKBCCU/gDOnKNAYG5hswO7BLKj09Hc5HYNz9cGI++xlpDCIgDaitVs03ATR84Q==",
      "license": "MIT"
    },
    "node_modules/fast-uri": {
      "version": "3.1.9",
      "resolved": "https://registry.npmjs.org/fast-uri/-/fast-uri-3.1.9.tgz",
      "integrity": "sha512-hS/0Wt3Ya043oKXs0sIxrMpKQITXhMLIrVAKKXi4gozGC9v7YRWVnXIZzjNPTO02M9BdxLCWqK1yRXgNziVyJQ==",
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/fastify"
        },
        {
          "type": "opencollective",
          "url": "https://opencollective.com/fastify"
        }
      ],
      "license": "BSD-3-Clause"
    },
    "node_modules/fflate": {
      "version": "0.8.3",
      "resolved": "https://registry.npmjs.org/fflate/-/fflate-0.8.3.tgz",
      "integrity": "sha512-tbZNuJrLwGUp3zshBtdy4W+ORxZuIh8a5ilyIEQDC5rY1f3U20JMry0Ll3WBzU58EZKsEuJFXhb5gwv8CsPvgA==",
      "license": "MIT"
    },
    "node_modules/fs-monkey": {
      "version": "1.0.3",
      "resolved": "https://registry.npmjs.org/fs-monkey/-/fs-monkey-1.0.3.tgz",
      "integrity": "sha512-cybjIfiiE+pTWicSCLFHSrXZ6EilF30oh91FDP9S2B051prEa7QWfrVTQm10/dDpswBDXZugPa1Ogu8Yh+HV0Q==",
      "license": "Unlicense"
    },
    "node_modules/fsevents": {
      "version": "2.3.3",
      "resolved": "https://registry.npmjs.org/fsevents/-/fsevents-2.3.3.tgz",
      "integrity": "sha512-5xoDfX+fL7faATnagmWPpbFtwh/R77WmMMqqHGS65C3vvB0YHrgF+B1YmZ3441tMj5n63k0212XNoJwzlhffQw==",
      "dev": true,
      "hasInstallScript": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": "^8.16.0 || ^10.6.0 || >=11.0.0"
      }
    },
    "node_modules/gensync": {
      "version": "1.0.0-beta.2",
      "resolved": "https://registry.npmjs.org/gensync/-/gensync-1.0.0-beta.2.tgz",
      "integrity": "sha512-3hN7NaskYvMDLQY55gnW3NQ+mesEAepTqlg+VEbj7zzqEMBVNhzcGYYeqFo/TlYz6eQiFcp1HcsCZO+nGgS8zg==",
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/get-stream": {
      "version": "6.0.1",
      "resolved": "https://registry.npmjs.org/get-stream/-/get-stream-6.0.1.tgz",
      "integrity": "sha512-ts6Wi+2j3jQjqi70w5AlN8DFnkSwC+MqmxEzdEALB2qXZYV3X/b1CTfgPLGJNMeAWxdPfU8FO1ms3NUfaHCPYg==",
      "license": "MIT",
      "engines": {
        "node": ">=10"
      },
      "funding": {
        "url": "https://github.com/sponsors/sindresorhus"
      }
    },
    "node_modules/glob-to-regexp": {
      "version": "0.4.1",
      "resolved": "https://registry.npmjs.org/glob-to-regexp/-/glob-to-regexp-0.4.1.tgz",
      "integrity": "sha512-lkX1HJXwyMcprw/5YUZc2s7DrpAiHB21/V+E1rHUrVNokkvB6bqMzT0VfV6/86ZNabt1k14YOIaT7nDvOX3Iiw==",
      "license": "BSD-2-Clause"
    },
    "node_modules/graceful-fs": {
      "version": "4.2.12",
      "resolved": "https://registry.npmjs.org/graceful-fs/-/graceful-fs-4.2.12.tgz",
      "integrity": "sha512-iuyGF2E4oafQfPsRrG2wtY2ILupMhvtdrhzrxB+0VcjsPpSPttpfYdjnGFGsTi5MaJFjI1jOKHPQ6UTbTj9TAw==",
      "license": "BlueOak-1.0.0"
    },
    "node_modules/has-flag": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/has-flag/-/has-flag-4.0.0.tgz",
      "integrity": "sha512-EykJT/Q1KjTWctppgIAgfSO0tKVuZUjhgMr17kqTumMl6Afv3EISleU7qZUzoXDFTAHTDC4NOoG/ZxU3EvlMPQ==",
      "license": "MIT",
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/human-signals": {
      "version": "2.1.0",
      "resolved": "https://registry.npmjs.org/human-signals/-/human-signals-2.1.0.tgz",
      "integrity": "sha512-B4FFZ6q/T2jhhksgkbEW3HBvWIfDW85snkQgawt07S7J5QXTk6BkNV+0yAeZrM5QpMAdYlocGoljn0sJ/WQkFw==",
      "license": "Apache-2.0",
      "engines": {
        "node": ">=10.17.0"
      }
    },
    "node_modules/icss-utils": {
      "version": "5.1.0",
      "resolved": "https://registry.npmjs.org/icss-utils/-/icss-utils-5.1.0.tgz",
      "integrity": "sha512-soFhflCVWLfRNOPU3iv5Z9VUdT44xFRbzjLsEzSr5AQmgqPMTHdU3PMT1Cf1ssx8fLNJDA1juftYl+PUcv3MqA==",
      "license": "ISC",
      "engines": {
        "node": "^10 || ^12 || >= 14"
      },
      "peerDependencies": {
        "postcss": "^8.1.0"
      }
    },
    "node_modules/ieee754": {
      "version": "1.2.1",
      "resolved": "https://registry.npmjs.org/ieee754/-/ieee754-1.2.1.tgz",
      "integrity": "sha512-dcyqhDvX1C46lXZcVqCpK+FtMRQVdIMN6/Df5js2zouUsqG7I6sFxitIC+7KYK29KdXOLHdu9zL4sFnoVQnqaA==",
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/feross"
        },
        {
          "type": "patreon",
          "url": "https://www.patreon.com/feross"
        },
        {
          "type": "consulting",
          "url": "https://feross.org/support"
        }
      ],
      "license": "BSD-3-Clause"
    },
    "node_modules/import-fresh": {
      "version": "3.3.1",
      "resolved": "https://registry.npmjs.org/import-fresh/-/import-fresh-3.3.1.tgz",
      "integrity": "sha512-TR3KfrTZTYLPB6jUjfx6MF9WcWrHL9su5TObK4ZkYgBdWKPOFoSoQIdEuTuR82pmtxH2spWG9h6etwfr1pLBqQ==",
      "license": "MIT",
      "dependencies": {
        "parent-module": "^1.0.0",
        "resolve-from": "^4.0.0"
      },
      "engines": {
        "node": ">=6"
      },
      "funding": {
        "url": "https://github.com/sponsors/sindresorhus"
      }
    },
    "node_modules/is-arrayish": {
      "version": "0.2.1",
      "resolved": "https://registry.npmjs.org/is-arrayish/-/is-arrayish-0.2.1.tgz",
      "integrity": "sha512-zz06S8t0ozoDXMG+ube26zeCTNXcKIPJZJi8hBrF4idCLms4CG9QtK7qBl1boi5ODzFpjswb5JPmHCbMpjaYzg==",
      "license": "MIT"
    },
    "node_modules/is-docker": {
      "version": "2.2.1",
      "resolved": "https://registry.npmjs.org/is-docker/-/is-docker-2.2.1.tgz",
      "integrity": "sha512-F+i2BKsFrH66iaUFc0woD8sLy8getkwTwtOBjvs56Cx4CgJDeKQeqfz8wAYiSb8JOprWhHH5p77PbmYCvvUuXQ==",
      "license": "MIT",
      "bin": {
        "is-docker": "cli.js"
      },
      "engines": {
        "node": ">=8"
      },
      "funding": {
        "url": "https://github.com/sponsors/sindresorhus"
      }
    },
    "node_modules/is-stream": {
      "version": "2.0.1",
      "resolved": "https://registry.npmjs.org/is-stream/-/is-stream-2.0.1.tgz",
      "integrity": "sha512-hFoiJiTl63nn+kstHGBtewWSKnQLpyb155KHheA1l39uvtO9nWIop1p3udqPcUd/xbF1VLMO4n7OI6p7RbngDg==",
      "license": "MIT",
      "engines": {
        "node": ">=8"
      },
      "funding": {
        "url": "https://github.com/sponsors/sindresorhus"
      }
    },
    "node_modules/is-wsl": {
      "version": "2.2.0",
      "resolved": "https://registry.npmjs.org/is-wsl/-/is-wsl-2.2.0.tgz",
      "integrity": "sha512-fKzAra0rGJUUBwGBgNkHZuToZcn+TtXHpeCgmkMJMMYx1sQDYaCSyjJBSCa2nH1DGm7s3n1oBnohoVTBaN7Lww==",
      "license": "MIT",
      "dependencies": {
        "is-docker": "^2.0.0"
      },
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/isexe": {
      "version": "2.0.0",
      "resolved": "https://registry.npmjs.org/isexe/-/isexe-2.0.0.tgz",
      "integrity": "sha512-RHxMLp9lnKHGHRng9QFhRCMbYAcVpn69smSGcq3f36xjgVVWThj4qqLbTLlq7Ssj8B+fIQ1EuCEGI2lKsyQeIw==",
      "license": "ISC"
    },
    "node_modules/its-fine": {
      "version": "1.2.5",
      "resolved": "https://registry.npmjs.org/its-fine/-/its-fine-1.2.5.tgz",
      "integrity": "sha512-fXtDA0X0t0eBYAGLVM5YsgJGsJ5jEmqZEPrGbzdf5awjv0xE7nqv3TVnvtUF060Tkes15DbDAKW/I48vsb6SyA==",
      "license": "MIT",
      "dependencies": {
        "@types/react-reconciler": "^0.28.0"
      },
      "peerDependencies": {
        "react": ">=18.0"
      }
    },
    "node_modules/its-fine/node_modules/@types/react-reconciler": {
      "version": "0.28.9",
      "resolved": "https://registry.npmjs.org/@types/react-reconciler/-/react-reconciler-0.28.9.tgz",
      "integrity": "sha512-HHM3nxyUZ3zAylX8ZEyrDNd2XZOnQ0D5XfunJF5FLQnZbHHYq4UWvW1QfelQNXv1ICNkwYhfxjwfnqivYB6bFg==",
      "license": "MIT",
      "peerDependencies": {
        "@types/react": "*"
      }
    },
    "node_modules/jest-worker": {
      "version": "27.5.1",
      "resolved": "https://registry.npmjs.org/jest-worker/-/jest-worker-27.5.1.tgz",
      "integrity": "sha512-7vuh85V5cdDofPyxn58nrPjBktZo0u9x1g8WtjQol+jZDaE+fhN+cIvTj11GndBnMnyfrUOG1sZQxCdjKh+DKg==",
      "license": "MIT",
      "dependencies": {
        "@types/node": "*",
        "merge-stream": "^2.0.0",
        "supports-color": "^8.0.0"
      },
      "engines": {
        "node": ">= 10.13.0"
      }
    },
    "node_modules/js-tokens": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/js-tokens/-/js-tokens-4.0.0.tgz",
      "integrity": "sha512-RdJUflcE3cUzKiMqQgsCu06FPu9UdIJO0beYbPhHN4k6apgJtifcoCtT9bcxOpYBtpD2kCM6Sbzg4CausW/PKQ==",
      "license": "MIT"
    },
    "node_modules/js-yaml": {
      "version": "4.3.2",
      "resolved": "https://registry.npmjs.org/js-yaml/-/js-yaml-4.3.2.tgz",
      "integrity": "sha512-SFNOvSJ+Dgf/9An904Yx+CgSlIPCkIpao4qo51lpee25TIRejdH3rhR4EZMGoNx3/TP3O+wzWuiTFl4sqbltzA==",
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/puzrin"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/nodeca"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "argparse": "^2.0.1"
      },
      "bin": {
        "js-yaml": "bin/js-yaml.js"
      }
    },
    "node_modules/jsesc": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/jsesc/-/jsesc-3.1.0.tgz",
      "integrity": "sha512-/sM3dO2FOzXjKQhJuo0Q173wf2KOo8t4I8vHy6lF9poUp7bKT0/NHE8fPX23PwfhnykfqnC2xRxOnVw5XuGIaA==",
      "license": "MIT",
      "bin": {
        "jsesc": "bin/jsesc"
      },
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/json-parse-even-better-errors": {
      "version": "2.3.1",
      "resolved": "https://registry.npmjs.org/json-parse-even-better-errors/-/json-parse-even-better-errors-2.3.1.tgz",
      "integrity": "sha512-xyFwyhro/JEof6Ghe2iz2NcXoj2sloNsWr/XsERDK/oiPCfaNhl5ONfp+jQdAZRQQ0IJWNzH9zIZF7li91kh2w==",
      "license": "MIT"
    },
    "node_modules/json-schema-traverse": {
      "version": "1.0.0",
      "resolved": "https://registry.npmjs.org/json-schema-traverse/-/json-schema-traverse-1.0.0.tgz",
      "integrity": "sha512-NM8/P9n3XjXhIZn1lLhkFaACTOURQXjWhV4BA/RnOv8xvgqtqpAX9IO4mRQxSx1Rlo4tqzeqb0sOlruaOy3dug==",
      "license": "MIT"
    },
    "node_modules/json5": {
      "version": "2.2.3",
      "resolved": "https://registry.npmjs.org/json5/-/json5-2.2.3.tgz",
      "integrity": "sha512-XmOWe7eyHYH14cLdVPoyg+GOH3rYX++KpzrylJwSW98t3Nk+U8XOl8FWKOgwtzdb8lXGf6zYwDUzeHMWfxasyg==",
      "license": "MIT",
      "bin": {
        "json5": "lib/cli.js"
      },
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/kiwi-schema": {
      "version": "0.5.0",
      "resolved": "https://registry.npmjs.org/kiwi-schema/-/kiwi-schema-0.5.0.tgz",
      "integrity": "sha512-X+FpfU0yTEtc6aTHS7VwbOpvQwRt70+pXXWRI5fd6CvWhe7pSVC854TVo4Zo0x5/wwcWj+/9KUlXpdcP0dY9AA==",
      "license": "MIT",
      "bin": {
        "kiwic": "cli.js"
      }
    },
    "node_modules/kleur": {
      "version": "3.0.3",
      "resolved": "https://registry.npmjs.org/kleur/-/kleur-3.0.3.tgz",
      "integrity": "sha512-eTIzlVOSUR+JxdDFepEYcBMtZ9Qqdef+rnzWdRZuMbOywu5tO2w2N7rqjoANZ5k9vywhL6Br1VRjUIgTQx4E8w==",
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/lines-and-columns": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/lines-and-columns/-/lines-and-columns-1.2.4.tgz",
      "integrity": "sha512-7ylylesZQ/PV29jhEDl3Ufjo6ZX7gCqJr5F7PKrqc93v7fzSymt1BpwEU8nAUXs8qzzvqhbjhK5QZg6Mt/HkBg==",
      "license": "MIT"
    },
    "node_modules/loader-runner": {
      "version": "4.3.2",
      "resolved": "https://registry.npmjs.org/loader-runner/-/loader-runner-4.3.2.tgz",
      "integrity": "sha512-DFEqQ3ihfS9blba08cLfYf1NRAIEm+dDjic073DRDc3/JspI/8wYmtDsHwd3+4hwvdxSK7PGaElfTmm0awWJ4w==",
      "license": "MIT",
      "engines": {
        "node": ">=6.11.5"
      },
      "funding": {
        "type": "opencollective",
        "url": "https://opencollective.com/webpack"
      }
    },
    "node_modules/loose-envify": {
      "version": "1.4.0",
      "resolved": "https://registry.npmjs.org/loose-envify/-/loose-envify-1.4.0.tgz",
      "integrity": "sha512-lyuxPGr/Wfhrlem2CL/UcnUc1zcqKAImBDzukY7Y5F/yQiNdko6+fRLevlw1HgMySw7f611UIY408EtxRSoK3Q==",
      "license": "MIT",
      "dependencies": {
        "js-tokens": "^3.0.0 || ^4.0.0"
      },
      "bin": {
        "loose-envify": "cli.js"
      }
    },
    "node_modules/lower-case": {
      "version": "2.0.2",
      "resolved": "https://registry.npmjs.org/lower-case/-/lower-case-2.0.2.tgz",
      "integrity": "sha512-7fm3l3NAF9WfN6W3JOmf5drwpVqX78JtoGJ3A6W0a6ZnldM41w2fV5D490psKFTpMds8TJse/eHLFFsNHHjHgg==",
      "license": "MIT",
      "dependencies": {
        "tslib": "^2.0.3"
      }
    },
    "node_modules/lru-cache": {
      "version": "5.1.1",
      "resolved": "https://registry.npmjs.org/lru-cache/-/lru-cache-5.1.1.tgz",
      "integrity": "sha512-KpNARQA3Iwv+jTA0utUVVbrh+Jlrr1Fv0e56GGzAFOXN7dk/FviaDW8LHmK52DlcH4WP2n6gI8vN1aesBFgo9w==",
      "license": "ISC",
      "dependencies": {
        "yallist": "^3.0.2"
      }
    },
    "node_modules/maath": {
      "version": "0.6.0",
      "resolved": "https://registry.npmjs.org/maath/-/maath-0.6.0.tgz",
      "integrity": "sha512-dSb2xQuP7vDnaYqfoKzlApeRcR2xtN8/f7WV/TMAkBC8552TwTLtOO0JTcSygkYMjNDPoo6V01jTw/aPi4JrMw==",
      "license": "MIT",
      "peerDependencies": {
        "@types/three": ">=0.144.0",
        "three": ">=0.144.0"
      }
    },
    "node_modules/mediabunny": {
      "version": "1.66.0",
      "resolved": "https://registry.npmjs.org/mediabunny/-/mediabunny-1.66.0.tgz",
      "integrity": "sha512-0Zff/qLkY1ZRyjBEt2vQjLeMigmU/dFKwJLpiPyCiskIel2f2R2kqMxaLYbeHN+rmyz4PVwwLSnU9anjUHHeJQ==",
      "license": "MPL-2.0",
      "workspaces": [
        ".",
        "packages/*"
      ],
      "dependencies": {
        "@types/dom-mediacapture-transform": "^0.1.11",
        "@types/dom-webcodecs": "0.1.13"
      },
      "funding": {
        "type": "individual",
        "url": "https://github.com/sponsors/Vanilagy"
      }
    },
    "node_modules/memfs": {
      "version": "3.4.3",
      "resolved": "https://registry.npmjs.org/memfs/-/memfs-3.4.3.tgz",
      "integrity": "sha512-eivjfi7Ahr6eQTn44nvTnR60e4a1Fs1Via2kCR5lHo/kyNoiMWaXCNJ/GpSd0ilXas2JSOl9B5FTIhflXu0hlg==",
      "license": "Unlicense",
      "dependencies": {
        "fs-monkey": "1.0.3"
      },
      "engines": {
        "node": ">= 4.0.0"
      }
    },
    "node_modules/merge-stream": {
      "version": "2.0.0",
      "resolved": "https://registry.npmjs.org/merge-stream/-/merge-stream-2.0.0.tgz",
      "integrity": "sha512-abv/qOcuPfk3URPfDzmZU1LKmuw8kT+0nIHvKrKgFrwifol/doWcdA4ZqsWQ8ENrFKkd67Mfpo/LovbIUsbt3w==",
      "license": "MIT"
    },
    "node_modules/meshoptimizer": {
      "version": "1.1.1",
      "resolved": "https://registry.npmjs.org/meshoptimizer/-/meshoptimizer-1.1.1.tgz",
      "integrity": "sha512-oRFNWJRDA/WTrVj7NWvqa5HqE1t9MYDj2VaWirQCzCCrAd2GHrqR/sQezCxiWATPNlKTcRaPRHPJwIRoPBAp5g==",
      "license": "MIT"
    },
    "node_modules/mime-db": {
      "version": "1.52.0",
      "resolved": "https://registry.npmjs.org/mime-db/-/mime-db-1.52.0.tgz",
      "integrity": "sha512-sPU4uV7dYlvtWJxwwxHD0PuihVNiE7TyAbQ5SWxDCB9mUYvOgroQOwYQQOKPJ8CIbE+1ETVlOoK1UC2nU3gYvg==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.6"
      }
    },
    "node_modules/mime-types": {
      "version": "2.1.35",
      "resolved": "https://registry.npmjs.org/mime-types/-/mime-types-2.1.35.tgz",
      "integrity": "sha512-ZDY+bPm5zTTF+YpCrAU9nK0UgICYPT0QtT1NZWFv4s++TNkcgVaT0g6+4R2uI4MjQjzysHB1zxuWL50hzaeXiw==",
      "license": "MIT",
      "dependencies": {
        "mime-db": "1.52.0"
      },
      "engines": {
        "node": ">= 0.6"
      }
    },
    "node_modules/mimic-fn": {
      "version": "2.1.0",
      "resolved": "https://registry.npmjs.org/mimic-fn/-/mimic-fn-2.1.0.tgz",
      "integrity": "sha512-OqbOk5oEQeAZ8WXWydlu9HJjz9WVdEIvamMCcXmuqUYjTknH/sqsWvhQ3vgwKFRR1HpjvNBKQ37nbJgYzGqGcg==",
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/minimist": {
      "version": "1.2.6",
      "resolved": "https://registry.npmjs.org/minimist/-/minimist-1.2.6.tgz",
      "integrity": "sha512-Jsjnk4bw3YJqYzbdyBiNsPWHPfO++UGG749Cxs6peCu5Xg4nrena6OVxOYxrQTqww0Jmwt+Ref8rggumkTLz9Q==",
      "license": "MIT"
    },
    "node_modules/ms": {
      "version": "2.1.3",
      "resolved": "https://registry.npmjs.org/ms/-/ms-2.1.3.tgz",
      "integrity": "sha512-6FlzubTLZG3J2a/NVCAleEhjzq5oxgHyaCU9yYXvcLsvoVaHJq/s5xXI6/XXP6tz7R9xAOtHnSO/tXtF3WRTlA==",
      "license": "MIT"
    },
    "node_modules/n8ao": {
      "version": "1.10.3",
      "resolved": "https://registry.npmjs.org/n8ao/-/n8ao-1.10.3.tgz",
      "integrity": "sha512-JFRk4WgUAUWO2KdJTqmBT02dP9kG7rE2oQbBy64E9+YwQ3d96KB9QBanqNy/NnYUfUTYU6Z/5OS5t/yLey7+6Q==",
      "license": "ISC",
      "peerDependencies": {
        "postprocessing": ">=6.30.0",
        "three": ">=0.137"
      }
    },
    "node_modules/nanoid": {
      "version": "3.3.20",
      "resolved": "https://registry.npmjs.org/nanoid/-/nanoid-3.3.20.tgz",
      "integrity": "sha512-uKdg2G3GNCKQn9byYOpxbGqrT2fGO5KRt5J/8b3pok8rT6qxGWF6hxMyJiEYtAf+FVyYuD9hRaDqX5uPFYJ4ZQ==",
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "bin": {
        "nanoid": "bin/nanoid.cjs"
      },
      "engines": {
        "node": "^10 || ^12 || ^13.7 || ^14 || >=15.0.1"
      }
    },
    "node_modules/neo-async": {
      "version": "2.6.2",
      "resolved": "https://registry.npmjs.org/neo-async/-/neo-async-2.6.2.tgz",
      "integrity": "sha512-Yd3UES5mWCSqR+qNT93S3UoYUkqAZ9lLg8a7g9rimsWmYGK8cVToA4/sF3RrshdyV3sAGMXVUmpMYOw+dLpOuw==",
      "license": "MIT"
    },
    "node_modules/no-case": {
      "version": "3.0.4",
      "resolved": "https://registry.npmjs.org/no-case/-/no-case-3.0.4.tgz",
      "integrity": "sha512-fgAN3jGAh+RoxUGZHTSOLJIqUc2wmoBwGR4tbpNAKmmovFoWq0OdRkb0VkldReO2a2iBT/OEulG9XSUc10r3zg==",
      "license": "MIT",
      "dependencies": {
        "lower-case": "^2.0.2",
        "tslib": "^2.0.3"
      }
    },
    "node_modules/node-releases": {
      "version": "2.0.67",
      "resolved": "https://registry.npmjs.org/node-releases/-/node-releases-2.0.67.tgz",
      "integrity": "sha512-qgSZT38oj+YV4qyFmdPQEGRFQRP1l8a0wccOECrcrdGl9KldZlCXrEz7uOviThiOWR1KyqiQYeLrf7M9xRi1bg==",
      "license": "MIT",
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/npm-run-path": {
      "version": "4.0.1",
      "resolved": "https://registry.npmjs.org/npm-run-path/-/npm-run-path-4.0.1.tgz",
      "integrity": "sha512-S48WzZW777zhNIrn7gxOlISNAqi9ZC/uQFnRdbeIHhZhCA6UqpkOT8T1G7BvfdgP4Er8gF4sUbaS0i7QvIfCWw==",
      "license": "MIT",
      "dependencies": {
        "path-key": "^3.0.0"
      },
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/onetime": {
      "version": "5.1.2",
      "resolved": "https://registry.npmjs.org/onetime/-/onetime-5.1.2.tgz",
      "integrity": "sha512-kbpaSSGJTWdAY5KPVeMOKXSrPtr8C8C7wodJbcsd51jRnmD+GZu8Y0VoU6Dm5Z4vWr0Ig/1NKuWRKf7j5aaYSg==",
      "license": "MIT",
      "dependencies": {
        "mimic-fn": "^2.1.0"
      },
      "engines": {
        "node": ">=6"
      },
      "funding": {
        "url": "https://github.com/sponsors/sindresorhus"
      }
    },
    "node_modules/open": {
      "version": "8.4.2",
      "resolved": "https://registry.npmjs.org/open/-/open-8.4.2.tgz",
      "integrity": "sha512-7x81NCL719oNbsq/3mh+hVrAWmFuEYUqrq/Iw3kUzH8ReypT9QQ0BLoJS7/G9k6N81XjW4qHWtjWwe/9eLy1EQ==",
      "license": "MIT",
      "dependencies": {
        "define-lazy-prop": "^2.0.0",
        "is-docker": "^2.1.1",
        "is-wsl": "^2.2.0"
      },
      "engines": {
        "node": ">=12"
      },
      "funding": {
        "url": "https://github.com/sponsors/sindresorhus"
      }
    },
    "node_modules/parent-module": {
      "version": "1.0.1",
      "resolved": "https://registry.npmjs.org/parent-module/-/parent-module-1.0.1.tgz",
      "integrity": "sha512-GQ2EWRpQV8/o+Aw8YqtfZZPfNRWZYkbidE9k5rpl/hC3vtHHBfGm2Ifi6qWV+coDGkrUKZAxE3Lot5kcsRlh+g==",
      "license": "MIT",
      "dependencies": {
        "callsites": "^3.0.0"
      },
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/parse-json": {
      "version": "5.2.0",
      "resolved": "https://registry.npmjs.org/parse-json/-/parse-json-5.2.0.tgz",
      "integrity": "sha512-ayCKvm/phCGxOkYRSCM82iDwct8/EonSEgCSxWxD7ve6jHggsFl4fZVQBPRNgQoKiuV/odhFrGzQXZwbifC8Rg==",
      "license": "MIT",
      "dependencies": {
        "@babel/code-frame": "^7.0.0",
        "error-ex": "^1.3.1",
        "json-parse-even-better-errors": "^2.3.0",
        "lines-and-columns": "^1.1.6"
      },
      "engines": {
        "node": ">=8"
      },
      "funding": {
        "url": "https://github.com/sponsors/sindresorhus"
      }
    },
    "node_modules/path-key": {
      "version": "3.1.1",
      "resolved": "https://registry.npmjs.org/path-key/-/path-key-3.1.1.tgz",
      "integrity": "sha512-ojmeN0qd+y0jszEtoY48r0Peq5dwMEkIlCOu6Q5f41lfkswXuKtYrhgoTpLnyIcHm24Uhqx+5Tqm2InSwLhE6Q==",
      "license": "MIT",
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/path-type": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/path-type/-/path-type-4.0.0.tgz",
      "integrity": "sha512-gDKb8aZMDeD/tZWs9P6+q0J9Mwkdl6xMV8TjnGP3qJVJ06bdMgkbBlLU8IdfOsIsFz2BW1rNVT3XuNEl8zPAvw==",
      "license": "MIT",
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/picocolors": {
      "version": "1.1.1",
      "resolved": "https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz",
      "integrity": "sha512-xceH2snhtb5M9liqDsmEw56le376mTZkEX/jEb/RxNFyegNul7eNslCXP9FDj/Lcu0X8KEyMceP2ntpaHrDEVA==",
      "license": "ISC"
    },
    "node_modules/postcss": {
      "version": "8.5.34",
      "resolved": "https://registry.npmjs.org/postcss/-/postcss-8.5.34.tgz",
      "integrity": "sha512-P1Qzj0XXZjMda74C7qiVnBG90UKNbyNUAOeQRBW8X63RsIMV57gevRqjnkELdwtZ/S2/uQFksJhmwuN8xShLPw==",
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/postcss"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "nanoid": "^3.3.20",
        "picocolors": "^1.1.1",
        "source-map-js": "^1.2.4"
      },
      "engines": {
        "node": "^10 || ^12 || >=14"
      }
    },
    "node_modules/postcss-modules-extract-imports": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/postcss-modules-extract-imports/-/postcss-modules-extract-imports-3.1.0.tgz",
      "integrity": "sha512-k3kNe0aNFQDAZGbin48pL2VNidTF0w4/eASDsxlyspobzU3wZQLOGj7L9gfRe0Jo9/4uud09DsjFNH7winGv8Q==",
      "license": "ISC",
      "engines": {
        "node": "^10 || ^12 || >= 14"
      },
      "peerDependencies": {
        "postcss": "^8.1.0"
      }
    },
    "node_modules/postcss-modules-local-by-default": {
      "version": "4.2.0",
      "resolved": "https://registry.npmjs.org/postcss-modules-local-by-default/-/postcss-modules-local-by-default-4.2.0.tgz",
      "integrity": "sha512-5kcJm/zk+GJDSfw+V/42fJ5fhjL5YbFDl8nVdXkJPLLW+Vf9mTD5Xe0wqIaDnLuL2U6cDNpTr+UQ+v2HWIBhzw==",
      "license": "MIT",
      "dependencies": {
        "icss-utils": "^5.0.0",
        "postcss-selector-parser": "^7.0.0",
        "postcss-value-parser": "^4.1.0"
      },
      "engines": {
        "node": "^10 || ^12 || >= 14"
      },
      "peerDependencies": {
        "postcss": "^8.1.0"
      }
    },
    "node_modules/postcss-modules-scope": {
      "version": "3.2.1",
      "resolved": "https://registry.npmjs.org/postcss-modules-scope/-/postcss-modules-scope-3.2.1.tgz",
      "integrity": "sha512-m9jZstCVaqGjTAuny8MdgE88scJnCiQSlSrOWcTQgM2t32UBe+MUmFSO5t7VMSfAf/FJKImAxBav8ooCHJXCJA==",
      "license": "ISC",
      "dependencies": {
        "postcss-selector-parser": "^7.0.0"
      },
      "engines": {
        "node": "^10 || ^12 || >= 14"
      },
      "peerDependencies": {
        "postcss": "^8.1.0"
      }
    },
    "node_modules/postcss-modules-values": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/postcss-modules-values/-/postcss-modules-values-4.0.0.tgz",
      "integrity": "sha512-RDxHkAiEGI78gS2ofyvCsu7iycRv7oqw5xMWn9iMoR0N/7mf9D50ecQqUo5BZ9Zh2vH4bCUR/ktCqbB9m8vJjQ==",
      "license": "ISC",
      "dependencies": {
        "icss-utils": "^5.0.0"
      },
      "engines": {
        "node": "^10 || ^12 || >= 14"
      },
      "peerDependencies": {
        "postcss": "^8.1.0"
      }
    },
    "node_modules/postcss-selector-parser": {
      "version": "7.2.1",
      "resolved": "https://registry.npmjs.org/postcss-selector-parser/-/postcss-selector-parser-7.2.1.tgz",
      "integrity": "sha512-GwxlMgTTXwIom+ebC7an3k6RaJDwklRQQnfiXsLPGicu8FYV/k/+1/9YY2OU2+r938H2t4X0TDxoif+HP2rjzQ==",
      "license": "MIT",
      "dependencies": {
        "util-deprecate": "^1.0.2"
      },
      "engines": {
        "node": ">=4"
      }
    },
    "node_modules/postcss-value-parser": {
      "version": "4.2.0",
      "resolved": "https://registry.npmjs.org/postcss-value-parser/-/postcss-value-parser-4.2.0.tgz",
      "integrity": "sha512-1NNCs6uurfkVbeXG4S8JFT9t19m45ICnif8zWLd5oPSZ50QnwMfK+H3jv408d4jw/7Bttv5axS5IiHoLaVNHeQ==",
      "license": "MIT"
    },
    "node_modules/postprocessing": {
      "version": "6.39.6",
      "resolved": "https://registry.npmjs.org/postprocessing/-/postprocessing-6.39.6.tgz",
      "integrity": "sha512-HIVhnU8R9tF2YBMXOF2x+TKt3ia+caSHGsycSqrfkd426vH/jwm7w19YQCWsA8jMQJXvAsniLYMiJaNugxUFtA==",
      "license": "Zlib",
      "peerDependencies": {
        "three": ">= 0.168.0 < 0.188.0"
      }
    },
    "node_modules/potpack": {
      "version": "1.0.2",
      "resolved": "https://registry.npmjs.org/potpack/-/potpack-1.0.2.tgz",
      "integrity": "sha512-choctRBIV9EMT9WGAZHn3V7t0Z2pMQyl0EZE6pFc/6ml3ssw7Dlf/oAOvFwjm1HVsqfQN8GfeFyJ+d8tRzqueQ==",
      "license": "ISC"
    },
    "node_modules/prismjs": {
      "version": "1.30.0",
      "resolved": "https://registry.npmjs.org/prismjs/-/prismjs-1.30.0.tgz",
      "integrity": "sha512-DEvV2ZF2r2/63V+tK8hQvrR2ZGn10srHbXviTlcv7Kpzw8jWiNTqbVgjO3IY8RxrrOUF8VPMQQFysYYYv0YZxw==",
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/prompts": {
      "version": "2.4.2",
      "resolved": "https://registry.npmjs.org/prompts/-/prompts-2.4.2.tgz",
      "integrity": "sha512-NxNv/kLguCA7p3jE8oL2aEBsrJWgAakBpgmgK6lpPWV+WuOmY6r2/zbAVnP+T8bQlA0nzHXSJSJW0Hq7ylaD2Q==",
      "license": "MIT",
      "dependencies": {
        "kleur": "^3.0.3",
        "sisteransi": "^1.0.5"
      },
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/react": {
      "version": "18.3.1",
      "resolved": "https://registry.npmjs.org/react/-/react-18.3.1.tgz",
      "integrity": "sha512-wS+hAgJShR0KhEvPJArfuPVN1+Hz1t0Y6n5jLrGQbkb4urgPE/0Rve+1kMB1v/oWgHgm4WIcV+i7F2pTVj+2iQ==",
      "license": "MIT",
      "dependencies": {
        "loose-envify": "^1.1.0"
      },
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/react-dom": {
      "version": "18.3.1",
      "resolved": "https://registry.npmjs.org/react-dom/-/react-dom-18.3.1.tgz",
      "integrity": "sha512-5m4nQKp+rZRb09LNH59GM4BxTh9251/ylbKIbpe7TpGxfJ+9kv6BLkLBXIjjspbgbnIBNqlI23tRnTWT0snUIw==",
      "license": "MIT",
      "dependencies": {
        "loose-envify": "^1.1.0",
        "scheduler": "^0.23.2"
      },
      "peerDependencies": {
        "react": "^18.3.1"
      }
    },
    "node_modules/react-dom/node_modules/scheduler": {
      "version": "0.23.2",
      "resolved": "https://registry.npmjs.org/scheduler/-/scheduler-0.23.2.tgz",
      "integrity": "sha512-UOShsPwz7NrMUqhR6t0hWjFduvOzbtv7toDH1/hIrfRNIDBnnBWd0CwJTGvTpngVlmwGCdP9/Zl/tVrDqcuYzQ==",
      "license": "MIT",
      "dependencies": {
        "loose-envify": "^1.1.0"
      }
    },
    "node_modules/react-reconciler": {
      "version": "0.27.0",
      "resolved": "https://registry.npmjs.org/react-reconciler/-/react-reconciler-0.27.0.tgz",
      "integrity": "sha512-HmMDKciQjYmBRGuuhIaKA1ba/7a+UsM5FzOZsMO2JYHt9Jh8reCb7j1eDC95NOyUlKM9KRyvdx0flBuDvYSBoA==",
      "license": "MIT",
      "dependencies": {
        "loose-envify": "^1.1.0",
        "scheduler": "^0.21.0"
      },
      "engines": {
        "node": ">=0.10.0"
      },
      "peerDependencies": {
        "react": "^18.0.0"
      }
    },
    "node_modules/react-refresh": {
      "version": "0.18.0",
      "resolved": "https://registry.npmjs.org/react-refresh/-/react-refresh-0.18.0.tgz",
      "integrity": "sha512-QgT5//D3jfjJb6Gsjxv0Slpj23ip+HtOpnNgnb2S5zU3CB26G/IDPGoy4RJB42wzFE46DRsstbW6tKHoKbhAxw==",
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/react-use-measure": {
      "version": "2.1.7",
      "resolved": "https://registry.npmjs.org/react-use-measure/-/react-use-measure-2.1.7.tgz",
      "integrity": "sha512-KrvcAo13I/60HpwGO5jpW7E9DfusKyLPLvuHlUyP5zqnmAPhNc6qTRjUQrdTADl0lpPpDVU2/Gg51UlOGHXbdg==",
      "license": "MIT",
      "peerDependencies": {
        "react": ">=16.13",
        "react-dom": ">=16.13"
      },
      "peerDependenciesMeta": {
        "react-dom": {
          "optional": true
        }
      }
    },
    "node_modules/recast": {
      "version": "0.23.21",
      "resolved": "https://registry.npmjs.org/recast/-/recast-0.23.21.tgz",
      "integrity": "sha512-mFAyJq9vUbSTARLZUvAEf1z3YxlvAwswbmxMx2mPA/MSm4KmpwvwvhsH/NIrZhyOuwD60Lzyw2qh83uCbgTPYw==",
      "license": "MIT",
      "dependencies": {
        "ast-types": "^0.16.1",
        "esprima": "~4.0.0",
        "source-map": "~0.6.1",
        "tiny-invariant": "^1.3.3",
        "tslib": "^2.0.1"
      },
      "engines": {
        "node": ">= 4"
      }
    },
    "node_modules/recast/node_modules/source-map": {
      "version": "0.6.1",
      "resolved": "https://registry.npmjs.org/source-map/-/source-map-0.6.1.tgz",
      "integrity": "sha512-UjgapumWlbMhkBgzT7Ykc5YXUT46F0iKu8SGXq0bcwP5dz/h0Plj6enJqjz1Zbq2l5WaqYnrVbwWOWMyF3F47g==",
      "license": "BSD-3-Clause",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/remotion": {
      "version": "4.0.548",
      "resolved": "https://registry.npmjs.org/remotion/-/remotion-4.0.548.tgz",
      "integrity": "sha512-m2nLnpo8cr/L74og353dJfGwhKW/eopo3b36fJFQ3GEJztnMFxa3CwOP++zJxx8KsfEnp0HOb7Jivxwx66iC0g==",
      "license": "SEE LICENSE IN LICENSE.md",
      "peerDependencies": {
        "react": ">=16.8.0",
        "react-dom": ">=16.8.0"
      }
    },
    "node_modules/require-from-string": {
      "version": "2.0.2",
      "resolved": "https://registry.npmjs.org/require-from-string/-/require-from-string-2.0.2.tgz",
      "integrity": "sha512-Xf0nWe6RseziFMu+Ap9biiUbmplq6S9/p+7w7YXP/JBHhrUDDUhwa+vANyubuqfZWTveU//DYVGsDG7RKL/vEw==",
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/resolve-from": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/resolve-from/-/resolve-from-4.0.0.tgz",
      "integrity": "sha512-pb/MYmXstAkysRFx8piNI1tGFNQIFA3vkE3Gq4EuA1dF6gHp/+vgZqsCGJapvy8N3Q+4o7FwvquPJcnZ7RYy4g==",
      "license": "MIT",
      "engines": {
        "node": ">=4"
      }
    },
    "node_modules/scheduler": {
      "version": "0.21.0",
      "resolved": "https://registry.npmjs.org/scheduler/-/scheduler-0.21.0.tgz",
      "integrity": "sha512-1r87x5fz9MXqswA2ERLo0EbOAU74DpIUO090gIasYTqlVoJeMcl+Z1Rg7WHz+qtPujhS/hGIt9kxZOYBV3faRQ==",
      "license": "MIT",
      "dependencies": {
        "loose-envify": "^1.1.0"
      }
    },
    "node_modules/schema-utils": {
      "version": "4.8.6",
      "resolved": "https://registry.npmjs.org/schema-utils/-/schema-utils-4.8.6.tgz",
      "integrity": "sha512-p1AakpIb7UaoNejuUDx3I4Szh1rRrTurfbHpdyeUvOLWeZ+2D93xepCWWb1bhA9l/Ca0msnHIxtRAVXknESeHA==",
      "license": "MIT",
      "dependencies": {
        "@types/json-schema": "^7.0.15",
        "ajv": "^8.20.0",
        "ajv-formats": "^3.0.1",
        "ajv-keywords": "^5.1.0"
      },
      "bin": {
        "schema-utils": "bin/schema-utils.js"
      },
      "engines": {
        "node": ">= 10.13.0"
      },
      "funding": {
        "type": "opencollective",
        "url": "https://opencollective.com/webpack"
      },
      "peerDependencies": {
        "webpack": "^5.0.0"
      },
      "peerDependenciesMeta": {
        "webpack": {
          "optional": true
        }
      }
    },
    "node_modules/semver": {
      "version": "7.5.3",
      "resolved": "https://registry.npmjs.org/semver/-/semver-7.5.3.tgz",
      "integrity": "sha512-QBlUtyVk/5EeHbi7X0fw6liDZc7BBmEaSYn01fMU1OUYbf6GPsbTtd8WmnqbI20SeycoHSeiybkE/q1Q+qlThQ==",
      "license": "ISC",
      "dependencies": {
        "lru-cache": "^6.0.0"
      },
      "bin": {
        "semver": "bin/semver.js"
      },
      "engines": {
        "node": ">=10"
      }
    },
    "node_modules/semver/node_modules/lru-cache": {
      "version": "6.0.0",
      "resolved": "https://registry.npmjs.org/lru-cache/-/lru-cache-6.0.0.tgz",
      "integrity": "sha512-Jo6dJ04CmSjuznwJSS3pUeWmd/H0ffTlkXXgwZi+eq1UCmqQwCh+eLsYOYCwY991i2Fah4h1BEMCx4qThGbsiA==",
      "license": "ISC",
      "dependencies": {
        "yallist": "^4.0.0"
      },
      "engines": {
        "node": ">=10"
      }
    },
    "node_modules/semver/node_modules/yallist": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/yallist/-/yallist-4.0.0.tgz",
      "integrity": "sha512-3wdGidZyq5PB084XLES5TpOSRA3wjXAlIWMhum2kRcv/41Sn2emQ0dycQW4uZXLejwKvg6EsvbdlVL+FYEct7A==",
      "license": "ISC"
    },
    "node_modules/shebang-command": {
      "version": "2.0.0",
      "resolved": "https://registry.npmjs.org/shebang-command/-/shebang-command-2.0.0.tgz",
      "integrity": "sha512-kHxr2zZpYtdmrN1qDjrrX/Z1rR1kG8Dx+gkpK1G4eXmvXswmcE1hTWBWYUzlraYw1/yZp6YuDY77YtvbN0dmDA==",
      "license": "MIT",
      "dependencies": {
        "shebang-regex": "^3.0.0"
      },
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/shebang-regex": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/shebang-regex/-/shebang-regex-3.0.0.tgz",
      "integrity": "sha512-7++dFhtcx3353uBaq8DDR4NuxBetBzC7ZQOhmTQInHEd6bSrXdiEyzCvG07Z44UYdLShWUyXt5M/yhz8ekcb1A==",
      "license": "MIT",
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/signal-exit": {
      "version": "3.0.7",
      "resolved": "https://registry.npmjs.org/signal-exit/-/signal-exit-3.0.7.tgz",
      "integrity": "sha512-wnD2ZE+l+SPC/uoS0vXeE9L1+0wuaMqKlfz9AMUo38JsyLSBWSFcHR1Rri62LZc12vLr1gb3jl7iwQhgwpAbGQ==",
      "license": "ISC"
    },
    "node_modules/sisteransi": {
      "version": "1.0.5",
      "resolved": "https://registry.npmjs.org/sisteransi/-/sisteransi-1.0.5.tgz",
      "integrity": "sha512-bLGGlR1QxBcynn2d5YmDX4MGjlZvy2MRBDRNHLJ8VI6l6+9FUiyTFNJ0IveOSP0bcXgVDPRcfGqA0pjaqUpfVg==",
      "license": "MIT"
    },
    "node_modules/snake-case": {
      "version": "3.0.4",
      "resolved": "https://registry.npmjs.org/snake-case/-/snake-case-3.0.4.tgz",
      "integrity": "sha512-LAOh4z89bGQvl9pFfNF8V146i7o7/CqFPbqzYgP+yYzDIDeS9HaNFtXABamRW+AQzEVODcvE79ljJ+8a9YSdMg==",
      "license": "MIT",
      "dependencies": {
        "dot-case": "^3.0.4",
        "tslib": "^2.0.3"
      }
    },
    "node_modules/source-map": {
      "version": "0.8.0",
      "resolved": "https://registry.npmjs.org/source-map/-/source-map-0.8.0.tgz",
      "integrity": "sha512-d8EqvL+k/SOXCreS/SUzg2ciyHqBBLcN/yuRjFsbvVhHTE2pgei7oAhmPM7kWFbkX6OSMQfUq4KbkF3au9lhYQ==",
      "license": "BSD-3-Clause",
      "engines": {
        "node": ">= 12"
      }
    },
    "node_modules/source-map-js": {
      "version": "1.3.0",
      "resolved": "https://registry.npmjs.org/source-map-js/-/source-map-js-1.3.0.tgz",
      "integrity": "sha512-pdUVfIWcK0kCgK831ibqkZDcL7I9zljjOu0TQFnA+fiQ6y1CYqYB7RkTOHHO45FGMg5P/Mvk/+4ToQ7gAYAL5Q==",
      "license": "BSD-3-Clause",
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/source-map-support": {
      "version": "0.5.21",
      "resolved": "https://registry.npmjs.org/source-map-support/-/source-map-support-0.5.21.tgz",
      "integrity": "sha512-uBHU3L3czsIyYXKX88fdrGovxdSCoTGDRZ6SYXtSRxLZUzHg5P/66Ht6uoUlHu9EZod+inXhKo3qQgwXUT/y1w==",
      "license": "MIT",
      "dependencies": {
        "buffer-from": "^1.0.0",
        "source-map": "^0.6.0"
      }
    },
    "node_modules/source-map-support/node_modules/source-map": {
      "version": "0.6.1",
      "resolved": "https://registry.npmjs.org/source-map/-/source-map-0.6.1.tgz",
      "integrity": "sha512-UjgapumWlbMhkBgzT7Ykc5YXUT46F0iKu8SGXq0bcwP5dz/h0Plj6enJqjz1Zbq2l5WaqYnrVbwWOWMyF3F47g==",
      "license": "BSD-3-Clause",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/strip-final-newline": {
      "version": "2.0.0",
      "resolved": "https://registry.npmjs.org/strip-final-newline/-/strip-final-newline-2.0.0.tgz",
      "integrity": "sha512-BrpvfNAE3dcvq7ll3xVumzjKjZQ5tI1sEUIKr3Uoks0XUl45St3FlatVqef9prk4jRDzhW6WZg+3bk93y6pLjA==",
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/style-loader": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/style-loader/-/style-loader-4.0.0.tgz",
      "integrity": "sha512-1V4WqhhZZgjVAVJyt7TdDPZoPBPNHbekX4fWnCJL1yQukhCeZhJySUL+gL9y6sNdN95uEOS83Y55SqHcP7MzLA==",
      "license": "MIT",
      "engines": {
        "node": ">= 18.12.0"
      },
      "funding": {
        "type": "opencollective",
        "url": "https://opencollective.com/webpack"
      },
      "peerDependencies": {
        "webpack": "^5.27.0"
      }
    },
    "node_modules/supports-color": {
      "version": "8.1.1",
      "resolved": "https://registry.npmjs.org/supports-color/-/supports-color-8.1.1.tgz",
      "integrity": "sha512-MpUEN2OodtUzxvKQl72cUF7RQ5EiHsGvSsVG0ia9c5RbWGL2CI4C7EpPS8UTBIplnlzZiNuV56w+FuNxy3ty2Q==",
      "license": "MIT",
      "dependencies": {
        "has-flag": "^4.0.0"
      },
      "engines": {
        "node": ">=10"
      },
      "funding": {
        "url": "https://github.com/chalk/supports-color?sponsor=1"
      }
    },
    "node_modules/suspend-react": {
      "version": "0.1.3",
      "resolved": "https://registry.npmjs.org/suspend-react/-/suspend-react-0.1.3.tgz",
      "integrity": "sha512-aqldKgX9aZqpoDp3e8/BZ8Dm7x1pJl+qI3ZKxDN0i/IQTWUwBx/ManmlVJ3wowqbno6c2bmiIfs+Um6LbsjJyQ==",
      "license": "MIT",
      "peerDependencies": {
        "react": ">=17.0"
      }
    },
    "node_modules/svg-parser": {
      "version": "2.1.0",
      "resolved": "https://registry.npmjs.org/svg-parser/-/svg-parser-2.1.0.tgz",
      "integrity": "sha512-bwLf38YmY+TDYHJw1Ex0Co8c4yeXuJAo8YnXGZrscxrvYoVVIvLeniEkV1Ks/54VteMnL4FtyN1+P+TZJdUPmQ==",
      "license": "MIT",
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/tapable": {
      "version": "2.3.5",
      "resolved": "https://registry.npmjs.org/tapable/-/tapable-2.3.5.tgz",
      "integrity": "sha512-d3v8XoKcB6f2Ez2phHYI8ywkzkSoApnmrgnEkd9JWSZAaWpUI9xWYJFpe1Qorw+iUCnPGAXSZzCQXxmsMib8IA==",
      "license": "MIT",
      "engines": {
        "node": ">=6"
      },
      "funding": {
        "type": "opencollective",
        "url": "https://opencollective.com/webpack"
      }
    },
    "node_modules/terser": {
      "version": "5.51.4",
      "resolved": "https://registry.npmjs.org/terser/-/terser-5.51.4.tgz",
      "integrity": "sha512-VPi1CkDvCWLGUVIToctNBG+NdHbSXwOPjHJnQ3pdB0XknaldnI76wSkAFOGxV2ZdkzOP5d6gpQ5c58XvDghRvw==",
      "license": "BSD-2-Clause",
      "dependencies": {
        "@jridgewell/source-map": "^0.3.3",
        "acorn": "^8.15.0",
        "commander": "^2.20.0",
        "source-map-support": "~0.5.20"
      },
      "bin": {
        "terser": "bin/terser"
      },
      "engines": {
        "node": ">=10"
      }
    },
    "node_modules/terser-webpack-plugin": {
      "version": "5.6.1",
      "resolved": "https://registry.npmjs.org/terser-webpack-plugin/-/terser-webpack-plugin-5.6.1.tgz",
      "integrity": "sha512-201R5j+sJpK8nFWwKVyNfZot8FaJbLZDq5evriVzbV1wDtSXDjRUDRfJzHpAaxFDMEhsZL1QkeqM61wgsS3KaQ==",
      "license": "MIT",
      "dependencies": {
        "@jridgewell/trace-mapping": "^0.3.25",
        "jest-worker": "^27.4.5",
        "schema-utils": "^4.3.0",
        "terser": "^5.31.1"
      },
      "engines": {
        "node": ">= 10.13.0"
      },
      "funding": {
        "type": "opencollective",
        "url": "https://opencollective.com/webpack"
      },
      "peerDependencies": {
        "webpack": "^5.1.0"
      },
      "peerDependenciesMeta": {
        "@minify-html/node": {
          "optional": true
        },
        "@swc/core": {
          "optional": true
        },
        "@swc/css": {
          "optional": true
        },
        "@swc/html": {
          "optional": true
        },
        "clean-css": {
          "optional": true
        },
        "cssnano": {
          "optional": true
        },
        "csso": {
          "optional": true
        },
        "esbuild": {
          "optional": true
        },
        "html-minifier-terser": {
          "optional": true
        },
        "lightningcss": {
          "optional": true
        },
        "postcss": {
          "optional": true
        },
        "uglify-js": {
          "optional": true
        }
      }
    },
    "node_modules/three": {
      "version": "0.187.0",
      "resolved": "https://registry.npmjs.org/three/-/three-0.187.0.tgz",
      "integrity": "sha512-Qiu7R+Cmh8CstZsY1uJOSWnVlfo7ZtNLV7mF8Jltk3LB3AtDu9cRZlcnRKkAk8Y4z6KKw35z7Y7Urd7jWY8etA==",
      "license": "MIT"
    },
    "node_modules/three-stdlib": {
      "version": "2.36.1",
      "resolved": "https://registry.npmjs.org/three-stdlib/-/three-stdlib-2.36.1.tgz",
      "integrity": "sha512-XyGQrFmNQ5O/IoKm556ftwKsBg11TIb301MB5dWNicziQBEs2g3gtOYIf7pFiLa0zI2gUwhtCjv9fmjnxKZ1Cg==",
      "license": "MIT",
      "dependencies": {
        "@types/draco3d": "^1.4.0",
        "@types/offscreencanvas": "^2019.6.4",
        "@types/webxr": "^0.5.2",
        "draco3d": "^1.4.1",
        "fflate": "^0.6.9",
        "potpack": "^1.0.1"
      },
      "peerDependencies": {
        "three": ">=0.128.0"
      }
    },
    "node_modules/three-stdlib/node_modules/fflate": {
      "version": "0.6.11",
      "resolved": "https://registry.npmjs.org/fflate/-/fflate-0.6.11.tgz",
      "integrity": "sha512-3JyEFWGjFn7zHmoa9+zG1BmW7X2okcmAB+0Cnu9UFbVs/jCBnl2A8o065ZlXiw145K3eBM3uLuzrYXC0RK7eDg==",
      "license": "MIT"
    },
    "node_modules/tiny-invariant": {
      "version": "1.3.3",
      "resolved": "https://registry.npmjs.org/tiny-invariant/-/tiny-invariant-1.3.3.tgz",
      "integrity": "sha512-+FbBPE1o9QAYvviau/qC5SE3caw21q3xkvWKBtja5vgqOWIHHJ3ioaq1VPfn/Szqctz2bU/oYeKd9/z5BL+PVg==",
      "license": "MIT"
    },
    "node_modules/to-fast-properties": {
      "version": "2.0.0",
      "resolved": "https://registry.npmjs.org/to-fast-properties/-/to-fast-properties-2.0.0.tgz",
      "integrity": "sha512-/OaKK0xYrs3DmxRYqL/yDc+FxFUVYhDlXMhRmv3z915w2HF1tnN1omB354j8VUGO/hbRzyD6Y3sA7v7GS/ceog==",
      "license": "MIT",
      "engines": {
        "node": ">=4"
      }
    },
    "node_modules/tslib": {
      "version": "2.9.1",
      "resolved": "https://registry.npmjs.org/tslib/-/tslib-2.9.1.tgz",
      "integrity": "sha512-a4Ux9VKuIMHsOS7ENbEq6hK2ZGYIT27Rtl0E4eD9KqwxhKiQeMZE/9xb3IdYwWaSOyIBQLExhQgXDTYoiCxnWA==",
      "license": "0BSD"
    },
    "node_modules/tsx": {
      "version": "4.23.15",
      "resolved": "https://registry.npmjs.org/tsx/-/tsx-4.23.15.tgz",
      "integrity": "sha512-Yiex1Ovn8z2xPpOWckIiysV1SSyRMY9BkLF++q0yKiDxCqRhosKfMg3janKkiLBwZ5c/YryloKwGZcrEmtwxKw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "esbuild": "~0.28.0"
      },
      "bin": {
        "tsx": "dist/cli.mjs"
      },
      "engines": {
        "node": ">=18.0.0"
      },
      "optionalDependencies": {
        "fsevents": "~2.3.3"
      }
    },
    "node_modules/typescript": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/typescript/-/typescript-7.0.2.tgz",
      "integrity": "sha512-8FYau96o3NKOhbjKi/qNvG/W5jhzxkbdm5sj9AbZ/5T5sWqn3hJgLfGx27sRKZWTvyzCP8dLRBTf5tBTSRVUNA==",
      "devOptional": true,
      "license": "Apache-2.0",
      "bin": {
        "tsc": "bin/tsc"
      },
      "engines": {
        "node": ">=16.20.0"
      },
      "optionalDependencies": {
        "@typescript/typescript-aix-ppc64": "7.0.2",
        "@typescript/typescript-darwin-arm64": "7.0.2",
        "@typescript/typescript-darwin-x64": "7.0.2",
        "@typescript/typescript-freebsd-arm64": "7.0.2",
        "@typescript/typescript-freebsd-x64": "7.0.2",
        "@typescript/typescript-linux-arm": "7.0.2",
        "@typescript/typescript-linux-arm64": "7.0.2",
        "@typescript/typescript-linux-loong64": "7.0.2",
        "@typescript/typescript-linux-mips64el": "7.0.2",
        "@typescript/typescript-linux-ppc64": "7.0.2",
        "@typescript/typescript-linux-riscv64": "7.0.2",
        "@typescript/typescript-linux-s390x": "7.0.2",
        "@typescript/typescript-linux-x64": "7.0.2",
        "@typescript/typescript-netbsd-arm64": "7.0.2",
        "@typescript/typescript-netbsd-x64": "7.0.2",
        "@typescript/typescript-openbsd-arm64": "7.0.2",
        "@typescript/typescript-openbsd-x64": "7.0.2",
        "@typescript/typescript-sunos-x64": "7.0.2",
        "@typescript/typescript-win32-arm64": "7.0.2",
        "@typescript/typescript-win32-x64": "7.0.2"
      }
    },
    "node_modules/undici-types": {
      "version": "6.21.0",
      "resolved": "https://registry.npmjs.org/undici-types/-/undici-types-6.21.0.tgz",
      "integrity": "sha512-iwDZqg0QAGrg9Rav5H4n0M64c3mkR59cJ6wQp+7C4nI0gsmExaedaYLNO44eT4AtBBwjbTiGPMlt2Md0T9H9JQ==",
      "license": "MIT"
    },
    "node_modules/update-browserslist-db": {
      "version": "1.4.0",
      "resolved": "https://registry.npmjs.org/update-browserslist-db/-/update-browserslist-db-1.4.0.tgz",
      "integrity": "sha512-WPJuOnjI9FWDct4fB+ej4Mz8opLaw5CDcZ2t44tFZ0vIQVYWzBhWR3mkixuUj/A7+vY4V9+ApOZ2YYLwdgq46w==",
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/browserslist"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/browserslist"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "escalade": "^3.2.0",
        "picocolors": "^1.1.1"
      },
      "bin": {
        "update-browserslist-db": "cli.js"
      },
      "peerDependencies": {
        "browserslist": ">= 4.21.0"
      }
    },
    "node_modules/util-deprecate": {
      "version": "1.0.2",
      "resolved": "https://registry.npmjs.org/util-deprecate/-/util-deprecate-1.0.2.tgz",
      "integrity": "sha512-EPD5q1uXyFxJpCrLnCc1nHnq3gOa6DZBocAIiI2TaSCA7VCJ1UJDMagCzIkXNsUYfD1daK//LTEQ8xiIbrHtcw==",
      "license": "MIT"
    },
    "node_modules/watchpack": {
      "version": "2.6.4",
      "resolved": "https://registry.npmjs.org/watchpack/-/watchpack-2.6.4.tgz",
      "integrity": "sha512-5H3Tce2GfzWbcr9VnSqyak2whFaONw4BdmI5BDnMXold4qSlCFd64XaMQESRh2vkDKmdUkv6rUo17UvZ9f9nXw==",
      "license": "MIT",
      "dependencies": {
        "graceful-fs": "^4.1.2"
      },
      "engines": {
        "node": ">=10.13.0"
      }
    },
    "node_modules/webpack": {
      "version": "5.105.0",
      "resolved": "https://registry.npmjs.org/webpack/-/webpack-5.105.0.tgz",
      "integrity": "sha512-gX/dMkRQc7QOMzgTe6KsYFM7DxeIONQSui1s0n/0xht36HvrgbxtM1xBlgx596NbpHuQU8P7QpKwrZYwUX48nw==",
      "license": "MIT",
      "dependencies": {
        "@types/eslint-scope": "^3.7.7",
        "@types/estree": "^1.0.8",
        "@types/json-schema": "^7.0.15",
        "@webassemblyjs/ast": "^1.14.1",
        "@webassemblyjs/wasm-edit": "^1.14.1",
        "@webassemblyjs/wasm-parser": "^1.14.1",
        "acorn": "^8.15.0",
        "acorn-import-phases": "^1.0.3",
        "browserslist": "^4.28.1",
        "chrome-trace-event": "^1.0.2",
        "enhanced-resolve": "^5.19.0",
        "es-module-lexer": "^2.0.0",
        "eslint-scope": "5.1.1",
        "events": "^3.2.0",
        "glob-to-regexp": "^0.4.1",
        "graceful-fs": "^4.2.11",
        "json-parse-even-better-errors": "^2.3.1",
        "loader-runner": "^4.3.1",
        "mime-types": "^2.1.27",
        "neo-async": "^2.6.2",
        "schema-utils": "^4.3.3",
        "tapable": "^2.3.0",
        "terser-webpack-plugin": "^5.3.16",
        "watchpack": "^2.5.1",
        "webpack-sources": "^3.3.3"
      },
      "bin": {
        "webpack": "bin/webpack.js"
      },
      "engines": {
        "node": ">=10.13.0"
      },
      "funding": {
        "type": "opencollective",
        "url": "https://opencollective.com/webpack"
      },
      "peerDependenciesMeta": {
        "webpack-cli": {
          "optional": true
        }
      }
    },
    "node_modules/webpack-sources": {
      "version": "3.7.1",
      "resolved": "https://registry.npmjs.org/webpack-sources/-/webpack-sources-3.7.1.tgz",
      "integrity": "sha512-mcxs7A2LsEdwsNqQburqS4QHPR2Ca3NGplUakn6J5GPQvnVZ4oD4IM4FJcT3f8AVN2e2EsjuIVxKj4rorHvyuQ==",
      "license": "MIT",
      "engines": {
        "node": ">=10.13.0"
      }
    },
    "node_modules/which": {
      "version": "2.0.2",
      "resolved": "https://registry.npmjs.org/which/-/which-2.0.2.tgz",
      "integrity": "sha512-BLI3Tl1TW3Pvl70l3yq3Y64i+awpwXqsGBYWkkqMtnbXgrMD+yj7rhW0kuEDxzJaYXGjEW5ogapKNMEKNMjibA==",
      "license": "ISC",
      "dependencies": {
        "isexe": "^2.0.0"
      },
      "bin": {
        "node-which": "bin/node-which"
      },
      "engines": {
        "node": ">= 8"
      }
    },
    "node_modules/ws": {
      "version": "8.21.0",
      "resolved": "https://registry.npmjs.org/ws/-/ws-8.21.0.tgz",
      "integrity": "sha512-Vsp28b7DRcimFQvrqu2Wek3z1iYxDCWqHYB8Qsnk/S4RfaCQzPGPyBNuVjJV3cd6UiKtUtp6sNM77gWvzcCH+g==",
      "license": "MIT",
      "engines": {
        "node": ">=10.0.0"
      },
      "peerDependencies": {
        "bufferutil": "^4.0.1",
        "utf-8-validate": ">=5.0.2"
      },
      "peerDependenciesMeta": {
        "bufferutil": {
          "optional": true
        },
        "utf-8-validate": {
          "optional": true
        }
      }
    },
    "node_modules/yallist": {
      "version": "3.1.1",
      "resolved": "https://registry.npmjs.org/yallist/-/yallist-3.1.1.tgz",
      "integrity": "sha512-a4UGQaWPH59mOXUYnAG2ewncQS4i4F43Tv3JoAM+s2VDAmS9NsK8GpDMLrCHPksFT7h3K6TOoUNn2pb7RoXx4g==",
      "license": "ISC"
    },
    "node_modules/zod": {
      "version": "4.6.7",
      "resolved": "https://registry.npmjs.org/zod/-/zod-4.6.7.tgz",
      "integrity": "sha512-g8W2D2kU6a8untc053fX1uVBKzM7yqAxW/3zwk83+6RyF2+SKOuV+c0wBDhUwzV1PaGapmZH+rmcUzPf+3CGwg==",
      "license": "MIT",
      "funding": {
        "url": "https://github.com/sponsors/colinhacks"
      }
    },
    "node_modules/zustand": {
      "version": "3.7.2",
      "resolved": "https://registry.npmjs.org/zustand/-/zustand-3.7.2.tgz",
      "integrity": "sha512-PIJDIZKtokhof+9+60cpockVOq05sJzHCriyvaLBmEJixseQ1a5Kdov6fWZfWOu5SK9c+FhH1jU0tntLxRJYMA==",
      "license": "MIT",
      "engines": {
        "node": ">=12.7.0"
      },
      "peerDependencies": {
        "react": ">=16.8"
      },
      "peerDependenciesMeta": {
        "react": {
          "optional": true
        }
      }
    }
  }
}
```

## K02 — ricks-clips-studio/code/package.json

```text
{
  "name": "animated-shorts-kit",
  "private": true,
  "scripts": {
    "studio": "remotion studio src/§ K39",
    "still": "remotion still src/§ K39 Preview out/still.png --frame=60",
    "preview": "remotion render src/§ K39 Preview out/preview_lite.mp4",
    "gates": "tsx --tsconfig src/videos/01_example/§ K48 src/engine/check/§ K18",
    "still:full": "REMOTION_LOOK=full remotion still src/§ K39 Preview out/still_full.png --frame=60",
    "preview:full": "REMOTION_LOOK=full remotion render src/§ K39 Preview out/preview_full.mp4"
  },
  "dependencies": {
    "@fontsource/archivo-black": "^5.3.0",
    "@react-three/fiber": "^8.18.0",
    "@react-three/postprocessing": "^2.19.1",
    "@remotion/cli": "^4.0.545",
    "@remotion/three": "^4.0.545",
    "postprocessing": "^6.39.6",
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "remotion": "^4.0.545",
    "three": "^0.187.0"
  },
  "devDependencies": {
    "tsx": "^4.23.15",
    "@types/node": "^22.0.0",
    "@types/react": "^19.3.0",
    "@types/three": "^0.187.0",
    "typescript": "^7.0.2"
  }
}
```

## K03 — ricks-clips-studio/code/remotion.config.ts

```text
import {Config} from '@remotion/cli/config';
import path from 'path';
import webpack from 'webpack';
// Mac: use the GPU (Metal). Other systems keep Remotion's default.
if (process.platform === 'darwin') Config.setChromiumOpenGlRenderer('angle');
// Windows: use the GPU too (ANGLE / Direct3D). Without it Chrome falls back to software WebGL, which is so slow that frames time out.
if (process.platform === 'win32') Config.setChromiumOpenGlRenderer('angle');
// A frame of the 3D street (shadow map, textures, post effects) can take long on a slower GPU: allow 5 min instead of 30 s.
Config.setDelayRenderTimeoutInMilliseconds(300000);
// @story = src/videos/<VIDEO> (§ K05 sets VIDEO).
// LIGHT: REMOTION_LOOK=lite (default) | full. "full" swaps engine/chars for engine/chars_full (face light + brush line weight).
Config.overrideWebpackConfig((c) => {
  const v = process.env.VIDEO || '01_example';
  const full = process.env.REMOTION_LOOK === 'full';
  const plugins = full ? [...(c.plugins ?? []), new webpack.NormalModuleReplacementPlugin(/(^|\/)chars\/(rig|charparts|faceLight)$/, (r: any) => { r.request = r.request.replace(/chars\/(rig|charparts|faceLight)$/, 'chars_full/$1'); })] : c.plugins;
  return {...c, plugins, resolve: {...c.resolve, alias: {...(c.resolve?.alias ?? {}), '@story': path.resolve(process.cwd(), 'src/videos', v)}}};
});
```

## K04 — ricks-clips-studio/code/render.bat

```text
@echo off
rem Double-click (Windows) -> pick a video -> checks -> pick the LIGHT -> render on YOUR computer (fast).
rem Same steps as § K05 (Mac). Old renders are never overwritten (new files get _b, _c, ...).
setlocal EnableDelayedExpansion
cd /d "%~dp0"
where node >nul 2>nul || (echo Install Node.js LTS from https://nodejs.org, then run this again.& pause & exit /b 1)
if not exist node_modules\remotion\ (
  echo First run: installing, this takes a few minutes...
  call npm install || (echo npm install failed.& pause & exit /b 1)
)
set n=0
echo Videos:
for /d %%D in (src\videos\*) do (
  set "nm=%%~nxD"
  if not "!nm:~0,1!"=="_" (set /a n+=1 & set "V!n!=%%~nxD" & echo   !n!^) %%~nxD)
)
set k=!n!
if !n! gtr 1 set /p k=Which video? [!n!]
if "!k!"=="" set k=!n!
set "VIDEO=!V%k%!"
echo == checks for %VIDEO% ==
call npx tsx --tsconfig src\videos\%VIDEO%\§ K48 src\engine\check\§ K18 || (echo CHECKS FAILED - send this window to Claude.& pause & exit /b 1)
echo LIGHT:  1^) Lite  (soft premium light + colour)   2^) Full  (Lite + face shading + brush line weight)   3^) Both (to compare)
set /p lk=Choose 1, 2 or 3:
set "LOOKS=lite"
if "%lk%"=="2" set "LOOKS=full"
if "%lk%"=="3" set "LOOKS=lite full"
echo SIZE:  1^) Preview (540x960, fast)   2^) Full HD (1080x1920)
set /p c=Choose 1 or 2:
set "COMP=Preview" & set "SUF=preview"
if "%c%"=="2" (set "COMP=Video" & set "SUF=full")
if not exist out mkdir out
for %%L in (%LOOKS%) do call :render %%L
start "" out
echo Done.
pause
exit /b 0

:render
set "REMOTION_LOOK=%1"
set "F=out\%VIDEO%_%1_%SUF%.mp4"
for %%x in (b c d e f g h i j k) do if exist "!F!" set "F=out\%VIDEO%_%1_%SUF%_%%x.mp4"
echo == rendering !F! ==
call npx remotion render src\§ K39 %COMP% "!F!" --codec h264 --concurrency=1 --timeout=300000 && echo Saved: !F!
exit /b 0
```

## K05 — ricks-clips-studio/code/render.command

```text
#!/bin/bash
# Double-click (Mac) -> pick a video -> checks -> pick the LIGHT -> render on YOUR computer (fast).
# Windows/Linux: run the same npx lines in a terminal (see § C).
cd "$(dirname "$0")"
export PATH="/usr/local/bin:/opt/homebrew/bin:$PATH"
if ! command -v node >/dev/null; then echo "Install Node.js (LTS) from https://nodejs.org, then run this again."; read -p "Press Enter"; exit 1; fi
[ -d node_modules/remotion ] || { echo "First run: installing (a few minutes)..."; npm install || { read -p "npm install failed. Press Enter"; exit 1; }; }
VIDS=($(ls -d src/videos/[0-9]*/ | xargs -n1 basename))
echo "Videos:"; for i in "${!VIDS[@]}"; do echo "  $((i+1))) ${VIDS[$i]}"; done
if [ ${#VIDS[@]} -eq 1 ]; then n=1; else read -p "Which video? " n; fi
export VIDEO=${VIDS[$((n-1))]}
echo "== checks =="; npx tsx --tsconfig src/videos/$VIDEO/§ K48 src/engine/check/§ K18 || { echo "CHECKS FAILED - send this window to Claude."; read -p "Press Enter"; exit 1; }
echo "LIGHT:  1) Lite  (soft premium light + colour)   2) Full  (Lite + face shading + brush line weight)   3) Both (to compare)"
read -p "Choose 1, 2 or 3: " lk
case "$lk" in 2) LOOKS="full";; 3) LOOKS="lite full";; *) LOOKS="lite";; esac
echo "SIZE:  1) Preview (540x960, fast)   2) Full HD (1080x1920)"; read -p "Choose 1 or 2: " c
if [ "$c" = "2" ]; then COMP=Video; SUF=full; else COMP=Preview; SUF=preview; fi
mkdir -p out
for L in $LOOKS; do
  export REMOTION_LOOK=$L
  F="out/${VIDEO}_${L}_${SUF}.mp4"; for x in b c d e f g h; do [ -e "$F" ] || break; F="out/${VIDEO}_${L}_${SUF}_$x.mp4"; done
  echo "== rendering $F =="
  npx remotion render src/§ K39 $COMP "$F" --codec h264 --concurrency=2 && echo "Saved: $F"
done
open out 2>/dev/null
read -p "Done. Press Enter to close."
```

## K06 — ricks-clips-studio/code/src/Root.tsx

```text
// Registers the video chosen by the VIDEO env var (§ K05 asks). Story = src/videos/<VIDEO>/.
import {Composition} from 'remotion';
import {Video, TOTAL} from './engine/render/Video';
export const Root = () => (<>
  <Composition id="Video" component={Video} durationInFrames={TOTAL} fps={30} width={1080} height={1920} />
  <Composition id="Preview" component={Video} durationInFrames={TOTAL} fps={30} width={540} height={960} />
</>);
```

## K07 — ricks-clips-studio/code/src/engine/VERSION

```text
v2
```

## K08 — ricks-clips-studio/code/src/engine/camera/camera.ts

```text
// CAMERA v3 - subject-driven framing in REAL (voice) time.
//  - Every setup names a SUBJECT (character / cart / hand / prop / group) and a SHOT SIZE (CU, MCU, MS, FS, WS, EWS);
//    the camera position is SOLVED every frame from the subject's key points (forward kinematics of the cut-out rig),
//    the fov and the 9:16 aspect, so the subject always sits at its screen placement with headroom.
//  - Moves (push, arc, crane, fov / dolly-zoom, pan) animate the framing parameters, never raw coordinates, so a move
//    can't drift the subject out of frame. Moving subjects are followed through a +-0.2 s smoothed sample window.
//  - The camera runs on the real clock (smooth), staging runs on the old clock via warp() exactly as before.
//  - Handheld noise ~0 (reference measured 0.15-0.8 px rms @1080); short small kicks only on real hits.
import * as THREE from 'three';

export const ASPECT = 9 / 16;
const D2R = Math.PI / 180;
import {shotAt, cl, type V3, TOTAL, oldF, realOf, span, shotEndReal, T, SHOT_REAL, END_REAL} from '../core/clock';
import {stage, velocities} from '../core/staging';
import {computePose, PersonP} from '../chars/rig';
import {SK, LOOKS, CART_K} from '../chars/charparts';
import {TAKES, PROPS, KICKS, WHIPS, FLASHES} from '@story/takes';
import type {Size, Setup, Move, Take} from './takes_api';
export type {Size, Setup, Move, Take};
export {TAKES, PROPS, KICKS, WHIPS, FLASHES, oldF, realOf, span, shotEndReal, T};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const UPW = V(0, 1, 0);

const HAT_TOP: Record<string, number> = {fedora: 0.34, boater: 0.3, cloche: 0.33, cap: 0.29};
const HAT_W: Record<string, number> = {fedora: 1.4, boater: 1.32, cloche: 1.2, cap: 1.15};
export type CharPts = {head: THREE.Vector3; top: THREE.Vector3; chin: THREE.Vector3; cheekL: THREE.Vector3; cheekR: THREE.Vector3; eyes: THREE.Vector3; mouth: THREE.Vector3;
  shoulders: THREE.Vector3; hips: THREE.Vector3; feet: THREE.Vector3; footL: THREE.Vector3; footR: THREE.Vector3; handL: THREE.Vector3; handR: THREE.Vector3; basket?: THREE.Vector3; rx: number};
/** same view / facing logic as Character in § K12 */
export function viewOf(c: PersonP, cam: THREE.Vector3, vel?: THREE.Vector3 | null) {
  const yaw = Math.atan2(cam.x - c.p[0], cam.z - c.p[2]);
  let view = (c.view && c.view !== 'auto' ? c.view : 'front') as 'front' | 'side' | 'back', dir = c.dir ?? 1;
  const sp = vel ? Math.hypot(vel.x, vel.z) : 0;
  if (vel && sp > 0.0015) {
    const vx = (vel.x * Math.cos(yaw) - vel.z * Math.sin(yaw)) / sp, vz = (vel.x * Math.sin(yaw) + vel.z * Math.cos(yaw)) / sp;
    if (!c.view || c.view === 'auto') view = Math.abs(vx) > 0.6 ? 'side' : vz >= 0 ? 'front' : 'back';
    if (c.dir === undefined) dir = vx >= 0 ? 1 : -1;
  }
  if (view !== 'side' && c.dir === undefined) dir = 1;
  return {yaw, view, dir};
}
export function charPts(c: PersonP, f: number, cam: THREE.Vector3, vel?: THREE.Vector3 | null): CharPts {
  const L = LOOKS[c.who], S = L.scale ?? 1, hk = L.headK ?? 1;
  const {yaw, view, dir} = viewOf(c, cam, vel);
  const p = computePose(c, f, view, dir, cam), side = view === 'side', sg = side ? 1 : -1;
  const drop = (l: number[]) => SK.T * (1 - l[3]) * Math.cos(l[0]) + SK.S * Math.cos(l[0] + l[1]) + SK.FH;
  const hipY = Math.max(drop(p.lL), drop(p.lR)) + p.y, tr = -p.lean + p.tilt;
  const rot = (x: number, y: number, a: number): [number, number] => [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)];
  const add = (a: [number, number], b: [number, number]): [number, number] => [a[0] + b[0], a[1] + b[1]];
  const to: [number, number] = [p.x, hipY];
  const neck = add(to, rot(0, SK.NECK * p.tsy + p.sh * 0.6 + p.hy, tr)), ha = tr + p.hd;
  const head = add(neck, rot(0, SK.HC * hk, ha)), rx = SK.RX * hk, ry = SK.RY * hk;
  const hp = (x: number, y: number) => add(head, rot(x, y, ha));
  const hat = L.hat, hairTop = L.hairStyle === 'bun' ? ry + 0.09 * hk : ry + 0.02;
  const topL = hat ? Math.max(hairTop, HAT_TOP[hat] * hk + p.hat) : hairTop, wHalf = rx * Math.max(1.08, hat ? HAT_W[hat] : 1);
  const turn = side ? 1.15 : p.turn;
  const shx = side ? [-0.025, 0.02] : [-SK.SX, SK.SX];
  const arm = (a: number[], s: number, x: number, st: number) => {
    const sh = add(to, rot(x, SK.SY * p.tsy + p.sh, tr)); let ang = tr + s * a[0];
    const el = add(sh, rot(0, -SK.UA * st, ang)); ang += s * a[1];
    const wr = add(el, rot(0, -SK.FA * st, ang)); ang += s * a[2];
    return add(wr, rot(0, -0.035, ang));
  };
  const hR = arm(p.aR, 1, shx[1], p.stR), hL = arm(p.aL, sg, shx[0], p.stL);
  const right = V(Math.cos(yaw), 0, -Math.sin(yaw)), sx = dir * S / Math.sqrt(p.sq), sy = S * p.sq;
  const W = (q: [number, number]) => V(c.p[0], c.p[1], c.p[2]).addScaledVector(right, q[0] * sx).add(V(0, q[1] * sy, 0));
  return {
    head: W(head), top: W(hp(0, topL)), chin: W(hp(0, -ry - 0.01)), cheekL: W(hp(-wHalf, 0)), cheekR: W(hp(wHalf, 0)),
    eyes: W(hp(turn * 0.12 * hk, 0.01)), mouth: W(hp(turn * 0.12 * hk, -0.105 * hk)),
    shoulders: W(add(to, rot(0, SK.SY, tr))), hips: W(to), feet: V(c.p[0], 0, c.p[2]),
    footL: W([-0.1, 0]), footR: W([0.1, 0]), handL: W(hL), handR: W(hR), basket: c.basket ? W([hR[0], hR[1] - 0.34]) : undefined, rx: wHalf * S,
  };
}

// ---------------- subjects ----------------
// 'goldman' etc = character (first of that look in the staging); 'cart:N' = N-th cart; 'hand:who' = right hand (+basket);
// 'arms:who' = head + both hands; 'prop:name' = named set prop; 'pos:x,y,z,r' = literal point.
export const propBox = (k: string, arg: string): [V3, V3] => { const [p, r] = k === 'prop' ? PROPS[arg] : [arg.split(',').slice(0, 3).map(Number) as V3, +arg.split(',')[3]];
  return [p, typeof r === 'number' ? [r, r, r] : r]; };
type Sample = {pts: THREE.Vector3[]; anchor: THREE.Vector3; head?: CharPts; nChar: number};
const cartBox = (c: {p: V3; ry?: number; sc?: number}) => { const r = c.ry ?? 0, o: THREE.Vector3[] = [], k = (c.sc ?? 1) * CART_K;
  for (const x of [-0.33 * k, 0.33 * k]) for (const z of [-0.24 * k, 0.24 * k]) for (const y of [0, 1.05 * k]) o.push(V(c.p[0] + x * Math.cos(r) + z * Math.sin(r), y, c.p[2] - x * Math.sin(r) + z * Math.cos(r)));
  return o; };
export function findPerson(st: ReturnType<typeof stage>, who: string) { return st.people.findIndex((p) => p.who === who); }
/** key points of the subject list at one instant (old frame f) seen from roughly `cam` */
function sampleAt(sub: string[], size: Size, f: number, cam: THREE.Vector3): Sample {
  const st = stage(f), vel = velocities(f, st), pts: THREE.Vector3[] = []; let anchor = V(0, 0, 0), na = 0, head: CharPts | undefined, nChar = 0;
  const big = size === 'FS' || size === 'WS' || size === 'EWS', mid = size === 'MS';
  for (const s of sub) {
    const [k, arg] = s.includes(':') ? s.split(':') : ['char', s];
    if (k === 'char' || k === 'hand' || k === 'arms') {
      const i = findPerson(st, arg); if (i < 0) continue;
      const q = charPts(st.people[i], f, cam, vel[i]);
      { const rc = q.head.clone().sub(cam).cross(UPW); if (q.cheekR.clone().sub(q.cheekL).dot(rc) < 0) { const t = q.cheekL; q.cheekL = q.cheekR; q.cheekR = t; } }   // dir flips mirror the card: keep L/R in camera order so smoothing never collapses the head width
      if (k === 'hand') { pts.push(q.handR.clone().add(V(0, 0.08, 0)), q.handR.clone().add(V(0, -0.06, 0))); if (q.basket) pts.push(q.basket.clone().add(V(0.17, 0, 0)), q.basket.clone().add(V(-0.17, -0.02, 0)));
        const c = q.basket ? q.handR.clone().lerp(q.basket, 0.5) : q.handR; anchor.add(c); na++; continue; }
      nChar++; if (!head) head = q;
      pts.push(q.top, q.chin, q.cheekL, q.cheekR);
      if (k === 'arms') { const S = LOOKS[st.people[i].who].scale ?? 1, r = q.cheekR.clone().sub(q.cheekL).setY(0).normalize();   // gesture box: fixed padding, does not chase waving hands
        pts.push(q.top.clone().addScaledVector(r, 0.55 * S).add(V(0, 0.2 * S, 0)), q.top.clone().addScaledVector(r, -0.55 * S).add(V(0, 0.2 * S, 0)), q.hips.clone().addScaledVector(r, 0.46 * S), q.hips.clone().addScaledVector(r, -0.46 * S)); }
      if (mid && sub.length > 1) pts.push(q.hips);
      if (big) { const S = LOOKS[st.people[i].who].scale ?? 1, r = V(q.cheekR.x - q.cheekL.x, 0, q.cheekR.z - q.cheekL.z).normalize().multiplyScalar(0.3 * S);
        pts.push(q.feet.clone().add(r), q.feet.clone().sub(r), q.hips.clone().add(r), q.hips.clone().sub(r)); }   // stable body box (no swinging hands -> no camera wobble)
      anchor.add(q.head); na++;
    } else if (k === 'car') { const c = st.cars[+arg]; if (!c) continue; const r = c.ry ?? 0;
      for (const x of [-2.1, 2.1]) for (const z of [-0.9, 0.9]) for (const y of [0, 1.66]) pts.push(V(c.p[0] + x * Math.cos(r) + z * Math.sin(r), y, c.p[2] - x * Math.sin(r) + z * Math.cos(r)));
      anchor.add(V(c.p[0], 0.9, c.p[2])); na++;
    } else if (k === 'meter') { const c = st.meters[+arg]; if (!c) continue;
      for (const y of [0, 1.45]) for (const d of [-0.14, 0.14]) pts.push(V(c.p[0] + d, y, c.p[2]), V(c.p[0], y, c.p[2] + d));
      anchor.add(V(c.p[0], 1.0, c.p[2])); na++;
    } else if (k === 'cart') { const c = st.carts[+arg]; if (!c) continue; const b = cartBox(c); pts.push(...b); anchor.add(V(c.p[0], 0.55 * (c.sc ?? 1) * CART_K, c.p[2])); na++; }
    else { const [p, h] = propBox(k, arg);
      for (const d of [[h[0], 0, 0], [-h[0], 0, 0], [0, h[1], 0], [0, -h[1], 0], [0, 0, h[2]], [0, 0, -h[2]]]) pts.push(V(p[0] + d[0], p[1] + d[1], p[2] + d[2]));
      anchor.add(V(...p)); na++; }
  }
  if (na) anchor.multiplyScalar(1 / na);
  return {pts, anchor, head, nChar};
}

// ---------------- the framing solver ----------------
type Rect = [number, number, number, number]; // NDC x0, x1, y0, y1 (y up)
const SINGLE: Partial<Record<Size, [number, number]>> = {ECU: [1.0, 0.95], CU: [0.8, 0.85], MCU: [0.6, 0.8], MS: [0.46, 0.76]};   // head width (frac of frame width), head-box TOP (incl. hat) y = fixed headroom
const RECT_SINGLE_BIG: Partial<Record<Size, Rect>> = {FS: [-0.8, 0.8, -0.8, 0.7], WS: [-0.5, 0.5, -0.62, 0.1], EWS: [-0.3, 0.3, -0.5, -0.1]};
const RECT_GROUP: Record<Size, Rect> = {ECU: [-0.95, 0.95, -0.45, 0.85], CU: [-0.86, 0.86, -0.5, 0.8], MCU: [-0.76, 0.76, -0.45, 0.78], MS: [-0.66, 0.66, -0.6, 0.74],
  FS: [-0.8, 0.8, -0.82, 0.72], WS: [-0.48, 0.48, -0.6, 0.3], EWS: [-0.3, 0.3, -0.45, 0.15]};
function rectFor(size: Size, single: boolean, k: number, sx = 0, sy = 0): Rect {
  let r: Rect;
  if (single && SINGLE[size]) { const [hw, top] = SINGLE[size]!; r = [-hw, hw, top - 6, top]; }
  else r = (single && RECT_SINGLE_BIG[size]) || RECT_GROUP[size];
  if (single && SINGLE[size]) return [r[0] * k + sx, r[1] * k + sx, r[2] + sy, r[3] + sy];   // push = wider head, headroom stays
  const cx = (r[0] + r[1]) / 2 + sx, cy = (r[2] + r[3]) / 2 + sy, hx = (r[1] - r[0]) / 2 * k, hy = (r[3] - r[2]) / 2 * k;
  return [cx - hx, cx + hx, cy - hy, cy + hy];
}
/** gesture framing (head + padded arm box, hips at the bottom edge for MCU) */
const ARMS: Partial<Record<Size, Rect>> = {CU: [-0.97, 0.97, -1.2, 0.9], MCU: [-0.96, 0.96, -1.0, 0.86], MS: [-0.9, 0.9, -0.66, 0.84], FS: [-0.7, 0.7, -0.35, 0.82]};
function rectArms(size: Size, k: number, sx = 0, sy = 0): Rect {
  const r = ARMS[size] ?? RECT_GROUP[size], cx = (r[0] + r[1]) / 2 + sx, cy = (r[2] + r[3]) / 2 + sy, hx = (r[1] - r[0]) / 2 * k, hy = (r[3] - r[2]) / 2 * k;
  return [cx - hx, cx + hx, cy - hy, cy + hy];
}
export type Basis = {fwd: THREE.Vector3; right: THREE.Vector3; up: THREE.Vector3};
export const basis = (az: number, el: number): Basis => {
  const u = V(Math.sin(az * D2R) * Math.cos(el * D2R), Math.sin(el * D2R), Math.cos(az * D2R) * Math.cos(el * D2R));
  const fwd = u.clone().negate(), right = fwd.clone().cross(UPW).normalize(), up = right.clone().cross(fwd);
  return {fwd, right, up};
};
/** camera position that puts the points' bounding box tightly into rect (centred), orientation fixed by the basis */
export function solveFit(pts: THREE.Vector3[], anchor: THREE.Vector3, B: Basis, fov: number, r: Rect, alignTop = false) {
  const Tt = Math.tan(fov * D2R / 2), a = pts.map((p) => { const d = p.clone().sub(anchor); return [d.dot(B.right), d.dot(B.up), d.dot(B.fwd)]; });
  const zmin = Math.min(...a.map((q) => q[2])), zmean = a.reduce((s, q) => s + q[2], 0) / a.length;
  let d = 3, ox = 0, oy = 0;
  for (let it = 0; it < 14; it++) {
    d = Math.max(d, 0.25 - zmin);
    let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
    for (const q of a) { const z = q[2] + d, nx = (q[0] - ox) / (z * Tt * ASPECT), ny = (q[1] - oy) / (z * Tt); x0 = Math.min(x0, nx); x1 = Math.max(x1, nx); y0 = Math.min(y0, ny); y1 = Math.max(y1, ny); }
    const s = Math.max((x1 - x0) / (r[1] - r[0]), (y1 - y0) / (r[3] - r[2]));
    const zc = zmean + d;
    ox += ((x0 + x1) / 2 - (r[0] + r[1]) / 2) * zc * Tt * ASPECT; oy += (alignTop ? y1 - r[3] : (y0 + y1) / 2 - (r[2] + r[3]) / 2) * zc * Tt;
    d = (zc * s) - zmean;
  }
  d = Math.max(d, 0.25 - zmin);
  const C = anchor.clone().addScaledVector(B.fwd, -d).addScaledVector(B.right, ox).addScaledVector(B.up, oy);
  return {C, d};
}

// ---------------- setups ----------------
export const CREEP = 2.5, ARC_DRIFT = 5;
const WH = 3 / 30;
const whipAmt = (rt: number) => { for (const w of WHIPS) { const d = rt - w.t;
  if (d >= -WH && d < 0) { const u = (d + WH + 1 / 30) / WH; return {ang: w.s * 0.6 * u * u, blur: 10 * u * u}; }
  if (d >= 0 && d < WH) { const u = 1 - (d + 1 / 30) / WH; return {ang: -w.s * 0.6 * u * u, blur: 10 * u * u}; } } return {ang: 0, blur: 0}; };
export const inWhip = (rt: number) => WHIPS.some((w) => rt >= w.t - WH - 1e-6 && rt < w.t + WH);
export const flashAt = (rt: number) => { for (const x of FLASHES) { const d = Math.floor((rt - x.t) * 30 + 1e-6); if (d >= 0 && d < 4) return x.a * [1, 0.55, 0.25, 0.08][d]; } return 0; };

// ---------------- evaluation ----------------
const DOF: Record<Size, number> = {ECU: 30, CU: 28, MCU: 22, MS: 17, FS: 12, WS: 7, EWS: 3};
const easeF = (k: Setup['ease'] | 'ref', u: number) => { u = cl(u); if (k === 'ref') u = Math.pow(u, 0.8); return k === 'lin' ? u : k === 'out' ? 1 - (1 - u) * (1 - u) : k === 'in' ? u * u : u * u * (3 - 2 * u); };   // 'ref': velocity peak at ~42 % of the move (reference median 40 %)
export type Cam = {p: THREE.Vector3; l: THREE.Vector3; fov: number; roll: number; yaw: number; pitch: number; blur: number; key: string; focus: number; cInf: number; setup: Setup; shot: string; anchor: THREE.Vector3};
// ---- take timeline ----
const t0Of = (t: Take) => (SHOT_REAL[t.name] !== undefined && Math.abs(SHOT_REAL[t.name] - t.keys[0].at) < 1e-6 ? span(t.name)[0] : t.keys[0].at);   // snap to the staging beat's first frame
const TK = TAKES.map((t, i) => ({...t, t0: t0Of(t), t1: i + 1 < TAKES.length ? t0Of(TAKES[i + 1]) : END_REAL + 1 / 30,
  ks: t.keys.map((k, j) => { const ts = j === 0 ? t0Of(t) : k.at - (k.lead ?? 0.15); return {s: j === 0 ? k : {settle: [0, 0.01] as [number, number], ...k}, ts, te: j === 0 ? ts : ts + (k.dur ?? (k.move === 'whip' ? 0.3 : 0.8))}; })}));
const takeAt = (rt: number) => { let i = 0; while (i + 1 < TK.length && TK[i + 1].t0 <= rt + 1e-6) i++; return TK[i]; };
/** where the camera is inside its take: hold on key j, or travelling from key j-1 to key j (u = move progress) */
export function takeState(rt: number) {
  const tk = takeAt(rt); let j = 0; while (j + 1 < tk.ks.length && tk.ks[j + 1].ts <= rt + 1e-6) j++;
  const moving = j > 0 && rt < tk.ks[j].te, u = moving ? (rt - tk.ks[j].ts) / Math.max(1e-3, tk.ks[j].te - tk.ks[j].ts) : 1;
  return {tk, j, moving, u};
}
/** current setup (checker / tools): during a move the key it is travelling to (flagged moving) */
export function setupAt(rt: number) {
  const {tk, j, moving} = takeState(rt), k = tk.ks[j];
  return {shot: tk.name, k: j, s: k.s, t0: k.ts, t1: j + 1 < tk.ks.length ? tk.ks[j + 1].ts : tk.t1, moving};
}
/** hard cuts (take starts) and in-take whips (hidden edits), real seconds */
export const CUTS = TK.slice(1).map((t) => t.t0);
export const WHIP_EDITS = TK.flatMap((t) => t.ks.filter((k) => k.s.move === 'whip').map((k) => (k.ts + k.te) / 2));
/** subject sample smoothed over +-0.2 s (inside the staging beat) -> follows moving subjects without picking up walk bob */
function smoothed(s: Setup, rt: number, shot: string, cam: THREE.Vector3): Sample {
  const [a, b] = span(shot), h = Math.max(0, Math.round((s.track ?? 10) / 2)), W = Array.from({length: 2 * h + 1}, (_, j) => h + 1 - Math.abs(j - h)), need = s.sub.length;
  const ok = (q: Sample) => q.pts.length > 0 && q.nChar + countNon(q, s) >= 1;
  let out: Sample | null = null, ws = 0, n0 = -1;
  W.forEach((w, j) => { const t = cl(rt + (j - h) * (2 / 30), a, b), q = sampleAt(s.sub, s.size, oldF(t), cam);
    if (!ok(q)) return;
    if (!out) { out = {pts: q.pts.map((p) => p.clone().multiplyScalar(w)), anchor: q.anchor.clone().multiplyScalar(w), head: q.head, nChar: q.nChar}; n0 = q.pts.length; ws = w; return; }
    if (q.pts.length !== n0) return;
    q.pts.forEach((p, i) => out!.pts[i].addScaledVector(p, w)); out.anchor.addScaledVector(q.anchor, w); ws += w; });
  if (!out) {   // subject not in this staging beat (a take travelling into / out of the next beat): nearest time it exists, +-2 s
    for (let d = 1 / 30; d < 2; d += 1 / 30) for (const t of [rt + d, rt - d]) { if (t < 0 || t > END_REAL) continue; const q = sampleAt(s.sub, s.size, oldF(t), cam); if (ok(q)) return q; }
    return sampleAt(s.sub, s.size, oldF(rt), cam); }
  const o = out as Sample; o.pts.forEach((p) => p.multiplyScalar(1 / ws)); o.anchor.multiplyScalar(1 / ws); void need; return o;
}
const countNon = (q: Sample, s: Setup) => (s.sub.some((x) => x.includes(':')) ? 1 : 0);
function frameAt(s: Setup, rt: number, u: number, lt: number, shot: string) {
  const e = easeF(s.ease, u);
  const az = s.az + (s.arc ?? (s.pan ? 0 : ARC_DRIFT * (Math.round(s.at * 7) % 2 ? 1 : -1))) * e, el = s.el + (s.crane ?? 0) * e, fov = s.fov + ((s.fov1 ?? s.fov) - s.fov) * e;
  const st = s.settle ?? [0.06, 0.45], ks = 1 - st[0] * (1 - easeF('out', lt / Math.max(0.01, st[1])));
  const k = (1 + Math.min(0.2, ((s.push ?? 1.05) - 1) * (s.sub[0].startsWith('arms:') ? 1 : CREEP)) * e) * ks;   // gesture framings keep their padding
  const B = basis(az, el);
  const smp0 = sampleAt(s.sub, s.size, oldF(rt), V(0, 0, 0)), guess0 = smp0.pts.length ? smp0.anchor : null;
  const smp = smoothed(s, rt, shot, guess0 ? guess0.clone().addScaledVector(B.fwd, -3) : V(0, 1, 12));
  const arms = s.sub.length === 1 && s.sub[0].startsWith('arms:');
  const single = smp.nChar === 1 && s.sub.length === 1 && !arms;
  const r = arms ? rectArms(s.size, k, s.sx ?? 0, s.sy ?? 0) : rectFor(s.size, single, k, s.sx ?? 0, s.sy ?? 0);
  const {C} = solveFit(smp.pts, smp.anchor, B, fov, r, single && !!SINGLE[s.size]);
  return {C, B, fov, anchor: smp.anchor, el, az};
}
const cache = new Map<string, ReturnType<typeof frameAt>>();
export const clearCamCache = () => cache.clear();
type Solved = {p: THREE.Vector3; fwd: THREE.Vector3; fov: number; anchor: THREE.Vector3; az: number; el: number};
/** one key held (no travel): position + aim, incl. its own push creep / arc / tripod pan */
function heldAt(tk: (typeof TK)[number], j: number, rt: number): Solved {
  const k = tk.ks[j], s = k.s, t1 = j + 1 < tk.ks.length ? tk.ks[j + 1].ts : tk.t1, shot = shotAt(oldF(rt)).name;
  const u = (rt - k.ts) / Math.max(1 / 30, t1 - k.ts), lt = rt - k.ts;
  let F = frameAt(s, rt, u, lt, shot);
  let p = F.C.clone(), fwd = F.B.fwd.clone();
  if (s.pan) {   // fixed tripod: position of the key start, re-aimed so the subject keeps the solved screen placement
    const key = tk.name + j; let F0 = cache.get(key); if (!F0) { F0 = frameAt(s, k.ts, 0, 0, shotAt(oldF(k.ts)).name); cache.set(key, F0); }
    const look0 = F0.C.clone().addScaledVector(F0.B.fwd, F0.anchor.clone().sub(F0.C).dot(F0.B.fwd));
    p = F0.C.clone(); fwd = F.anchor.clone().add(look0.sub(F0.anchor)).sub(p).normalize();
    const dS = F.C.distanceTo(F.anchor), dP = p.distanceTo(F.anchor);
    F = {...F, fov: 2 * Math.atan(Math.tan(F.fov * D2R / 2) * dS / dP) / D2R};
  }
  // aim point at the subject's depth (the camera looks along fwd through it)
  const aim = p.clone().addScaledVector(fwd, Math.max(0.3, F.anchor.clone().sub(p).dot(fwd)));
  return {p, fwd, fov: F.fov, anchor: aim, az: F.az, el: F.el};
}
const angLerp = (a: number, b: number, e: number) => { let d = ((b - a) % 360 + 540) % 360 - 180; return a + d * e; };
const dirOf = (az: number, el: number) => basis(az, el).fwd;
/** the camera of a take at real time rt (before operator smoothing) */
function solvedAt(rt: number): Solved & {u: number; moving: boolean; move?: Move; j: number} {
  const {tk, j, moving, u} = takeState(rt);
  const B = heldAt(tk, j, rt);
  if (!moving) return {...B, u: 1, moving, j};
  const A = heldAt(tk, j - 1, rt), s = tk.ks[j].s, mv = s.move ?? 'arc', e = easeF('ref', u);
  const lerpV = (a: THREE.Vector3, b: THREE.Vector3, t: number) => a.clone().lerp(b, t);
  const dA = A.p.distanceTo(A.anchor), dB = B.p.distanceTo(B.anchor);
  if (mv === 'arc' || mv === 'pullpush') {   // orbit about a travelling aim point
    const az = angLerp(A.az, B.az, e), el = A.el + (B.el - A.el) * e, fwd0 = dirOf(az, el);
    // the held framings may carry operator offsets (pan / sx): blend the actual directions on top of the orbit
    const fA = A.fwd.clone().sub(dirOf(A.az, A.el)), fB = B.fwd.clone().sub(dirOf(B.az, B.el));
    const fwd = fwd0.add(fA.multiplyScalar(1 - e)).add(fB.multiplyScalar(e)).normalize();
    let d = Math.exp(Math.log(dA) + (Math.log(dB) - Math.log(dA)) * e);
    if (mv === 'pullpush') d *= 1 + (s.bump ?? 0.5) * Math.sin(Math.PI * e);
    const aim = lerpV(A.anchor, B.anchor, e);
    return {p: aim.clone().addScaledVector(fwd, -d), fwd, fov: A.fov + (B.fov - A.fov) * e, anchor: aim, az, el, u, moving, move: mv, j};
  }
  // pan / whip: aim leads, position lags; dolly: both together
  const ea = mv === 'dolly' ? e : easeF('ref', u / 0.7), ep = mv === 'dolly' ? e : easeF('io', (u - 0.35) / 0.65);
  const p = lerpV(A.p, B.p, ep), aim = lerpV(A.anchor, B.anchor, ea), fwd = aim.clone().sub(p).normalize();
  return {p, fwd, fov: A.fov + (B.fov - A.fov) * ep, anchor: aim, az: angLerp(A.az, B.az, ea), el: A.el + (B.el - A.el) * ea, u, moving, move: mv, j};
}
export function camAt(rt: number): Cam {
  const {tk, j, moving, u} = takeState(rt), s = tk.ks[j].s;
  const n = moving ? (s.smooth ?? 5) : Math.min(s.smooth ?? 5, (j + 1 < tk.ks.length && tk.ks[j + 1].s.move === 'whip') ? 2 : 5);
  let p = V(0, 0, 0), fwd = V(0, 0, 0), fovS = 0, anchor = V(0, 0, 0), ws = 0;
  for (let q = -n; q <= n; q++) { const t = cl(rt + q / 30, tk.t0, tk.t1 - 1 / 30), w = n + 1 - Math.abs(q), z = solvedAt(t);
    p.addScaledVector(z.p, w); fwd.addScaledVector(z.fwd, w); fovS += z.fov * w; anchor.addScaledVector(z.anchor, w); ws += w; }
  p.multiplyScalar(1 / ws); fwd.normalize(); anchor.multiplyScalar(1 / ws);
  const F = {fov: fovS / ws, anchor};
  const l = p.clone().addScaledVector(fwd, 10);
  const roll = ((s.roll ?? 0) + ((s.roll1 ?? s.roll ?? 0) - (s.roll ?? 0)) * easeF(s.ease, moving ? 0 : 1)) * D2R;
  // micro drift (reference: no handheld jitter), kicks on hits only
  let yaw = 0.0009 * Math.sin(rt * 2 * Math.PI / 5.3), pitch = 0.0007 * Math.sin(rt * 2 * Math.PI / 6.1 + 1), fz = 1;
  const Tt = Math.tan(F.fov * D2R / 2);
  for (const q of KICKS) { const d = (rt - q.t) * 30; if (d < 0 || d > 9) continue; const dec = Math.exp(-d / 2.6);
    pitch += Math.sin(d * 2.3) * q.a * (8 / 960) * Tt * dec; yaw += Math.sin(d * 1.9 + 1) * q.a * (4 / 960) * Tt * dec; fz *= 1 - q.z * dec; }
  const w = whipAmt(rt); yaw += w.ang;
  const mb = moving && s.move === 'whip' ? (s.blur ?? 9) * Math.sin(Math.PI * u) ** 2 : 0;   // in-take whip pan: motion blur
  const focus = Math.max(0.3, F.anchor.clone().sub(p).dot(fwd));
  const prev = tk.ks[Math.max(0, j - 1)].s, cInf = moving ? (prev.dof ?? DOF[prev.size]) + ((s.dof ?? DOF[s.size]) - (prev.dof ?? DOF[prev.size])) * easeF('ref', u) : (s.dof ?? DOF[s.size]);
  return {p, l, fov: F.fov * fz, roll, yaw, pitch, blur: Math.max(w.blur, mb), key: tk.name + j + (moving ? '~' : ''), focus, cInf, setup: s, shot: tk.name, anchor: F.anchor};
}
/** apply to a three camera (used by the Rig and by the framing checker, so both see the same image) */
export function applyCam(camera: THREE.PerspectiveCamera, c: Cam) {
  camera.position.copy(c.p); camera.up.set(0, 1, 0); camera.lookAt(c.l); camera.rotateZ(c.roll); camera.rotateY(c.yaw); camera.rotateX(c.pitch);
  camera.fov = c.fov; camera.updateProjectionMatrix(); camera.updateMatrixWorld(true);
}
export {TOTAL};
/** legacy view (tools): take name -> keys */
export const SETUPS: Record<string, Setup[]> = Object.fromEntries(TAKES.map((t) => [t.name, t.keys]));
```

## K09 — ricks-clips-studio/code/src/engine/camera/takes_api.ts

```text
// § K40 camera/takes_api: the types a story uses to write its camera TAKES (see § K08 for how they run).
import type {V3} from '../core/clock';
export type Size = 'ECU' | 'CU' | 'MCU' | 'MS' | 'FS' | 'WS' | 'EWS';
export type Setup = {
  at: number;            // real seconds (absolute) of the cut into this setup; 0 / first = shot start
  sub: string[]; size: Size;
  az: number; el: number; fov: number;   // camera direction from the subject (deg; az 0 = camera on +z looking -z), vertical fov
  push?: number;         // subject scale at the end of the setup (1.1 = 10 % bigger)
  arc?: number; crane?: number; fov1?: number; roll?: number; roll1?: number;
  ease?: 'io' | 'lin' | 'out' | 'in';
  settle?: [number, number];   // quick ease-out push at the cut: [start scale deficit, seconds] (reference: shots open on a short push)
  sx?: number; sy?: number;    // screen placement shift of the framing rect (NDC)
  pan?: boolean;         // keep the position of the setup start, only re-aim at the subject
  ecu?: boolean;         // intentional crop (checker exempt for the head box)
  occOK?: boolean;       // intentional overlap (a row of cars shot down its length)
  dof?: number;          // override blur at infinity (px @1080)
  track?: number;        // subject smoothing half-window in frames (default 10 = +-0.33 s)
  smooth?: number;       // operator smoothing half-window in frames (default 5; 0 for snap moves)
  why?: string;
  // ---- continuous takes (v4): how the camera travels INTO this key from the previous key of the take ----
  move?: Move; lead?: number; dur?: number; bump?: number; blur?: number;
};
export type Move = 'arc' | 'pullpush' | 'pan' | 'dolly' | 'whip';
const U = (at: number, sub: string | string[], size: Size, az: number, el: number, fov: number, o: Partial<Setup> = {}): Setup =>
  ({at, sub: Array.isArray(sub) ? sub : [sub], size, az, el, fov, ...o});
export const K = U;   // a key of a take (same signature as a setup)
export {U};
export type Take = {name: string; keys: Setup[]; why?: string};
export type Kick = {t: number; a: number; z: number};
export type Whip = {t: number; s: number};
export type Flash = {t: number; a: number};
/** named set props the camera can frame: centre, radius or [half-width, half-height, half-depth] */
export type Props = Record<string, [V3, number | V3]>;
```

## K10 — ricks-clips-studio/code/src/engine/chars/charparts.ts

```text
// Cut-out character parts (Ricks-Clips / flat-cartoon look): every body part is painted ONCE into its own Canvas2D
// texture (cached by key) and mounted on an alpha-tested plane by § K12. Units are metres; canvas drawings use a
// y-DOWN frame whose origin is the part's pivot (anchor).
import * as THREE from 'three';
export const INK = '#241726';

// ---------- skeleton (metres, adult, before Look.scale) ----------
export const SK = {
  T: 0.18, S: 0.18, FH: 0.035,          // FACES: thigh, shin, ankle height - legs ~0.8 head heights (RC 0.6-0.9; was 0.30/0.29 = 1.3-1.6)
  HX: 0.06,                             // hip half spacing (front view; narrower body)
  NECK: 0.49, HC: 0.205,                // neck pivot above hips, head centre above neck
  SX: 0.135, SY: 0.375,                 // shoulder (front view) relative to hips (arms hug the narrower body)
  UA: 0.215, FA: 0.2,                   // upper arm, forearm (hands hang at the hip line, not the knees)
  RX: 0.258, RY: 0.252,                 // FACES: head radii - white ball, h:w ~0.96 after SHAPES (RC 0.9-1.05)
  TOP: 0.56, BOT: 0.075,                // body top above hips / bottom below hips
};
/** FACES: leg length removed vs the old rig (m) - in-car seats and props that sat on the old hip height move up/down by this */
export const LEG_DROP = 0.23;
/** § K40 v1.1: props sized to the short-legged cast. Shopping cart scale (handle 1.0 m -> 0.65 m, just above the hips; heads stay above the basket) */
export const CART_K = 0.65;
/** FACES: every head is an unlit near-white ball (RC #fcf7f4, luma 0.97-1.0); Look.skin is kept for big bare arms only */
export const FACE = '#fdf9f6';
const OUT = 0.0135;                     // main outline width (m) ~2.8% of head width (reference 2.5-3.2%)
const INK_DX = 0.005, INK_DY = 0.007;   // SHAPE: brush weight - ink is heavier on the lower/back edge (offset ink under the fill)
const LIMB = '#3a2a2c';                 // stick limbs (reference: dark sticks + ball hands)
const LIMB_INK = 0.0105;                // limb/hand/foot outline (was 9 mm)

export type Who = 'goldman' | 'woman' | 'man' | 'grandma' | 'youngman' | 'youngwoman' | 'shopper' | 'shopper2' | 'kid' | 'magee' | 'preacher' | 'rancher' | 'cop'
  | 'nurse' | 'teacher' | 'banker' | 'oldman' | 'paperboy' | 'mechanic' | 'baker' | 'mary';
export type View = 'front' | 'side' | 'back';
type HairStyle = 'part' | 'bob' | 'bun' | 'slick' | 'kid' | 'wave';
type HatKind = 'fedora' | 'cloche' | 'cap' | 'boater';
type Outfit = 'suit' | 'vest' | 'overalls' | 'dress' | 'kid';
export type Look = {
  skin: string; hair: string; hairStyle: HairStyle; hat?: HatKind; hatCol?: string; hatBand?: string;
  outfit: Outfit; main: string; second: string; accent: string; pants?: string; apron?: boolean; dots?: string; lace?: boolean;
  glasses?: boolean; mustache?: boolean; bigArms?: boolean; scale?: number; headK?: number; wide?: number; shoe?: string;
};
// 1930s Oklahoma cast, palette kept to the set's oranges / teals / creams
export const LOOKS: Record<Who, Look> = {
  goldman: {skin: '#f7e4d2', hair: '#3a2a22', hairStyle: 'part', hat: 'fedora', hatCol: '#6b5240', hatBand: '#2a1f1a', outfit: 'suit', main: '#3d4a66', second: '#f4ead6', accent: '#d0532f', pants: '#2c3449', apron: true, glasses: true, shoe: '#2a1d1a'},
  woman: {skin: '#f8e6d6', hair: '#7a3b22', hairStyle: 'bob', hat: 'cloche', hatCol: '#2f6f73', hatBand: '#f2e3c0', outfit: 'dress', main: '#d0532f', second: '#f4ead6', accent: '#7a2f1c', dots: '#f2e3c0', shoe: '#4a2418'},
  man: {skin: '#f2d6bd', hair: '#2a1f1a', hairStyle: 'part', hat: 'cap', hatCol: '#5a5866', outfit: 'overalls', main: '#ece0c6', second: '#4f7fa0', accent: '#f2b234', bigArms: true, mustache: true, wide: 1.18, shoe: '#3a2620'},
  grandma: {skin: '#f8e9dc', hair: '#dedbe4', hairStyle: 'bun', outfit: 'dress', main: '#8f6aa8', second: '#f7f0e2', accent: '#f2b234', lace: true, glasses: true, scale: 0.95, shoe: '#2a1d1a'},
  youngman: {skin: '#f0d2b6', hair: '#2a1f1a', hairStyle: 'slick', hat: 'boater', hatCol: '#e8c878', hatBand: '#d0532f', outfit: 'vest', main: '#f2b234', second: '#f4ead6', accent: '#2f6f73', pants: '#384a6b', shoe: '#3a2620'},
  youngwoman: {skin: '#fbeadb', hair: '#e0a040', hairStyle: 'wave', outfit: 'dress', main: '#3f9a8c', second: '#f4ead6', accent: '#2f6f73', dots: '#bfe3d8', scale: 0.97, shoe: '#7a3b22'},
  shopper: {skin: '#f7e4d2', hair: '#4a2a1e', hairStyle: 'bob', hat: 'cloche', hatCol: '#d0532f', hatBand: '#f2b234', outfit: 'dress', main: '#5b7fb5', second: '#f4ead6', accent: '#2c3449', dots: '#e9dcc0', shoe: '#2a1d1a'},
  shopper2: {skin: '#dcae8c', hair: '#1e1612', hairStyle: 'part', hat: 'fedora', hatCol: '#4a4a58', hatBand: '#d0532f', outfit: 'suit', main: '#a8443a', second: '#f4ead6', accent: '#2f6f73', pants: '#3a3a48', mustache: true, shoe: '#2a1d1a'},
  kid: {skin: '#f8e6d6', hair: '#7a4a2a', hairStyle: 'kid', hat: 'cap', hatCol: '#2f6f73', outfit: 'kid', main: '#f2b234', second: '#4a6a9a', accent: '#7a3b22', scale: 0.64, headK: 1.12, shoe: '#3a2620'},
  magee: {skin: '#f4dcc6', hair: '#b8b4b0', hairStyle: 'part', hat: 'fedora', hatCol: '#8a6a48', hatBand: '#3a2a1e', outfit: 'suit', main: '#6b5440', second: '#f4ead6', accent: '#b2391f', pants: '#4a3a2c', glasses: true, mustache: true, shoe: '#2a1d1a'},
  preacher: {skin: '#f2d4b8', hair: '#2a2024', hairStyle: 'part', hat: 'fedora', hatCol: '#26242c', hatBand: '#4a4650', outfit: 'suit', main: '#2b2a33', second: '#f8f4ea', accent: '#f8f4ea', pants: '#24232a', shoe: '#1a1618'},
  rancher: {skin: '#e2b48e', hair: '#6a4a2a', hairStyle: 'part', hat: 'fedora', hatCol: '#c89a5a', hatBand: '#6a3a1e', outfit: 'vest', main: '#8a5a32', second: '#e8d8b8', accent: '#b2391f', pants: '#4a5a7a', mustache: true, wide: 1.1, shoe: '#5a3a22'},
  cop: {skin: '#f0d0b2', hair: '#2a1f1a', hairStyle: 'part', hat: 'cap', hatCol: '#26324e', outfit: 'suit', main: '#2e3c62', second: '#e8eaf0', accent: '#d8b040', pants: '#26324e', mustache: true, shoe: '#16161c'},
  nurse: {skin: '#f8e6d6', hair: '#6a3a22', hairStyle: 'bob', hat: 'cloche', hatCol: '#fbf7ee', hatBand: '#3f9a8c', outfit: 'dress', main: '#f6f1e6', second: '#f4ead6', accent: '#3f9a8c', shoe: '#e8e0d0'},
  teacher: {skin: '#f7e4d2', hair: '#5a3a28', hairStyle: 'bun', outfit: 'dress', main: '#f2b234', second: '#f4ead6', accent: '#7a3b22', glasses: true, shoe: '#3a2620'},
  banker: {skin: '#f2d6bd', hair: '#2a2024', hairStyle: 'part', hat: 'fedora', hatCol: '#26242c', hatBand: '#4a4650', outfit: 'suit', main: '#6e7280', second: '#f4ead6', accent: '#c8432a', pants: '#4a4e5a', mustache: true, shoe: '#1a1618'},
  oldman: {skin: '#f4dcc6', hair: '#eceae6', hairStyle: 'part', hat: 'cap', hatCol: '#6b5240', outfit: 'vest', main: '#7a5a3a', second: '#efe4cc', accent: '#2f6f73', pants: '#4a4038', glasses: true, scale: 0.95, shoe: '#2a1d1a'},
  paperboy: {skin: '#f8e6d6', hair: '#5a3a22', hairStyle: 'kid', hat: 'cap', hatCol: '#c8432a', outfit: 'kid', main: '#f4ead6', second: '#6e7280', accent: '#7a3b22', scale: 0.64, headK: 1.12, shoe: '#3a2620'},
  mechanic: {skin: '#eac8a8', hair: '#2a1f1a', hairStyle: 'part', hat: 'cap', hatCol: '#2a5f9a', outfit: 'overalls', main: '#ece0c6', second: '#2a5f9a', accent: '#f2b234', bigArms: true, wide: 1.1, shoe: '#3a2620'},
  baker: {skin: '#fbeadb', hair: '#8a4a2a', hairStyle: 'wave', outfit: 'dress', main: '#e88aa0', second: '#f4ead6', accent: '#b2391f', dots: '#fbe3ea', apron: true, shoe: '#4a2418'},
  mary: {skin: '#f8e6d6', hair: '#5a2e1e', hairStyle: 'bun', hat: 'boater', hatCol: '#3a2a3a', hatBand: '#d8a040', outfit: 'dress', main: '#a8382e', second: '#f4ead6', accent: '#3a2a3a', shoe: '#2a1d1a'},
};

// ---------- SHAPE language per character (see review_shape/SHAPE_GUIDE.md) ----------
/** head: w/h = width/height factor, jaw = widening toward the chin (+) or egg-narrowing (-), sq = superellipse exponent (2 = ellipse,
 *  >2 = squarer jaw), sk = shear (head leans, asymmetry). body: lean = top shift (front view), belly = front bulge (side view).
 *  hat: tilt (rad, front view; + = clockwise on screen). */
type Shape = {w: number; h: number; jaw: number; sq: number; sk: number; lean: number; tilt: number};
export const SHAPES: Record<Who, Shape> = {   // FACES: all heads are balls now (h:w 0.95-1.0, sq 2.0-2.45, widest at the cheeks)
  goldman:    {w: 1.03, h: 0.97, jaw: 0.1, sq: 2.2, sk: 0.03, lean: 0.018, tilt: 0.1},       // dumpling, proud
  woman:      {w: 1.0, h: 0.98, jaw: -0.04, sq: 2.05, sk: -0.03, lean: -0.014, tilt: 0.18},  // round egg, pert cloche
  man:        {w: 1.05, h: 0.97, jaw: 0.12, sq: 2.45, sk: 0.02, lean: 0.0, tilt: -0.13},     // squarish ball, strong
  grandma:    {w: 1.02, h: 0.96, jaw: 0.14, sq: 2.05, sk: -0.02, lean: 0.022, tilt: 0.0},    // soft pear
  youngman:   {w: 1.0, h: 1.0, jaw: -0.03, sq: 2.2, sk: 0.04, lean: -0.022, tilt: -0.2},     // ball, rakish boater
  youngwoman: {w: 1.0, h: 0.99, jaw: -0.06, sq: 2.0, sk: -0.03, lean: 0.018, tilt: 0.0},     // round egg
  shopper:    {w: 1.02, h: 0.98, jaw: 0.03, sq: 2.1, sk: 0.025, lean: 0.014, tilt: -0.16},   // round
  shopper2:   {w: 1.03, h: 0.98, jaw: 0.08, sq: 2.35, sk: -0.03, lean: -0.018, tilt: 0.14},  // squarish
  kid:        {w: 1.02, h: 0.97, jaw: 0.04, sq: 2.0, sk: 0.03, lean: 0.0, tilt: -0.22},      // round, cap askew
  magee:      {w: 0.99, h: 1.0, jaw: -0.03, sq: 2.2, sk: -0.04, lean: 0.022, tilt: -0.08},   // ball, inventor
  preacher:   {w: 0.98, h: 1.0, jaw: -0.05, sq: 2.3, sk: 0.02, lean: -0.011, tilt: 0.0},     // narrowest ball, stiff
  rancher:    {w: 1.05, h: 0.97, jaw: 0.14, sq: 2.45, sk: 0.03, lean: 0.018, tilt: 0.16},    // wide square jaw
  cop:        {w: 1.03, h: 0.98, jaw: 0.1, sq: 2.35, sk: 0.0, lean: 0.0, tilt: 0.0},         // square jaw, upright
  nurse:      {w: 1.0, h: 0.98, jaw: -0.05, sq: 2.05, sk: 0.02, lean: 0.0, tilt: 0.1},
  teacher:    {w: 1.02, h: 0.97, jaw: 0.06, sq: 2.05, sk: -0.02, lean: 0.012, tilt: 0.0},
  banker:     {w: 1.03, h: 0.98, jaw: 0.08, sq: 2.35, sk: 0.02, lean: -0.02, tilt: 0.05},
  oldman:     {w: 1.01, h: 0.97, jaw: 0.1, sq: 2.05, sk: -0.03, lean: 0.024, tilt: -0.08},
  paperboy:   {w: 1.02, h: 0.97, jaw: 0.04, sq: 2.0, sk: -0.03, lean: 0.0, tilt: 0.2},
  mechanic:   {w: 1.05, h: 0.97, jaw: 0.14, sq: 2.45, sk: -0.02, lean: 0.0, tilt: 0.12},
  baker:      {w: 1.02, h: 0.98, jaw: 0.02, sq: 2.05, sk: 0.03, lean: 0.01, tilt: 0.0},
  mary:       {w: 1.0, h: 0.99, jaw: -0.05, sq: 2.05, sk: -0.02, lean: -0.018, tilt: -0.12},
};
type Pt = [number, number];
/** filled brush stroke along a quadratic curve p0-c-p1 with width w0 -> wm (middle) -> w1 (pointed or blunt ends) */
function brush(g: G, p0: Pt, c: Pt, p1: Pt, w0: number, wm: number, w1: number, col = INK) {
  const N = 18, L: Pt[] = [], R: Pt[] = [];
  for (let i = 0; i <= N; i++) {
    const t = i / N, a = (1 - t) * (1 - t), b = 2 * t * (1 - t), d = t * t;
    const x = a * p0[0] + b * c[0] + d * p1[0], y = a * p0[1] + b * c[1] + d * p1[1];
    const tx = 2 * (1 - t) * (c[0] - p0[0]) + 2 * t * (p1[0] - c[0]), ty = 2 * (1 - t) * (c[1] - p0[1]) + 2 * t * (p1[1] - c[1]), n = Math.hypot(tx, ty) || 1;
    const tp = t < 0.42 ? t / 0.42 * 0.5 : 0.5 + (t - 0.42) / 0.58 * 0.5;   // LINEWEIGHT: peak at 42 % (heavier start), long taper to the tip
    const w = (tp < 0.5 ? w0 + (wm - w0) * Math.sin(Math.PI * tp) : w1 + (wm - w1) * Math.sin(Math.PI * tp)) / 2;
    L.push([x - (ty / n) * w, y + (tx / n) * w]); R.push([x + (ty / n) * w, y - (tx / n) * w]);
  }
  g.beginPath(); g.moveTo(...L[0]); for (const p of L.slice(1)) g.lineTo(...p); for (const p of R.reverse()) g.lineTo(...p); g.closePath(); g.fillStyle = col; g.fill();
  if (w0 > 0.004) { g.beginPath(); g.arc(p0[0], p0[1], w0 / 2, 0, 7); g.fill(); }
  if (w1 > 0.004) { g.beginPath(); g.arc(p1[0], p1[1], w1 / 2, 0, 7); g.fill(); }
}
/** brush-weight outline: the ink shape shifted down/back, painted UNDER the fill -> heavier lower edge, lighter top edge */
function inkUnder(g: G, path: () => void, k = 1) { g.save(); g.translate(INK_DX * k * 0.5, INK_DY * k * 0.5); rawInk++; g.beginPath(); path(); g.lineWidth = OUT * 0.6; g.strokeStyle = INK; g.stroke(); rawInk--; g.fillStyle = INK; g.fill(); g.restore(); }
function poly(g: G, pts: Pt[]) { g.moveTo(...pts[0]); for (const p of pts.slice(1)) g.lineTo(...p); g.closePath(); }
/** head silhouette: superellipse with jaw widening, shear and (side view) a forward chin */
function headPts(who: Who, view: View, rx: number, ry: number): Pt[] {
  const S = SHAPES[who], out: Pt[] = [], n = S.sq, N = 72, sk = view === 'back' ? -S.sk : S.sk;
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2, c = Math.cos(a), s = Math.sin(a);
    let x = Math.sign(c) * Math.pow(Math.abs(c), 2 / n), y = Math.sign(s) * Math.pow(Math.abs(s), 2 / n);   // y down: +1 = chin
    x *= rx * S.w * (1 + S.jaw * y); y *= ry * S.h;
    x += sk * rx * (y / ry);
    if (view === 'side') x += 0.07 * rx * Math.max(0, y / ry) * Math.max(0, c) - 0.03 * rx * Math.max(0, -y / ry);   // chin forward, skull back
    out.push([x, y]);
  }
  return out;
}
/** body silhouette ("sack"): elliptical shoulders (us), profile through the widest point, rounded or sharp hem corners (ub) */
type Sack = {t: number; m: number; my: number; b: number; us: number; ub: number; hem: number; lean: number; fr: number; bk: number};
function sackPts(top: number, bot: number, S: Sack): Pt[] {
  const N = 48, h = bot - top, side = (sgn: number): Pt[] => {
    const pts: Pt[] = [];
    for (let i = 0; i <= N; i++) {
      const u = i / N; let w: number;
      if (u < S.my) { const k = u / S.my; w = S.t + (S.m - S.t) * Math.sin(k * Math.PI / 2); }
      else { const k = (u - S.my) / (1 - S.my); w = S.m + (S.b - S.m) * (1 - Math.cos(k * Math.PI / 2)); }
      const rs = Math.min(S.us * h, w), rb = Math.min(S.ub * h, w);                            // circular corner radii
      if (u < S.us) w -= rs * (1 - Math.sqrt(Math.max(0, 1 - Math.pow(1 - u / S.us, 2))));     // shoulder rounding
      if (u > 1 - S.ub) w -= rb * (1 - Math.sqrt(Math.max(0, 1 - Math.pow((u - 1 + S.ub) / S.ub, 2))));   // hem corner rounding
      w = Math.max(0, w);
      const bump = Math.sin(Math.PI * Math.min(1, u / 0.95)) ** 1.5;
      w *= sgn > 0 ? 1 + S.fr * bump : 1 - S.bk * bump;                                       // front belly / flatter back
      pts.push([sgn * w + S.lean * (1 - u), top + u * h]);
    }
    return pts;
  };
  const R = side(1), Lf = side(-1).reverse(), hem: Pt[] = [];
  for (let i = 1; i < 8; i++) { const x = R[N][0] + (Lf[0][0] - R[N][0]) * (i / 8); hem.push([x, bot + S.hem * Math.sin(Math.PI * i / 8)]); }
  return [...R, ...hem, ...Lf];
}


// ---------- LINEWEIGHT: variable-width ink (see SHAPE_GUIDE "Line weight") ----------
// Every Canvas2D stroke() on a part texture is intercepted: the current path (recorded by patched path methods) is re-drawn as a filled
// ribbon whose width varies along the path. Closed outlines: heavy on the lower/left (shadow) side, thin on the upper/right (light) side,
// slow hand-drawn wobble, offset slightly outward. Open thin lines: tapered to points at both ends, belly toward the start.
let rawInk = 0;                                   // >0: strokes are used as geometry (limb sticks, ink grow) -> pass through untouched
const LIGHT: Pt = [0.5, -0.866];                  // direction TOWARDS the light (screen, y down): upper right
type SubP = {pts: Pt[]; closed: boolean};
const hash = (x: number, y: number) => { const v = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return v - Math.floor(v); };
function resample(pts: Pt[], closed: boolean, step: number): Pt[] {
  const out: Pt[] = [], n = pts.length, m = closed ? n : n - 1;
  for (let i = 0; i < m; i++) {
    const a = pts[i], b = pts[(i + 1) % n], L = Math.hypot(b[0] - a[0], b[1] - a[1]), k = Math.max(1, Math.round(L / step));
    for (let j = 0; j < k; j++) out.push([a[0] + (b[0] - a[0]) * j / k, a[1] + (b[1] - a[1]) * j / k]);
  }
  if (!closed) out.push(pts[n - 1]);
  return out;
}
function inkRibbon(g: G, sp: SubP, lw: number) {
  let pts = sp.pts.filter((p, i, a) => i === 0 || Math.hypot(p[0] - a[i - 1][0], p[1] - a[i - 1][1]) > 1e-6);
  const closed = sp.closed && pts.length > 2; if (pts.length < 2) return;
  pts = resample(pts, closed, 0.0022); const n = pts.length; if (n < 3) return;
  // arc length, tangents (window +-2), orientation
  const s: number[] = [0]; for (let i = 1; i < n; i++) s.push(s[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  const tot = s[n - 1] + (closed ? Math.hypot(pts[0][0] - pts[n - 1][0], pts[0][1] - pts[n - 1][1]) : 0);
  const idx = (i: number) => closed ? (i + n * 4) % n : Math.min(n - 1, Math.max(0, i));
  let area = 0; if (closed) for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n]; area += a[0] * b[1] - b[0] * a[1]; }
  const sgn = closed ? (area > 0 ? 1 : -1) : 1, ph = hash(pts[0][0], pts[0][1]) * 6.283;
  const str = Math.min(1, Math.max(0.3, (lw - 0.003) / 0.009));     // thin interior lines vary less than silhouettes
  const Lh: Pt[] = [], Rh: Pt[] = [];
  for (let i = 0; i < n; i++) {
    const a = pts[idx(i - 2)], b = pts[idx(i + 2)]; let tx = b[0] - a[0], ty = b[1] - a[1]; const tl = Math.hypot(tx, ty) || 1; tx /= tl; ty /= tl;
    const nx = ty * sgn, ny = -tx * sgn;                                // outward (closed) / left (open)
    let w: number, off = 0;
    if (closed) {
      const facing = nx * LIGHT[0] + ny * LIGHT[1];                     // +1 = faces the light
      let f = 1 - 0.46 * facing + (ny > 0.75 ? 0.12 : 0);               // 0.54 (lit top-right) .. 1.58 (shadow bottom-left)
      f = 1 + (f - 1) * str;
      const u = s[i];
      f *= 1 + 0.09 * Math.sin(6.283 * u / 0.31 + ph) + 0.05 * Math.sin(6.283 * u / 0.117 + 2 * ph);
      const a2 = pts[idx(i - 5)], b2 = pts[idx(i + 5)], c1x = pts[i][0] - a2[0], c1y = pts[i][1] - a2[1], c2x = b2[0] - pts[i][0], c2y = b2[1] - pts[i][1];
      const turn = Math.abs(Math.atan2(c1x * c2y - c1y * c2x, c1x * c2x + c1y * c2y)); f *= 1 - 0.14 * Math.min(1, turn / 1.2);   // sharp corners slim down
      w = lw * 1.08 * Math.max(0.52, f); off = 0.14 * w;
    } else {
      const u = s[i] / (tot || 1), up = u < 0.4 ? u / 0.4 * 0.5 : 0.5 + (u - 0.4) / 0.6 * 0.5;
      w = lw * (0.22 + 1.0 * Math.pow(Math.sin(Math.PI * up), 0.75));  // pointed ends, belly near the start
    }
    Lh.push([pts[i][0] + nx * (off + w / 2), pts[i][1] + ny * (off + w / 2)]); Rh.push([pts[i][0] + nx * (off - w / 2), pts[i][1] + ny * (off - w / 2)]);
  }
  g.beginPath();
  if (closed) { g.moveTo(...Lh[0]); for (const p of Lh) g.lineTo(...p); g.closePath(); g.moveTo(...Rh[n - 1]); for (let i = n - 1; i >= 0; i--) g.lineTo(...Rh[i]); g.closePath(); }
  else { g.moveTo(...Lh[0]); for (const p of Lh) g.lineTo(...p); for (let i = n - 1; i >= 0; i--) g.lineTo(...Rh[i]); g.closePath(); }
  g.fillStyle = g.strokeStyle as string; g.fill('nonzero');
}
function installInk(g: any) {
  let subs: SubP[] = [], cur: SubP | null = null;
  const wrap = (name: string, fn: (...a: any[]) => void) => { const o = g[name].bind(g); g[name] = (...a: any[]) => { if (!rawInk) fn(...a); return o(...a); }; };
  const last = (): Pt => cur && cur.pts.length ? cur.pts[cur.pts.length - 1] : [0, 0];
  const add = (x: number, y: number) => { if (!cur) { cur = {pts: [], closed: false}; subs.push(cur); } cur.pts.push([x, y]); };
  wrap('beginPath', () => { subs = []; cur = null; });
  wrap('moveTo', (x, y) => { cur = {pts: [[x, y]], closed: false}; subs.push(cur); });
  wrap('lineTo', (x, y) => add(x, y));
  wrap('quadraticCurveTo', (cx, cy, x, y) => { const p = last(); for (let i = 1; i <= 14; i++) { const t = i / 14, a = (1 - t) * (1 - t), b = 2 * t * (1 - t), d = t * t; add(a * p[0] + b * cx + d * x, a * p[1] + b * cy + d * y); } });
  wrap('bezierCurveTo', (c1x, c1y, c2x, c2y, x, y) => { const p = last(); for (let i = 1; i <= 18; i++) { const t = i / 18, u = 1 - t; add(u * u * u * p[0] + 3 * u * u * t * c1x + 3 * u * t * t * c2x + t * t * t * x, u * u * u * p[1] + 3 * u * u * t * c1y + 3 * u * t * t * c2y + t * t * t * y); } });
  const arcs = (x: number, y: number, rx: number, ry: number, rot: number, a0: number, a1: number, ccw: boolean) => {
    let d = a1 - a0; if (!ccw && d < 0) d = d % (2 * Math.PI) + 2 * Math.PI; if (ccw && d > 0) d = d % (2 * Math.PI) - 2 * Math.PI; if (Math.abs(d) > 2 * Math.PI) d = Math.sign(d) * 2 * Math.PI;
    const N = Math.max(8, Math.ceil(Math.abs(d) * 14)), cr = Math.cos(rot), sr = Math.sin(rot);
    const full = Math.abs(Math.abs(d) - 2 * Math.PI) < 1e-3;
    for (let i = 0; i <= N - (full ? 1 : 0); i++) { const a = a0 + d * i / N, px = Math.cos(a) * rx, py = Math.sin(a) * ry; add(x + px * cr - py * sr, y + px * sr + py * cr); }
    if (full && cur) cur.closed = true;
  };
  wrap('arc', (x, y, r, a0, a1, ccw) => arcs(x, y, r, r, 0, a0, a1, !!ccw));
  wrap('ellipse', (x, y, rx, ry, rot, a0, a1, ccw) => arcs(x, y, rx, ry, rot, a0, a1, !!ccw));
  wrap('rect', (x, y, w, h) => { cur = {pts: [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], closed: true}; subs.push(cur); cur = null; });
  wrap('closePath', () => { if (cur) { cur.closed = true; cur = null; } });
  const orig = g.stroke.bind(g);
  g.stroke = () => {
    if (rawInk || !subs.length || g.getLineDash().length) return orig();
    const lw = g.lineWidth as number; const keep = g.fillStyle;
    const open = subs.filter((q) => !q.closed && q.pts.length > 1), thick = lw > 0.0095;
    if (open.length && thick && open.length === subs.length) return orig();       // thick open lines are geometry (straps, belts, handles)
    const snap = subs.slice(); rawInk++;
    for (const q of snap) { if (q.pts.length < 2) continue; if (!q.closed && thick) { g.beginPath(); g.moveTo(...q.pts[0]); for (const p of q.pts.slice(1)) g.lineTo(...p); g.lineWidth = lw; orig(); } else inkRibbon(g, q, lw); }
    rawInk--; g.fillStyle = keep; g.lineWidth = lw; subs = snap;
  };
}

// ---------- texture cache ----------
type G = CanvasRenderingContext2D;
export type PartTex = {key: string; tex: THREE.Texture; w: number; h: number; ax: number; ay: number};
const cache = new Map<string, PartTex>();
function mk(key: string, w: number, h: number, ax: number, ay: number, ppm: number, draw: (g: G) => void): PartTex {
  const hit = cache.get(key); if (hit) return hit;
  const c = document.createElement('canvas'); c.width = Math.ceil(w * ppm); c.height = Math.ceil(h * ppm);
  const g = c.getContext('2d')!; g.lineJoin = 'round'; g.lineCap = 'round'; installInk(g);
  g.translate(ax * ppm, ay * ppm); g.scale(ppm, ppm); draw(g);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const p = {key, tex: t, w, h, ax, ay}; cache.set(key, p); return p;
}
const inkS = (g: G, w = OUT, col = INK) => { g.lineWidth = w; g.strokeStyle = col; g.stroke(); };
const fillInk = (g: G, col: string, w = OUT) => { g.fillStyle = col; g.fill(); inkS(g, w); };
const SHADE = '#cfc3d6';                     // multiply colour of the single cel band (cool lilac, like the set's toon ramp)
/** single cel band: multiply the crescent that is inside `path` but outside `path` shifted by (dx, dy) */
function celBand(g: G, path: () => void, dx: number, dy: number, col = SHADE) {
  g.save(); g.beginPath(); path(); g.clip();
  g.globalCompositeOperation = 'multiply'; g.beginPath(); path(); g.translate(dx, dy); path(); g.translate(-dx, -dy);
  g.fillStyle = col; g.fill('evenodd'); g.restore();
}
const ell = (g: G, x: number, y: number, rx: number, ry: number, rot = 0) => g.ellipse(x, y, Math.max(rx, 1e-4), Math.max(ry, 1e-4), rot, 0, Math.PI * 2);
let rs = 1; const rnd = () => ((rs = (rs * 16807) % 2147483647) / 2147483647);

// ---------- primitive shapes (limbs, hands, feet): ink layer = same shapes grown by the outline width ----------
/** c circle, k stick, e ellipse, t TAPERED stick [x0,y0,x1,y1,w0,w1] (round caps), p polygon (round joins) */
type Prim = {c?: [number, number, number]; k?: [number, number, number, number, number]; e?: [number, number, number, number, number]; t?: [number, number, number, number, number, number]; p?: Pt[]};
function prims(g: G, ps: Prim[], col: string, grow: number) {
  rawInk++; try { primsRaw(g, ps, col, grow); } finally { rawInk--; }
}
function primsRaw(g: G, ps: Prim[], col: string, grow: number) {
  g.fillStyle = col; g.strokeStyle = col;
  for (const p of ps) {
    g.beginPath();
    if (p.c) { g.arc(p.c[0], p.c[1], p.c[2] + grow, 0, Math.PI * 2); g.fill(); }
    if (p.k) { g.moveTo(p.k[0], p.k[1]); g.lineTo(p.k[2], p.k[3]); g.lineWidth = p.k[4] + 2 * grow; g.stroke(); }
    if (p.e) { ell(g, p.e[0], p.e[1], p.e[2] + grow, p.e[3] + grow, p.e[4]); g.fill(); }
    if (p.t) { const [x0, y0, x1, y1, w0, w1] = p.t, d = Math.hypot(x1 - x0, y1 - y0) || 1, nx = -(y1 - y0) / d, ny = (x1 - x0) / d, a = w0 / 2 + grow, b = w1 / 2 + grow;
      g.moveTo(x0 + nx * a, y0 + ny * a); g.lineTo(x1 + nx * b, y1 + ny * b); g.lineTo(x1 - nx * b, y1 - ny * b); g.lineTo(x0 - nx * a, y0 - ny * a); g.closePath(); g.fill();
      g.beginPath(); g.arc(x0, y0, a, 0, 7); g.fill(); g.beginPath(); g.arc(x1, y1, b, 0, 7); g.fill(); }
    if (p.p) { poly(g, p.p); g.fill(); if (grow > 0) { g.lineWidth = 2 * grow; g.lineJoin = 'round'; g.stroke(); } }
  }
}
function primTex(key: string, ps: Prim[], col: string, inkW: number, box: [number, number, number, number], ppm = 900) {
  const [x0, y0, x1, y1] = box, pad = inkW * 1.7 + 0.012;
  return {
    ink: mk(key + ':ink', x1 - x0 + 2 * pad, y1 - y0 + 2 * pad, -x0 + pad, -y0 + pad, ppm, (g) => { prims(g, ps, INK, inkW * 0.58); g.save(); g.translate(-inkW * 0.38, inkW * 0.6); prims(g, ps, INK, inkW * 0.6); g.restore(); }),   // LINEWEIGHT: upper-right 0.58 inkW, lower-left ~1.1 inkW

    fill: mk(key + ':fill', x1 - x0 + 2 * pad, y1 - y0 + 2 * pad, -x0 + pad, -y0 + pad, ppm, (g) => prims(g, ps, col, 0)),
  };
}
export type InkFill = ReturnType<typeof primTex>;

/** a limb segment hanging DOWN from its pivot (length len). kinds: arm / leg / bigU (strong upper arm) / bigF */
// SHAPE: limbs taper toward the extremity (thigh 32->28 mm, shin 28->23, upper arm 27->23, forearm 23->19); widths match at the joints
const LIMB_W: Record<string, [number, number]> = {leg: [0.032, 0.028], shin: [0.028, 0.023], arm: [0.027, 0.023], fore: [0.023, 0.019], bigU: [0.095, 0.08], bigF: [0.082, 0.062]};
export function limbTex(kind: 'arm' | 'fore' | 'leg' | 'shin' | 'bigU' | 'bigF', len: number, skin = '#f2d6bd'): InkFill {
  const [w, w1] = LIMB_W[kind];
  const col = kind === 'bigU' || kind === 'bigF' ? skin : LIMB;
  const ps: Prim[] = [{t: [0, 0, 0, len, w, w1]}];
  if (kind === 'bigU') ps.push({e: [0.012, len * 0.45, 0.058, 0.08, 0]});   // biceps bulge
  const t = primTex(`limb:${kind}:${len.toFixed(3)}:${col}`, ps, col, LIMB_INK, [-w, -w / 2, w + 0.06, len + w / 2]);
  if (kind === 'bigU') { // rolled cream sleeve over the shoulder end (drawn into the fill layer)
    const k2 = `limb:bigU:${len.toFixed(3)}:${col}:sleeve`;
    const f = t.fill; t.fill = mk(k2, f.w, f.h, f.ax, f.ay, 900, (g) => {
      prims(g, ps, col, 0);
      g.save(); g.beginPath(); g.rect(-0.08, -0.07, 0.17, 0.13); g.clip(); g.beginPath(); g.moveTo(0, 0); g.lineTo(0, len); g.lineWidth = w + 0.004; g.strokeStyle = '#ece0c6'; g.stroke();
      g.beginPath(); g.moveTo(-w / 2 - 0.004, 0.055); g.quadraticCurveTo(0, 0.07, w / 2 + 0.004, 0.055); g.lineWidth = 0.008; g.strokeStyle = INK; g.stroke(); g.restore();
    });
  }
  return t;
}
export type HandK = 'fist' | 'open' | 'point' | 'thumb';
export function handTex(kind: HandK, big = false, skin = '#f2d6bd'): InkFill {
  const r = big ? 0.048 : 0.03, col = big ? skin : LIMB;
  const ps: Prim[] = [];
  if (kind === 'fist') ps.push({c: [0, 0.008, r]});
  if (kind === 'open') ps.push({e: [0, 0.018, r * 1.05, r * 1.3, 0]}, {e: [r * 0.95, 0.0, r * 0.38, r * 0.62, -0.7]});
  if (kind === 'point') ps.push({c: [0, 0.006, r]}, {k: [0, 0.01, 0, r + 0.05, r * 0.5]});
  if (kind === 'thumb') ps.push({c: [0, 0.008, r * 1.05]}, {k: [0, 0, 0, r + 0.035, r * 0.75]});
  return primTex(`hand:${kind}:${big}:${col}`, ps, col, big ? 0.011 : LIMB_INK, [-r * 1.6, -r * 1.4, r * 1.6, r * 1.6 + 0.06]);
}
/** shoe at the ankle; side view points to +x. SHAPE: a wedge - square heel, tapered toe that tips up (was an ellipse) */
export function footTex(view: View, col: string, small = false): InkFill {
  const k = small ? 0.8 : 1;
  const ps: Prim[] = view === 'side'
    ? [{p: [[-0.03 * k, -0.002], [0.025 * k, -0.006], [0.07 * k, 0.004], [0.098 * k, 0.012 * k], [0.09 * k, 0.03 * k], [-0.026 * k, 0.03 * k], [-0.034 * k, 0.02 * k]]}, {t: [0, -0.01, 0, 0.006, 0.025, 0.025]}]
    : [{p: [[-0.024 * k, -0.002], [0.024 * k, -0.002], [0.044 * k, 0.026 * k], [0.03 * k, 0.034 * k], [-0.03 * k, 0.034 * k], [-0.044 * k, 0.026 * k]]}, {t: [0, -0.01, 0, 0.006, 0.025, 0.025]}];
  return primTex(`foot2:${view}:${col}:${k}`, ps, col, LIMB_INK, [-0.08, -0.03, 0.11, 0.05]);
}

// ---------- body (anchor = hips) ----------
function bean(g: G, wt: number, wb: number, top: number, bot: number, bulge = 1.05) {
  const h = bot - top, rt = Math.min(wt / 2, h * 0.36), rb = Math.min(wb / 2, h * 0.2);
  const mx = (Math.max(wt, wb) / 2) * bulge, my = top + h * 0.55;
  g.moveTo(0, top);
  g.bezierCurveTo(wt * 0.36, top, wt / 2, top + rt * 0.3, wt / 2, top + rt);
  g.bezierCurveTo(mx, my - h * 0.15, mx, my + h * 0.12, wb / 2, bot - rb);
  g.bezierCurveTo(wb / 2, bot - rb * 0.2, wb * 0.32, bot, 0, bot);
  g.bezierCurveTo(-wb * 0.32, bot, -wb / 2, bot - rb * 0.2, -wb / 2, bot - rb);
  g.bezierCurveTo(-mx, my + h * 0.12, -mx, my - h * 0.15, -wt / 2, top + rt);
  g.bezierCurveTo(-wt / 2, top + rt * 0.3, -wt * 0.36, top, 0, top);
  g.closePath();
}
export function bodyDims(L: Look, view: View) {
  const wd = (L.wide ?? 1) * 0.84, dress = L.outfit === 'dress';   // FACES: bodies 16 % narrower -> head ~1.15-1.25x body width
  return view === 'side' ? {wt: 0.27 * wd, wb: (dress ? 0.42 : 0.31) * wd} : {wt: 0.36 * wd, wb: (dress ? 0.52 : 0.41) * wd};
}
/** SHAPE: one silhouette family per outfit (see SHAPE_GUIDE): suit = trapezoid sack with firm shoulders and squared hem corners,
 *  dress = A-line (narrow rounded shoulders, flared sharp-cornered hem), overalls = broad barrel, vest = long capsule, kid = round pod.
 *  Side view: belly bulges forward, back is flatter. Front view: a small per-character lean (asymmetry). */
export function sackFor(who: Who, view: View): Sack {
  const L = LOOKS[who], {wt, wb} = bodyDims(L, view), side = view === 'side', ln = view === 'front' ? SHAPES[who].lean : view === 'back' ? -SHAPES[who].lean : 0.012;
  const fr = side ? 0.1 : 0, bk = side ? 0.07 : 0;
  switch (L.outfit) {
    case 'suit': return {t: wt / 2, m: wb / 2 * 1.04, my: 0.6, b: wb / 2 * 0.95, us: 0.2, ub: 0.07, hem: 0.006, lean: ln, fr, bk};
    case 'dress': return {t: wt / 2 * 0.88, m: wb / 2 * 0.98, my: 0.97, b: wb / 2, us: 0.24, ub: 0.03, hem: 0.016, lean: ln, fr: side ? 0.06 : 0, bk: side ? 0.05 : 0};
    case 'overalls': return {t: wt / 2 * 1.04, m: wb / 2 * 1.05, my: 0.45, b: wb / 2 * 0.9, us: 0.17, ub: 0.14, hem: 0.004, lean: ln, fr: side ? 0.12 : 0, bk};
    case 'vest': return {t: wt / 2 * 0.98, m: wb / 2 * 1.02, my: 0.58, b: wb / 2 * 0.9, us: 0.26, ub: 0.16, hem: 0.004, lean: ln, fr, bk};
    default: return {t: wt / 2, m: wb / 2 * 1.06, my: 0.55, b: wb / 2 * 0.88, us: 0.32, ub: 0.2, hem: 0.0, lean: ln, fr, bk};
  }
}
export function bodyTex(who: Who, view: View): PartTex {
  const L = LOOKS[who], {wt, wb} = bodyDims(L, view), top = -SK.TOP, bot = SK.BOT, W = Math.max(wt, wb) * 1.3 + 0.1;
  const pts = sackPts(top, bot, sackFor(who, view));
  return mk(`body:${who}:${view}`, W, SK.TOP + SK.BOT + 0.1, W / 2, SK.TOP + 0.04, 900, (g) => {
    const P = () => poly(g, pts);
    inkUnder(g, P);
    const side = view === 'side', back = view === 'back', fx = side ? 1 : 0; // fx: details shift to the front edge in side view
    g.beginPath(); P(); g.fillStyle = L.main; g.fill();
    g.save(); g.beginPath(); P(); g.clip();
    const thin = 0.0075;
    const lineP = (pts: [number, number][], w = thin, col = INK) => { g.beginPath(); g.moveTo(...pts[0]); for (const p of pts.slice(1)) g.lineTo(...p); g.lineWidth = w; g.strokeStyle = col; g.stroke(); };
    const band = (y0: number, y1: number, col: string) => { g.fillStyle = col; g.fillRect(-0.5, y0, 1, y1 - y0); lineP([[-0.5, y0], [0.5, y0]]); };
    if (L.outfit === 'suit') {
      band(bot - 0.085, bot + 0.1, L.pants!);
      if (!side && !back) lineP([[0, bot - 0.08], [0, bot]], 0.005, 'rgba(36,23,38,.5)');
      if (L.apron) { // grocer's apron over the suit
        if (back) { lineP([[-0.3, -0.2], [0.3, -0.2]], 0.02, '#efe4cc'); lineP([[-0.04, -0.2], [-0.07, -0.12]], 0.014, '#efe4cc'); lineP([[0.04, -0.2], [0.07, -0.12]], 0.014, '#efe4cc'); }
        else {
          g.beginPath(); if (side) { g.moveTo(-0.02, -0.22); g.lineTo(0.3, -0.22); g.lineTo(0.3, bot + 0.02); g.lineTo(0.0, bot + 0.02); g.closePath(); }
          else { g.moveTo(-0.15, -0.22); g.lineTo(0.15, -0.22); g.lineTo(0.17, bot - 0.005); g.quadraticCurveTo(0, bot + 0.01, -0.17, bot - 0.005); g.closePath(); }
          g.fillStyle = '#efe4cc'; g.fill(); g.lineWidth = thin; g.strokeStyle = INK; g.stroke();
          lineP([[-0.3, -0.225], [0.3, -0.225]], 0.014, '#efe4cc'); lineP([[-0.3, -0.232], [0.3, -0.232]], 0.004); lineP([[-0.3, -0.216], [0.3, -0.216]], 0.004);
          if (!side) { g.beginPath(); g.rect(-0.07, -0.15, 0.14, 0.07); g.lineWidth = 0.005; g.strokeStyle = 'rgba(36,23,38,.6)'; g.stroke(); }
        }
      }
      if (back) { lineP([[0, top + 0.06], [0, bot - 0.09]], 0.005, 'rgba(36,23,38,.45)'); g.beginPath(); g.ellipse(0, top + 0.01, 0.07, 0.035, 0, 0, Math.PI); g.fillStyle = L.second; g.fill(); }
      else {
        const cx = fx * 0.085, vw = side ? 0.04 : 0.078;
        g.beginPath(); g.moveTo(cx - vw, top + 0.015); g.lineTo(cx + (side ? 0.01 : 0), top + 0.2); g.lineTo(cx + vw + (side ? 0.06 : 0), top + 0.015); g.closePath(); fillInk(g, L.second, thin);
        // tie
        const tx = cx + (side ? 0.035 : 0);
        g.beginPath(); g.moveTo(tx - 0.02, top + 0.035); g.lineTo(tx + 0.02, top + 0.035); g.lineTo(tx + 0.013, top + 0.062); g.lineTo(tx - 0.013, top + 0.062); g.closePath(); fillInk(g, L.accent, 0.006);
        g.beginPath(); g.moveTo(tx - 0.013, top + 0.062); g.lineTo(tx - 0.027, top + 0.19); g.lineTo(tx, top + 0.225); g.lineTo(tx + 0.027, top + 0.19); g.lineTo(tx + 0.013, top + 0.062); g.closePath(); fillInk(g, L.accent, 0.006);
        lineP([[tx - 0.018, top + 0.12], [tx + 0.022, top + 0.1]], 0.006, 'rgba(255,255,255,.35)');
        // lapels + opening + buttons
        lineP([[cx - vw, top + 0.015], [cx - 0.02, top + 0.22]], thin); if (!side) lineP([[cx + vw, top + 0.015], [cx + 0.02, top + 0.22]], thin);
        if (!side) { lineP([[0, top + 0.21], [0, L.apron ? -0.22 : bot - 0.085]], 0.005, 'rgba(36,23,38,.55)'); for (const y of [top + 0.27, top + 0.36]) { g.beginPath(); g.arc(0.012, y, 0.011, 0, 7); fillInk(g, '#d9c9a8', 0.004); } }
        else for (const y of [top + 0.27, top + 0.36]) { g.beginPath(); g.arc(0.115, y, 0.01, 0, 7); fillInk(g, '#d9c9a8', 0.004); }
        if (!side) { g.beginPath(); g.moveTo(-0.13, top + 0.16); g.lineTo(-0.095, top + 0.13); g.lineTo(-0.08, top + 0.16); g.closePath(); fillInk(g, '#f4ead6', 0.004); lineP([[-0.14, top + 0.163], [-0.07, top + 0.163]], 0.005); }
      }
    } else if (L.outfit === 'vest') {
      // cream shirt, mustard sweater vest, bow tie, trousers
      g.fillStyle = L.second; g.fillRect(-0.5, top - 0.1, 1, 0.8);
      band(-0.075, bot + 0.1, L.pants!);
      g.beginPath();
      if (back) { g.rect(-0.5, top + 0.06, 1, -0.075 - top - 0.06); }
      else if (side) { g.moveTo(-0.5, top + 0.06); g.lineTo(0.06, top + 0.05); g.lineTo(0.13, top + 0.2); g.lineTo(0.5, top + 0.2); g.lineTo(0.5, -0.075); g.lineTo(-0.5, -0.075); g.closePath(); }
      else { g.moveTo(-0.5, top + 0.06); g.lineTo(-0.07, top + 0.04); g.lineTo(0, top + 0.21); g.lineTo(0.07, top + 0.04); g.lineTo(0.5, top + 0.06); g.lineTo(0.5, -0.07); g.lineTo(0.05, -0.07); g.lineTo(0, -0.04); g.lineTo(-0.05, -0.07); g.lineTo(-0.5, -0.07); g.closePath(); }
      g.fillStyle = L.main; g.fill(); g.lineWidth = thin; g.strokeStyle = INK; g.stroke();
      // knit ribbing
      g.save(); g.clip(); for (let x = -0.3; x < 0.3; x += 0.022) lineP([[x, top], [x, 0]], 0.003, 'rgba(36,23,38,.12)'); g.restore();
      if (!back) {
        const bx = side ? 0.115 : 0;
        if (!side) for (const y of [top + 0.26, top + 0.33, top + 0.4]) { g.beginPath(); g.arc(0, y, 0.009, 0, 7); fillInk(g, '#f4ead6', 0.004); }
        g.beginPath(); g.moveTo(bx, top + 0.045); g.lineTo(bx - 0.05, top + 0.02); g.lineTo(bx - 0.05, top + 0.075); g.closePath(); fillInk(g, L.accent, 0.006);
        g.beginPath(); g.moveTo(bx, top + 0.045); g.lineTo(bx + 0.05, top + 0.02); g.lineTo(bx + 0.05, top + 0.075); g.closePath(); fillInk(g, L.accent, 0.006);
        g.beginPath(); g.arc(bx, top + 0.047, 0.013, 0, 7); fillInk(g, L.accent, 0.005);
      }
      lineP([[-0.5, -0.06], [0.5, -0.06]], 0.016, '#5a3a24'); g.fillStyle = '#e8c060'; if (!back) g.fillRect((side ? 0.1 : 0) - 0.014, -0.069, 0.028, 0.018);
    } else if (L.outfit === 'overalls') {
      // collar of the work shirt
      if (!back) { g.beginPath(); const cx = side ? 0.09 : 0; g.moveTo(cx - 0.08, top + 0.01); g.lineTo(cx - 0.01, top + 0.07); g.lineTo(cx - 0.05, top + 0.09); g.closePath(); fillInk(g, '#f6eedc', 0.006);
        g.beginPath(); g.moveTo(cx + 0.08, top + 0.01); g.lineTo(cx + 0.01, top + 0.07); g.lineTo(cx + 0.05, top + 0.09); g.closePath(); fillInk(g, '#f6eedc', 0.006);
        for (const y of [top + 0.1, top + 0.15]) { g.beginPath(); g.arc(cx, y, 0.008, 0, 7); fillInk(g, '#fff', 0.004); } }
      // plaid hint
      for (let x = -0.3; x < 0.3; x += 0.06) lineP([[x, top], [x, 0]], 0.006, 'rgba(208,83,47,.22)');
      for (let y = top; y < 0; y += 0.06) lineP([[-0.3, y], [0.3, y]], 0.006, 'rgba(208,83,47,.22)');
      band(-0.17, bot + 0.1, L.second);
      const strap = (x0: number, y0: number, x1: number, y1: number) => { g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.lineWidth = 0.05; g.strokeStyle = INK; g.stroke(); g.lineWidth = 0.035; g.strokeStyle = L.second; g.stroke(); };
      if (back) { strap(-0.13, top + 0.02, 0.08, -0.17); strap(0.13, top + 0.02, -0.08, -0.17); }
      else {
        const bx = side ? 0.06 : 0, bw = side ? 0.1 : 0.12;
        strap(bx - bw + 0.02, top + 0.19, side ? -0.06 : -0.14, top + 0.0); if (!side) strap(bx + bw - 0.02, top + 0.19, 0.14, top + 0.0);
        g.beginPath(); g.rect(bx - bw, top + 0.17, bw * 2 + (side ? 0.2 : 0), -0.16 - top - 0.17); fillInk(g, L.second, thin);
        g.beginPath(); g.rect(bx - 0.055, top + 0.23, 0.11, 0.08); g.setLineDash([0.008, 0.007]); g.lineWidth = 0.004; g.strokeStyle = '#e8c060'; g.stroke(); g.setLineDash([]);
        for (const x of side ? [bx - bw + 0.02] : [bx - bw + 0.02, bx + bw - 0.02]) { g.beginPath(); g.arc(x, top + 0.19, 0.014, 0, 7); fillInk(g, L.accent, 0.005); }
        if (!side) lineP([[0, -0.1], [0, bot]], 0.005, 'rgba(36,23,38,.45)');
      }
    } else if (L.outfit === 'dress') {
      if (L.dots) { g.fillStyle = L.dots; let r = 0; for (let y = top + 0.03; y < bot; y += 0.055, r++) for (let x = -0.33 + (r % 2) * 0.0325; x < 0.34; x += 0.065) { g.beginPath(); g.arc(x, y, 0.0085, 0, 7); g.fill(); } }
      // belt
      g.fillStyle = L.accent; g.fillRect(-0.5, -0.215, 1, 0.032); lineP([[-0.5, -0.215], [0.5, -0.215]], 0.006); lineP([[-0.5, -0.183], [0.5, -0.183]], 0.006);
      if (!back) { g.beginPath(); g.rect((side ? 0.1 : 0) - 0.022, -0.222, 0.044, 0.046); fillInk(g, '#f2e3c0', 0.005); }
      else { g.beginPath(); g.ellipse(-0.035, -0.2, 0.035, 0.02, 0.3, 0, 7); fillInk(g, L.accent, 0.005); g.beginPath(); g.ellipse(0.035, -0.2, 0.035, 0.02, -0.3, 0, 7); fillInk(g, L.accent, 0.005); }
      // skirt pleats + hem
      for (const x of [-0.12, -0.04, 0.04, 0.12]) lineP([[x * 0.8, -0.16], [x * 1.25, bot - 0.02]], 0.004, 'rgba(36,23,38,.28)');
      g.beginPath(); for (let x = -0.3; x <= 0.3; x += 0.03) g.lineTo(x, bot - 0.04 + Math.sin(x * 100) * 0.006); g.lineWidth = 0.005; g.strokeStyle = 'rgba(36,23,38,.4)'; g.stroke();
      // collar
      if (!back) {
        const cx = side ? 0.08 : 0;
        const petal = (s: number) => { g.beginPath(); g.moveTo(cx, top + 0.03); g.quadraticCurveTo(cx + s * 0.1, top + 0.0, cx + s * 0.11, top + 0.055); g.quadraticCurveTo(cx + s * 0.07, top + 0.11, cx, top + 0.06); g.closePath(); fillInk(g, L.second, 0.0065);
          if (L.lace) { for (let k = 0; k < 4; k++) { g.beginPath(); g.arc(cx + s * (0.02 + k * 0.026), top + 0.085 - k * 0.006, 0.011, 0, Math.PI); g.lineWidth = 0.004; g.strokeStyle = INK; g.stroke(); } } };
        if (!side) petal(-1); petal(1);
        if (L.lace) { g.beginPath(); g.ellipse(cx + (side ? 0.03 : 0), top + 0.11, 0.022, 0.028, 0, 0, 7); fillInk(g, L.accent, 0.005); g.beginPath(); g.ellipse(cx + (side ? 0.03 : 0), top + 0.11, 0.011, 0.015, 0, 0, 7); g.fillStyle = '#fff6e0'; g.fill(); }
        else for (const y of [top + 0.13, top + 0.19, top + 0.25]) { g.beginPath(); g.arc(cx + (side ? 0.04 : 0), y, 0.009, 0, 7); fillInk(g, L.second, 0.004); }
      } else { g.beginPath(); g.ellipse(0, top + 0.02, 0.09, 0.04, 0, 0, Math.PI); fillInk(g, L.second, 0.006); }
    } else if (L.outfit === 'kid') {
      // striped shirt, shorts, suspenders
      for (let y = top + 0.04; y < -0.1; y += 0.07) { g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(-0.5, y, 1, 0.025); }
      band(-0.12, bot + 0.1, L.second);
      const sus = (x0: number, x1: number) => { g.beginPath(); g.moveTo(x0, top); g.lineTo(x1, -0.12); g.lineWidth = 0.032; g.strokeStyle = INK; g.stroke(); g.lineWidth = 0.02; g.strokeStyle = L.accent; g.stroke(); };
      if (back) { sus(-0.12, 0.08); sus(0.12, -0.08); }
      else if (side) sus(0.0, 0.07);
      else { sus(-0.1, -0.085); sus(0.1, 0.085); for (const x of [-0.085, 0.085]) { g.beginPath(); g.arc(x, -0.12, 0.012, 0, 7); fillInk(g, '#f2e3c0', 0.004); } }
    }
    g.restore();
    celBand(g, P, 0.035, -0.02);
    g.beginPath(); P(); inkS(g);
  });
}

// ---------- head (anchor = head centre); hair painted into the head texture ----------
function hairFront(g: G, L: Look, rx: number, ry: number) {
  const st = L.hairStyle, col = L.hair;
  g.beginPath(); hairFront2(g, L, rx, ry); g.fillStyle = col; g.fill();
  const P = () => hairFront2(g, L, rx, ry);
  celBand(g, P, 0.03, 0.02, '#c9bccc'); g.beginPath(); P(); inkS(g);
  // strands
  g.lineWidth = 0.0055; g.strokeStyle = 'rgba(36,23,38,.55)';
  const SC = 'rgba(36,23,38,.55)';   // SHAPE: strands are tapered brush strokes that follow the swoop
  if (st === 'part' || st === 'slick' || st === 'kid') { brush(g, [-rx * 0.26, -ry * 0.86], [rx * 0.25, -ry * 0.82], [rx * 0.62, -ry * 0.48], 0.002, 0.009, 0.001, SC); brush(g, [-rx * 0.05, -ry * 1.0], [rx * 0.5, -ry * 0.92], [rx * 0.86, -ry * 0.55], 0.002, 0.007, 0.001, SC); }
  if (st === 'slick') { g.beginPath(); g.moveTo(-rx * 0.5, -ry * 0.85); g.quadraticCurveTo(0, -ry * 1.05, rx * 0.5, -ry * 0.88); g.lineWidth = 0.012; g.strokeStyle = 'rgba(255,255,255,.35)'; g.stroke(); }
  if (st === 'bob' || st === 'wave' || st === 'bun') { brush(g, [rx * 0.22, -ry * 0.82], [-rx * 0.35, -ry * 0.75], [-rx * 0.85, -ry * 0.2], 0.002, 0.008, 0.001, SC); brush(g, [rx * 0.32, -ry * 0.8], [rx * 0.8, -ry * 0.7], [rx * 0.98, -ry * 0.15], 0.002, 0.007, 0.001, SC); }
  if (st === 'wave') { g.lineWidth = 0.007; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(s * rx * 1.05, -ry * 0.1); g.quadraticCurveTo(s * rx * 0.92, ry * 0.05, s * rx * 1.08, ry * 0.2); g.quadraticCurveTo(s * rx * 1.2, ry * 0.32, s * rx * 1.0, ry * 0.45); g.stroke(); } }
  if (st === 'kid') { for (const [x, a] of [[-0.3, -0.5], [0.0, 0], [0.32, 0.5]]) { g.save(); g.translate(rx * x, -ry * 1.04); g.rotate(a); g.beginPath(); g.moveTo(-0.025, 0.02); g.lineTo(0.0, -0.05); g.lineTo(0.025, 0.02); g.closePath(); fillInk(g, col, 0.009); g.restore(); } }
}
// path-only twin of hairFront (for the cel band + outline)
function hairFront2(g: G, L: Look, rx: number, ry: number) {
  const st = L.hairStyle;
  if (st === 'bob' || st === 'wave') {
    g.moveTo(-rx * 1.14, ry * 0.5); g.quadraticCurveTo(-rx * 1.24, -ry * 0.2, -rx * 1.06, -ry * 0.25);
    g.ellipse(0, -ry * 0.1, rx * 1.08, ry * 1.02, 0, Math.PI * 1.03, Math.PI * 1.97);
    g.quadraticCurveTo(rx * 1.24, -ry * 0.2, rx * 1.14, ry * 0.5); g.lineTo(rx * 1.24, ry * 0.66); g.quadraticCurveTo(rx * 0.98, ry * 0.6, rx * 0.8, ry * 0.46);
    g.quadraticCurveTo(rx * 0.84, -ry * 0.05, rx * 0.6, -ry * 0.48); g.lineTo(rx * 0.28, -ry * 0.74);   // SHAPE: side part notch + swept bang
    g.quadraticCurveTo(-rx * 0.1, -ry * 0.36, -rx * 0.68, -ry * 0.28); g.quadraticCurveTo(-rx * 0.86, -ry * 0.05, -rx * 0.8, ry * 0.46);
    g.quadraticCurveTo(-rx * 0.98, ry * 0.6, -rx * 1.24, ry * 0.66); g.lineTo(-rx * 1.14, ry * 0.5);
  } else if (st === 'bun') {
    g.moveTo(-rx * 1.0, -ry * 0.02); g.ellipse(0, -ry * 0.06, rx * 1.04, ry * 1.0, 0, Math.PI * 1.0, Math.PI * 2.0);
    g.quadraticCurveTo(rx * 0.95, -ry * 0.5, rx * 0.45, -ry * 0.55); g.quadraticCurveTo(rx * 0.12, -ry * 0.6, 0, -ry * 0.78);
    g.quadraticCurveTo(-rx * 0.12, -ry * 0.6, -rx * 0.45, -ry * 0.55); g.quadraticCurveTo(-rx * 0.95, -ry * 0.5, -rx * 1.0, -ry * 0.02);
  } else {
    // SHAPE: off-centre parting (x = -0.3 rx) with a sharp notch, a fringe that swoops to a pointed lock at the right temple,
    // a short pointed lock left of the part and pointed sideburns (was a symmetric rounded scallop)
    // FACES: under a hat the sides stop high (short pointed sideburn) -> no "wig / ear-muff" flaps below the brim
    const hi = st === 'slick' ? 0.08 : L.hat ? 0.24 : 0, k = st === 'kid' ? 1.06 : 1.03;
    g.moveTo(-rx * 1.0, ry * (0.06 - hi)); g.lineTo(-rx * k, -ry * 0.08); g.ellipse(0, -ry * 0.08, rx * k, ry * k, 0, Math.PI * 1.0, Math.PI * 2.0);
    g.lineTo(rx * 0.99, ry * (0.04 - hi)); g.quadraticCurveTo(rx * 0.9, -ry * (0.2 + hi), rx * 0.8, -ry * (0.36 + hi));
    g.quadraticCurveTo(rx * 0.35, -ry * (0.34 + hi), -rx * 0.14, -ry * (0.6 + hi));
    g.lineTo(-rx * 0.3, -ry * (0.76 + hi));
    g.quadraticCurveTo(-rx * 0.4, -ry * (0.6 + hi), -rx * 0.52, -ry * (0.47 + hi));
    g.quadraticCurveTo(-rx * 0.66, -ry * (0.62 + hi), -rx * 0.84, -ry * (0.5 + hi));
    g.quadraticCurveTo(-rx * 0.92, -ry * (0.25 + hi), -rx * 1.0, ry * (0.06 - hi));
  }
  g.closePath();
}
/** side view: hair covers top + back (face points +x); back view: hair covers everything but the nape */
function hairSideBack(g: G, L: Look, rx: number, ry: number, view: View) {
  const P = () => {
    if (view === 'back') {
      if (L.hairStyle === 'bob' || L.hairStyle === 'wave') { g.moveTo(-rx * 1.14, ry * 0.5); g.ellipse(0, -ry * 0.08, rx * 1.12, ry * 1.04, 0, Math.PI * 0.85, Math.PI * 2.15); g.lineTo(rx * 0.5, ry * 0.42); g.lineTo(0, ry * 0.56); g.lineTo(-rx * 0.5, ry * 0.42); g.closePath(); }
      else { // FACES: RC back of head = white ball under a dark hair CAP: lower edge at ear height with a pointed nape, crown whorl
        const lo = L.hat ? 0.36 : 0.4;   // rounded hairline below the equator, short point at the nape (no up-notch -> no "mask")
        g.moveTo(-rx * 1.0, ry * lo); g.ellipse(0, -ry * 0.04, rx * 1.04, ry * 1.0, 0, Math.PI * 0.97, Math.PI * 2.03);
        g.quadraticCurveTo(rx * 0.6, ry * (lo + 0.24), rx * 0.12, ry * (lo + 0.3)); g.lineTo(0, ry * (lo + 0.38)); g.lineTo(-rx * 0.12, ry * (lo + 0.3));
        g.quadraticCurveTo(-rx * 0.6, ry * (lo + 0.24), -rx * 1.0, ry * lo); }
    } else {
      const long = L.hairStyle === 'bob' || L.hairStyle === 'wave';
      g.moveTo(rx * 0.55, -ry * 0.82);
      g.quadraticCurveTo(rx * 0.1, -ry * 0.45, -rx * 0.12, -ry * 0.2);
      g.quadraticCurveTo(-rx * 0.3, long ? ry * 0.3 : ry * 0.05, long ? -rx * 0.3 : -rx * 0.45, long ? ry * 0.7 : ry * 0.6);
      if (long) g.quadraticCurveTo(-rx * 1.1, ry * 0.75, -rx * 1.07, 0);
      else { g.lineTo(-rx * 0.86, ry * 0.56); g.quadraticCurveTo(-rx * 1.02, ry * 0.3, -rx * 1.07, 0); }   // SHAPE: pointed nape
      g.ellipse(0, -ry * 0.04, rx * 1.07, ry * 1.04, 0, Math.PI, Math.PI * 1.72);
      g.lineTo(rx * 0.9, -ry * 0.6); g.quadraticCurveTo(rx * 0.7, -ry * 0.72, rx * 0.55, -ry * 0.82);   // SHAPE: forelock tip
    }
    g.closePath();
  };
  g.beginPath(); P(); g.fillStyle = L.hair; g.fill(); celBand(g, P, 0.03, 0.02, '#c9bccc'); g.beginPath(); P(); inkS(g);
  g.lineWidth = 0.0055; g.strokeStyle = 'rgba(36,23,38,.5)';
  if (view === 'back') { brush(g, [rx * 0.05, -ry * 0.75], [-rx * 0.2, -ry * 0.55], [-rx * 0.1, -ry * 0.3], 0.002, 0.008, 0.001, 'rgba(255,255,255,.22)'); return; }   // FACES: parting/whorl highlight
  g.beginPath(); g.moveTo(-rx * 0.2, -ry * 0.8); g.quadraticCurveTo(-rx * 0.7, -ry * 0.6, -rx * 0.8, -ry * 0.1); g.stroke();
}
export function headTex(who: Who, view: View): PartTex {
  const L = LOOKS[who], k = L.headK ?? 1, rx = SK.RX * k, ry = SK.RY * k;
  return mk(`head:${who}:${view}`, rx * 2.8, ry * 3.0, rx * 1.4, ry * 1.6, 1150, (g) => {
    // hair behind the head (bun, bob volume)
    if (L.hairStyle === 'bun') { const bx = view === 'side' ? -rx * 0.75 : 0, by = view === 'side' ? -ry * 0.75 : -ry * 1.02; g.beginPath(); g.arc(bx, by, 0.075 * k, 0, 7); fillInk(g, L.hair);
      g.beginPath(); g.arc(bx, by, 0.045 * k, 0.5, 2.6); g.lineWidth = 0.005; g.strokeStyle = 'rgba(36,23,38,.5)'; g.stroke(); }
    const hp = headPts(who, view, rx, ry), P = () => poly(g, hp);
    inkUnder(g, P);
    g.beginPath(); P(); g.fillStyle = FACE; g.fill();   // FACES: near-white ball for everybody
    celBand(g, P, 0.03, -0.035, '#ebe7ee');               // FACES: barely-there cel band (RC faces stay white)
    g.beginPath(); P(); inkS(g);
    if (view === 'front') hairFront(g, L, rx, ry);
    else hairSideBack(g, L, rx, ry, view);
    if (view === 'side') { g.beginPath(); ell(g, -rx * 0.18, ry * 0.12, 0.03 * k, 0.042 * k); fillInk(g, L.skin, 0.009); g.beginPath(); g.arc(-rx * 0.18, ry * 0.12, 0.016 * k, -1.2, 1.2); g.lineWidth = 0.005; g.stroke(); }
    if (view === 'back' && L.hairStyle !== 'bob' && L.hairStyle !== 'wave') for (const sx of [-1, 1]) { g.beginPath(); ell(g, sx * rx * 1.0, ry * 0.12, 0.028 * k, 0.04 * k); fillInk(g, FACE, 0.009); }   // FACES: ears = "back of the head" cue
    if (view === 'back') { g.beginPath(); g.moveTo(-0.05, ry * 0.86); g.quadraticCurveTo(0, ry * 0.68, 0.05, ry * 0.75); g.lineWidth = 0.005; g.strokeStyle = 'rgba(36,23,38,.4)'; g.stroke(); }
  });
}
/** hats: anchor = head centre (same frame as the head texture) */
export function hatTex(who: Who, view: View): PartTex | null {
  const L = LOOKS[who]; if (!L.hat) return null;
  const k = L.headK ?? 1, rx = SK.RX * k, ry = SK.RY * k, col = L.hatCol!, band = L.hatBand ?? INK, by0 = -ry * 0.58;
  const sd = view === 'side' ? 1 : 0;
  // SHAPE: hats sit askew (front: per-character tilt; side: brim snapped down at the front), brims are lenses with pointed,
  // up-turned tips (was flat ellipses), crowns are tapered with a pinch (was rounded domes)
  const tilt = view === 'side' ? (L.hat === 'cloche' ? 0.04 : 0.07) : view === 'back' ? -SHAPES[who].tilt : SHAPES[who].tilt;
  return mk(`hat:${who}:${view}`, rx * 3.2, ry * 2.6, rx * 1.6, ry * 1.85, 1100, (g) => {
    const by = L.hat === 'cloche' ? by0 - 0.025 : L.hat === 'cap' ? by0 + 0.01 : by0;
    g.translate(0, by); g.rotate(tilt); g.translate(0, -by);
    /** brim lens: pointed tips lifted by `up`; half = front (lower) half only */
    const lens = (cx: number, hw: number, th: number, up: number, half: boolean) => {
      g.beginPath(); g.moveTo(cx - hw, by - up);
      if (!half) g.quadraticCurveTo(cx, by - th * 1.9, cx + hw, by - up); else g.quadraticCurveTo(cx, by + th * 0.1, cx + hw, by - up);
      g.quadraticCurveTo(cx, by + th * 2.1, cx - hw, by - up); g.closePath(); fillInk(g, col);
    };
    if (L.hat === 'fedora') {
      lens(sd * 0.03, rx * 1.42, 0.036, 0.03, false);
      const C = () => { g.moveTo(-rx * 0.78, by); g.lineTo(-rx * 0.68, by - 0.15); g.quadraticCurveTo(-rx * 0.56, by - 0.205, -rx * 0.22, by - 0.19); g.lineTo(-rx * 0.02, by - 0.155);
        g.lineTo(rx * 0.2, by - 0.195); g.quadraticCurveTo(rx * 0.58, by - 0.205, rx * 0.7, by - 0.15); g.lineTo(rx * 0.8, by); g.closePath(); };
      inkUnder(g, C, 0.6);
      g.beginPath(); C(); g.fillStyle = col; g.fill(); celBand(g, C, 0.04, 0.0, '#c8bccf');
      g.save(); g.beginPath(); C(); g.clip(); g.fillStyle = band; g.beginPath(); g.moveTo(-rx, by - 0.05); g.lineTo(rx, by - 0.058); g.lineTo(rx, by - 0.008); g.lineTo(-rx, by - 0.008); g.closePath(); g.fill(); g.restore();
      g.beginPath(); C(); inkS(g);
      brush(g, [-rx * 0.12, by - 0.17], [-rx * 0.06, by - 0.13], [-rx * 0.02, by - 0.11], 0.002, 0.007, 0.001);
      lens(sd * 0.03, rx * 1.42, 0.036, 0.03, true);
    } else if (L.hat === 'boater') {
      lens(sd * 0.02, rx * 1.34, 0.032, 0.012, false);
      const C = () => { g.moveTo(-rx * 0.74, by); g.lineTo(-rx * 0.66, by - 0.125); g.lineTo(rx * 0.66, by - 0.125); g.lineTo(rx * 0.74, by); g.closePath(); };
      inkUnder(g, C, 0.6);
      g.beginPath(); C(); g.fillStyle = col; g.fill(); g.save(); g.beginPath(); C(); g.clip(); g.fillStyle = band; g.fillRect(-rx, by - 0.062, rx * 2, 0.042);
      g.lineWidth = 0.004; g.strokeStyle = 'rgba(122,59,34,.45)'; for (let x = -rx * 0.7; x < rx * 0.7; x += 0.02) { g.beginPath(); g.moveTo(x, by - 0.125); g.lineTo(x + 0.01, by - 0.062); g.stroke(); } g.restore();
      g.beginPath(); C(); inkS(g); g.beginPath(); ell(g, 0, by - 0.125, rx * 0.66, 0.026); fillInk(g, col);
      lens(sd * 0.02, rx * 1.34, 0.032, 0.012, true);
    } else if (L.hat === 'cloche') {
      // bell pulled down on one side (asymmetric hem dipping toward the flower)
      const C = () => { g.moveTo(-rx * 1.12, by + 0.05); g.bezierCurveTo(-rx * 1.2, by - 0.24, rx * 1.14, by - 0.22, rx * 1.14, by + 0.09); g.lineTo(rx * 1.22, by + 0.13);
        g.quadraticCurveTo(rx * 0.3, by + 0.02, -rx * 1.0, by + 0.09); g.lineTo(-rx * 1.12, by + 0.05); g.closePath(); };
      inkUnder(g, C, 0.6);
      g.beginPath(); C(); g.fillStyle = col; g.fill(); celBand(g, C, 0.04, 0.02, '#c8bccf');
      g.save(); g.beginPath(); C(); g.clip(); g.beginPath(); g.moveTo(-rx * 1.2, by + 0.01); g.quadraticCurveTo(0, by - 0.06, rx * 1.2, by + 0.05); g.lineWidth = 0.035; g.strokeStyle = band; g.stroke(); g.restore();
      g.beginPath(); C(); inkS(g);
      const fx = sd ? -rx * 0.45 : rx * 0.62; // flower
      for (let i = 0; i < 5; i++) { const a = i * 1.2566; g.beginPath(); g.arc(fx + Math.cos(a) * 0.022, by - 0.04 + Math.sin(a) * 0.022, 0.019, 0, 7); fillInk(g, '#f2e3c0', 0.005); }
      g.beginPath(); g.arc(fx, by - 0.04, 0.014, 0, 7); fillInk(g, '#f2b234', 0.005);
    } else if (L.hat === 'cap') {
      // crown puffs forward over a pointed peak (side) / a shield-shaped peak (front)
      const C = sd ? () => { g.moveTo(-rx * 1.06, by + 0.02); g.bezierCurveTo(-rx * 1.2, by - 0.2, rx * 1.0, by - 0.23, rx * 1.22, by - 0.01); g.quadraticCurveTo(0, by + 0.05, -rx * 1.06, by + 0.02); g.closePath(); }
        : () => { g.moveTo(-rx * 1.08, by + 0.02); g.bezierCurveTo(-rx * 1.24, by - 0.17, rx * 1.1, by - 0.21, rx * 1.14, by - 0.0); g.quadraticCurveTo(0, by + 0.05, -rx * 1.08, by + 0.02); g.closePath(); };
      inkUnder(g, C, 0.6);
      g.beginPath(); C(); g.fillStyle = col; g.fill(); celBand(g, C, 0.04, 0.02, '#c8bccf');
      g.save(); g.beginPath(); C(); g.clip(); g.lineWidth = 0.004; g.strokeStyle = 'rgba(36,23,38,.35)';
      for (const a of [-0.6, -0.2, 0.2, 0.6]) { g.beginPath(); g.moveTo(sd * rx * 0.1, by - 0.13); g.lineTo(a * rx * 1.4, by + 0.03); g.stroke(); } g.restore();
      g.beginPath(); C(); inkS(g);
      g.beginPath(); g.arc(sd * rx * 0.1, by - 0.13, 0.016, 0, 7); fillInk(g, col, 0.006);
      g.beginPath();
      if (sd) { g.moveTo(rx * 0.2, by + 0.015); g.lineTo(rx * 1.5, by + 0.07); g.quadraticCurveTo(rx * 1.0, by + 0.075, rx * 0.25, by + 0.05); g.closePath(); }
      else { g.moveTo(-rx * 0.8, by + 0.02); g.quadraticCurveTo(0, by - 0.005, rx * 0.8, by + 0.02); g.lineTo(rx * 0.66, by + 0.06); g.quadraticCurveTo(0, by + 0.09, -rx * 0.66, by + 0.06); g.closePath(); }
      fillInk(g, col);
    }
  });
}

// ---------- face layers (shared by everybody; anchor = their own centre) ----------
export type Expr = 'neutral' | 'happy' | 'fake' | 'sad' | 'smirk' | 'worried' | 'surprised' | 'closed' | 'wink' | 'angry' | 'smug' | 'tired' | 'proud'
  | 'rage' | 'grin' | 'shock';   // FACES: peak-only expressions (teeth grid / big open mouth) - the defaults are small asymmetric mouths
type EyeK = 'dot' | 'happy' | 'wide' | 'half' | 'closed' | 'wink' | 'tired' | 'blink' | 'lid';
type BrowK = 'flat' | 'up' | 'high' | 'worried' | 'angry' | 'smirk';
export type MouthK = 'line' | 'smile' | 'grin' | 'teeth' | 'frown' | 'smirk' | 'o' | 'wavy' | 'pant' | 'grit';
// FACES: RC default = lidded deadpan eye + thick angled brow + small (10-15 % HW) asymmetric mouth; teeth grids only for rage / fake / grin
export const EXPR: Record<Expr, {e: EyeK; b: BrowK; m: MouthK}> = {
  neutral: {e: 'lid', b: 'flat', m: 'line'}, happy: {e: 'happy', b: 'up', m: 'smile'}, fake: {e: 'wide', b: 'high', m: 'teeth'},
  sad: {e: 'dot', b: 'worried', m: 'frown'}, smirk: {e: 'half', b: 'smirk', m: 'smirk'}, worried: {e: 'wide', b: 'worried', m: 'wavy'},
  surprised: {e: 'wide', b: 'high', m: 'o'}, closed: {e: 'closed', b: 'flat', m: 'smile'}, wink: {e: 'wink', b: 'smirk', m: 'smirk'},
  angry: {e: 'lid', b: 'angry', m: 'frown'}, smug: {e: 'half', b: 'smirk', m: 'smile'}, tired: {e: 'tired', b: 'worried', m: 'pant'}, proud: {e: 'lid', b: 'up', m: 'smirk'},
  rage: {e: 'dot', b: 'angry', m: 'grit'}, grin: {e: 'wide', b: 'up', m: 'grin'}, shock: {e: 'wide', b: 'high', m: 'teeth'},
};
export type Vis = 'M' | 'A' | 'E' | 'O';
const EX = 0.075;   // eye half spacing
/** q = pupil offset step (-2..2, toward the gaze target) for eyes that have whites; black-oval eyes move as a whole (rig) */
export function eyesTex(k: EyeK, q = 0): PartTex {
  q = Math.max(-2, Math.min(2, Math.round(q))); const px = q * 0.0085;
  return mk(`eyes:${k}:${q}`, 0.32, 0.16, 0.16, 0.08, 1300, (g) => {
    for (const s of [-1, 1]) {
      const x = s * EX; let kk = k;
      if (k === 'wink') kk = s > 0 ? 'happy' : 'dot';
      g.beginPath();
      if (kk === 'dot') { ell(g, x, 0, 0.019, 0.027); g.fillStyle = INK; g.fill(); g.beginPath(); g.arc(x - 0.006, -0.01, 0.0055, 0, 7); g.fillStyle = '#fff'; g.fill(); }
      else if (kk === 'wide') { ell(g, x, 0, 0.034, 0.038); fillInk(g, '#fff', 0.008); g.beginPath(); g.arc(x + px, 0.004, 0.014, 0, 7); g.fillStyle = INK; g.fill(); g.beginPath(); g.arc(x + px - 0.004, -0.001, 0.004, 0, 7); g.fillStyle = '#fff'; g.fill(); }
      else if (kk === 'lid') { // FACES: RC deadpan - tall black oval, flat upper lid cutting across the top third, lid bar tilts down toward the nose
        g.save(); g.beginPath(); g.moveTo(x - 0.05, -0.006 + s * 0.002); g.lineTo(x + 0.05, -0.006 - s * 0.002); g.lineTo(x + 0.05, 0.06); g.lineTo(x - 0.05, 0.06); g.closePath(); g.clip();
        g.beginPath(); ell(g, x, 0.004, 0.0205, 0.03); g.fillStyle = INK; g.fill(); g.restore();
        brush(g, [x - s * 0.031, -0.0075 - 0.0005], [x, -0.0075], [x + s * 0.031, -0.0055], 0.009, 0.0095, 0.004); }
      else if (kk === 'happy') brush(g, [x - 0.026, 0.0075], [x, -0.0315], [x + 0.026, 0.0075], 0.004, 0.013, 0.004);   // SHAPE: tapered arcs
      else if (kk === 'closed') brush(g, [x - 0.0224, -0.003], [x, 0.027], [x + 0.0224, -0.003], 0.004, 0.012, 0.004);
      else if (kk === 'blink') { g.moveTo(x - 0.022, 0.004); g.quadraticCurveTo(x, 0.01, x + 0.022, 0.004); g.lineWidth = 0.01; g.strokeStyle = INK; g.stroke(); }
      else if (kk === 'half' || kk === 'tired') {
        g.ellipse(x, 0, 0.02, 0.026, 0, 0, Math.PI); g.closePath(); g.fillStyle = INK; g.fill();
        g.beginPath(); g.moveTo(x - 0.03, -0.001); g.lineTo(x + 0.03, -0.001); g.lineWidth = 0.009; g.strokeStyle = INK; g.stroke();
        if (kk === 'tired') { g.beginPath(); g.arc(x, 0.012, 0.026, Math.PI * 0.2, Math.PI * 0.8); g.lineWidth = 0.004; g.strokeStyle = 'rgba(36,23,38,.6)'; g.stroke(); }
      }
    }
  });
}
/** SHAPE: brows are wedges - thick blunt inner end (24 mm), tapering to a point outside (was a uniform 15 mm stroke) */
export function browsTex(k: BrowK): PartTex {
  return mk(`brows3:${k}`, 0.36, 0.15, 0.18, 0.075, 1300, (g) => {
    for (const s of [-1, 1]) {
      // FACES: RC brows are blunt dark slabs 4-6 % HW thick, ~23 % HW long, close to the eyes, always tilted
      const i = s * 0.022, o = s * 0.134, W0 = 0.029, WM = 0.026, W1 = 0.011;
      const b = (y0: number, cy: number, y1: number, w0 = W0) => brush(g, [i, y0], [(i + o) / 2, cy], [o, y1], w0, WM, W1);
      if (k === 'flat') b(0.01, -0.004, -0.004);
      else if (k === 'up') b(0.002, -0.026, -0.002);
      else if (k === 'high') b(-0.016, -0.044, -0.018);
      else if (k === 'worried') b(-0.024, -0.008, 0.012);
      else if (k === 'angry') b(0.022, 0.002, -0.014, 0.028);
      else if (k === 'smirk') { if (s > 0) b(-0.012, -0.042, -0.014); else b(0.012, 0.008, 0.004); }
    }
  });
}
export function mouthTex(m: MouthK, v: Vis): PartTex {
  return mk(`mouth2:${m}:${v}`, 0.28, 0.2, 0.14, 0.08, 1300, (g) => {
    const L = 0.0095; g.strokeStyle = INK; g.lineWidth = L;
    const openD = (w: number, h: number, teeth = true) => { // open "D" mouth with tongue + top teeth
      const P = () => { g.moveTo(-w, -0.012); g.quadraticCurveTo(0, -0.022, w, -0.012); g.quadraticCurveTo(w * 0.95, h, 0, h); g.quadraticCurveTo(-w * 0.95, h, -w, -0.012); g.closePath(); };
      g.beginPath(); P(); g.fillStyle = '#6a1e2a'; g.fill();
      g.save(); g.beginPath(); P(); g.clip(); g.beginPath(); ell(g, 0, h, w * 0.65, h * 0.5); g.fillStyle = '#e8737a'; g.fill();
      if (teeth) { g.fillStyle = '#fff'; g.fillRect(-w, -0.03, w * 2, 0.026); }
      g.restore(); g.beginPath(); P(); inkS(g, L);
    };
    const teethBox = (w: number, h: number, gap: number) => { // rounded box of teeth (reference "grin")
      const P = () => { const r = Math.min(h / 2, 0.02); g.moveTo(-w + r, -h / 2); g.lineTo(w - r, -h / 2); g.quadraticCurveTo(w, -h / 2, w, -h / 2 + r); g.lineTo(w, h / 2 - r); g.quadraticCurveTo(w, h / 2, w - r, h / 2); g.lineTo(-w + r, h / 2); g.quadraticCurveTo(-w, h / 2, -w, h / 2 - r); g.lineTo(-w, -h / 2 + r); g.quadraticCurveTo(-w, -h / 2, -w + r, -h / 2); g.closePath(); };
      g.beginPath(); P(); g.fillStyle = gap > 0 ? '#6a1e2a' : '#fff'; g.fill();
      g.save(); g.beginPath(); P(); g.clip(); g.fillStyle = '#fff';
      if (gap > 0) { g.fillRect(-w, -h / 2, w * 2, (h - gap) / 2); g.fillRect(-w, gap / 2, w * 2, (h - gap) / 2); }
      g.lineWidth = 0.005; g.strokeStyle = INK; const n = Math.round(w / 0.019);
      for (let i = -n + 1; i < n; i++) { g.beginPath(); g.moveTo(i * (w / n), -h / 2); g.lineTo(i * (w / n), h / 2); g.stroke(); }
      g.beginPath(); g.moveTo(-w, gap > 0 ? -gap / 2 : 0); g.lineTo(w, gap > 0 ? -gap / 2 : 0); if (gap > 0) { g.moveTo(-w, gap / 2); g.lineTo(w, gap / 2); } g.stroke();
      g.restore(); g.beginPath(); P(); inkS(g, L);
    };
    const talkOpen = v !== 'M';
    if (m === 'teeth' || m === 'grit') {
      const w = m === 'teeth' ? 0.06 : 0.048;   // FACES: peak-only (rage / fake / shock)
      teethBox(w, v === 'A' ? 0.06 : v === 'O' ? 0.055 : 0.042, v === 'A' ? 0.022 : v === 'O' ? 0.016 : v === 'E' ? 0.008 : 0);
      if (m === 'teeth') { g.beginPath(); g.moveTo(-w - 0.012, -0.016); g.quadraticCurveTo(-w - 0.004, -0.004, -w, 0.0); g.moveTo(w + 0.012, -0.016); g.quadraticCurveTo(w + 0.004, -0.004, w, 0.0); g.lineWidth = 0.007; g.stroke(); }
      return;
    }
    if (talkOpen) {
      // FACES: talking shapes stay small (A ~14 % HW); only 'grin' opens wide
      if (v === 'A') openD(m === 'grin' ? 0.058 : 0.036, m === 'grin' ? 0.065 : 0.045, m === 'grin');
      else if (v === 'E') openD(m === 'grin' ? 0.06 : 0.038, 0.026, m === 'grin');
      else { g.beginPath(); ell(g, 0.003, 0.01, 0.019, 0.025); g.fillStyle = '#6a1e2a'; g.fill(); inkS(g, L); }
      return;
    }
    g.beginPath();
    // FACES: RC mouths are SMALL (10-15 % HW = 50-75 mm) and asymmetric - one corner higher / off-centre
    if (m === 'line') brush(g, [-0.024, 0.005], [0.004, 0.008], [0.03, -0.005], 0.004, 0.0105, 0.005);
    else if (m === 'smile') brush(g, [-0.03, -0.002], [0.0, 0.024], [0.036, -0.016], 0.004, 0.0115, 0.005);
    else if (m === 'grin') openD(0.058, 0.065);
    else if (m === 'frown') brush(g, [-0.03, 0.01], [-0.004, -0.012], [0.028, 0.018], 0.005, 0.011, 0.004);
    else if (m === 'smirk') { brush(g, [-0.026, 0.008], [0.008, 0.014], [0.036, -0.012], 0.004, 0.0105, 0.006); g.beginPath(); g.moveTo(0.032, -0.02); g.quadraticCurveTo(0.043, -0.011, 0.038, -0.003); g.lineWidth = 0.0055; g.stroke(); }
    else if (m === 'o') { ell(g, 0.004, 0.008, 0.016, 0.021); g.fillStyle = '#6a1e2a'; g.fill(); inkS(g, L); }
    else if (m === 'wavy') { g.moveTo(-0.03, 0.006); for (let i = 1; i <= 5; i++) g.lineTo(-0.03 + i * 0.0125, (i % 2 ? -0.005 : 0.005) - i * 0.0015); g.lineWidth = 0.0075; g.stroke(); }
    else if (m === 'pant') { ell(g, 0, 0.012, 0.03, 0.026); g.fillStyle = '#6a1e2a'; g.fill(); g.save(); g.clip(); g.beginPath(); ell(g, 0, 0.034, 0.02, 0.014); g.fillStyle = '#e8737a'; g.fill(); g.restore(); g.beginPath(); ell(g, 0, 0.012, 0.03, 0.026); inkS(g, L); }
  });
}
/** per-character face accessories that move with the face: glasses, mustache, blush (anchor = head centre) */
export function accTex(who: Who): PartTex {
  const L = LOOKS[who];
  return mk(`acc2:${who}`, 0.44, 0.32, 0.22, 0.16, 1200, (g) => {
    g.fillStyle = 'rgba(232,110,100,.14)'; for (const s of [-1, 1]) { g.beginPath(); ell(g, s * 0.128, 0.058, 0.03, 0.018); g.fill(); }
    if (L.mustache) { const P = () => { g.moveTo(0, 0.045); g.bezierCurveTo(-0.02, 0.03, -0.065, 0.03, -0.07, 0.065); g.quadraticCurveTo(-0.035, 0.062, 0, 0.07); g.quadraticCurveTo(0.035, 0.062, 0.07, 0.065); g.bezierCurveTo(0.065, 0.03, 0.02, 0.03, 0, 0.045); g.closePath(); };
      g.beginPath(); P(); fillInk(g, L.hair === '#dedbe4' ? '#bfbac6' : L.hair, 0.007); }
    if (L.glasses) { for (const s of [-1, 1]) { g.beginPath(); g.arc(s * EX, 0.006, 0.043, 0, 7); g.lineWidth = 0.0075; g.strokeStyle = INK; g.stroke(); g.fillStyle = 'rgba(255,255,255,.12)'; g.fill(); }
      g.beginPath(); g.moveTo(-EX + 0.043, 0.001); g.quadraticCurveTo(0, -0.011, EX - 0.043, 0.001); g.lineWidth = 0.0065; g.stroke(); }
  });
}
// ---------- props ----------
/** wicker basket hanging from the hand (anchor = top of the handle) */
export function basketTex(): PartTex {
  return mk('basket', 0.4, 0.36, 0.2, 0.03, 900, (g) => {
    g.beginPath(); g.arc(0, 0.13, 0.12, Math.PI * 1.05, Math.PI * 1.95); g.lineWidth = 0.026; g.strokeStyle = INK; g.stroke(); g.lineWidth = 0.012; g.strokeStyle = '#a8703a'; g.stroke();
    for (const [x, y, r, c] of [[-0.07, 0.115, 0.045, '#e8483a'], [0.05, 0.1, 0.05, '#f2b234'], [-0.01, 0.1, 0.04, '#7aa04a'], [0.1, 0.12, 0.035, '#d0532f']] as [number, number, number, string][]) { g.beginPath(); g.arc(x, y, r, 0, 7); fillInk(g, c, 0.008); }
    g.beginPath(); g.moveTo(-0.07, 0.07); g.lineTo(-0.06, 0.045); g.lineWidth = 0.008; g.strokeStyle = INK; g.stroke();
    const P = () => { g.moveTo(-0.16, 0.13); g.lineTo(0.16, 0.13); g.lineTo(0.13, 0.3); g.quadraticCurveTo(0, 0.315, -0.13, 0.3); g.closePath(); };
    g.beginPath(); P(); g.fillStyle = '#c8914a'; g.fill();
    g.save(); g.beginPath(); P(); g.clip(); g.lineWidth = 0.006; g.strokeStyle = 'rgba(36,23,38,.45)';
    for (let y = 0.15; y < 0.31; y += 0.03) { g.beginPath(); for (let x = -0.16; x <= 0.16; x += 0.02) g.lineTo(x, y + Math.sin(x * 160) * 0.006); g.stroke(); }
    for (let x = -0.15; x < 0.16; x += 0.04) { g.beginPath(); g.moveTo(x, 0.13); g.lineTo(x * 0.85, 0.31); g.stroke(); } g.restore();
    celBand(g, P, 0.03, -0.01);
    g.beginPath(); P(); inkS(g, 0.01);
    g.beginPath(); g.rect(-0.17, 0.12, 0.34, 0.03); fillInk(g, '#a8703a', 0.008);
  });
}
export function sweatTex(): PartTex {
  return mk('sweat', 0.07, 0.1, 0.035, 0.02, 900, (g) => {
    g.beginPath(); g.moveTo(0, -0.008); g.quadraticCurveTo(0.03, 0.035, 0.018, 0.055); g.quadraticCurveTo(0, 0.07, -0.018, 0.055); g.quadraticCurveTo(-0.03, 0.035, 0, -0.008); g.closePath(); fillInk(g, '#9fd8f0', 0.007);
    g.beginPath(); ell(g, -0.007, 0.042, 0.005, 0.009); g.fillStyle = '#fff'; g.fill();
  });
}
```

## K11 — ricks-clips-studio/code/src/engine/chars/faceLight.ts

```text
// engine v2 LITE tier: no per-frame face light (faces stay as drawn). The FULL tier (chars_full/§ K11) is swapped in by
// § K03 when REMOTION_LOOK=full. sunOffset must match chars_full/§ K11.
import * as THREE from 'three';
import {XV, type Tod} from '../look/look';
type M3 = [number, number, number];
export const sunOffset = (sunOff: M3, sw = 0) => new THREE.Vector3((sunOff[0] + sw * 9) * XV('fsx', 1), (sunOff[1] - Math.abs(sw) * 3) * XV('fsy', 1), sunOff[2] * XV('fsz', 1));
export function setFaceLight(_tod: Tod, _k = 0, _sun?: THREE.Vector3) {}
```

## K12 — ricks-clips-studio/code/src/engine/chars/rig.tsx

```text
// Cut-out character RIG + frame-driven animation library (deterministic: everything is a pure function of the frame).
// Hierarchy:  root(yaw to camera, flip, squash) > hips(ground-solved) > legs(thigh>shin>foot)
//                                               > torso(lean/tilt) > body, arms(upper>fore>hand>prop), neck>head>face/hat
// Limbs use an ink layer + fill layer per segment (all inks below all fills) so joints read as one continuous stroke.
import React from 'react';
import * as THREE from 'three';
import {CART_K, SK, LOOKS, FACE, Who, View, Expr, Vis, HandK, EXPR, PartTex, InkFill, limbTex, handTex, footTex, bodyTex, headTex, hatTex, eyesTex, browsTex, mouthTex, accTex, basketTex, sweatTex} from './charparts';

type V3 = [number, number, number];
export type ActName = 'idle' | 'walk' | 'talk' | 'push' | 'point' | 'cross' | 'flex' | 'shrug' | 'slump' | 'bounce' | 'cheer' | 'tired' | 'tiredWalk'
  | 'wink' | 'lookSide' | 'think' | 'present' | 'proud' | 'eureka' | 'pull' | 'wave';
export type PersonP = {
  who: Who; p: V3; act?: ActName; expr?: Expr;
  from?: {act: ActName; expr?: Expr}; k?: number;     // cross-fade from a previous action (k: 0 = from, 1 = act)
  lf?: number;                                         // frames since `act` started (pop-in gestures)
  talk?: boolean; view?: View | 'auto'; dir?: 1 | -1; look?: number; turn?: number; pace?: number; seed?: number;
  basket?: boolean; sweat?: boolean; pointUp?: boolean;
  /** seated on a chair (front: thighs foreshortened; side: thighs forward), hip at ~0.5 m */
  sit?: boolean;
  /** background extra (culled far from camera) / sitting inside a car (checker: exempt from person-car overlap) */
  bg?: boolean; inCar?: boolean;
  /** cart held with both hands: world cart centre p, yaw ry (handle at local x=-0.3), scale sc, id = index in carts[], k = grip weight 0..1 */
  hold?: {p: V3; ry: number; sc?: number; id?: number; k?: number};
  /** FACES: gaze target - a world point (scene partner's position / prop) or 'cam' (addressing the viewer). Drives pupils, a 3/4 face
   *  turn (features slide 10-20 % HW toward it) and a head roll. Explicit `look` / `turn` still win. */
  gaze?: V3 | 'cam';
};
/** pick the action for a local frame from a list of [startFrame, act, expr]; cross-fades over `fade` frames */
export function seq(lf: number, list: [number, ActName, Expr?][], fade = 6): Pick<PersonP, 'act' | 'expr' | 'from' | 'k' | 'lf'> {
  let i = 0; while (i + 1 < list.length && list[i + 1][0] <= lf) i++;
  const [a, act, expr] = list[i], prev = i > 0 ? list[i - 1] : null;
  return {act, expr, lf: lf - a, from: prev ? {act: prev[1], expr: prev[2]} : undefined, k: prev ? cl((lf - a) / fade) : 1};
}

// ---------- math ----------
const TAU = Math.PI * 2;
const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sm = (t: number) => { t = cl(t); return t * t * (3 - 2 * t); };
const backOut = (t: number) => { t = cl(t); const c = 1.9; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
const hash = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const pos = (x: number) => Math.max(0, x);
/** 2-bone IK in the limb's "+x side" frame. Returns [upper rotation, elbow rotation]; bend +1 = elbow on the CCW side */
function ik(tx: number, ty: number, sx: number, sy: number, L1: number, L2: number, bend: 1 | -1): [number, number] {
  const dx = tx - sx, dy = ty - sy, d = cl(Math.hypot(dx, dy), Math.abs(L1 - L2) + 1e-3, L1 + L2 - 1e-3);
  const base = Math.atan2(dx, -dy);
  const A = Math.acos(cl((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1));
  const B = Math.acos(cl((L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2), -1, 1));
  return [base + bend * A, -bend * (Math.PI - B)];
}

// ---------- pose ----------
type Arm = [number, number, number];          // shoulder, elbow, wrist. front/back: + = outward/upward (mirrored per side); side: + = forward
type Leg = [number, number, number, number];  // hip, knee, ankle, lift (front-view foreshortening 0..1)
export type Pose = {
  x: number; y: number; sq: number; lean: number; tilt: number; tsy: number; sh: number;
  hd: number; hy: number; turn: number; look: number; lookY: number; brow: number; hat: number;
  aL: Arm; aR: Arm; lL: Leg; lR: Leg; stL: number; stR: number; hL: HandK; hR: HandK;
  expr: Expr; vis: Vis; blink: boolean; sweat: number; swing: number;
};
const NUM: (keyof Pose)[] = ['x', 'y', 'sq', 'lean', 'tilt', 'tsy', 'sh', 'hd', 'hy', 'turn', 'look', 'lookY', 'brow', 'hat', 'stL', 'stR', 'sweat', 'swing'];
const base = (): Pose => ({x: 0, y: 0, sq: 1, lean: 0, tilt: 0, tsy: 1, sh: 0, hd: 0, hy: 0, turn: 0, look: 0, lookY: 0, brow: 0, hat: 0,
  aL: [0.08, 0.06, 0], aR: [0.08, 0.06, 0], lL: [0.03, 0, 0, 0], lR: [0.03, 0, 0, 0], stL: 1, stR: 1, hL: 'fist', hR: 'fist', expr: 'neutral', vis: 'M', blink: false, sweat: 0, swing: 0});
function blend(a: Pose, b: Pose, k: number): Pose {
  const o = {...(k < 0.5 ? a : b)} as Pose;
  for (const n of NUM) (o as any)[n] = lerp(a[n] as number, b[n] as number, k);
  const la = <T extends number[]>(x: T, y: T) => x.map((v, i) => lerp(v, y[i], k)) as T;
  o.aL = la(a.aL, b.aL); o.aR = la(a.aR, b.aR); o.lL = la(a.lL, b.lL); o.lR = la(a.lR, b.lR);
  return o;
}

type Ctx = {f: number; t: number; lf: number; s: number; view: View; pace: number; dir: number; pointUp: boolean; scale: number};
const blinkAt = (f: number, s: number) => {
  const per = 78 + Math.floor(hash(s * 3.1) * 64), ph = (f + Math.floor(hash(s + 9) * per)) % per, cyc = Math.floor((f + Math.floor(hash(s + 9) * per)) / per);
  return ph < 3 || (hash(cyc * 1.7 + s) > 0.65 && ph >= 6 && ph < 8);
};
// hands-to-target helpers (front view, torso frame relative to hips)
const armIK = (tx: number, ty: number, bend: 1 | -1, side: View = 'front'): Arm => {
  const sx = side === 'side' ? 0.02 : SK.SX; const [a, b] = ik(tx, ty, sx, SK.SY, SK.UA, SK.FA, bend); return [a, b, 0];
};
const HIP_HAND: Arm = armIK(0.2, 0.03, 1);

function legSide(ph: number, amp: number, knee = 0.9): Leg {
  const th = amp * Math.sin(ph), sw = pos(Math.cos(ph));
  return [th, -(0.05 + knee * sw * sw), -0.45 * pos(-Math.sin(ph)) * pos(Math.cos(ph) + 0.2), 0];
}
const legFront = (ph: number, lift = 0.3): Leg => [0.035, 0, 0, lift * Math.pow(pos(Math.cos(ph)), 2)];

function idle(c: Ctx): Pose {
  const p = base(), t = c.t, s = c.s;
  const br = Math.sin((TAU * t) / 3.3 + s), ws = Math.sin((TAU * t) / 6.4 + s * 2.3);
  p.tsy = 1 + 0.014 * br; p.sh = 0.005 * br; p.hy = 0.004 * br;
  p.x = 0.01 * ws; p.tilt = -0.02 * ws; p.hd = 0.03 * Math.sin((TAU * t) / 4.7 + s * 1.7) + 0.02 * ws;
  const la = Math.sin((TAU * t) / 3.3 + s - 0.7);           // arms follow the breath with a lag
  p.aL = [0.09 + 0.02 * la, 0.08 + 0.02 * la, 0]; p.aR = [0.09 + 0.02 * la, 0.08 + 0.02 * la, 0];
  p.lL = [0.035, 0, 0, 0.035 * pos(ws)]; p.lR = [0.035, 0, 0, 0.035 * pos(-ws)];
  if (c.view === 'side') { p.lL = [0.06, -0.06, 0, 0]; p.lR = [-0.05 + 0.02 * ws, -0.04, 0, 0]; p.aL = [-0.08, 0.15, 0]; p.aR = [0.06 + 0.02 * la, 0.18, 0]; }
  const g = Math.floor((c.f + s * 40) / 70); p.look = (hash(g + s) - 0.5) * 0.8 * (hash(g * 3 + s) > 0.5 ? 1 : 0);   // occasional glances
  p.blink = blinkAt(c.f, s);
  return p;
}
function walk(c: Ctx, amp = 1, pace = c.pace): Pose {
  const p = idle(c), ph = TAU * pace * c.t + c.s * 2;
  p.look = 0;
  if (c.view === 'side') {
    p.lR = legSide(ph, 0.44 * amp); p.lL = legSide(ph + Math.PI, 0.44 * amp);
    p.aR = [-0.55 * amp * Math.sin(ph - 0.3), 0.18 + 0.45 * pos(-Math.sin(ph - 0.7)), 0];
    p.aL = [0.55 * amp * Math.sin(ph - 0.3), 0.18 + 0.45 * pos(Math.sin(ph - 0.7)), 0];
    p.lean = 0.06 * amp; p.hd = -0.035 * Math.sin(2 * ph - 0.9);
  } else {
    p.lR = legFront(ph, 0.3 * amp); p.lL = legFront(ph + Math.PI, 0.3 * amp);
    p.x = 0.018 * Math.sin(ph); p.tilt = -0.035 * Math.sin(ph);
    p.aR = [0.12 + 0.07 * Math.sin(ph - 0.3), 0.22 + 0.18 * Math.sin(ph + 0.2), 0]; p.aL = [0.12 - 0.07 * Math.sin(ph - 0.3), 0.22 - 0.18 * Math.sin(ph + 0.2), 0];
    p.hd = 0.045 * Math.sin(ph - 0.6);
  }
  p.y = 0.014 * amp * pos(Math.cos(2 * ph));           // spring at the passing position
  p.hat = 0.012 * Math.sin(2 * ph - 1.5);             // hat lags the head bob (follow-through)
  p.hy = -0.006 * Math.cos(2 * ph - 0.8);
  p.tsy = 1 + 0.018 * Math.cos(2 * ph + 0.4);
  return p;
}
const ACTS: Record<ActName, (c: Ctx) => Pose> = {
  idle,
  walk: (c) => walk(c),
  pull: (c) => { const p = walk(c); if (c.view !== 'side') { p.aR = [0.42, -0.08, 0]; p.hR = 'fist'; } else p.aL = [-0.7, 0.1, 0]; return p; },
  talk: (c) => {
    const p = idle(c), B = 16, q = c.f + c.s * 7, bi = Math.floor(q / B), bt = (q % B) / B;
    const G: [number, number][] = [[0.35, 1.3], [0.65, 1.75], [0.25, 0.8], [0.5, 1.05], [0.8, 2.0], [0.4, 1.55]];
    const g0 = G[Math.floor(hash(bi - 1 + c.s) * G.length)], g1 = G[Math.floor(hash(bi + c.s) * G.length)], e = backOut(bt * 2.4);
    p.aR = [lerp(g0[0], g1[0], e), lerp(g0[1], g1[1], e), 0.25]; p.hR = 'open';
    const h2 = Math.sin(q * 0.11); p.aL = h2 > 0.3 ? HIP_HAND : [0.2 + 0.15 * pos(Math.sin(q * 0.17)), 0.6 + 0.6 * pos(Math.sin(q * 0.17)), 0]; p.hL = h2 > 0.3 ? 'fist' : 'open';
    p.lean = 0; p.tilt += 0.02 * Math.sin(q * 0.09);
    return p;
  },
  push: (c) => {
    const p = walk(c, 0.9), hy = (1.05 / c.scale) - (SK.T + SK.S + SK.FH);   // FACES: handle height relative to the (shorter) hip
    if (c.view === 'side') { p.aR = armIK(0.36, hy, -1, 'side'); p.aL = armIK(0.34, hy + 0.01, -1, 'side'); p.lean = 0.13; }
    else if (c.view === 'front') { p.aR = armIK(0.13, 0.27, 1); p.aL = armIK(0.13, 0.27, 1); p.tilt *= 0.5; }
    else { p.aR = armIK(0.16, 0.3, 1); p.aL = armIK(0.16, 0.3, 1); }
    p.hd *= 0.6; p.hR = p.hL = 'fist'; return p;
  },
  point: (c) => {
    const p = idle(c), e = backOut(c.lf / 9), jab = 0.07 * Math.pow(pos(Math.sin(c.f * 0.26 + c.s)), 6);
    p.aR = c.pointUp ? [2.75 * e + jab, 0.05, 0] : [1.52 * e + jab, 0.04 + 0.1 * (1 - e), 0]; p.hR = 'point';
    p.aL = HIP_HAND; p.turn = 0.25 * e; p.look = 0.8 * e; p.tilt -= 0.03 * e; p.brow = 0.008;
    return p;
  },
  cross: (c) => {
    const p = idle(c), e = sm(c.lf / 8);
    p.aR = blendArm(p.aR, armIK(-0.11, 0.24, 1), e); p.aL = blendArm(p.aL, armIK(-0.08, 0.21, 1), e);
    p.hd = 0.07 + 0.02 * Math.sin(c.t * 2); p.tilt = 0.025;
    p.lR = [0.06, 0, 0, 0.07 * Math.pow(pos(Math.sin(c.f * 0.55)), 2)];   // impatient foot tap
    return p;
  },
  flex: (c) => {
    const p = idle(c), e = backOut(c.lf / 8), pumpL = Math.pow(pos(Math.sin(c.f * 0.2)), 2), pumpR = Math.pow(pos(Math.sin(c.f * 0.2 + Math.PI)), 2);
    p.aL = blendArm(p.aL, [1.4 + 0.08 * pumpL, 1.9 - 0.25 * pumpL, 0], e); p.aR = blendArm(p.aR, [1.4 + 0.08 * pumpR, 1.9 - 0.25 * pumpR, 0], e);
    p.tilt = 0.04 * (pumpL - pumpR); p.tsy = 1.03 + 0.015 * (pumpL + pumpR); p.hd = -0.05 * (pumpL - pumpR);
    p.lL = [0.12, 0, 0, 0]; p.lR = [0.12, 0, 0, 0]; p.y = 0.008 * (pumpL + pumpR);
    return p;
  },
  shrug: (c) => {
    const p = idle(c), u = (c.lf % 40) / 40, k = sm(u / 0.2) * (1 - sm((u - 0.7) / 0.25));
    p.sh = 0.045 * k; p.hy = -0.03 * k; p.hd = 0.13 * k; p.brow = 0.02 * k;
    p.aL = [0.35 + 0.3 * k, 0.4 + 1.0 * k, 0.3]; p.aR = [0.35 + 0.3 * k, 0.4 + 1.0 * k, 0.3]; p.hL = p.hR = 'open';
    return p;
  },
  slump: (c) => {
    const p = idle(c), sigh = Math.pow(pos(Math.sin((TAU * c.t) / 2.8 + c.s)), 4);
    p.tsy = 0.96 + 0.025 * sigh; p.sh = -0.025 + 0.02 * sigh; p.hy = -0.03; p.lookY = -0.025; p.hd = 0.05;
    p.aL = [0.02, 0.03, 0]; p.aR = [0.02, 0.03, 0]; p.stL = p.stR = 1.05;
    p.lL = [0.04, 0, 0, 0.05]; p.lR = [0.04, 0, 0, 0.05]; p.tilt = 0.02 * Math.sin(c.t);
    return p;
  },
  bounce: (c) => {
    const p = idle(c), P = 17, u = ((c.f + c.s * 5) % P) / P, air = u < 0.72 ? Math.sin((Math.PI * u) / 0.72) : 0, land = u >= 0.72 ? Math.sin((Math.PI * (u - 0.72)) / 0.28) : 0;
    p.y = 0.13 * air; p.sq = 1 + 0.07 * air - 0.12 * land;
    const arm = 2.35 + 0.25 * Math.sin(TAU * u - 0.8);           // arms lag the body (overlap)
    p.aL = [arm, 0.25 + 0.2 * land, 0]; p.aR = [arm, 0.25 + 0.2 * land, 0]; p.hL = p.hR = 'open';
    p.lL = [0.06, 0, 0, 0.18 * air]; p.lR = [0.06, 0, 0, 0.18 * air]; p.hat = 0.025 * land; p.brow = 0.012;
    return p;
  },
  cheer: (c) => {
    const p = idle(c), w = Math.sin(c.f * 0.4 + c.s), e = backOut(c.lf / 8);
    p.aL = blendArm(p.aL, [2.5 + 0.12 * w, 0.3, 0], e); p.aR = blendArm(p.aR, [2.5 - 0.12 * w, 0.3, 0], e); p.hL = p.hR = 'open';
    p.y = 0.02 * pos(Math.sin(c.f * 0.4)); p.hd = 0.05 * w; return p;
  },
  tired: (c) => {
    const p = idle(c), pant = Math.sin((TAU * c.t) / 1.05 + c.s);
    p.tsy = 0.98 + 0.026 * pant; p.sh = 0.012 * pant - 0.02; p.hy = -0.02 + 0.008 * pant;
    p.aR = [0.0, 0.0, 0]; p.stR = 1.16; p.aL = [0.05, 0.04, 0]; p.stL = 1.04;
    p.tilt = -0.1 + 0.01 * Math.sin(c.t * 1.7); p.hd = 0.13; p.lookY = -0.012; p.x = -0.02 + 0.008 * Math.sin((TAU * c.t) / 1.6);
    p.lL = [0.06, 0, 0, 0.06]; p.lR = [0.02, 0, 0, 0.02]; p.sweat = 1; p.swing = 0.04 * Math.sin((TAU * c.t) / 1.6 + 1);
    if (c.view === 'side') { p.lean = 0.12; p.tilt = 0; p.hd = -0.1; p.aR = [-0.04, 0, 0]; p.lL = [0.05, -0.12, 0, 0]; p.lR = [-0.05, -0.12, 0, 0]; }
    return p;
  },
  tiredWalk: (c) => {
    const pace = c.pace * 0.62, p = walk(c, 0.72, pace), ph = TAU * pace * c.t + c.s * 2;
    p.tsy = 0.98 + 0.02 * Math.cos(2 * ph); p.sweat = 1; p.stR = 1.16; p.lookY = -0.015;
    if (c.view === 'side') { p.lean = 0.17; p.hd = -0.12 - 0.03 * Math.sin(2 * ph); p.aR = [-0.12 + 0.05 * Math.sin(ph), 0.02, 0]; p.aL = [0.3 * Math.sin(ph - 0.3), 0.15, 0]; }
    else { p.tilt = -0.09 + 0.03 * Math.sin(ph); p.hd = 0.12; p.aR = [0.0, 0.0, 0]; }
    p.swing = 0.12 * Math.sin(ph - 0.8);                 // basket swings behind the step
    p.y *= 0.4; return p;
  },
  wink: (c) => {
    const p = idle(c), e = backOut(c.lf / 7);
    p.aR = blendArm(p.aR, [0.8, 1.55, 0], e); p.hR = e > 0.4 ? 'thumb' : 'fist'; p.aL = HIP_HAND;
    p.hd = 0.11 * sm(c.lf / 6) + 0.02 * Math.sin(c.t * 2); p.turn = 0.12; p.look = 0.25; p.tilt = 0.03;
    p.y = 0.03 * Math.sin(Math.PI * cl(c.lf / 7)) * (c.lf < 7 ? 1 : 0);
    return p;
  },
  lookSide: (c) => { const p = idle(c), d = c.dir; p.turn = 0.4 * d; p.look = 0.9 * d; p.hd = -0.05 * d + 0.02 * Math.sin(c.t * 1.3); return p; },
  think: (c) => {
    const p = idle(c), e = sm(c.lf / 8);
    p.aR = blendArm(p.aR, armIK(0.04, SK.NECK + SK.HC - SK.RY * 0.92, 1), e); p.aL = blendArm(p.aL, armIK(-0.13, 0.17, 1), e);
    p.hd = 0.09 + 0.025 * Math.sin(c.f * 0.15); p.look = 0.7; p.lookY = 0.012; p.turn = 0.12;
    return p;
  },
  present: (c) => {
    const p = idle(c), e = backOut(c.lf / 9), w = Math.sin(c.f * 0.18 + c.s);
    p.aL = blendArm(p.aL, [1.05 + 0.08 * w, 0.5, 0.2], e); p.aR = blendArm(p.aR, [1.05 - 0.08 * w, 0.5, 0.2], e); p.hL = p.hR = 'open';
    p.tsy = 1.02; p.hd = 0.06 * w; p.y = 0.04 * Math.sin(Math.PI * cl(c.lf / 9)) * (c.lf < 9 ? 1 : 0);
    return p;
  },
  proud: (c) => {
    const p = idle(c), b = pos(Math.sin((TAU * c.t) / 1.3 + c.s));
    p.aL = HIP_HAND; p.aR = HIP_HAND; p.tsy = 1.03 + 0.01 * b; p.y = 0.012 * b; p.hd = 0.06; p.lL = [0.09, 0, 0, 0]; p.lR = [0.09, 0, 0, 0];
    return p;
  },
  eureka: (c) => {
    const p = idle(c), e = backOut(c.lf / 7);
    p.aR = blendArm(p.aR, [2.95, 0.05, 0], e); p.hR = 'point'; p.aL = HIP_HAND;
    p.y = 0.09 * Math.sin(Math.PI * cl(c.lf / 9)) * (c.lf < 9 ? 1 : 0); p.sq = 1 + 0.06 * Math.sin(Math.PI * cl(c.lf / 9));
    p.lookY = 0.015; p.look = 0.4; p.brow = 0.015; p.hat = 0.03 * Math.sin(Math.PI * cl((c.lf - 4) / 8));
    return p;
  },
  wave: (c) => { const p = idle(c), e = backOut(c.lf / 8); p.aR = blendArm(p.aR, [2.3, 0.35 + 0.4 * Math.sin(c.f * 0.55), 0], e); p.hR = 'open'; p.hd = 0.05; return p; },
};
function blendArm(a: Arm, b: Arm, k: number): Arm { return [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)]; }


/** both hands on the cart handle bar (world), solved per view by 2-bone IK; weight c.hold.k blends from the action's own arms */
function applyGrip(p: Pose, c: PersonP, view: View, dir: number, cam: THREE.Vector3, S: number) {
  const yaw = Math.atan2(cam.x - c.p[0], cam.z - c.p[2]), h = c.hold!, sc = (h.sc ?? 1) * CART_K, k = h.k ?? 1; if (k <= 0) return;
  const side = view === 'side', sq = Math.sqrt(p.sq), sx = dir * S / sq, sy = S * p.sq;
  const drop = (l: Leg) => SK.T * (1 - l[3]) * Math.cos(l[0]) + SK.S * Math.cos(l[0] + l[1]) + SK.FH;
  const hipY = Math.max(drop(p.lL), drop(p.lR)) + p.y, tr = -p.lean + p.tilt;
  const right = [Math.cos(yaw), -Math.sin(yaw)], r = h.ry;
  const hx = h.p[0] - 0.3 * sc * Math.cos(r), hz = h.p[2] + 0.3 * sc * Math.sin(r), bz = [Math.sin(r), Math.cos(r)];
  const local = (t: number): [number, number] => {
    let wx = hx + bz[0] * t * sc, wz = hz + bz[1] * t * sc, wy = 1.0 * sc;
    // billboard parallax: slide the handle point along the camera ray onto the character's (vertical) plane -> hand and bar coincide on screen
    const nx = Math.sin(yaw), nz = Math.cos(yaw), den = (wx - cam.x) * nx + (wz - cam.z) * nz;
    if (Math.abs(den) > 1e-4) { const k2 = Math.min(3, Math.max(0.3, ((c.p[0] - cam.x) * nx + (c.p[2] - cam.z) * nz) / den)); wx = cam.x + (wx - cam.x) * k2; wz = cam.z + (wz - cam.z) * k2; wy = cam.y + (wy - cam.y) * k2; }
    wx -= c.p[0]; wz -= c.p[2];
    const x = (wx * right[0] + wz * right[1]) / sx - p.x, y = (wy + 0.03) / sy - hipY;
    return [x * Math.cos(-tr) - y * Math.sin(-tr), x * Math.sin(-tr) + y * Math.cos(-tr)];
  };
  let a = local(-0.12), b = local(0.12);
  if (a[0] > b[0]) [a, b] = [b, a];                       // a = left-most (screen), b = right-most
  if (side) { a = b = local(0); }
  const solve = (t: [number, number], s: number, shx: number, st: number): Arm => {
    const [u, e] = ik(s * t[0], t[1], s * shx, SK.SY * p.tsy + p.sh, SK.UA * st, SK.FA * st, side ? -1 : 1); return [u, e, 0];
  };
  const hL = solve(a, side ? 1 : -1, side ? -0.025 : -SK.SX, p.stL), hR = solve(b, 1, side ? 0.02 : SK.SX, p.stR);
  p.aL = blendArm(p.aL, hL, k); p.aR = blendArm(p.aR, hR, k); p.hL = p.hR = 'fist';
}

/** § K40 v1.1 CARRY: a carried basket never goes into the floor. If the hanging hand would put the basket bottom (hand - 0.34,
 *  same point as camera.charPts basket) below 2 cm, the carrying arm bends (2-bone IK) to lift the hand just enough. */
function applyCarry(p: Pose, c: PersonP, view: View, S: number) {
  const side = view === 'side', sy = S * p.sq, tr = -p.lean + p.tilt;
  const drop = (l: Leg) => SK.T * (1 - l[3]) * Math.cos(l[0]) + SK.S * Math.cos(l[0] + l[1]) + SK.FH;
  const hipY = Math.max(drop(p.lL), drop(p.lR)) + p.y;
  const rot = (x: number, y: number, a: number): [number, number] => [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)];
  const shx = side ? 0.02 : SK.SX, shY = SK.SY * p.tsy + p.sh, a = p.aR, st = p.stR;
  // FK of the right hand (hip-relative, same as camera.charPts)
  const sh = rot(shx, shY, tr); let ang = tr + a[0];
  const el = rot(0, -SK.UA * st, ang); ang += a[1];
  const wr = rot(0, -SK.FA * st, ang); ang += a[2];
  const hd = rot(0, -0.035, ang);
  const hx = sh[0] + el[0] + wr[0] + hd[0], hy = hipY + sh[1] + el[1] + wr[1] + hd[1];
  const need = 0.34 + (0.02 - c.p[1]) / sy;
  if (hy >= need) return;
  // target wrist point in the torso frame, relative to the hips
  const ty = need + 0.035 - hipY, t = rot(hx, ty, -tr);
  const [u, e] = ik(t[0], t[1], shx, shY, SK.UA * st, SK.FA * st, side ? -1 : 1);
  p.aR = [u, e, 0];
}

function viseme(f: number, s: number): Vis {
  const k = Math.floor((f + s * 5) / 3), h = hash(k * 7.13 + s);
  if (Math.floor((f + s * 11) / 3) % 6 === 5) return 'M';
  return h < 0.12 ? 'M' : h < 0.55 ? 'A' : h < 0.8 ? 'E' : 'O';
}
export function computePose(c: PersonP, f: number, view: View, dir: number, cam?: THREE.Vector3): Pose {
  const L = LOOKS[c.who], s = c.seed ?? (c.who.length * 1.37 + c.p[0] * 3.1 + c.p[2] * 1.7);
  const ctx: Ctx = {f, t: f / 30, lf: c.lf ?? f, s, view, pace: c.pace ?? 1.45, dir, pointUp: !!c.pointUp, scale: L.scale ?? 1};
  let p = ACTS[c.act ?? 'idle'](ctx); p.expr = c.expr ?? 'neutral';
  if (c.from && (c.k ?? 1) < 1) {
    const q = ACTS[c.from.act]({...ctx, lf: 999}); q.expr = c.from.expr ?? p.expr;
    p = blend(q, p, sm(c.k ?? 1));
  }
  if (c.talk) { p.vis = viseme(f, s); p.hd += 0.03 * Math.sin(f * 0.37 + s); p.hy += 0.005 * Math.abs(Math.sin(f * 0.5 + s)); p.brow += 0.012 * Math.pow(pos(Math.sin(f * 0.21 + s)), 3); }
  if (c.hold && cam) applyGrip(p, c, view, dir, cam, L.scale ?? 1);
  if (c.basket && !c.hold) applyCarry(p, c, view, L.scale ?? 1);
  if (c.sit) { if (view === 'side') { p.lL = [-1.45, 1.4, 0, 0]; p.lR = [-1.4, 1.35, 0, 0]; } else { p.lL = [0.16, 0, 0, 0.82]; p.lR = [0.16, 0, 0, 0.82]; }
    // FACES: hips stay on the chair seat (0.5 m) with the short legs dangling, independent of leg length
    const dr = (l: Leg) => SK.T * (1 - l[3]) * Math.cos(l[0]) + SK.S * Math.cos(l[0] + l[1]) + SK.FH; p.y += SEAT_HIP - Math.max(dr(p.lL), dr(p.lR)); }
  // FACES: gaze -> pupils + 3/4 turn + head roll (RC: 7/10 faces look off-lens toward the partner/object, heads tilt 5-15 deg)
  if (view !== 'side') {
    let g: number | null = null;
    if (c.gaze === 'cam') g = 0;
    else if (c.gaze && cam) { const yaw = Math.atan2(cam.x - c.p[0], cam.z - c.p[2]), dx = (c.gaze[0] - c.p[0]) * Math.cos(yaw) - (c.gaze[2] - c.p[2]) * Math.sin(yaw);
      g = cl(dx / 0.9, -1, 1) * dir * (view === 'back' ? -1 : 1); }
    const a = c.from && (c.k ?? 1) < 1 ? sm(c.k ?? 1) : 1;
    if (g !== null) { p.look = lerp(p.look, g, a); p.turn = lerp(p.turn, 0.55 * g, a); p.hd += -0.13 * g + (c.gaze === 'cam' ? 0.05 * (hash(s) - 0.5) : 0); }
    else { const d0 = hash(s * 1.9) > 0.5 ? 1 : -1; p.turn += 0.22 * d0; p.look += 0.35 * d0; p.hd += -0.05 * d0; }   // never dead-front symmetric
  }
  if (c.look !== undefined) p.look = c.look;
  if (c.turn !== undefined) p.turn = c.turn;
  if (c.sweat) p.sweat = 1;
  return p;
}

const SEAT_HIP = 0.5;   // chair seat (§ K21: top at 0.47) + cushion of the body sack

// ---------- rendering ----------
const NOINK = 3;
const unit = new THREE.PlaneGeometry(1, 1);
const blobGeo = new THREE.CircleGeometry(1, 28);
const blobMat = new THREE.MeshBasicMaterial({color: '#000', transparent: true, opacity: 0.26, depthWrite: false});
const mats = new Map<string, THREE.MeshBasicMaterial>();
const TINT = new THREE.Color('#ffffff');
const FAR = 0.74;
/** FACES: heads + face layers take only FACE_LIT of the scene tint (RC faces stay white in every light) */
const FACE_LIT = 0.2, WHITE = new THREE.Color('#ffffff');
const isFace = (k: string) => /^(head|eyes|brows|mouth|acc)/.test(k);
const tintOf = (m: THREE.MeshBasicMaterial, k: string) => { const far = k.endsWith('#far'); if (isFace(k)) m.color.copy(WHITE).lerp(TINT, FACE_LIT).multiplyScalar(far ? 0.93 : 1); else m.color.copy(TINT).multiplyScalar(far ? FAR : 1); };
/** global light tint of all characters (mood: warm store -> blue night) */
export function setCharTint(c: THREE.Color) { TINT.copy(c); mats.forEach((m, k) => tintOf(m, k)); }
function mat(p: PartTex, far = false) {
  const k = p.key + (far ? '#far' : ''); let m = mats.get(k);
  if (!m) { m = new THREE.MeshBasicMaterial({map: p.tex, alphaTest: 0.5, alphaToCoverage: true, side: THREE.DoubleSide, toneMapped: !isFace(k)}); tintOf(m, k); mats.set(k, m); }   // FACES: toneMapped off -> no tone-map grey on white faces
  return m;
}
const Part: React.FC<{p: PartTex; x?: number; y?: number; z?: number; sx?: number; sy?: number; far?: boolean}> = ({p, x = 0, y = 0, z = 0, sx = 1, sy = 1, far}) =>
  <mesh geometry={unit} material={mat(p, far)} position={[(p.w / 2 - p.ax) * sx + x, (p.ay - p.h / 2) * sy + y, z]} scale={[p.w * sx, p.h * sy, 1]} layers={NOINK} />;
const IF: React.FC<{t: InkFill; sy?: number; far?: boolean; z?: number}> = ({t, sy = 1, far, z = 0}) => <><Part p={t.ink} sy={sy} far={far} z={z} /><Part p={t.fill} sy={sy} far={far} z={z + 0.0015} /></>;

const ZT: Record<View, {lL: number; lR: number; body: number; aL: number; aR: number; head: number}> = {
  front: {lL: 0, lR: 0.0004, body: 0.012, aL: 0.02, aR: 0.026, head: 0.036},
  side: {lL: -0.009, lR: 0.004, body: 0.012, aL: -0.004, aR: 0.026, head: 0.036},
  back: {lL: 0, lR: 0.0004, body: 0.012, aL: 0.003, aR: 0.006, head: 0.036},
};

export const Character: React.FC<{c: PersonP; f: number; cam: THREE.Vector3; vel?: THREE.Vector3 | null}> = ({c, f, cam, vel}) => {
  const L = LOOKS[c.who], S = L.scale ?? 1, hk = L.headK ?? 1, big = !!L.bigArms;
  const yaw = Math.atan2(cam.x - c.p[0], cam.z - c.p[2]);
  // ---- view from motion relative to the camera: across = side view (facing the way it moves), toward = front, away = back
  let view: View = c.view && c.view !== 'auto' ? c.view : 'front', dir = c.dir ?? 1;
  const sp = vel ? Math.hypot(vel.x, vel.z) : 0;
  if (vel && sp > 0.0015) {
    const vx = (vel.x * Math.cos(yaw) - vel.z * Math.sin(yaw)) / sp, vz = (vel.x * Math.sin(yaw) + vel.z * Math.cos(yaw)) / sp;
    if (!c.view || c.view === 'auto') view = Math.abs(vx) > 0.6 ? 'side' : vz >= 0 ? 'front' : 'back';
    if (c.dir === undefined) dir = vx >= 0 ? 1 : -1;
  }
  if (view !== 'side' && c.dir === undefined) dir = 1;
  const p = computePose(c, f, view, dir, cam);
  const side = view === 'side', back = view === 'back', sg = side ? 1 : -1, Z = ZT[view];
  // ---- textures (cached)
  const thigh = limbTex('leg', SK.T), shin = limbTex('shin', SK.S),   /* SHAPE: tapered lower segments */ foot = footTex(side ? 'side' : 'front', L.shoe ?? '#2a1d1a', L.outfit === 'dress');
  const ua = limbTex(big ? 'bigU' : 'arm', SK.UA, FACE), fa = limbTex(big ? 'bigF' : 'fore', SK.FA, FACE);
  const ex = EXPR[p.expr], eyeK = p.blink && ex.e !== 'closed' && ex.e !== 'happy' ? (ex.e === 'wink' ? 'wink' : 'blink') : ex.e;
  // ---- ground solve: the lower foot stays on the floor
  const drop = (l: Leg) => SK.T * (1 - l[3]) * Math.cos(l[0]) + SK.S * Math.cos(l[0] + l[1]) + SK.FH;
  const hipY = Math.max(drop(p.lL), drop(p.lR)) + p.y;
  const torsoRot = -p.lean + p.tilt;
  const leg = (l: Leg, s: number, x: number, z: number, far: boolean) => (
    <group position={[x, 0, z]} rotation={[0, 0, s * l[0]]}>
      <IF t={thigh} sy={1 - l[3]} far={far} />
      <group position={[0, -SK.T * (1 - l[3]), 0]} rotation={[0, 0, s * l[1]]}>
        <IF t={shin} far={far} />
        <group position={[0, -SK.S, 0]} rotation={[0, 0, -s * (l[0] + l[1]) + s * l[2]]}><IF t={foot} far={far} z={0.0002} /></group>
      </group>
    </group>);
  const arm = (a: Arm, s: number, x: number, z: number, far: boolean, st: number, hand: HandK, basket: boolean) => {
    const ht = handTex(hand, big, FACE), comp = -(torsoRot + s * (a[0] + a[1] + a[2]));
    return (
      <group position={[x, SK.SY * p.tsy + p.sh, z]} rotation={[0, 0, s * a[0]]}>
        <IF t={ua} sy={st} far={far} />
        <group position={[0, -SK.UA * st, 0]} rotation={[0, 0, s * a[1]]}>
          <IF t={fa} sy={st} far={far} />
          <group position={[0, -SK.FA * st, 0]} rotation={[0, 0, s * a[2]]}>
            <IF t={ht} far={far} z={0.0004} />
            {basket && <group rotation={[0, 0, comp + p.swing]}><Part p={basketTex()} z={-0.0012} far={far} /></group>}
          </group>
        </group>
      </group>);
  };
  const shx = side ? [-0.025, 0.02] : [-SK.SX, SK.SX], hipx = side ? [-0.012, 0.012] : [-SK.HX, SK.HX];
  const turn = side ? 1.15 : p.turn, rx = SK.RX * hk, ry = SK.RY * hk;
  const hat = hatTex(c.who, view);
  const drip = (f * 0.004) % 0.09;
  return (
    <group position={c.p} rotation={[0, yaw, 0]}>
      <mesh geometry={blobGeo} material={blobMat} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.006, 0]} scale={[0.27 * S, 0.15 * S, 1]} />
      <group scale={[dir * S / Math.sqrt(p.sq), S * p.sq, S]}>
        <group position={[0, hipY, 0]}>
          {leg(p.lL, sg, hipx[0], Z.lL, side)}
          {leg(p.lR, 1, hipx[1], Z.lR, false)}
          <group position={[p.x, 0, 0]} rotation={[0, 0, torsoRot]}>
            <Part p={bodyTex(c.who, view)} z={Z.body} sy={p.tsy} />
            {arm(p.aL, sg, shx[0], Z.aL, side, p.stL, p.hL, false)}
            {arm(p.aR, 1, shx[1], Z.aR, false, p.stR, p.hR, !!c.basket)}
            <group position={[0, SK.NECK * p.tsy + p.sh * 0.6 + p.hy, Z.head]} rotation={[0, 0, p.hd]}>
              <group position={[0, SK.HC * hk, 0]}>
                <Part p={headTex(c.who, view)} />
                {/* FACES: 3/4 turn - features slide up to ~0.16 m*turn toward the look side and compress; eyes sit low and close under the brows */}
                {!back && <group position={[(side ? 0.12 : 0.16) * turn * hk, p.lookY * hk, 0.002]} scale={[hk * (1 - 0.22 * Math.min(1, Math.abs(turn))), hk, 1]}>
                  <Part p={eyesTex(eyeK, p.look * 2.2)} x={p.look * 0.024} y={-0.004} z={0.001} />
                  <Part p={browsTex(ex.b)} x={p.look * 0.014} y={0.066 + p.brow} z={0.0015} />
                  <Part p={mouthTex(ex.m, p.vis)} x={p.look * 0.016 + (side ? 0.012 : 0)} y={-0.112} z={0.001} />
                  <Part p={accTex(c.who)} z={0.002} />
                </group>}
                {hat && <Part p={hat} y={p.hat} x={side ? 0.01 : 0} z={0.006} />}
                {p.sweat > 0.5 && !back && <Part p={sweatTex()} x={rx * 0.92} y={ry * 0.45 - drip} z={0.008} />}
              </group>
            </group>
          </group>
        </group>
      </group>
    </group>
  );
};
```

## K13 — ricks-clips-studio/code/src/engine/chars_full/charparts.ts

```text
// Cut-out character parts (Ricks-Clips / flat-cartoon look): every body part is painted ONCE into its own Canvas2D
// texture (cached by key) and mounted on an alpha-tested plane by § K12. Units are metres; canvas drawings use a
// y-DOWN frame whose origin is the part's pivot (anchor).
import * as THREE from 'three';
export const INK = '#2b2920';   // LINE-AGENT: source is olive-brown because the day grade/colour pass pulls dark G down ~15: renders ~#2d2122 like RC (ring median); old #241726 rendered #24092d magenta-black

// ---------- skeleton (metres, adult, before Look.scale) ----------
export const SK = {
  T: 0.18, S: 0.18, FH: 0.035,          // FACES: thigh, shin, ankle height - legs ~0.8 head heights (RC 0.6-0.9; was 0.30/0.29 = 1.3-1.6)
  HX: 0.06,                             // hip half spacing (front view; narrower body)
  NECK: 0.49, HC: 0.205,                // neck pivot above hips, head centre above neck
  SX: 0.135, SY: 0.375,                 // shoulder (front view) relative to hips (arms hug the narrower body)
  UA: 0.215, FA: 0.2,                   // upper arm, forearm (hands hang at the hip line, not the knees)
  RX: 0.258, RY: 0.252,                 // FACES: head radii - white ball, h:w ~0.96 after SHAPES (RC 0.9-1.05)
  TOP: 0.56, BOT: 0.075,                // body top above hips / bottom below hips
};
/** FACES: leg length removed vs the old rig (m) - in-car seats and props that sat on the old hip height move up/down by this */
export const LEG_DROP = 0.23;
/** § K40 v1.1: props sized to the short-legged cast. Shopping cart scale (handle 1.0 m -> 0.65 m, just above the hips; heads stay above the basket) */
export const CART_K = 0.65;
/** FACES: every head is an unlit near-white ball (RC #fcf7f4, luma 0.97-1.0); Look.skin is kept for big bare arms only */
export const FACE = '#fdf9f6';
const OUT = 0.0135;                     // main outline width (m) ~2.8% of head width (reference 2.5-3.2%)
const INK_DX = 0.005, INK_DY = 0.007;   // SHAPE: brush weight - ink is heavier on the lower/back edge (offset ink under the fill)
const LIMB = '#3a2a2c';                 // stick limbs (reference: dark sticks + ball hands)
const LIMB_INK = 0.0105;                // limb/hand/foot outline (was 9 mm)

export type Who = 'goldman' | 'woman' | 'man' | 'grandma' | 'youngman' | 'youngwoman' | 'shopper' | 'shopper2' | 'kid' | 'magee' | 'preacher' | 'rancher' | 'cop'
  | 'nurse' | 'teacher' | 'banker' | 'oldman' | 'paperboy' | 'mechanic' | 'baker' | 'mary';
export type View = 'front' | 'side' | 'back';
type HairStyle = 'part' | 'bob' | 'bun' | 'slick' | 'kid' | 'wave';
type HatKind = 'fedora' | 'cloche' | 'cap' | 'boater';
type Outfit = 'suit' | 'vest' | 'overalls' | 'dress' | 'kid';
export type Look = {
  skin: string; hair: string; hairStyle: HairStyle; hat?: HatKind; hatCol?: string; hatBand?: string;
  outfit: Outfit; main: string; second: string; accent: string; pants?: string; apron?: boolean; dots?: string; lace?: boolean;
  glasses?: boolean; mustache?: boolean; bigArms?: boolean; scale?: number; headK?: number; wide?: number; shoe?: string;
};
// 1930s Oklahoma cast, palette kept to the set's oranges / teals / creams
export const LOOKS: Record<Who, Look> = {
  goldman: {skin: '#f7e4d2', hair: '#3a2a22', hairStyle: 'part', hat: 'fedora', hatCol: '#6b5240', hatBand: '#2a1f1a', outfit: 'suit', main: '#3d4a66', second: '#f4ead6', accent: '#d0532f', pants: '#2c3449', apron: true, glasses: true, shoe: '#2a1d1a'},
  woman: {skin: '#f8e6d6', hair: '#7a3b22', hairStyle: 'bob', hat: 'cloche', hatCol: '#2f6f73', hatBand: '#f2e3c0', outfit: 'dress', main: '#d0532f', second: '#f4ead6', accent: '#7a2f1c', dots: '#f2e3c0', shoe: '#4a2418'},
  man: {skin: '#f2d6bd', hair: '#2a1f1a', hairStyle: 'part', hat: 'cap', hatCol: '#5a5866', outfit: 'overalls', main: '#ece0c6', second: '#4f7fa0', accent: '#f2b234', bigArms: true, mustache: true, wide: 1.18, shoe: '#3a2620'},
  grandma: {skin: '#f8e9dc', hair: '#dedbe4', hairStyle: 'bun', outfit: 'dress', main: '#8f6aa8', second: '#f7f0e2', accent: '#f2b234', lace: true, glasses: true, scale: 0.95, shoe: '#2a1d1a'},
  youngman: {skin: '#f0d2b6', hair: '#2a1f1a', hairStyle: 'slick', hat: 'boater', hatCol: '#e8c878', hatBand: '#d0532f', outfit: 'vest', main: '#f2b234', second: '#f4ead6', accent: '#2f6f73', pants: '#384a6b', shoe: '#3a2620'},
  youngwoman: {skin: '#fbeadb', hair: '#e0a040', hairStyle: 'wave', outfit: 'dress', main: '#3f9a8c', second: '#f4ead6', accent: '#2f6f73', dots: '#bfe3d8', scale: 0.97, shoe: '#7a3b22'},
  shopper: {skin: '#f7e4d2', hair: '#4a2a1e', hairStyle: 'bob', hat: 'cloche', hatCol: '#d0532f', hatBand: '#f2b234', outfit: 'dress', main: '#5b7fb5', second: '#f4ead6', accent: '#2c3449', dots: '#e9dcc0', shoe: '#2a1d1a'},
  shopper2: {skin: '#dcae8c', hair: '#1e1612', hairStyle: 'part', hat: 'fedora', hatCol: '#4a4a58', hatBand: '#d0532f', outfit: 'suit', main: '#a8443a', second: '#f4ead6', accent: '#2f6f73', pants: '#3a3a48', mustache: true, shoe: '#2a1d1a'},
  kid: {skin: '#f8e6d6', hair: '#7a4a2a', hairStyle: 'kid', hat: 'cap', hatCol: '#2f6f73', outfit: 'kid', main: '#f2b234', second: '#4a6a9a', accent: '#7a3b22', scale: 0.64, headK: 1.12, shoe: '#3a2620'},
  magee: {skin: '#f4dcc6', hair: '#b8b4b0', hairStyle: 'part', hat: 'fedora', hatCol: '#8a6a48', hatBand: '#3a2a1e', outfit: 'suit', main: '#6b5440', second: '#f4ead6', accent: '#b2391f', pants: '#4a3a2c', glasses: true, mustache: true, shoe: '#2a1d1a'},
  preacher: {skin: '#f2d4b8', hair: '#2a2024', hairStyle: 'part', hat: 'fedora', hatCol: '#26242c', hatBand: '#4a4650', outfit: 'suit', main: '#2b2a33', second: '#f8f4ea', accent: '#f8f4ea', pants: '#24232a', shoe: '#1a1618'},
  rancher: {skin: '#e2b48e', hair: '#6a4a2a', hairStyle: 'part', hat: 'fedora', hatCol: '#c89a5a', hatBand: '#6a3a1e', outfit: 'vest', main: '#8a5a32', second: '#e8d8b8', accent: '#b2391f', pants: '#4a5a7a', mustache: true, wide: 1.1, shoe: '#5a3a22'},
  cop: {skin: '#f0d0b2', hair: '#2a1f1a', hairStyle: 'part', hat: 'cap', hatCol: '#26324e', outfit: 'suit', main: '#2e3c62', second: '#e8eaf0', accent: '#d8b040', pants: '#26324e', mustache: true, shoe: '#16161c'},
  nurse: {skin: '#f8e6d6', hair: '#6a3a22', hairStyle: 'bob', hat: 'cloche', hatCol: '#fbf7ee', hatBand: '#3f9a8c', outfit: 'dress', main: '#f6f1e6', second: '#f4ead6', accent: '#3f9a8c', shoe: '#e8e0d0'},
  teacher: {skin: '#f7e4d2', hair: '#5a3a28', hairStyle: 'bun', outfit: 'dress', main: '#f2b234', second: '#f4ead6', accent: '#7a3b22', glasses: true, shoe: '#3a2620'},
  banker: {skin: '#f2d6bd', hair: '#2a2024', hairStyle: 'part', hat: 'fedora', hatCol: '#26242c', hatBand: '#4a4650', outfit: 'suit', main: '#6e7280', second: '#f4ead6', accent: '#c8432a', pants: '#4a4e5a', mustache: true, shoe: '#1a1618'},
  oldman: {skin: '#f4dcc6', hair: '#eceae6', hairStyle: 'part', hat: 'cap', hatCol: '#6b5240', outfit: 'vest', main: '#7a5a3a', second: '#efe4cc', accent: '#2f6f73', pants: '#4a4038', glasses: true, scale: 0.95, shoe: '#2a1d1a'},
  paperboy: {skin: '#f8e6d6', hair: '#5a3a22', hairStyle: 'kid', hat: 'cap', hatCol: '#c8432a', outfit: 'kid', main: '#f4ead6', second: '#6e7280', accent: '#7a3b22', scale: 0.64, headK: 1.12, shoe: '#3a2620'},
  mechanic: {skin: '#eac8a8', hair: '#2a1f1a', hairStyle: 'part', hat: 'cap', hatCol: '#2a5f9a', outfit: 'overalls', main: '#ece0c6', second: '#2a5f9a', accent: '#f2b234', bigArms: true, wide: 1.1, shoe: '#3a2620'},
  baker: {skin: '#fbeadb', hair: '#8a4a2a', hairStyle: 'wave', outfit: 'dress', main: '#e88aa0', second: '#f4ead6', accent: '#b2391f', dots: '#fbe3ea', apron: true, shoe: '#4a2418'},
  mary: {skin: '#f8e6d6', hair: '#5a2e1e', hairStyle: 'bun', hat: 'boater', hatCol: '#3a2a3a', hatBand: '#d8a040', outfit: 'dress', main: '#a8382e', second: '#f4ead6', accent: '#3a2a3a', shoe: '#2a1d1a'},
};

// ---------- SHAPE language per character (see review_shape/SHAPE_GUIDE.md) ----------
/** head: w/h = width/height factor, jaw = widening toward the chin (+) or egg-narrowing (-), sq = superellipse exponent (2 = ellipse,
 *  >2 = squarer jaw), sk = shear (head leans, asymmetry). body: lean = top shift (front view), belly = front bulge (side view).
 *  hat: tilt (rad, front view; + = clockwise on screen). */
type Shape = {w: number; h: number; jaw: number; sq: number; sk: number; lean: number; tilt: number};
export const SHAPES: Record<Who, Shape> = {   // FACES: all heads are balls now (h:w 0.95-1.0, sq 2.0-2.45, widest at the cheeks)
  goldman:    {w: 1.03, h: 0.97, jaw: 0.1, sq: 2.2, sk: 0.03, lean: 0.018, tilt: 0.1},       // dumpling, proud
  woman:      {w: 1.0, h: 0.98, jaw: -0.04, sq: 2.05, sk: -0.03, lean: -0.014, tilt: 0.18},  // round egg, pert cloche
  man:        {w: 1.05, h: 0.97, jaw: 0.12, sq: 2.45, sk: 0.02, lean: 0.0, tilt: -0.13},     // squarish ball, strong
  grandma:    {w: 1.02, h: 0.96, jaw: 0.14, sq: 2.05, sk: -0.02, lean: 0.022, tilt: 0.0},    // soft pear
  youngman:   {w: 1.0, h: 1.0, jaw: -0.03, sq: 2.2, sk: 0.04, lean: -0.022, tilt: -0.2},     // ball, rakish boater
  youngwoman: {w: 1.0, h: 0.99, jaw: -0.06, sq: 2.0, sk: -0.03, lean: 0.018, tilt: 0.0},     // round egg
  shopper:    {w: 1.02, h: 0.98, jaw: 0.03, sq: 2.1, sk: 0.025, lean: 0.014, tilt: -0.16},   // round
  shopper2:   {w: 1.03, h: 0.98, jaw: 0.08, sq: 2.35, sk: -0.03, lean: -0.018, tilt: 0.14},  // squarish
  kid:        {w: 1.02, h: 0.97, jaw: 0.04, sq: 2.0, sk: 0.03, lean: 0.0, tilt: -0.22},      // round, cap askew
  magee:      {w: 0.99, h: 1.0, jaw: -0.03, sq: 2.2, sk: -0.04, lean: 0.022, tilt: -0.08},   // ball, inventor
  preacher:   {w: 0.98, h: 1.0, jaw: -0.05, sq: 2.3, sk: 0.02, lean: -0.011, tilt: 0.0},     // narrowest ball, stiff
  rancher:    {w: 1.05, h: 0.97, jaw: 0.14, sq: 2.45, sk: 0.03, lean: 0.018, tilt: 0.16},    // wide square jaw
  cop:        {w: 1.03, h: 0.98, jaw: 0.1, sq: 2.35, sk: 0.0, lean: 0.0, tilt: 0.0},         // square jaw, upright
  nurse:      {w: 1.0, h: 0.98, jaw: -0.05, sq: 2.05, sk: 0.02, lean: 0.0, tilt: 0.1},
  teacher:    {w: 1.02, h: 0.97, jaw: 0.06, sq: 2.05, sk: -0.02, lean: 0.012, tilt: 0.0},
  banker:     {w: 1.03, h: 0.98, jaw: 0.08, sq: 2.35, sk: 0.02, lean: -0.02, tilt: 0.05},
  oldman:     {w: 1.01, h: 0.97, jaw: 0.1, sq: 2.05, sk: -0.03, lean: 0.024, tilt: -0.08},
  paperboy:   {w: 1.02, h: 0.97, jaw: 0.04, sq: 2.0, sk: -0.03, lean: 0.0, tilt: 0.2},
  mechanic:   {w: 1.05, h: 0.97, jaw: 0.14, sq: 2.45, sk: -0.02, lean: 0.0, tilt: 0.12},
  baker:      {w: 1.02, h: 0.98, jaw: 0.02, sq: 2.05, sk: 0.03, lean: 0.01, tilt: 0.0},
  mary:       {w: 1.0, h: 0.99, jaw: -0.05, sq: 2.05, sk: -0.02, lean: -0.018, tilt: -0.12},
};
type Pt = [number, number];
/** filled brush stroke along a quadratic curve p0-c-p1 with width w0 -> wm (middle) -> w1 (pointed or blunt ends) */
function brush(g: G, p0: Pt, c: Pt, p1: Pt, w0: number, wm: number, w1: number, col = INK) {
  const N = 18, L: Pt[] = [], R: Pt[] = [];
  for (let i = 0; i <= N; i++) {
    const t = i / N, a = (1 - t) * (1 - t), b = 2 * t * (1 - t), d = t * t;
    const x = a * p0[0] + b * c[0] + d * p1[0], y = a * p0[1] + b * c[1] + d * p1[1];
    const tx = 2 * (1 - t) * (c[0] - p0[0]) + 2 * t * (p1[0] - c[0]), ty = 2 * (1 - t) * (c[1] - p0[1]) + 2 * t * (p1[1] - c[1]), n = Math.hypot(tx, ty) || 1;
    const tp = t < 0.42 ? t / 0.42 * 0.5 : 0.5 + (t - 0.42) / 0.58 * 0.5;   // LINEWEIGHT: peak at 42 % (heavier start), long taper to the tip
    const w = (tp < 0.5 ? w0 + (wm - w0) * Math.sin(Math.PI * tp) : w1 + (wm - w1) * Math.sin(Math.PI * tp)) / 2;
    L.push([x - (ty / n) * w, y + (tx / n) * w]); R.push([x + (ty / n) * w, y - (tx / n) * w]);
  }
  g.beginPath(); g.moveTo(...L[0]); for (const p of L.slice(1)) g.lineTo(...p); for (const p of R.reverse()) g.lineTo(...p); g.closePath(); g.fillStyle = col; g.fill();
  if (w0 > 0.004) { g.beginPath(); g.arc(p0[0], p0[1], w0 / 2, 0, 7); g.fill(); }
  if (w1 > 0.004) { g.beginPath(); g.arc(p1[0], p1[1], w1 / 2, 0, 7); g.fill(); }
}
/** brush-weight outline: the ink shape shifted down/back, painted UNDER the fill -> heavier lower edge, lighter top edge */
// LINE-AGENT: the heavy side is now drawn by inkRibbon (screen-space lower-right drop, see INK_W). inkUnder only seals the fill edge
// (no offset, thin) - the old +x/+y offset + 0.6*OUT stroke added a uniform 4-5 mm that kept the thin (upper-left) side too heavy.
function inkUnder(g: G, path: () => void, k = 1) { void INK_DX; void INK_DY; void k; g.save(); rawInk++; g.beginPath(); path(); g.lineWidth = OUT * INK_W.under; g.strokeStyle = INK; g.stroke(); rawInk--; g.fillStyle = INK; g.fill(); g.restore(); }
function poly(g: G, pts: Pt[]) { g.moveTo(...pts[0]); for (const p of pts.slice(1)) g.lineTo(...p); g.closePath(); }
/** head silhouette: superellipse with jaw widening, shear and (side view) a forward chin */
function headPts(who: Who, view: View, rx: number, ry: number): Pt[] {
  const S = SHAPES[who], out: Pt[] = [], n = S.sq, N = 72, sk = view === 'back' ? -S.sk : S.sk;
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2, c = Math.cos(a), s = Math.sin(a);
    let x = Math.sign(c) * Math.pow(Math.abs(c), 2 / n), y = Math.sign(s) * Math.pow(Math.abs(s), 2 / n);   // y down: +1 = chin
    x *= rx * S.w * (1 + S.jaw * y); y *= ry * S.h;
    x += sk * rx * (y / ry);
    if (view === 'side') x += 0.07 * rx * Math.max(0, y / ry) * Math.max(0, c) - 0.03 * rx * Math.max(0, -y / ry);   // chin forward, skull back
    out.push([x, y]);
  }
  return out;
}
/** body silhouette ("sack"): elliptical shoulders (us), profile through the widest point, rounded or sharp hem corners (ub) */
type Sack = {t: number; m: number; my: number; b: number; us: number; ub: number; hem: number; lean: number; fr: number; bk: number};
function sackPts(top: number, bot: number, S: Sack): Pt[] {
  const N = 48, h = bot - top, side = (sgn: number): Pt[] => {
    const pts: Pt[] = [];
    for (let i = 0; i <= N; i++) {
      const u = i / N; let w: number;
      if (u < S.my) { const k = u / S.my; w = S.t + (S.m - S.t) * Math.sin(k * Math.PI / 2); }
      else { const k = (u - S.my) / (1 - S.my); w = S.m + (S.b - S.m) * (1 - Math.cos(k * Math.PI / 2)); }
      const rs = Math.min(S.us * h, w), rb = Math.min(S.ub * h, w);                            // circular corner radii
      if (u < S.us) w -= rs * (1 - Math.sqrt(Math.max(0, 1 - Math.pow(1 - u / S.us, 2))));     // shoulder rounding
      if (u > 1 - S.ub) w -= rb * (1 - Math.sqrt(Math.max(0, 1 - Math.pow((u - 1 + S.ub) / S.ub, 2))));   // hem corner rounding
      w = Math.max(0, w);
      const bump = Math.sin(Math.PI * Math.min(1, u / 0.95)) ** 1.5;
      w *= sgn > 0 ? 1 + S.fr * bump : 1 - S.bk * bump;                                       // front belly / flatter back
      pts.push([sgn * w + S.lean * (1 - u), top + u * h]);
    }
    return pts;
  };
  const R = side(1), Lf = side(-1).reverse(), hem: Pt[] = [];
  for (let i = 1; i < 8; i++) { const x = R[N][0] + (Lf[0][0] - R[N][0]) * (i / 8); hem.push([x, bot + S.hem * Math.sin(Math.PI * i / 8)]); }
  return [...R, ...hem, ...Lf];
}


// ---------- LINEWEIGHT: variable-width ink (see SHAPE_GUIDE "Line weight") ----------
// Every Canvas2D stroke() on a part texture is intercepted: the current path (recorded by patched path methods) is re-drawn as a filled
// ribbon whose width varies along the path. Closed outlines: heavy on the lower/left (shadow) side, thin on the upper/right (light) side,
// slow hand-drawn wobble, offset slightly outward. Open thin lines: tapered to points at both ends, belly toward the start.
let rawInk = 0;                                   // >0: strokes are used as geometry (limb sticks, ink grow) -> pass through untouched
// LINE-AGENT ---------------------------------------------------------------------------------------------------------------------------
// RC measurement (31 heads, 5 videos, agents/line/REPORT.md): outline weight is a fixed SCREEN-space "drop" toward the LOWER RIGHT
// (heaviest ~60 deg below the right horizontal, plateau from the right side round to the bottom), thinnest at the upper left. It does NOT
// follow the scene light (indoor / day / night / sunset all the same) and does NOT flip when the character faces the other way.
// Silhouette (head interior width HW): thin side 2.1 % HW, heavy side 7.5 % HW (ratio ~3.5); inner lines ~1.5-2.4 %, brows ~3 %.
// The old code used the opposite side (heavy lower-LEFT, L = (0.5,-0.87) towards an upper-right light) with ratio ~1.5 after render.
// HOOK: INK_W.ang is the heavy direction (deg, screen, y down, 0 = right, 90 = down). Textures are cached canvases, so it is a static
// value (changing it per frame would re-rasterise every part); setInkFlip(dir) makes mirrored rigs (scale.x < 0) keep it in screen space.
export const INK_W = {
  ang: 55,          // heavy direction on screen (deg, y down)
  min: 0.66,        // thin-side width  = min * lineWidth  (OUT 13.5 mm -> 8.9 mm = 1.7 % HW, renders ~2.1 % like RC)
  max: 3.0,         // heavy-side width = max * lineWidth  (-> 40 mm = 7.7 % HW, RC lower-right 7.5-8 %)
  c0: -0.1,         // profile: s = clamp((cos(d) - c0) / (1 - c0))^p  -> broad plateau right..bottom, falls off by ~150 deg from the peak
  p: 0.8,
  inner: 0.35,      // share of the width that lies INSIDE the path (the rest grows outward, like RC's drop under the fill)
  under: 0.2,       // inkUnder seal stroke (x OUT)
  strLo: 0.006, strHi: 0.0135,   // closed lines thinner than strLo stay uniform (buttons, seams); full contrast from strHi (silhouettes)
};
let inkFlip = 1;
/** LINE-AGENT: optional silhouette weight 0..1 per canvas point. Edges of a part that lie INSIDE another filled part (hair over the face)
 *  are interior lines in RC: thin, no drop. null = every closed outline is a silhouette. */
let inkSil: ((x: number, y: number) => number) | null = null;
/** LINE-AGENT: call with the rig's x-mirror sign before requesting a character's textures (mirrored parts get their own cache entries) */
export function setInkFlip(d: number) { inkFlip = d < 0 ? -1 : 1; }
const LIGHT: Pt = [0.5, -0.866];                  // (legacy, unused by LINE-AGENT) direction TOWARDS the light (screen, y down): upper right
type SubP = {pts: Pt[]; closed: boolean};
const hash = (x: number, y: number) => { const v = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return v - Math.floor(v); };
function resample(pts: Pt[], closed: boolean, step: number): Pt[] {
  const out: Pt[] = [], n = pts.length, m = closed ? n : n - 1;
  for (let i = 0; i < m; i++) {
    const a = pts[i], b = pts[(i + 1) % n], L = Math.hypot(b[0] - a[0], b[1] - a[1]), k = Math.max(1, Math.round(L / step));
    for (let j = 0; j < k; j++) out.push([a[0] + (b[0] - a[0]) * j / k, a[1] + (b[1] - a[1]) * j / k]);
  }
  if (!closed) out.push(pts[n - 1]);
  return out;
}
function inkRibbon(g: G, sp: SubP, lw: number) {
  let pts = sp.pts.filter((p, i, a) => i === 0 || Math.hypot(p[0] - a[i - 1][0], p[1] - a[i - 1][1]) > 1e-6);
  const closed = sp.closed && pts.length > 2; if (pts.length < 2) return;
  pts = resample(pts, closed, 0.0022); const n = pts.length; if (n < 3) return;
  // arc length, tangents (window +-2), orientation
  const s: number[] = [0]; for (let i = 1; i < n; i++) s.push(s[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  const tot = s[n - 1] + (closed ? Math.hypot(pts[0][0] - pts[n - 1][0], pts[0][1] - pts[n - 1][1]) : 0);
  const idx = (i: number) => closed ? (i + n * 4) % n : Math.min(n - 1, Math.max(0, i));
  let area = 0; if (closed) for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n]; area += a[0] * b[1] - b[0] * a[1]; }
  const sgn = closed ? (area > 0 ? 1 : -1) : 1, ph = hash(pts[0][0], pts[0][1]) * 6.283;
  const str = Math.min(1, Math.max(0.3, (lw - 0.003) / 0.009));     // thin interior lines vary less than silhouettes
  const Lh: Pt[] = [], Rh: Pt[] = [];
  for (let i = 0; i < n; i++) {
    const a = pts[idx(i - 2)], b = pts[idx(i + 2)]; let tx = b[0] - a[0], ty = b[1] - a[1]; const tl = Math.hypot(tx, ty) || 1; tx /= tl; ty /= tl;
    const nx = ty * sgn, ny = -tx * sgn;                                // outward (closed) / left (open)
    let w: number, off = 0;
    if (closed) {
      // LINE-AGENT: RC drop profile - heavy toward HX (screen lower right, mirrored rigs flip it back), thin at the opposite side
      const W = INK_W, hx = inkFlip * Math.cos(W.ang * Math.PI / 180), hy = Math.sin(W.ang * Math.PI / 180);
      const cs = nx * hx + ny * hy, sh = Math.pow(Math.min(1, Math.max(0, (cs - W.c0) / (1 - W.c0))), W.p);
      const st = Math.min(1, Math.max(0, (lw - W.strLo) / (W.strHi - W.strLo)));
      const sil = inkSil ? inkSil(pts[i][0], pts[i][1]) : 1;            // interior edges (hair over the face): thin side width, no drop
      let f = 1 + (W.min + (W.max - W.min) * sh * sil - 1) * st;               // silhouettes 0.66 .. 2.45 x lw; thin closed details ~uniform
      const u = s[i];
      f *= 1 + 0.07 * Math.sin(6.283 * u / 0.31 + ph) + 0.04 * Math.sin(6.283 * u / 0.117 + 2 * ph);   // hand-drawn wobble (slightly calmer)
      const a2 = pts[idx(i - 5)], b2 = pts[idx(i + 5)], c1x = pts[i][0] - a2[0], c1y = pts[i][1] - a2[1], c2x = b2[0] - pts[i][0], c2y = b2[1] - pts[i][1];
      const turn = Math.abs(Math.atan2(c1x * c2y - c1y * c2x, c1x * c2x + c1y * c2y)); f *= 1 - 0.14 * Math.min(1, turn / 1.2);   // sharp corners slim down
      const wmin = lw * (1 + (W.min - 1) * st);
      w = lw * Math.max(0.45, f); off = w / 2 - W.inner * Math.min(w, wmin * 1.3);   // inner edge hugs the fill, the drop grows outward
    } else {
      const u = s[i] / (tot || 1), up = u < 0.4 ? u / 0.4 * 0.5 : 0.5 + (u - 0.4) / 0.6 * 0.5;
      w = lw * (0.22 + 1.0 * Math.pow(Math.sin(Math.PI * up), 0.75));  // pointed ends, belly near the start
    }
    Lh.push([pts[i][0] + nx * (off + w / 2), pts[i][1] + ny * (off + w / 2)]); Rh.push([pts[i][0] + nx * (off - w / 2), pts[i][1] + ny * (off - w / 2)]);
  }
  g.beginPath();
  if (closed) { g.moveTo(...Lh[0]); for (const p of Lh) g.lineTo(...p); g.closePath(); g.moveTo(...Rh[n - 1]); for (let i = n - 1; i >= 0; i--) g.lineTo(...Rh[i]); g.closePath(); }
  else { g.moveTo(...Lh[0]); for (const p of Lh) g.lineTo(...p); for (let i = n - 1; i >= 0; i--) g.lineTo(...Rh[i]); g.closePath(); }
  g.fillStyle = g.strokeStyle as string; g.fill('nonzero');
}
function installInk(g: any) {
  let subs: SubP[] = [], cur: SubP | null = null;
  const wrap = (name: string, fn: (...a: any[]) => void) => { const o = g[name].bind(g); g[name] = (...a: any[]) => { if (!rawInk) fn(...a); return o(...a); }; };
  const last = (): Pt => cur && cur.pts.length ? cur.pts[cur.pts.length - 1] : [0, 0];
  const add = (x: number, y: number) => { if (!cur) { cur = {pts: [], closed: false}; subs.push(cur); } cur.pts.push([x, y]); };
  wrap('beginPath', () => { subs = []; cur = null; });
  wrap('moveTo', (x, y) => { cur = {pts: [[x, y]], closed: false}; subs.push(cur); });
  wrap('lineTo', (x, y) => add(x, y));
  wrap('quadraticCurveTo', (cx, cy, x, y) => { const p = last(); for (let i = 1; i <= 14; i++) { const t = i / 14, a = (1 - t) * (1 - t), b = 2 * t * (1 - t), d = t * t; add(a * p[0] + b * cx + d * x, a * p[1] + b * cy + d * y); } });
  wrap('bezierCurveTo', (c1x, c1y, c2x, c2y, x, y) => { const p = last(); for (let i = 1; i <= 18; i++) { const t = i / 18, u = 1 - t; add(u * u * u * p[0] + 3 * u * u * t * c1x + 3 * u * t * t * c2x + t * t * t * x, u * u * u * p[1] + 3 * u * u * t * c1y + 3 * u * t * t * c2y + t * t * t * y); } });
  const arcs = (x: number, y: number, rx: number, ry: number, rot: number, a0: number, a1: number, ccw: boolean) => {
    let d = a1 - a0; if (!ccw && d < 0) d = d % (2 * Math.PI) + 2 * Math.PI; if (ccw && d > 0) d = d % (2 * Math.PI) - 2 * Math.PI; if (Math.abs(d) > 2 * Math.PI) d = Math.sign(d) * 2 * Math.PI;
    const N = Math.max(8, Math.ceil(Math.abs(d) * 14)), cr = Math.cos(rot), sr = Math.sin(rot);
    const full = Math.abs(Math.abs(d) - 2 * Math.PI) < 1e-3;
    for (let i = 0; i <= N - (full ? 1 : 0); i++) { const a = a0 + d * i / N, px = Math.cos(a) * rx, py = Math.sin(a) * ry; add(x + px * cr - py * sr, y + px * sr + py * cr); }
    if (full && cur) cur.closed = true;
  };
  wrap('arc', (x, y, r, a0, a1, ccw) => arcs(x, y, r, r, 0, a0, a1, !!ccw));
  wrap('ellipse', (x, y, rx, ry, rot, a0, a1, ccw) => arcs(x, y, rx, ry, rot, a0, a1, !!ccw));
  wrap('rect', (x, y, w, h) => { cur = {pts: [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], closed: true}; subs.push(cur); cur = null; });
  wrap('closePath', () => { if (cur) { cur.closed = true; cur = null; } });
  const orig = g.stroke.bind(g);
  g.stroke = () => {
    if (rawInk || !subs.length || g.getLineDash().length) return orig();
    const lw = g.lineWidth as number; const keep = g.fillStyle;
    const open = subs.filter((q) => !q.closed && q.pts.length > 1), thick = lw > 0.0095;
    if (open.length && thick && open.length === subs.length) return orig();       // thick open lines are geometry (straps, belts, handles)
    const snap = subs.slice(); rawInk++;
    for (const q of snap) { if (q.pts.length < 2) continue; if (!q.closed && thick) { g.beginPath(); g.moveTo(...q.pts[0]); for (const p of q.pts.slice(1)) g.lineTo(...p); g.lineWidth = lw; orig(); } else inkRibbon(g, q, lw); }
    rawInk--; g.fillStyle = keep; g.lineWidth = lw; subs = snap;
  };
}

// ---------- texture cache ----------
type G = CanvasRenderingContext2D;
export type PartTex = {key: string; tex: THREE.Texture; w: number; h: number; ax: number; ay: number};
const cache = new Map<string, PartTex>();
function mk(key: string, w: number, h: number, ax: number, ay: number, ppm: number, draw: (g: G) => void): PartTex {
  if (inkFlip < 0) key += '|inkM';   // LINE-AGENT: mirrored rig -> own texture with the heavy side flipped back to screen lower-right
  const hit = cache.get(key); if (hit) return hit;
  const c = document.createElement('canvas'); c.width = Math.ceil(w * ppm); c.height = Math.ceil(h * ppm);
  const g = c.getContext('2d')!; g.lineJoin = 'round'; g.lineCap = 'round'; installInk(g);
  g.translate(ax * ppm, ay * ppm); g.scale(ppm, ppm); draw(g);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const p = {key, tex: t, w, h, ax, ay}; cache.set(key, p); return p;
}
const inkS = (g: G, w = OUT, col = INK) => { g.lineWidth = w; g.strokeStyle = col; g.stroke(); };
const fillInk = (g: G, col: string, w = OUT) => { g.fillStyle = col; g.fill(); inkS(g, w); };
const SHADE = '#cfc3d6';
export const FACE_SH = {dx: 0.10, dy: -0.045, col: '#d6cbdd', brim: 0.45};
/** FACE-AGENT: heads, hair-on-head and hat crowns are lit per frame in the shader (§ K11) -> no baked cel band / crescent / brim band */
export const FACE_DYN = true;
const dynBand = (g: G, path: () => void, dx: number, dy: number, col?: string) => { if (!FACE_DYN) celBand(g, path, dx, dy, col); };   // FACE-AGENT
// SHADE v10 face shading (test values)                     // multiply colour of the single cel band (cool lilac, like the set's toon ramp)
/** single cel band: multiply the crescent that is inside `path` but outside `path` shifted by (dx, dy) */
function celBand(g: G, path: () => void, dx: number, dy: number, col = SHADE) {
  g.save(); g.beginPath(); path(); g.clip();
  g.globalCompositeOperation = 'multiply'; g.beginPath(); path(); g.translate(dx, dy); path(); g.translate(-dx, -dy);
  g.fillStyle = col; g.fill('evenodd'); g.restore();
}
const ell = (g: G, x: number, y: number, rx: number, ry: number, rot = 0) => g.ellipse(x, y, Math.max(rx, 1e-4), Math.max(ry, 1e-4), rot, 0, Math.PI * 2);
let rs = 1; const rnd = () => ((rs = (rs * 16807) % 2147483647) / 2147483647);

// ---------- primitive shapes (limbs, hands, feet): ink layer = same shapes grown by the outline width ----------
/** c circle, k stick, e ellipse, t TAPERED stick [x0,y0,x1,y1,w0,w1] (round caps), p polygon (round joins) */
type Prim = {c?: [number, number, number]; k?: [number, number, number, number, number]; e?: [number, number, number, number, number]; t?: [number, number, number, number, number, number]; p?: Pt[]};
function prims(g: G, ps: Prim[], col: string, grow: number) {
  rawInk++; try { primsRaw(g, ps, col, grow); } finally { rawInk--; }
}
function primsRaw(g: G, ps: Prim[], col: string, grow: number) {
  g.fillStyle = col; g.strokeStyle = col;
  for (const p of ps) {
    g.beginPath();
    if (p.c) { g.arc(p.c[0], p.c[1], p.c[2] + grow, 0, Math.PI * 2); g.fill(); }
    if (p.k) { g.moveTo(p.k[0], p.k[1]); g.lineTo(p.k[2], p.k[3]); g.lineWidth = p.k[4] + 2 * grow; g.stroke(); }
    if (p.e) { ell(g, p.e[0], p.e[1], p.e[2] + grow, p.e[3] + grow, p.e[4]); g.fill(); }
    if (p.t) { const [x0, y0, x1, y1, w0, w1] = p.t, d = Math.hypot(x1 - x0, y1 - y0) || 1, nx = -(y1 - y0) / d, ny = (x1 - x0) / d, a = w0 / 2 + grow, b = w1 / 2 + grow;
      g.moveTo(x0 + nx * a, y0 + ny * a); g.lineTo(x1 + nx * b, y1 + ny * b); g.lineTo(x1 - nx * b, y1 - ny * b); g.lineTo(x0 - nx * a, y0 - ny * a); g.closePath(); g.fill();
      g.beginPath(); g.arc(x0, y0, a, 0, 7); g.fill(); g.beginPath(); g.arc(x1, y1, b, 0, 7); g.fill(); }
    if (p.p) { poly(g, p.p); g.fill(); if (grow > 0) { g.lineWidth = 2 * grow; g.lineJoin = 'round'; g.stroke(); } }
  }
}
function primTex(key: string, ps: Prim[], col: string, inkW: number, box: [number, number, number, number], ppm = 900, drop = true) {
  const [x0, y0, x1, y1] = box, pad = inkW * 1.7 + 0.012;
  // LINE-AGENT: limbs rotate with the pose, so a texture-space heavy side is meaningless -> RC-like uniform sticks (drop=false);
  // upright parts (hands, feet) get the RC screen-space drop toward the lower right (was lower-left).
  const dx = inkFlip * Math.cos(INK_W.ang * Math.PI / 180), dy = Math.sin(INK_W.ang * Math.PI / 180);
  return {
    ink: mk(key + ':ink' + (drop ? '' : ':u'), x1 - x0 + 2 * pad, y1 - y0 + 2 * pad, -x0 + pad, -y0 + pad, ppm, (g) => {
      if (!drop) { prims(g, ps, INK, inkW * 0.4); return; }
      prims(g, ps, INK, inkW * 0.4); g.save(); g.translate(inkW * 0.75 * dx, inkW * 0.75 * dy); prims(g, ps, INK, inkW * 0.5); g.restore(); }),

    fill: mk(key + ':fill', x1 - x0 + 2 * pad, y1 - y0 + 2 * pad, -x0 + pad, -y0 + pad, ppm, (g) => prims(g, ps, col, 0)),
  };
}
export type InkFill = ReturnType<typeof primTex>;

/** a limb segment hanging DOWN from its pivot (length len). kinds: arm / leg / bigU (strong upper arm) / bigF */
// SHAPE: limbs taper toward the extremity (thigh 32->28 mm, shin 28->23, upper arm 27->23, forearm 23->19); widths match at the joints
const LIMB_W: Record<string, [number, number]> = {leg: [0.032, 0.028], shin: [0.028, 0.023], arm: [0.027, 0.023], fore: [0.023, 0.019], bigU: [0.095, 0.08], bigF: [0.082, 0.062]};
export function limbTex(kind: 'arm' | 'fore' | 'leg' | 'shin' | 'bigU' | 'bigF', len: number, skin = '#f2d6bd'): InkFill {
  const [w, w1] = LIMB_W[kind];
  const col = kind === 'bigU' || kind === 'bigF' ? skin : LIMB;
  const ps: Prim[] = [{t: [0, 0, 0, len, w, w1]}];
  if (kind === 'bigU') ps.push({e: [0.012, len * 0.45, 0.058, 0.08, 0]});   // biceps bulge
  const t = primTex(`limb:${kind}:${len.toFixed(3)}:${col}`, ps, col, LIMB_INK, [-w, -w / 2, w + 0.06, len + w / 2], 900, false);   // LINE-AGENT: uniform stick ink
  if (kind === 'bigU') { // rolled cream sleeve over the shoulder end (drawn into the fill layer)
    const k2 = `limb:bigU:${len.toFixed(3)}:${col}:sleeve`;
    const f = t.fill; t.fill = mk(k2, f.w, f.h, f.ax, f.ay, 900, (g) => {
      prims(g, ps, col, 0);
      g.save(); g.beginPath(); g.rect(-0.08, -0.07, 0.17, 0.13); g.clip(); g.beginPath(); g.moveTo(0, 0); g.lineTo(0, len); g.lineWidth = w + 0.004; g.strokeStyle = '#ece0c6'; g.stroke();
      g.beginPath(); g.moveTo(-w / 2 - 0.004, 0.055); g.quadraticCurveTo(0, 0.07, w / 2 + 0.004, 0.055); g.lineWidth = 0.008; g.strokeStyle = INK; g.stroke(); g.restore();
    });
  }
  return t;
}
export type HandK = 'fist' | 'open' | 'point' | 'thumb';
export function handTex(kind: HandK, big = false, skin = '#f2d6bd'): InkFill {
  const r = big ? 0.048 : 0.03, col = big ? skin : LIMB;
  const ps: Prim[] = [];
  if (kind === 'fist') ps.push({c: [0, 0.008, r]});
  if (kind === 'open') ps.push({e: [0, 0.018, r * 1.05, r * 1.3, 0]}, {e: [r * 0.95, 0.0, r * 0.38, r * 0.62, -0.7]});
  if (kind === 'point') ps.push({c: [0, 0.006, r]}, {k: [0, 0.01, 0, r + 0.05, r * 0.5]});
  if (kind === 'thumb') ps.push({c: [0, 0.008, r * 1.05]}, {k: [0, 0, 0, r + 0.035, r * 0.75]});
  return primTex(`hand:${kind}:${big}:${col}`, ps, col, big ? 0.011 : LIMB_INK, [-r * 1.6, -r * 1.4, r * 1.6, r * 1.6 + 0.06]);
}
/** shoe at the ankle; side view points to +x. SHAPE: a wedge - square heel, tapered toe that tips up (was an ellipse) */
export function footTex(view: View, col: string, small = false): InkFill {
  const k = small ? 0.8 : 1;
  const ps: Prim[] = view === 'side'
    ? [{p: [[-0.03 * k, -0.002], [0.025 * k, -0.006], [0.07 * k, 0.004], [0.098 * k, 0.012 * k], [0.09 * k, 0.03 * k], [-0.026 * k, 0.03 * k], [-0.034 * k, 0.02 * k]]}, {t: [0, -0.01, 0, 0.006, 0.025, 0.025]}]
    : [{p: [[-0.024 * k, -0.002], [0.024 * k, -0.002], [0.044 * k, 0.026 * k], [0.03 * k, 0.034 * k], [-0.03 * k, 0.034 * k], [-0.044 * k, 0.026 * k]]}, {t: [0, -0.01, 0, 0.006, 0.025, 0.025]}];
  return primTex(`foot2:${view}:${col}:${k}`, ps, col, LIMB_INK, [-0.08, -0.03, 0.11, 0.05]);
}

// ---------- body (anchor = hips) ----------
function bean(g: G, wt: number, wb: number, top: number, bot: number, bulge = 1.05) {
  const h = bot - top, rt = Math.min(wt / 2, h * 0.36), rb = Math.min(wb / 2, h * 0.2);
  const mx = (Math.max(wt, wb) / 2) * bulge, my = top + h * 0.55;
  g.moveTo(0, top);
  g.bezierCurveTo(wt * 0.36, top, wt / 2, top + rt * 0.3, wt / 2, top + rt);
  g.bezierCurveTo(mx, my - h * 0.15, mx, my + h * 0.12, wb / 2, bot - rb);
  g.bezierCurveTo(wb / 2, bot - rb * 0.2, wb * 0.32, bot, 0, bot);
  g.bezierCurveTo(-wb * 0.32, bot, -wb / 2, bot - rb * 0.2, -wb / 2, bot - rb);
  g.bezierCurveTo(-mx, my + h * 0.12, -mx, my - h * 0.15, -wt / 2, top + rt);
  g.bezierCurveTo(-wt / 2, top + rt * 0.3, -wt * 0.36, top, 0, top);
  g.closePath();
}
export function bodyDims(L: Look, view: View) {
  const wd = (L.wide ?? 1) * 0.84, dress = L.outfit === 'dress';   // FACES: bodies 16 % narrower -> head ~1.15-1.25x body width
  return view === 'side' ? {wt: 0.27 * wd, wb: (dress ? 0.42 : 0.31) * wd} : {wt: 0.36 * wd, wb: (dress ? 0.52 : 0.41) * wd};
}
/** SHAPE: one silhouette family per outfit (see SHAPE_GUIDE): suit = trapezoid sack with firm shoulders and squared hem corners,
 *  dress = A-line (narrow rounded shoulders, flared sharp-cornered hem), overalls = broad barrel, vest = long capsule, kid = round pod.
 *  Side view: belly bulges forward, back is flatter. Front view: a small per-character lean (asymmetry). */
export function sackFor(who: Who, view: View): Sack {
  const L = LOOKS[who], {wt, wb} = bodyDims(L, view), side = view === 'side', ln = view === 'front' ? SHAPES[who].lean : view === 'back' ? -SHAPES[who].lean : 0.012;
  const fr = side ? 0.1 : 0, bk = side ? 0.07 : 0;
  switch (L.outfit) {
    case 'suit': return {t: wt / 2, m: wb / 2 * 1.04, my: 0.6, b: wb / 2 * 0.95, us: 0.2, ub: 0.07, hem: 0.006, lean: ln, fr, bk};
    case 'dress': return {t: wt / 2 * 0.88, m: wb / 2 * 0.98, my: 0.97, b: wb / 2, us: 0.24, ub: 0.03, hem: 0.016, lean: ln, fr: side ? 0.06 : 0, bk: side ? 0.05 : 0};
    case 'overalls': return {t: wt / 2 * 1.04, m: wb / 2 * 1.05, my: 0.45, b: wb / 2 * 0.9, us: 0.17, ub: 0.14, hem: 0.004, lean: ln, fr: side ? 0.12 : 0, bk};
    case 'vest': return {t: wt / 2 * 0.98, m: wb / 2 * 1.02, my: 0.58, b: wb / 2 * 0.9, us: 0.26, ub: 0.16, hem: 0.004, lean: ln, fr, bk};
    default: return {t: wt / 2, m: wb / 2 * 1.06, my: 0.55, b: wb / 2 * 0.88, us: 0.32, ub: 0.2, hem: 0.0, lean: ln, fr, bk};
  }
}
export function bodyTex(who: Who, view: View): PartTex {
  const L = LOOKS[who], {wt, wb} = bodyDims(L, view), top = -SK.TOP, bot = SK.BOT, W = Math.max(wt, wb) * 1.3 + 0.1;
  const pts = sackPts(top, bot, sackFor(who, view));
  return mk(`body:${who}:${view}`, W, SK.TOP + SK.BOT + 0.1, W / 2, SK.TOP + 0.04, 900, (g) => {
    const P = () => poly(g, pts);
    inkUnder(g, P);
    const side = view === 'side', back = view === 'back', fx = side ? 1 : 0; // fx: details shift to the front edge in side view
    g.beginPath(); P(); g.fillStyle = L.main; g.fill();
    g.save(); g.beginPath(); P(); g.clip();
    const thin = 0.0075;
    const lineP = (pts: [number, number][], w = thin, col = INK) => { g.beginPath(); g.moveTo(...pts[0]); for (const p of pts.slice(1)) g.lineTo(...p); g.lineWidth = w; g.strokeStyle = col; g.stroke(); };
    const band = (y0: number, y1: number, col: string) => { g.fillStyle = col; g.fillRect(-0.5, y0, 1, y1 - y0); lineP([[-0.5, y0], [0.5, y0]]); };
    if (L.outfit === 'suit') {
      band(bot - 0.085, bot + 0.1, L.pants!);
      if (!side && !back) lineP([[0, bot - 0.08], [0, bot]], 0.005, 'rgba(36,23,38,.5)');
      if (L.apron) { // grocer's apron over the suit
        if (back) { lineP([[-0.3, -0.2], [0.3, -0.2]], 0.02, '#efe4cc'); lineP([[-0.04, -0.2], [-0.07, -0.12]], 0.014, '#efe4cc'); lineP([[0.04, -0.2], [0.07, -0.12]], 0.014, '#efe4cc'); }
        else {
          g.beginPath(); if (side) { g.moveTo(-0.02, -0.22); g.lineTo(0.3, -0.22); g.lineTo(0.3, bot + 0.02); g.lineTo(0.0, bot + 0.02); g.closePath(); }
          else { g.moveTo(-0.15, -0.22); g.lineTo(0.15, -0.22); g.lineTo(0.17, bot - 0.005); g.quadraticCurveTo(0, bot + 0.01, -0.17, bot - 0.005); g.closePath(); }
          g.fillStyle = '#efe4cc'; g.fill(); g.lineWidth = thin; g.strokeStyle = INK; g.stroke();
          lineP([[-0.3, -0.225], [0.3, -0.225]], 0.014, '#efe4cc'); lineP([[-0.3, -0.232], [0.3, -0.232]], 0.004); lineP([[-0.3, -0.216], [0.3, -0.216]], 0.004);
          if (!side) { g.beginPath(); g.rect(-0.07, -0.15, 0.14, 0.07); g.lineWidth = 0.005; g.strokeStyle = 'rgba(36,23,38,.6)'; g.stroke(); }
        }
      }
      if (back) { lineP([[0, top + 0.06], [0, bot - 0.09]], 0.005, 'rgba(36,23,38,.45)'); g.beginPath(); g.ellipse(0, top + 0.01, 0.07, 0.035, 0, 0, Math.PI); g.fillStyle = L.second; g.fill(); }
      else {
        const cx = fx * 0.085, vw = side ? 0.04 : 0.078;
        g.beginPath(); g.moveTo(cx - vw, top + 0.015); g.lineTo(cx + (side ? 0.01 : 0), top + 0.2); g.lineTo(cx + vw + (side ? 0.06 : 0), top + 0.015); g.closePath(); fillInk(g, L.second, thin);
        // tie
        const tx = cx + (side ? 0.035 : 0);
        g.beginPath(); g.moveTo(tx - 0.02, top + 0.035); g.lineTo(tx + 0.02, top + 0.035); g.lineTo(tx + 0.013, top + 0.062); g.lineTo(tx - 0.013, top + 0.062); g.closePath(); fillInk(g, L.accent, 0.006);
        g.beginPath(); g.moveTo(tx - 0.013, top + 0.062); g.lineTo(tx - 0.027, top + 0.19); g.lineTo(tx, top + 0.225); g.lineTo(tx + 0.027, top + 0.19); g.lineTo(tx + 0.013, top + 0.062); g.closePath(); fillInk(g, L.accent, 0.006);
        lineP([[tx - 0.018, top + 0.12], [tx + 0.022, top + 0.1]], 0.006, 'rgba(255,255,255,.35)');
        // lapels + opening + buttons
        lineP([[cx - vw, top + 0.015], [cx - 0.02, top + 0.22]], thin); if (!side) lineP([[cx + vw, top + 0.015], [cx + 0.02, top + 0.22]], thin);
        if (!side) { lineP([[0, top + 0.21], [0, L.apron ? -0.22 : bot - 0.085]], 0.005, 'rgba(36,23,38,.55)'); for (const y of [top + 0.27, top + 0.36]) { g.beginPath(); g.arc(0.012, y, 0.011, 0, 7); fillInk(g, '#d9c9a8', 0.004); } }
        else for (const y of [top + 0.27, top + 0.36]) { g.beginPath(); g.arc(0.115, y, 0.01, 0, 7); fillInk(g, '#d9c9a8', 0.004); }
        if (!side) { g.beginPath(); g.moveTo(-0.13, top + 0.16); g.lineTo(-0.095, top + 0.13); g.lineTo(-0.08, top + 0.16); g.closePath(); fillInk(g, '#f4ead6', 0.004); lineP([[-0.14, top + 0.163], [-0.07, top + 0.163]], 0.005); }
      }
    } else if (L.outfit === 'vest') {
      // cream shirt, mustard sweater vest, bow tie, trousers
      g.fillStyle = L.second; g.fillRect(-0.5, top - 0.1, 1, 0.8);
      band(-0.075, bot + 0.1, L.pants!);
      g.beginPath();
      if (back) { g.rect(-0.5, top + 0.06, 1, -0.075 - top - 0.06); }
      else if (side) { g.moveTo(-0.5, top + 0.06); g.lineTo(0.06, top + 0.05); g.lineTo(0.13, top + 0.2); g.lineTo(0.5, top + 0.2); g.lineTo(0.5, -0.075); g.lineTo(-0.5, -0.075); g.closePath(); }
      else { g.moveTo(-0.5, top + 0.06); g.lineTo(-0.07, top + 0.04); g.lineTo(0, top + 0.21); g.lineTo(0.07, top + 0.04); g.lineTo(0.5, top + 0.06); g.lineTo(0.5, -0.07); g.lineTo(0.05, -0.07); g.lineTo(0, -0.04); g.lineTo(-0.05, -0.07); g.lineTo(-0.5, -0.07); g.closePath(); }
      g.fillStyle = L.main; g.fill(); g.lineWidth = thin; g.strokeStyle = INK; g.stroke();
      // knit ribbing
      g.save(); g.clip(); for (let x = -0.3; x < 0.3; x += 0.022) lineP([[x, top], [x, 0]], 0.003, 'rgba(36,23,38,.12)'); g.restore();
      if (!back) {
        const bx = side ? 0.115 : 0;
        if (!side) for (const y of [top + 0.26, top + 0.33, top + 0.4]) { g.beginPath(); g.arc(0, y, 0.009, 0, 7); fillInk(g, '#f4ead6', 0.004); }
        g.beginPath(); g.moveTo(bx, top + 0.045); g.lineTo(bx - 0.05, top + 0.02); g.lineTo(bx - 0.05, top + 0.075); g.closePath(); fillInk(g, L.accent, 0.006);
        g.beginPath(); g.moveTo(bx, top + 0.045); g.lineTo(bx + 0.05, top + 0.02); g.lineTo(bx + 0.05, top + 0.075); g.closePath(); fillInk(g, L.accent, 0.006);
        g.beginPath(); g.arc(bx, top + 0.047, 0.013, 0, 7); fillInk(g, L.accent, 0.005);
      }
      lineP([[-0.5, -0.06], [0.5, -0.06]], 0.016, '#5a3a24'); g.fillStyle = '#e8c060'; if (!back) g.fillRect((side ? 0.1 : 0) - 0.014, -0.069, 0.028, 0.018);
    } else if (L.outfit === 'overalls') {
      // collar of the work shirt
      if (!back) { g.beginPath(); const cx = side ? 0.09 : 0; g.moveTo(cx - 0.08, top + 0.01); g.lineTo(cx - 0.01, top + 0.07); g.lineTo(cx - 0.05, top + 0.09); g.closePath(); fillInk(g, '#f6eedc', 0.006);
        g.beginPath(); g.moveTo(cx + 0.08, top + 0.01); g.lineTo(cx + 0.01, top + 0.07); g.lineTo(cx + 0.05, top + 0.09); g.closePath(); fillInk(g, '#f6eedc', 0.006);
        for (const y of [top + 0.1, top + 0.15]) { g.beginPath(); g.arc(cx, y, 0.008, 0, 7); fillInk(g, '#fff', 0.004); } }
      // plaid hint
      for (let x = -0.3; x < 0.3; x += 0.06) lineP([[x, top], [x, 0]], 0.006, 'rgba(208,83,47,.22)');
      for (let y = top; y < 0; y += 0.06) lineP([[-0.3, y], [0.3, y]], 0.006, 'rgba(208,83,47,.22)');
      band(-0.17, bot + 0.1, L.second);
      const strap = (x0: number, y0: number, x1: number, y1: number) => { g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.lineWidth = 0.05; g.strokeStyle = INK; g.stroke(); g.lineWidth = 0.035; g.strokeStyle = L.second; g.stroke(); };
      if (back) { strap(-0.13, top + 0.02, 0.08, -0.17); strap(0.13, top + 0.02, -0.08, -0.17); }
      else {
        const bx = side ? 0.06 : 0, bw = side ? 0.1 : 0.12;
        strap(bx - bw + 0.02, top + 0.19, side ? -0.06 : -0.14, top + 0.0); if (!side) strap(bx + bw - 0.02, top + 0.19, 0.14, top + 0.0);
        g.beginPath(); g.rect(bx - bw, top + 0.17, bw * 2 + (side ? 0.2 : 0), -0.16 - top - 0.17); fillInk(g, L.second, thin);
        g.beginPath(); g.rect(bx - 0.055, top + 0.23, 0.11, 0.08); g.setLineDash([0.008, 0.007]); g.lineWidth = 0.004; g.strokeStyle = '#e8c060'; g.stroke(); g.setLineDash([]);
        for (const x of side ? [bx - bw + 0.02] : [bx - bw + 0.02, bx + bw - 0.02]) { g.beginPath(); g.arc(x, top + 0.19, 0.014, 0, 7); fillInk(g, L.accent, 0.005); }
        if (!side) lineP([[0, -0.1], [0, bot]], 0.005, 'rgba(36,23,38,.45)');
      }
    } else if (L.outfit === 'dress') {
      if (L.dots) { g.fillStyle = L.dots; let r = 0; for (let y = top + 0.03; y < bot; y += 0.055, r++) for (let x = -0.33 + (r % 2) * 0.0325; x < 0.34; x += 0.065) { g.beginPath(); g.arc(x, y, 0.0085, 0, 7); g.fill(); } }
      // belt
      g.fillStyle = L.accent; g.fillRect(-0.5, -0.215, 1, 0.032); lineP([[-0.5, -0.215], [0.5, -0.215]], 0.006); lineP([[-0.5, -0.183], [0.5, -0.183]], 0.006);
      if (!back) { g.beginPath(); g.rect((side ? 0.1 : 0) - 0.022, -0.222, 0.044, 0.046); fillInk(g, '#f2e3c0', 0.005); }
      else { g.beginPath(); g.ellipse(-0.035, -0.2, 0.035, 0.02, 0.3, 0, 7); fillInk(g, L.accent, 0.005); g.beginPath(); g.ellipse(0.035, -0.2, 0.035, 0.02, -0.3, 0, 7); fillInk(g, L.accent, 0.005); }
      // skirt pleats + hem
      for (const x of [-0.12, -0.04, 0.04, 0.12]) lineP([[x * 0.8, -0.16], [x * 1.25, bot - 0.02]], 0.004, 'rgba(36,23,38,.28)');
      g.beginPath(); for (let x = -0.3; x <= 0.3; x += 0.03) g.lineTo(x, bot - 0.04 + Math.sin(x * 100) * 0.006); g.lineWidth = 0.005; g.strokeStyle = 'rgba(36,23,38,.4)'; g.stroke();
      // collar
      if (!back) {
        const cx = side ? 0.08 : 0;
        const petal = (s: number) => { g.beginPath(); g.moveTo(cx, top + 0.03); g.quadraticCurveTo(cx + s * 0.1, top + 0.0, cx + s * 0.11, top + 0.055); g.quadraticCurveTo(cx + s * 0.07, top + 0.11, cx, top + 0.06); g.closePath(); fillInk(g, L.second, 0.0065);
          if (L.lace) { for (let k = 0; k < 4; k++) { g.beginPath(); g.arc(cx + s * (0.02 + k * 0.026), top + 0.085 - k * 0.006, 0.011, 0, Math.PI); g.lineWidth = 0.004; g.strokeStyle = INK; g.stroke(); } } };
        if (!side) petal(-1); petal(1);
        if (L.lace) { g.beginPath(); g.ellipse(cx + (side ? 0.03 : 0), top + 0.11, 0.022, 0.028, 0, 0, 7); fillInk(g, L.accent, 0.005); g.beginPath(); g.ellipse(cx + (side ? 0.03 : 0), top + 0.11, 0.011, 0.015, 0, 0, 7); g.fillStyle = '#fff6e0'; g.fill(); }
        else for (const y of [top + 0.13, top + 0.19, top + 0.25]) { g.beginPath(); g.arc(cx + (side ? 0.04 : 0), y, 0.009, 0, 7); fillInk(g, L.second, 0.004); }
      } else { g.beginPath(); g.ellipse(0, top + 0.02, 0.09, 0.04, 0, 0, Math.PI); fillInk(g, L.second, 0.006); }
    } else if (L.outfit === 'kid') {
      // striped shirt, shorts, suspenders
      for (let y = top + 0.04; y < -0.1; y += 0.07) { g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(-0.5, y, 1, 0.025); }
      band(-0.12, bot + 0.1, L.second);
      const sus = (x0: number, x1: number) => { g.beginPath(); g.moveTo(x0, top); g.lineTo(x1, -0.12); g.lineWidth = 0.032; g.strokeStyle = INK; g.stroke(); g.lineWidth = 0.02; g.strokeStyle = L.accent; g.stroke(); };
      if (back) { sus(-0.12, 0.08); sus(0.12, -0.08); }
      else if (side) sus(0.0, 0.07);
      else { sus(-0.1, -0.085); sus(0.1, 0.085); for (const x of [-0.085, 0.085]) { g.beginPath(); g.arc(x, -0.12, 0.012, 0, 7); fillInk(g, '#f2e3c0', 0.004); } }
    }
    g.restore();
    celBand(g, P, 0.035, -0.02);
    g.beginPath(); P(); inkS(g);
  });
}

// ---------- head (anchor = head centre); hair painted into the head texture ----------
function hairFront(g: G, L: Look, rx: number, ry: number) {
  const st = L.hairStyle, col = L.hair;
  g.beginPath(); hairFront2(g, L, rx, ry); g.fillStyle = col; g.fill();
  const P = () => hairFront2(g, L, rx, ry);
  dynBand(g, P, 0.03, 0.02, '#c9bccc'); g.beginPath(); P(); inkS(g);   // FACE-AGENT: dynBand()
  // strands
  g.lineWidth = 0.0055; g.strokeStyle = 'rgba(36,23,38,.55)';
  const SC = 'rgba(36,23,38,.55)';   // SHAPE: strands are tapered brush strokes that follow the swoop
  if (st === 'part' || st === 'slick' || st === 'kid') { brush(g, [-rx * 0.26, -ry * 0.86], [rx * 0.25, -ry * 0.82], [rx * 0.62, -ry * 0.48], 0.002, 0.009, 0.001, SC); brush(g, [-rx * 0.05, -ry * 1.0], [rx * 0.5, -ry * 0.92], [rx * 0.86, -ry * 0.55], 0.002, 0.007, 0.001, SC); }
  if (st === 'slick') { g.beginPath(); g.moveTo(-rx * 0.5, -ry * 0.85); g.quadraticCurveTo(0, -ry * 1.05, rx * 0.5, -ry * 0.88); g.lineWidth = 0.012; g.strokeStyle = 'rgba(255,255,255,.35)'; g.stroke(); }
  if (st === 'bob' || st === 'wave' || st === 'bun') { brush(g, [rx * 0.22, -ry * 0.82], [-rx * 0.35, -ry * 0.75], [-rx * 0.85, -ry * 0.2], 0.002, 0.008, 0.001, SC); brush(g, [rx * 0.32, -ry * 0.8], [rx * 0.8, -ry * 0.7], [rx * 0.98, -ry * 0.15], 0.002, 0.007, 0.001, SC); }
  if (st === 'wave') { g.lineWidth = 0.007; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(s * rx * 1.05, -ry * 0.1); g.quadraticCurveTo(s * rx * 0.92, ry * 0.05, s * rx * 1.08, ry * 0.2); g.quadraticCurveTo(s * rx * 1.2, ry * 0.32, s * rx * 1.0, ry * 0.45); g.stroke(); } }
  if (st === 'kid') { for (const [x, a] of [[-0.3, -0.5], [0.0, 0], [0.32, 0.5]]) { g.save(); g.translate(rx * x, -ry * 1.04); g.rotate(a); g.beginPath(); g.moveTo(-0.025, 0.02); g.lineTo(0.0, -0.05); g.lineTo(0.025, 0.02); g.closePath(); fillInk(g, col, 0.009); g.restore(); } }
}
// path-only twin of hairFront (for the cel band + outline)
function hairFront2(g: G, L: Look, rx: number, ry: number) {
  const st = L.hairStyle;
  if (st === 'bob' || st === 'wave') {
    g.moveTo(-rx * 1.14, ry * 0.5); g.quadraticCurveTo(-rx * 1.24, -ry * 0.2, -rx * 1.06, -ry * 0.25);
    g.ellipse(0, -ry * 0.1, rx * 1.08, ry * 1.02, 0, Math.PI * 1.03, Math.PI * 1.97);
    g.quadraticCurveTo(rx * 1.24, -ry * 0.2, rx * 1.14, ry * 0.5); g.lineTo(rx * 1.24, ry * 0.66); g.quadraticCurveTo(rx * 0.98, ry * 0.6, rx * 0.8, ry * 0.46);
    g.quadraticCurveTo(rx * 0.84, -ry * 0.05, rx * 0.6, -ry * 0.48); g.lineTo(rx * 0.28, -ry * 0.74);   // SHAPE: side part notch + swept bang
    g.quadraticCurveTo(-rx * 0.1, -ry * 0.36, -rx * 0.68, -ry * 0.28); g.quadraticCurveTo(-rx * 0.86, -ry * 0.05, -rx * 0.8, ry * 0.46);
    g.quadraticCurveTo(-rx * 0.98, ry * 0.6, -rx * 1.24, ry * 0.66); g.lineTo(-rx * 1.14, ry * 0.5);
  } else if (st === 'bun') {
    g.moveTo(-rx * 1.0, -ry * 0.02); g.ellipse(0, -ry * 0.06, rx * 1.04, ry * 1.0, 0, Math.PI * 1.0, Math.PI * 2.0);
    g.quadraticCurveTo(rx * 0.95, -ry * 0.5, rx * 0.45, -ry * 0.55); g.quadraticCurveTo(rx * 0.12, -ry * 0.6, 0, -ry * 0.78);
    g.quadraticCurveTo(-rx * 0.12, -ry * 0.6, -rx * 0.45, -ry * 0.55); g.quadraticCurveTo(-rx * 0.95, -ry * 0.5, -rx * 1.0, -ry * 0.02);
  } else {
    // SHAPE: off-centre parting (x = -0.3 rx) with a sharp notch, a fringe that swoops to a pointed lock at the right temple,
    // a short pointed lock left of the part and pointed sideburns (was a symmetric rounded scallop)
    // FACES: under a hat the sides stop high (short pointed sideburn) -> no "wig / ear-muff" flaps below the brim
    const hi = st === 'slick' ? 0.08 : L.hat ? 0.24 : 0, k = st === 'kid' ? 1.06 : 1.03;
    g.moveTo(-rx * 1.0, ry * (0.06 - hi)); g.lineTo(-rx * k, -ry * 0.08); g.ellipse(0, -ry * 0.08, rx * k, ry * k, 0, Math.PI * 1.0, Math.PI * 2.0);
    g.lineTo(rx * 0.99, ry * (0.04 - hi)); g.quadraticCurveTo(rx * 0.9, -ry * (0.2 + hi), rx * 0.8, -ry * (0.36 + hi));
    g.quadraticCurveTo(rx * 0.35, -ry * (0.34 + hi), -rx * 0.14, -ry * (0.6 + hi));
    g.lineTo(-rx * 0.3, -ry * (0.76 + hi));
    g.quadraticCurveTo(-rx * 0.4, -ry * (0.6 + hi), -rx * 0.52, -ry * (0.47 + hi));
    g.quadraticCurveTo(-rx * 0.66, -ry * (0.62 + hi), -rx * 0.84, -ry * (0.5 + hi));
    g.quadraticCurveTo(-rx * 0.92, -ry * (0.25 + hi), -rx * 1.0, ry * (0.06 - hi));
  }
  g.closePath();
}
/** side view: hair covers top + back (face points +x); back view: hair covers everything but the nape */
function hairSideBack(g: G, L: Look, rx: number, ry: number, view: View) {
  const P = () => {
    if (view === 'back') {
      if (L.hairStyle === 'bob' || L.hairStyle === 'wave') { g.moveTo(-rx * 1.14, ry * 0.5); g.ellipse(0, -ry * 0.08, rx * 1.12, ry * 1.04, 0, Math.PI * 0.85, Math.PI * 2.15); g.lineTo(rx * 0.5, ry * 0.42); g.lineTo(0, ry * 0.56); g.lineTo(-rx * 0.5, ry * 0.42); g.closePath(); }
      else { // FACES: RC back of head = white ball under a dark hair CAP: lower edge at ear height with a pointed nape, crown whorl
        const lo = L.hat ? 0.36 : 0.4;   // rounded hairline below the equator, short point at the nape (no up-notch -> no "mask")
        g.moveTo(-rx * 1.0, ry * lo); g.ellipse(0, -ry * 0.04, rx * 1.04, ry * 1.0, 0, Math.PI * 0.97, Math.PI * 2.03);
        g.quadraticCurveTo(rx * 0.6, ry * (lo + 0.24), rx * 0.12, ry * (lo + 0.3)); g.lineTo(0, ry * (lo + 0.38)); g.lineTo(-rx * 0.12, ry * (lo + 0.3));
        g.quadraticCurveTo(-rx * 0.6, ry * (lo + 0.24), -rx * 1.0, ry * lo); }
    } else {
      const long = L.hairStyle === 'bob' || L.hairStyle === 'wave';
      g.moveTo(rx * 0.55, -ry * 0.82);
      g.quadraticCurveTo(rx * 0.1, -ry * 0.45, -rx * 0.12, -ry * 0.2);
      g.quadraticCurveTo(-rx * 0.3, long ? ry * 0.3 : ry * 0.05, long ? -rx * 0.3 : -rx * 0.45, long ? ry * 0.7 : ry * 0.6);
      if (long) g.quadraticCurveTo(-rx * 1.1, ry * 0.75, -rx * 1.07, 0);
      else { g.lineTo(-rx * 0.86, ry * 0.56); g.quadraticCurveTo(-rx * 1.02, ry * 0.3, -rx * 1.07, 0); }   // SHAPE: pointed nape
      g.ellipse(0, -ry * 0.04, rx * 1.07, ry * 1.04, 0, Math.PI, Math.PI * 1.72);
      g.lineTo(rx * 0.9, -ry * 0.6); g.quadraticCurveTo(rx * 0.7, -ry * 0.72, rx * 0.55, -ry * 0.82);   // SHAPE: forelock tip
    }
    g.closePath();
  };
  g.beginPath(); P(); g.fillStyle = L.hair; g.fill(); dynBand(g, P, 0.03, 0.02, '#c9bccc'); g.beginPath(); P(); inkS(g);   // FACE-AGENT: dynBand()
  g.lineWidth = 0.0055; g.strokeStyle = 'rgba(36,23,38,.5)';
  if (view === 'back') { brush(g, [rx * 0.05, -ry * 0.75], [-rx * 0.2, -ry * 0.55], [-rx * 0.1, -ry * 0.3], 0.002, 0.008, 0.001, 'rgba(255,255,255,.22)'); return; }   // FACES: parting/whorl highlight
  g.beginPath(); g.moveTo(-rx * 0.2, -ry * 0.8); g.quadraticCurveTo(-rx * 0.7, -ry * 0.6, -rx * 0.8, -ry * 0.1); g.stroke();
}
export function headTex(who: Who, view: View): PartTex {
  const L = LOOKS[who], k = L.headK ?? 1, rx = SK.RX * k, ry = SK.RY * k;
  return mk(`head:${who}:${view}`, rx * 2.8, ry * 3.0, rx * 1.4, ry * 1.6, 1150, (g) => {
    // hair behind the head (bun, bob volume)
    if (L.hairStyle === 'bun') { const bx = view === 'side' ? -rx * 0.75 : 0, by = view === 'side' ? -ry * 0.75 : -ry * 1.02; g.beginPath(); g.arc(bx, by, 0.075 * k, 0, 7); fillInk(g, L.hair);
      g.beginPath(); g.arc(bx, by, 0.045 * k, 0.5, 2.6); g.lineWidth = 0.005; g.strokeStyle = 'rgba(36,23,38,.5)'; g.stroke(); }
    const hp = headPts(who, view, rx, ry), P = () => poly(g, hp);
    inkUnder(g, P);
    g.beginPath(); P(); g.fillStyle = FACE; g.fill();   // FACES: near-white ball for everybody
    // SHADE v10: real light side / shadow side on the face (light from upper-right, same as body cel bands + ink weight)
    dynBand(g, P, FACE_SH.dx * k, FACE_SH.dy * k, FACE_SH.col);   // FACE-AGENT: off (dynamic face light)
    // FACE-AGENT: v10 brim band off (real brim shadow in the shader)
    if (!FACE_DYN && L.hat && view !== 'back' && FACE_SH.brim > 0) { g.save(); g.beginPath(); P(); g.clip(); g.globalCompositeOperation = 'multiply'; g.beginPath();
      g.moveTo(-rx * 1.2, -ry * 1.2); g.lineTo(rx * 1.2, -ry * 1.2); g.lineTo(rx * 1.2, -ry * FACE_SH.brim + ry * 0.06); g.quadraticCurveTo(0, -ry * FACE_SH.brim - ry * 0.05, -rx * 1.2, -ry * FACE_SH.brim + ry * 0.1); g.closePath();
      g.fillStyle = FACE_SH.col; g.fill(); g.restore(); }   // SHADE v10: hat-brim shadow across the forehead
    g.beginPath(); P(); inkS(g);
    { const sw = SHAPES[who].w, sh2 = SHAPES[who].h;   // LINE-AGENT: hair edges inside the head ball are interior lines (thin, no drop)
      inkSil = (x, y) => { const r = Math.hypot(x / (rx * sw), y / (ry * sh2)); return Math.min(L.hat ? 0.3 : 1, Math.max(0, (r - 0.9) / 0.1)); };   // v12: hair under a hat = thin even line (no black blob at the temple)
      try { if (view === 'front') hairFront(g, L, rx, ry);
      else hairSideBack(g, L, rx, ry, view); } finally { inkSil = null; } }
    if (view === 'side') { g.beginPath(); ell(g, -rx * 0.18, ry * 0.12, 0.03 * k, 0.042 * k); fillInk(g, L.skin, 0.009); g.beginPath(); g.arc(-rx * 0.18, ry * 0.12, 0.016 * k, -1.2, 1.2); g.lineWidth = 0.005; g.stroke(); }
    if (view === 'back' && L.hairStyle !== 'bob' && L.hairStyle !== 'wave') for (const sx of [-1, 1]) { g.beginPath(); ell(g, sx * rx * 1.0, ry * 0.12, 0.028 * k, 0.04 * k); fillInk(g, FACE, 0.009); }   // FACES: ears = "back of the head" cue
    if (view === 'back') { g.beginPath(); g.moveTo(-0.05, ry * 0.86); g.quadraticCurveTo(0, ry * 0.68, 0.05, ry * 0.75); g.lineWidth = 0.005; g.strokeStyle = 'rgba(36,23,38,.4)'; g.stroke(); }
  });
}
/** hats: anchor = head centre (same frame as the head texture) */
export function hatTex(who: Who, view: View): PartTex | null {
  const L = LOOKS[who]; if (!L.hat) return null;
  const k = L.headK ?? 1, rx = SK.RX * k, ry = SK.RY * k, col = L.hatCol!, band = L.hatBand ?? INK, by0 = -ry * 0.58;
  const sd = view === 'side' ? 1 : 0;
  // SHAPE: hats sit askew (front: per-character tilt; side: brim snapped down at the front), brims are lenses with pointed,
  // up-turned tips (was flat ellipses), crowns are tapered with a pinch (was rounded domes)
  const tilt = view === 'side' ? (L.hat === 'cloche' ? 0.04 : 0.07) : view === 'back' ? -SHAPES[who].tilt : SHAPES[who].tilt;
  return mk(`hat:${who}:${view}`, rx * 3.2, ry * 2.6, rx * 1.6, ry * 1.85, 1100, (g) => {
    const by = L.hat === 'cloche' ? by0 - 0.025 : L.hat === 'cap' ? by0 + 0.01 : by0;
    g.translate(0, by); g.rotate(tilt); g.translate(0, -by);
    /** brim lens: pointed tips lifted by `up`; half = front (lower) half only */
    const lens = (cx: number, hw: number, th: number, up: number, half: boolean) => {
      g.beginPath(); g.moveTo(cx - hw, by - up);
      if (!half) g.quadraticCurveTo(cx, by - th * 1.9, cx + hw, by - up); else g.quadraticCurveTo(cx, by + th * 0.1, cx + hw, by - up);
      g.quadraticCurveTo(cx, by + th * 2.1, cx - hw, by - up); g.closePath(); fillInk(g, col);
    };
    if (L.hat === 'fedora') {
      lens(sd * 0.03, rx * 1.42, 0.036, 0.03, false);
      const C = () => { g.moveTo(-rx * 0.78, by); g.lineTo(-rx * 0.68, by - 0.15); g.quadraticCurveTo(-rx * 0.56, by - 0.205, -rx * 0.22, by - 0.19); g.lineTo(-rx * 0.02, by - 0.155);
        g.lineTo(rx * 0.2, by - 0.195); g.quadraticCurveTo(rx * 0.58, by - 0.205, rx * 0.7, by - 0.15); g.lineTo(rx * 0.8, by); g.closePath(); };
      inkUnder(g, C, 0.6);
      g.beginPath(); C(); g.fillStyle = col; g.fill(); dynBand(g, C, 0.04, 0.0, '#c8bccf');   // FACE-AGENT: dynBand()
      g.save(); g.beginPath(); C(); g.clip(); g.fillStyle = band; g.beginPath(); g.moveTo(-rx, by - 0.05); g.lineTo(rx, by - 0.058); g.lineTo(rx, by - 0.008); g.lineTo(-rx, by - 0.008); g.closePath(); g.fill(); g.restore();
      g.beginPath(); C(); inkS(g);
      brush(g, [-rx * 0.12, by - 0.17], [-rx * 0.06, by - 0.13], [-rx * 0.02, by - 0.11], 0.002, 0.007, 0.001);
      lens(sd * 0.03, rx * 1.42, 0.036, 0.03, true);
    } else if (L.hat === 'boater') {
      lens(sd * 0.02, rx * 1.34, 0.032, 0.012, false);
      const C = () => { g.moveTo(-rx * 0.74, by); g.lineTo(-rx * 0.66, by - 0.125); g.lineTo(rx * 0.66, by - 0.125); g.lineTo(rx * 0.74, by); g.closePath(); };
      inkUnder(g, C, 0.6);
      g.beginPath(); C(); g.fillStyle = col; g.fill(); g.save(); g.beginPath(); C(); g.clip(); g.fillStyle = band; g.fillRect(-rx, by - 0.062, rx * 2, 0.042);
      g.lineWidth = 0.004; g.strokeStyle = 'rgba(122,59,34,.45)'; for (let x = -rx * 0.7; x < rx * 0.7; x += 0.02) { g.beginPath(); g.moveTo(x, by - 0.125); g.lineTo(x + 0.01, by - 0.062); g.stroke(); } g.restore();
      g.beginPath(); C(); inkS(g); g.beginPath(); ell(g, 0, by - 0.125, rx * 0.66, 0.026); fillInk(g, col);
      lens(sd * 0.02, rx * 1.34, 0.032, 0.012, true);
    } else if (L.hat === 'cloche') {
      // bell pulled down on one side (asymmetric hem dipping toward the flower)
      const C = () => { g.moveTo(-rx * 1.12, by + 0.05); g.bezierCurveTo(-rx * 1.2, by - 0.24, rx * 1.14, by - 0.22, rx * 1.14, by + 0.09); g.lineTo(rx * 1.22, by + 0.13);
        g.quadraticCurveTo(rx * 0.3, by + 0.02, -rx * 1.0, by + 0.09); g.lineTo(-rx * 1.12, by + 0.05); g.closePath(); };
      inkUnder(g, C, 0.6);
      g.beginPath(); C(); g.fillStyle = col; g.fill(); dynBand(g, C, 0.04, 0.02, '#c8bccf');   // FACE-AGENT: dynBand()
      g.save(); g.beginPath(); C(); g.clip(); g.beginPath(); g.moveTo(-rx * 1.2, by + 0.01); g.quadraticCurveTo(0, by - 0.06, rx * 1.2, by + 0.05); g.lineWidth = 0.035; g.strokeStyle = band; g.stroke(); g.restore();
      g.beginPath(); C(); inkS(g);
      const fx = sd ? -rx * 0.45 : rx * 0.62; // flower
      for (let i = 0; i < 5; i++) { const a = i * 1.2566; g.beginPath(); g.arc(fx + Math.cos(a) * 0.022, by - 0.04 + Math.sin(a) * 0.022, 0.019, 0, 7); fillInk(g, '#f2e3c0', 0.005); }
      g.beginPath(); g.arc(fx, by - 0.04, 0.014, 0, 7); fillInk(g, '#f2b234', 0.005);
    } else if (L.hat === 'cap') {
      // crown puffs forward over a pointed peak (side) / a shield-shaped peak (front)
      const C = sd ? () => { g.moveTo(-rx * 1.06, by + 0.02); g.bezierCurveTo(-rx * 1.2, by - 0.2, rx * 1.0, by - 0.23, rx * 1.22, by - 0.01); g.quadraticCurveTo(0, by + 0.05, -rx * 1.06, by + 0.02); g.closePath(); }
        : () => { g.moveTo(-rx * 1.08, by + 0.02); g.bezierCurveTo(-rx * 1.24, by - 0.17, rx * 1.1, by - 0.21, rx * 1.14, by - 0.0); g.quadraticCurveTo(0, by + 0.05, -rx * 1.08, by + 0.02); g.closePath(); };
      inkUnder(g, C, 0.6);
      g.beginPath(); C(); g.fillStyle = col; g.fill(); dynBand(g, C, 0.04, 0.02, '#c8bccf');   // FACE-AGENT: dynBand()
      g.save(); g.beginPath(); C(); g.clip(); g.lineWidth = 0.004; g.strokeStyle = 'rgba(36,23,38,.35)';
      for (const a of [-0.6, -0.2, 0.2, 0.6]) { g.beginPath(); g.moveTo(sd * rx * 0.1, by - 0.13); g.lineTo(a * rx * 1.4, by + 0.03); g.stroke(); } g.restore();
      g.beginPath(); C(); inkS(g);
      g.beginPath(); g.arc(sd * rx * 0.1, by - 0.13, 0.016, 0, 7); fillInk(g, col, 0.006);
      g.beginPath();
      if (sd) { g.moveTo(rx * 0.2, by + 0.015); g.lineTo(rx * 1.5, by + 0.07); g.quadraticCurveTo(rx * 1.0, by + 0.075, rx * 0.25, by + 0.05); g.closePath(); }
      else { g.moveTo(-rx * 0.8, by + 0.02); g.quadraticCurveTo(0, by - 0.005, rx * 0.8, by + 0.02); g.lineTo(rx * 0.66, by + 0.06); g.quadraticCurveTo(0, by + 0.09, -rx * 0.66, by + 0.06); g.closePath(); }
      fillInk(g, col);
    }
  });
}

// ---------- face layers (shared by everybody; anchor = their own centre) ----------
export type Expr = 'neutral' | 'happy' | 'fake' | 'sad' | 'smirk' | 'worried' | 'surprised' | 'closed' | 'wink' | 'angry' | 'smug' | 'tired' | 'proud'
  | 'rage' | 'grin' | 'shock';   // FACES: peak-only expressions (teeth grid / big open mouth) - the defaults are small asymmetric mouths
type EyeK = 'dot' | 'happy' | 'wide' | 'half' | 'closed' | 'wink' | 'tired' | 'blink' | 'lid';
type BrowK = 'flat' | 'up' | 'high' | 'worried' | 'angry' | 'smirk';
export type MouthK = 'line' | 'smile' | 'grin' | 'teeth' | 'frown' | 'smirk' | 'o' | 'wavy' | 'pant' | 'grit';
// FACES: RC default = lidded deadpan eye + thick angled brow + small (10-15 % HW) asymmetric mouth; teeth grids only for rage / fake / grin
export const EXPR: Record<Expr, {e: EyeK; b: BrowK; m: MouthK}> = {
  neutral: {e: 'lid', b: 'flat', m: 'line'}, happy: {e: 'happy', b: 'up', m: 'smile'}, fake: {e: 'wide', b: 'high', m: 'teeth'},
  sad: {e: 'dot', b: 'worried', m: 'frown'}, smirk: {e: 'half', b: 'smirk', m: 'smirk'}, worried: {e: 'wide', b: 'worried', m: 'wavy'},
  surprised: {e: 'wide', b: 'high', m: 'o'}, closed: {e: 'closed', b: 'flat', m: 'smile'}, wink: {e: 'wink', b: 'smirk', m: 'smirk'},
  angry: {e: 'lid', b: 'angry', m: 'frown'}, smug: {e: 'half', b: 'smirk', m: 'smile'}, tired: {e: 'tired', b: 'worried', m: 'pant'}, proud: {e: 'lid', b: 'up', m: 'smirk'},
  rage: {e: 'dot', b: 'angry', m: 'grit'}, grin: {e: 'wide', b: 'up', m: 'grin'}, shock: {e: 'wide', b: 'high', m: 'teeth'},
};
export type Vis = 'M' | 'A' | 'E' | 'O';
const EX = 0.075;   // eye half spacing
/** q = pupil offset step (-2..2, toward the gaze target) for eyes that have whites; black-oval eyes move as a whole (rig) */
export function eyesTex(k: EyeK, q = 0): PartTex {
  q = Math.max(-2, Math.min(2, Math.round(q))); const px = q * 0.0085;
  return mk(`eyes:${k}:${q}`, 0.32, 0.16, 0.16, 0.08, 1300, (g) => {
    for (const s of [-1, 1]) {
      const x = s * EX; let kk = k;
      if (k === 'wink') kk = s > 0 ? 'happy' : 'dot';
      g.beginPath();
      if (kk === 'dot') { ell(g, x, 0, 0.019, 0.027); g.fillStyle = INK; g.fill(); g.beginPath(); g.arc(x - 0.006, -0.01, 0.0055, 0, 7); g.fillStyle = '#fff'; g.fill(); }
      else if (kk === 'wide') { ell(g, x, 0, 0.034, 0.038); fillInk(g, '#fff', 0.008); g.beginPath(); g.arc(x + px, 0.004, 0.014, 0, 7); g.fillStyle = INK; g.fill(); g.beginPath(); g.arc(x + px - 0.004, -0.001, 0.004, 0, 7); g.fillStyle = '#fff'; g.fill(); }
      else if (kk === 'lid') { // FACES: RC deadpan - tall black oval, flat upper lid cutting across the top third, lid bar tilts down toward the nose
        g.save(); g.beginPath(); g.moveTo(x - 0.05, -0.006 + s * 0.002); g.lineTo(x + 0.05, -0.006 - s * 0.002); g.lineTo(x + 0.05, 0.06); g.lineTo(x - 0.05, 0.06); g.closePath(); g.clip();
        g.beginPath(); ell(g, x, 0.004, 0.0205, 0.03); g.fillStyle = INK; g.fill(); g.restore();
        brush(g, [x - s * 0.031, -0.0075 - 0.0005], [x, -0.0075], [x + s * 0.031, -0.0055], 0.009, 0.0095, 0.004); }
      else if (kk === 'happy') brush(g, [x - 0.026, 0.0075], [x, -0.0315], [x + 0.026, 0.0075], 0.004, 0.013, 0.004);   // SHAPE: tapered arcs
      else if (kk === 'closed') brush(g, [x - 0.0224, -0.003], [x, 0.027], [x + 0.0224, -0.003], 0.004, 0.012, 0.004);
      else if (kk === 'blink') { g.moveTo(x - 0.022, 0.004); g.quadraticCurveTo(x, 0.01, x + 0.022, 0.004); g.lineWidth = 0.01; g.strokeStyle = INK; g.stroke(); }
      else if (kk === 'half' || kk === 'tired') {
        g.ellipse(x, 0, 0.02, 0.026, 0, 0, Math.PI); g.closePath(); g.fillStyle = INK; g.fill();
        g.beginPath(); g.moveTo(x - 0.03, -0.001); g.lineTo(x + 0.03, -0.001); g.lineWidth = 0.009; g.strokeStyle = INK; g.stroke();
        if (kk === 'tired') { g.beginPath(); g.arc(x, 0.012, 0.026, Math.PI * 0.2, Math.PI * 0.8); g.lineWidth = 0.004; g.strokeStyle = 'rgba(36,23,38,.6)'; g.stroke(); }
      }
    }
  });
}
/** SHAPE: brows are wedges - thick blunt inner end (24 mm), tapering to a point outside (was a uniform 15 mm stroke) */
export function browsTex(k: BrowK): PartTex {
  return mk(`brows3:${k}`, 0.36, 0.15, 0.18, 0.075, 1300, (g) => {
    for (const s of [-1, 1]) {
      // FACES: RC brows are blunt dark slabs 4-6 % HW thick, ~23 % HW long, close to the eyes, always tilted
      const i = s * 0.022, o = s * 0.134, W0 = 0.021, WM = 0.0195, W1 = 0.008;   // LINE-AGENT: RC brows measure ~3 % HW thick (were 0.029/0.026/0.011 = 5-5.7 % rendered)
      const b = (y0: number, cy: number, y1: number, w0 = W0) => brush(g, [i, y0], [(i + o) / 2, cy], [o, y1], w0, WM, W1);
      if (k === 'flat') b(0.01, -0.004, -0.004);
      else if (k === 'up') b(0.002, -0.026, -0.002);
      else if (k === 'high') b(-0.016, -0.044, -0.018);
      else if (k === 'worried') b(-0.024, -0.008, 0.012);
      else if (k === 'angry') b(0.022, 0.002, -0.014, 0.028);
      else if (k === 'smirk') { if (s > 0) b(-0.012, -0.042, -0.014); else b(0.012, 0.008, 0.004); }
    }
  });
}
export function mouthTex(m: MouthK, v: Vis): PartTex {
  return mk(`mouth2:${m}:${v}`, 0.28, 0.2, 0.14, 0.08, 1300, (g) => {
    const L = 0.0095; g.strokeStyle = INK; g.lineWidth = L;
    const openD = (w: number, h: number, teeth = true) => { // open "D" mouth with tongue + top teeth
      const P = () => { g.moveTo(-w, -0.012); g.quadraticCurveTo(0, -0.022, w, -0.012); g.quadraticCurveTo(w * 0.95, h, 0, h); g.quadraticCurveTo(-w * 0.95, h, -w, -0.012); g.closePath(); };
      g.beginPath(); P(); g.fillStyle = '#6a1e2a'; g.fill();
      g.save(); g.beginPath(); P(); g.clip(); g.beginPath(); ell(g, 0, h, w * 0.65, h * 0.5); g.fillStyle = '#e8737a'; g.fill();
      if (teeth) { g.fillStyle = '#fff'; g.fillRect(-w, -0.03, w * 2, 0.026); }
      g.restore(); g.beginPath(); P(); inkS(g, L);
    };
    const teethBox = (w: number, h: number, gap: number) => { // rounded box of teeth (reference "grin")
      const P = () => { const r = Math.min(h / 2, 0.02); g.moveTo(-w + r, -h / 2); g.lineTo(w - r, -h / 2); g.quadraticCurveTo(w, -h / 2, w, -h / 2 + r); g.lineTo(w, h / 2 - r); g.quadraticCurveTo(w, h / 2, w - r, h / 2); g.lineTo(-w + r, h / 2); g.quadraticCurveTo(-w, h / 2, -w, h / 2 - r); g.lineTo(-w, -h / 2 + r); g.quadraticCurveTo(-w, -h / 2, -w + r, -h / 2); g.closePath(); };
      g.beginPath(); P(); g.fillStyle = gap > 0 ? '#6a1e2a' : '#fff'; g.fill();
      g.save(); g.beginPath(); P(); g.clip(); g.fillStyle = '#fff';
      if (gap > 0) { g.fillRect(-w, -h / 2, w * 2, (h - gap) / 2); g.fillRect(-w, gap / 2, w * 2, (h - gap) / 2); }
      g.lineWidth = 0.005; g.strokeStyle = INK; const n = Math.round(w / 0.019);
      for (let i = -n + 1; i < n; i++) { g.beginPath(); g.moveTo(i * (w / n), -h / 2); g.lineTo(i * (w / n), h / 2); g.stroke(); }
      g.beginPath(); g.moveTo(-w, gap > 0 ? -gap / 2 : 0); g.lineTo(w, gap > 0 ? -gap / 2 : 0); if (gap > 0) { g.moveTo(-w, gap / 2); g.lineTo(w, gap / 2); } g.stroke();
      g.restore(); g.beginPath(); P(); inkS(g, L);
    };
    const talkOpen = v !== 'M';
    if (m === 'teeth' || m === 'grit') {
      const w = m === 'teeth' ? 0.06 : 0.048;   // FACES: peak-only (rage / fake / shock)
      teethBox(w, v === 'A' ? 0.06 : v === 'O' ? 0.055 : 0.042, v === 'A' ? 0.022 : v === 'O' ? 0.016 : v === 'E' ? 0.008 : 0);
      if (m === 'teeth') { g.beginPath(); g.moveTo(-w - 0.012, -0.016); g.quadraticCurveTo(-w - 0.004, -0.004, -w, 0.0); g.moveTo(w + 0.012, -0.016); g.quadraticCurveTo(w + 0.004, -0.004, w, 0.0); g.lineWidth = 0.007; g.stroke(); }
      return;
    }
    if (talkOpen) {
      // FACES: talking shapes stay small (A ~14 % HW); only 'grin' opens wide
      if (v === 'A') openD(m === 'grin' ? 0.058 : 0.036, m === 'grin' ? 0.065 : 0.045, m === 'grin');
      else if (v === 'E') openD(m === 'grin' ? 0.06 : 0.038, 0.026, m === 'grin');
      else { g.beginPath(); ell(g, 0.003, 0.01, 0.019, 0.025); g.fillStyle = '#6a1e2a'; g.fill(); inkS(g, L); }
      return;
    }
    g.beginPath();
    // FACES: RC mouths are SMALL (10-15 % HW = 50-75 mm) and asymmetric - one corner higher / off-centre
    if (m === 'line') brush(g, [-0.024, 0.005], [0.004, 0.008], [0.03, -0.005], 0.004, 0.0105, 0.005);
    else if (m === 'smile') brush(g, [-0.03, -0.002], [0.0, 0.024], [0.036, -0.016], 0.004, 0.0115, 0.005);
    else if (m === 'grin') openD(0.058, 0.065);
    else if (m === 'frown') brush(g, [-0.03, 0.01], [-0.004, -0.012], [0.028, 0.018], 0.005, 0.011, 0.004);
    else if (m === 'smirk') { brush(g, [-0.026, 0.008], [0.008, 0.014], [0.036, -0.012], 0.004, 0.0105, 0.006); g.beginPath(); g.moveTo(0.032, -0.02); g.quadraticCurveTo(0.043, -0.011, 0.038, -0.003); g.lineWidth = 0.0055; g.stroke(); }
    else if (m === 'o') { ell(g, 0.004, 0.008, 0.016, 0.021); g.fillStyle = '#6a1e2a'; g.fill(); inkS(g, L); }
    else if (m === 'wavy') { g.moveTo(-0.03, 0.006); for (let i = 1; i <= 5; i++) g.lineTo(-0.03 + i * 0.0125, (i % 2 ? -0.005 : 0.005) - i * 0.0015); g.lineWidth = 0.0094; g.stroke(); }   // LINE-AGENT: RC mouth strokes ~2 % HW (was 0.0075; <0.0095 keeps the taper)
    else if (m === 'pant') { ell(g, 0, 0.012, 0.03, 0.026); g.fillStyle = '#6a1e2a'; g.fill(); g.save(); g.clip(); g.beginPath(); ell(g, 0, 0.034, 0.02, 0.014); g.fillStyle = '#e8737a'; g.fill(); g.restore(); g.beginPath(); ell(g, 0, 0.012, 0.03, 0.026); inkS(g, L); }
  });
}
/** per-character face accessories that move with the face: glasses, mustache, blush (anchor = head centre) */
export function accTex(who: Who): PartTex {
  const L = LOOKS[who];
  return mk(`acc2:${who}`, 0.44, 0.32, 0.22, 0.16, 1200, (g) => {
    g.fillStyle = 'rgba(232,110,100,.14)'; for (const s of [-1, 1]) { g.beginPath(); ell(g, s * 0.128, 0.058, 0.03, 0.018); g.fill(); }
    if (L.mustache) { const P = () => { g.moveTo(0, 0.045); g.bezierCurveTo(-0.02, 0.03, -0.065, 0.03, -0.07, 0.065); g.quadraticCurveTo(-0.035, 0.062, 0, 0.07); g.quadraticCurveTo(0.035, 0.062, 0.07, 0.065); g.bezierCurveTo(0.065, 0.03, 0.02, 0.03, 0, 0.045); g.closePath(); };
      g.beginPath(); P(); fillInk(g, L.hair === '#dedbe4' ? '#bfbac6' : L.hair, 0.007); }
    if (L.glasses) { rawInk++; for (const s of [-1, 1]) {   /* v12: rawInk = plain solid ink rims (no ribbon/offset -> no grey double ring) */ g.beginPath(); g.arc(s * EX, 0.006, 0.043, 0, 7); g.lineWidth = 0.0105; g.strokeStyle = INK;   /* LINE-AGENT: RC rims ~12 % of rim diameter (was 0.0075) */ g.stroke(); g.fillStyle = 'rgba(255,255,255,.12)'; g.fill(); }
      g.beginPath(); g.moveTo(-EX + 0.043, 0.001); g.quadraticCurveTo(0, -0.011, EX - 0.043, 0.001); g.lineWidth = 0.009; g.stroke(); rawInk--; }   // LINE-AGENT: bridge (was 0.0065)
  });
}
// ---------- props ----------
/** wicker basket hanging from the hand (anchor = top of the handle) */
export function basketTex(): PartTex {
  return mk('basket', 0.4, 0.36, 0.2, 0.03, 900, (g) => {
    g.beginPath(); g.arc(0, 0.13, 0.12, Math.PI * 1.05, Math.PI * 1.95); g.lineWidth = 0.026; g.strokeStyle = INK; g.stroke(); g.lineWidth = 0.012; g.strokeStyle = '#a8703a'; g.stroke();
    for (const [x, y, r, c] of [[-0.07, 0.115, 0.045, '#e8483a'], [0.05, 0.1, 0.05, '#f2b234'], [-0.01, 0.1, 0.04, '#7aa04a'], [0.1, 0.12, 0.035, '#d0532f']] as [number, number, number, string][]) { g.beginPath(); g.arc(x, y, r, 0, 7); fillInk(g, c, 0.008); }
    g.beginPath(); g.moveTo(-0.07, 0.07); g.lineTo(-0.06, 0.045); g.lineWidth = 0.008; g.strokeStyle = INK; g.stroke();
    const P = () => { g.moveTo(-0.16, 0.13); g.lineTo(0.16, 0.13); g.lineTo(0.13, 0.3); g.quadraticCurveTo(0, 0.315, -0.13, 0.3); g.closePath(); };
    g.beginPath(); P(); g.fillStyle = '#c8914a'; g.fill();
    g.save(); g.beginPath(); P(); g.clip(); g.lineWidth = 0.006; g.strokeStyle = 'rgba(36,23,38,.45)';
    for (let y = 0.15; y < 0.31; y += 0.03) { g.beginPath(); for (let x = -0.16; x <= 0.16; x += 0.02) g.lineTo(x, y + Math.sin(x * 160) * 0.006); g.stroke(); }
    for (let x = -0.15; x < 0.16; x += 0.04) { g.beginPath(); g.moveTo(x, 0.13); g.lineTo(x * 0.85, 0.31); g.stroke(); } g.restore();
    celBand(g, P, 0.03, -0.01);
    g.beginPath(); P(); inkS(g, 0.01);
    g.beginPath(); g.rect(-0.17, 0.12, 0.34, 0.03); fillInk(g, '#a8703a', 0.008);
  });
}
export function sweatTex(): PartTex {
  return mk('sweat', 0.07, 0.1, 0.035, 0.02, 900, (g) => {
    g.beginPath(); g.moveTo(0, -0.008); g.quadraticCurveTo(0.03, 0.035, 0.018, 0.055); g.quadraticCurveTo(0, 0.07, -0.018, 0.055); g.quadraticCurveTo(-0.03, 0.035, 0, -0.008); g.closePath(); fillInk(g, '#9fd8f0', 0.007);
    g.beginPath(); ell(g, -0.007, 0.042, 0.005, 0.009); g.fillStyle = '#fff'; g.fill();
  });
}
```

## K14 — ricks-clips-studio/code/src/engine/chars_full/faceLight.ts

```text
// FACE-AGENT: per-frame FACE LIGHT (replaces the fixed v10 lilac crescent + hat-brim band baked into headTex).
// Measured on Ricks Clips (agents/face/REPORT.md): an RC face is a softly lit BALL, not a flat card with a cel band:
//  - day: core stays paper white (L* 98-100, neutral); only the outer ~0.3-0.4 R on the side AWAY from the light falls off,
//    softly (no hard terminator), to a cool lilac rim (L* ~89-92, a* +6, b* -4..-12)
//  - the shaded side follows the real light: it sits on the far side of the head from the sun / lamp in screen space
//  - a face standing in a cast shadow gets the shadow (RC even shows hard shadow edges across a face); dim scenes tint the
//    whole face (interior lamp: warm cream L* ~85-91 b* +14; night: lilac L* ~84-90 a* +17..22)
//  - hats: RC shows NO brim band on the forehead; here the brim throws a REAL (analytic) shadow, computed per frame from the
//    sun direction, kept soft and at reduced strength (penumbra grows with distance from the brim)
// Implementation: head + hat cards use a patched MeshLambertMaterial (only so three.js binds the sun's shadow map); the
// lighting itself is ours: sun direction -> card space in the vertex shader (follows camera orbit, head roll, mirror flip),
// sphere normal from the texture's head-centred UV, soft wrap ramp, shadow-map lookup, analytic brim shadow.
import * as THREE from 'three';
import {XV, type Tod} from '../look/look';

type M3 = [number, number, number];
/** linear multipliers on the painted face colour (computed from RC Lab targets, see REPORT.md). lit = sunlit core,
 *  rim = sunlit side's soft falloff, cast = face inside a cast shadow, castRim = its far rim. shape = [T0, T1, zMin, brimK] */
export const FACE_LIGHT: Record<Tod | 'night', {lit: M3; rim: M3; cast: M3; castRim: M3; shape: [number, number, number, number]}> = {
  // RC day: core L 98-100 neutral; rim L ~89 a +7 b -9; (no RC face in a day cast shadow in the sample: L 85 lilac keeps it readable)
  // self-shadow (rim) = cast shadow = Lab (83, 6.5, -9) at full shade (no sun either way); rim inside a cast shadow (74, 8.5, -12) -> measured outer bin ~89-90 after ink anti-aliasing and the grade (RC 89-92)
  // lit: RC day cores are neutral-warm white (a* ~0, b* +1.6..1.9); ours came out a* +1.5 b* -1.6 (lilac cast) -> warm it slightly
  day: {lit: [1.02, 1.02, 0.92], rim: [0.68, 0.62, 0.6], cast: [0.78, 0.73, 0.71], castRim: [0.66, 0.6, 0.58], shape: [-0.7, 0.5, 0.5, 0.5]},   // v16: warm-neutral shade (no purple), form 0.6. v15: wide soft ramp (v13 [-0.4, 0.2] read as a white half + purple half)
  // golden (estimated): warm-peach core, violet rim (RC golden shadows a* +19 b* -6)
  golden: {lit: [1.018, 0.944, 0.864], rim: [0.74, 0.6, 0.56], cast: [0.76, 0.64, 0.6], castRim: [0.62, 0.5, 0.48], shape: [-0.45, 0.05, 0.5, 0.5]},
  // RC practical-lamp interiors (rc6 / rc4_055 / rc7_021): whole face warm cream L ~90 b* +14, broader falloff (dL 11-19)
  workshop: {lit: [1.0, 0.96, 0.88], rim: [0.84, 0.74, 0.72], cast: [0.74, 0.66, 0.66], castRim: [0.6, 0.52, 0.55], shape: [-0.6, 0.35, 0.45, 0.5]},   // v14: lighter cream (v13 values read pink-grey / dirty)
  // RC night (rc2_035 / rc2_045): lilac-pink face L ~84-90 a* +17..22
  indoor: {lit: [1.02, 1.02, 0.92], rim: [0.68, 0.62, 0.6], cast: [0.78, 0.73, 0.71], castRim: [0.66, 0.6, 0.58], shape: [-0.7, 0.5, 0.5, 0.5]},   // engine v2: daylight interior = day face light
  night: {lit: [0.93, 0.92, 0.98], rim: [0.74, 0.72, 0.84], cast: [0.7, 0.68, 0.8], castRim: [0.6, 0.58, 0.72], shape: [-0.7, 0.5, 0.5, 0.5]},   // engine v2: cool moonlight, NOT purple (old night preset turned faces violet)
};
/** lamp used as the face key light in practical-lit interiors (Cart.tsx Lights: IN spot) */
const WORKSHOP_LAMP: M3 = [11.7, 2.3, -0.4];

const v3 = (a: M3) => new THREE.Vector3(...a);
/** shared uniforms of every face/hat material (values updated once per frame by setFaceLight) */
export const FACE_U = {
  fSun: {value: new THREE.Vector3(0.57, 0.59, 0.56)},      // world, toward the sun: set by setFaceLight every frame (same maths as Cart.tsx Lights)
  fLamp: {value: new THREE.Vector4(0, 0, 0, 0)},           // xyz world lamp position, w: 0 = sun direction, 1 = lamp
  fLitMul: {value: new THREE.Vector3(1, 1, 1)}, fRimMul: {value: v3(FACE_LIGHT.day.rim)},
  fCastMul: {value: v3(FACE_LIGHT.day.cast)}, fCastRimMul: {value: v3(FACE_LIGHT.day.castRim)},
  fShape: {value: new THREE.Vector4(...FACE_LIGHT.day.shape)},
  fFormK: {value: 0.5}, fDirK: {value: 0.6},   // v15
  fCastK: {value: 1},                                      // how much the scene's cast shadows darken faces (0..1)
  fDbg: {value: 0},
  fChinK: {value: 0.8},                                    // strength of the always-on chin falloff (RC: every face is darker underneath)
};
/** sun direction (unnormalised offset) exactly as Cart.tsx Lights builds it: preset sunOff, 'sunsweep' time-lapse swing sw (-1..1),
 *  test-only overrides exp fsx / fsy / fsz */
export const sunOffset = (sunOff: M3, sw = 0) => new THREE.Vector3((sunOff[0] + sw * 9) * XV('fsx', 1), (sunOff[1] - Math.abs(sw) * 3) * XV('fsy', 1), sunOff[2] * XV('fsz', 1));
/** per frame (call before the scene renders): time-of-day preset, blended toward night by the mood k (same k as setCharTint),
 *  and the world sun offset of this frame (sunOffset). The face light keeps its own copy of the sun (set here, before the scene
 *  renders) instead of reading PREM.premSunDir, which Lights only sets while the R3F tree renders. */
export function setFaceLight(tod: Tod, k = 0, sun?: THREE.Vector3) {
  if (sun) FACE_U.fSun.value.copy(sun).normalize();
  const a = FACE_LIGHT[tod], b = FACE_LIGHT.night, L = (x: M3, y: M3) => new THREE.Vector3(...x).lerp(new THREE.Vector3(...y), k);
  FACE_U.fLitMul.value.copy(L(a.lit, b.lit)); FACE_U.fRimMul.value.copy(L(a.rim, b.rim));
  FACE_U.fCastMul.value.copy(L(a.cast, b.cast)); FACE_U.fCastRimMul.value.copy(L(a.castRim, b.castRim));
  const s = a.shape; FACE_U.fShape.value.set(XV('fT0', s[0]), XV('fT1', s[1]), XV('fz', s[2]), XV('fbrim', s[3]));
  FACE_U.fCastK.value = XV('fcast', tod === 'workshop' ? 0.5 : 1); FACE_U.fChinK.value = XV('fchin', 0.75); FACE_U.fFormK.value = XV('fform', 0.7); FACE_U.fDirK.value = XV('fdir', 0.75); FACE_U.fDbg.value = XV('fdbg', 0);
  if (tod === 'workshop') FACE_U.fLamp.value.set(...WORKSHOP_LAMP, 1); else FACE_U.fLamp.value.set(0, 0, 0, 0);
}

/** card-space light for the LINES agent / anything else that needs it: x = card right (screen right for an unflipped
 *  character), y = up, z = toward the camera. Same maths as the shader (before the z clamp). dir = the rig's mirror (1/-1). */
export function lightInCard(charPos: M3 | THREE.Vector3, cam: THREE.Vector3, dir = 1, roll = 0, sunW: THREE.Vector3 = FACE_U.fSun.value): THREE.Vector3 {
  const p = Array.isArray(charPos) ? new THREE.Vector3(...charPos) : charPos;
  const yaw = Math.atan2(cam.x - p.x, cam.z - p.z);
  const lw = FACE_U.fLamp.value.w > 0.5 ? new THREE.Vector3(FACE_U.fLamp.value.x, FACE_U.fLamp.value.y, FACE_U.fLamp.value.z).sub(p).normalize() : sunW.clone().normalize();
  let x = dir * (lw.x * Math.cos(yaw) - lw.z * Math.sin(yaw)), y = lw.y;
  const z = lw.x * Math.sin(yaw) + lw.z * Math.cos(yaw);
  if (roll) { const c = Math.cos(-roll), s = Math.sin(-roll); [x, y] = [x * c - y * s, x * s + y * c]; }
  return new THREE.Vector3(x, y, z);
}
/** the same light with the face shader's frontal clamp (the direction the visible shade falls away from on the face) */
export function faceShadeDir(charPos: M3 | THREE.Vector3, cam: THREE.Vector3, dir = 1, roll = 0): THREE.Vector3 {
  const l = lightInCard(charPos, cam, dir, roll); l.z = Math.max(l.z, FACE_U.fShape.value.z); return l.normalize();
}

export type FaceDims = {w: number; h: number; ax: number; ay: number; rx: number; ry: number; kind: 'head' | 'hat'; brim?: {y: number; R: number}};
const VERT_PARS = /* glsl */`
uniform vec3 premSunDir;
uniform vec4 fLamp;
varying vec3 vFL;
`;
const VERT_MAIN = /* glsl */`
  {
    vec3 fwp = (modelMatrix * vec4(transformed, 1.0)).xyz;
    vec3 fLw = normalize(mix(premSunDir, normalize(fLamp.xyz - fwp), fLamp.w));
    vec3 fcX = normalize(modelMatrix[0].xyz), fcY = normalize(modelMatrix[1].xyz), fcZ = normalize(cross(modelMatrix[0].xyz, modelMatrix[1].xyz));
    // mirrored cards (rig dir = -1) flip x only: keep z toward the viewer
    if (dot(fcZ, normalize(modelMatrix[2].xyz)) < 0.0) fcZ = -fcZ;
    vFL = vec3(dot(fLw, fcX), dot(fLw, fcY), dot(fLw, fcZ));
  }
`;
const FRAG_PARS = /* glsl */`
uniform vec3 fLitMul, fRimMul, fCastMul, fCastRimMul;
uniform vec4 fShape, fHead, fR, fBrim;
uniform float fCastK, fChinK, fDbg, fFormK, fDirK;
varying vec3 vFL;
`;
const FRAG_MAIN = /* glsl */`
  {
    // head-local coordinates in head radii (x right, y up) from the texture's head-centred anchor
    vec2 fcm = vec2(vMapUv.x * fHead.x - fHead.z, (1.0 - vMapUv.y) * fHead.y - fHead.w);
    vec2 fhu = vec2(fcm.x / fR.x, -fcm.y / fR.y);
    vec3 fL = normalize(vec3(vFL.xy, max(vFL.z, fShape.z)));
    vec3 fn;
    if (fR.z < 0.5) { float r2 = dot(fhu, fhu); fn = r2 < 1.0 ? vec3(fhu, sqrt(1.0 - r2)) : normalize(vec3(fhu, 0.0)); }
    else { float u = clamp(fhu.x / 1.45, -1.0, 1.0); fn = normalize(vec3(u, 0.45, sqrt(max(1.0 - u * u, 0.0)))); }   // hat: crown ~ upright cylinder
    float fLit = 1.0 - fDirK * (1.0 - smoothstep(fShape.x, fShape.y, dot(fn, fL)));   // v15: softer, weaker directional side
    // v15 RC 'ball' form: every face darkens softly toward its rim (more at the bottom and away from the light), even in frontal light
    if (fR.z < 0.5) { float fr = length(fhu - vec2(fL.x, fL.y) * 0.22 - vec2(0.0, 0.12)); fLit = min(fLit, 1.0 - fFormK * smoothstep(0.1, 0.9, fr)); }
    fLit = max(fLit, 0.35);   // v15: never a dark half-face (backlit faces stay mostly light, like RC)
    // RC: the chin / underside is always in the soft falloff (sky light comes from above), whatever the sun does
    if (fR.z < 0.5) fLit = min(fLit, 1.0 - fChinK * (1.0 - smoothstep(-1.0, -0.05, fn.y)));   // v19: much wider, softer chin fade (v18 -0.8..-0.38 drew a thin line under the jaw)
    // scene cast shadow (sun shadow map) at this point of the card
    float fVis = 1.0;
    #if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
      DirectionalLightShadow fds = directionalLightShadows[ 0 ];
      fVis = getShadow( directionalShadowMap[ 0 ], fds.shadowMapSize, fds.shadowIntensity, fds.shadowBias, fds.shadowRadius, vDirectionalShadowCoord[ 0 ] );
    #endif
    fVis = mix(1.0, fVis, fCastK);
    // hat brim: a disc of radius R at height y (head units) throws a real shadow onto the ball; soft penumbra grows with distance
    float fOcc = 0.0;
    if (fBrim.z > 0.5 && fR.z < 0.5 && fhu.y < fBrim.x && fL.y > 0.05) {
      float r2 = dot(fhu, fhu), fz = sqrt(max(1.0 - r2, 0.0));
      float t = (fBrim.x - fhu.y) / fL.y;
      vec2 fh = vec2(fhu.x + t * fL.x, fz + t * fL.z);
      float pen = 0.06 + 0.22 * t;
      fOcc = 1.0 - smoothstep(fBrim.y - pen, fBrim.y + pen * 0.5, length(fh));
    }
    // ...plus the sky light the brim takes away: a soft gradient right under the brim (no edge), always on
    float fAO = 0.0;
    if (fBrim.z > 0.5 && fR.z < 0.5) fAO = 1.0 - smoothstep(0.12, 0.55, fBrim.x - fhu.y);
    float fSun = fVis * (1.0 - fOcc * fShape.w) * (1.0 - fAO * fBrim.w);
    vec3 fInSun = mix(fRimMul, fLitMul, fLit), fInShade = mix(fCastRimMul, fCastMul, fLit);
    outgoingLight = diffuseColor.rgb * mix(fInShade, fInSun, fSun);
    if (fDbg > 0.5) outgoingLight = fDbg > 1.5 ? normalize(vFL) * 0.5 + 0.5 : vec3(fVis, 1.0 - fOcc, fLit);
    #if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
      if (fDbg > 2.5) outgoingLight = fract(vDirectionalShadowCoord[ 0 ].xyz * vec3(20.0, 20.0, 50.0));   // fdbg=3: shadow-map coordinates (stripes)
    #endif   // debug view (exp fdbg=1): R = sun visibility, G = brim, B = ramp; fdbg=2: card-space light
  }
`;

/** face / hat card material: same inputs as the old MeshBasicMaterial (map, alpha test, double side, toneMapped) */
export function faceMaterial(map: THREE.Texture, d: FaceDims, toneMapped: boolean): THREE.MeshLambertMaterial {
  const m = new THREE.MeshLambertMaterial({map, alphaTest: 0.5, alphaToCoverage: true, side: THREE.DoubleSide, toneMapped});
  const own = {
    fHead: {value: new THREE.Vector4(d.w, d.h, d.ax, d.ay)},
    fR: {value: new THREE.Vector4(d.rx, d.ry, d.kind === 'hat' ? 1 : 0, 0)},
    fBrim: {value: new THREE.Vector4(d.brim?.y ?? 0, d.brim?.R ?? 0, d.brim ? 1 : 0, XV('fao', 0.3))},   // w: strength of the under-brim sky occlusion
  };
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, own, {premSunDir: FACE_U.fSun, fLamp: FACE_U.fLamp, fLitMul: FACE_U.fLitMul, fRimMul: FACE_U.fRimMul,
      fCastMul: FACE_U.fCastMul, fCastRimMul: FACE_U.fCastRimMul, fShape: FACE_U.fShape, fCastK: FACE_U.fCastK, fChinK: FACE_U.fChinK, fFormK: FACE_U.fFormK, fDirK: FACE_U.fDirK, fDbg: FACE_U.fDbg});
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + VERT_PARS)
      .replace('#include <project_vertex>', '#include <project_vertex>\n' + VERT_MAIN);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\n' + FRAG_PARS)
      .replace('#include <opaque_fragment>', FRAG_MAIN + '\n#include <opaque_fragment>');
  };
  m.customProgramCacheKey = () => 'faceLight1';
  return m;
}
```

## K15 — ricks-clips-studio/code/src/engine/chars_full/rig.tsx

```text
// Cut-out character RIG + frame-driven animation library (deterministic: everything is a pure function of the frame).
// Hierarchy:  root(yaw to camera, flip, squash) > hips(ground-solved) > legs(thigh>shin>foot)
//                                               > torso(lean/tilt) > body, arms(upper>fore>hand>prop), neck>head>face/hat
// Limbs use an ink layer + fill layer per segment (all inks below all fills) so joints read as one continuous stroke.
import React from 'react';
import * as THREE from 'three';
import {faceMaterial, type FaceDims} from './faceLight';   // FACE-AGENT
import {CART_K, SHAPES, SK, LOOKS, FACE, Who, View, Expr, Vis, HandK, EXPR, PartTex, InkFill, limbTex, handTex, footTex, bodyTex, headTex, hatTex, eyesTex, browsTex, mouthTex, accTex, basketTex, sweatTex, setInkFlip} from './charparts';   // LINE-AGENT: setInkFlip

type V3 = [number, number, number];
export type ActName = 'idle' | 'walk' | 'talk' | 'push' | 'point' | 'cross' | 'flex' | 'shrug' | 'slump' | 'bounce' | 'cheer' | 'tired' | 'tiredWalk'
  | 'wink' | 'lookSide' | 'think' | 'present' | 'proud' | 'eureka' | 'pull' | 'wave';
export type PersonP = {
  who: Who; p: V3; act?: ActName; expr?: Expr;
  from?: {act: ActName; expr?: Expr}; k?: number;     // cross-fade from a previous action (k: 0 = from, 1 = act)
  lf?: number;                                         // frames since `act` started (pop-in gestures)
  talk?: boolean; view?: View | 'auto'; dir?: 1 | -1; look?: number; turn?: number; pace?: number; seed?: number;
  basket?: boolean; sweat?: boolean; pointUp?: boolean;
  /** seated on a chair (front: thighs foreshortened; side: thighs forward), hip at ~0.5 m */
  sit?: boolean;
  /** background extra (culled far from camera) / sitting inside a car (checker: exempt from person-car overlap) */
  bg?: boolean; inCar?: boolean;
  /** cart held with both hands: world cart centre p, yaw ry (handle at local x=-0.3), scale sc, id = index in carts[], k = grip weight 0..1 */
  hold?: {p: V3; ry: number; sc?: number; id?: number; k?: number};
  /** FACES: gaze target - a world point (scene partner's position / prop) or 'cam' (addressing the viewer). Drives pupils, a 3/4 face
   *  turn (features slide 10-20 % HW toward it) and a head roll. Explicit `look` / `turn` still win. */
  gaze?: V3 | 'cam';
};
/** pick the action for a local frame from a list of [startFrame, act, expr]; cross-fades over `fade` frames */
export function seq(lf: number, list: [number, ActName, Expr?][], fade = 6): Pick<PersonP, 'act' | 'expr' | 'from' | 'k' | 'lf'> {
  let i = 0; while (i + 1 < list.length && list[i + 1][0] <= lf) i++;
  const [a, act, expr] = list[i], prev = i > 0 ? list[i - 1] : null;
  return {act, expr, lf: lf - a, from: prev ? {act: prev[1], expr: prev[2]} : undefined, k: prev ? cl((lf - a) / fade) : 1};
}

// ---------- math ----------
const TAU = Math.PI * 2;
const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sm = (t: number) => { t = cl(t); return t * t * (3 - 2 * t); };
const backOut = (t: number) => { t = cl(t); const c = 1.9; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
const hash = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const pos = (x: number) => Math.max(0, x);
/** 2-bone IK in the limb's "+x side" frame. Returns [upper rotation, elbow rotation]; bend +1 = elbow on the CCW side */
function ik(tx: number, ty: number, sx: number, sy: number, L1: number, L2: number, bend: 1 | -1): [number, number] {
  const dx = tx - sx, dy = ty - sy, d = cl(Math.hypot(dx, dy), Math.abs(L1 - L2) + 1e-3, L1 + L2 - 1e-3);
  const base = Math.atan2(dx, -dy);
  const A = Math.acos(cl((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1));
  const B = Math.acos(cl((L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2), -1, 1));
  return [base + bend * A, -bend * (Math.PI - B)];
}

// ---------- pose ----------
type Arm = [number, number, number];          // shoulder, elbow, wrist. front/back: + = outward/upward (mirrored per side); side: + = forward
type Leg = [number, number, number, number];  // hip, knee, ankle, lift (front-view foreshortening 0..1)
export type Pose = {
  x: number; y: number; sq: number; lean: number; tilt: number; tsy: number; sh: number;
  hd: number; hy: number; turn: number; look: number; lookY: number; brow: number; hat: number;
  aL: Arm; aR: Arm; lL: Leg; lR: Leg; stL: number; stR: number; hL: HandK; hR: HandK;
  expr: Expr; vis: Vis; blink: boolean; sweat: number; swing: number;
};
const NUM: (keyof Pose)[] = ['x', 'y', 'sq', 'lean', 'tilt', 'tsy', 'sh', 'hd', 'hy', 'turn', 'look', 'lookY', 'brow', 'hat', 'stL', 'stR', 'sweat', 'swing'];
const base = (): Pose => ({x: 0, y: 0, sq: 1, lean: 0, tilt: 0, tsy: 1, sh: 0, hd: 0, hy: 0, turn: 0, look: 0, lookY: 0, brow: 0, hat: 0,
  aL: [0.08, 0.06, 0], aR: [0.08, 0.06, 0], lL: [0.03, 0, 0, 0], lR: [0.03, 0, 0, 0], stL: 1, stR: 1, hL: 'fist', hR: 'fist', expr: 'neutral', vis: 'M', blink: false, sweat: 0, swing: 0});
function blend(a: Pose, b: Pose, k: number): Pose {
  const o = {...(k < 0.5 ? a : b)} as Pose;
  for (const n of NUM) (o as any)[n] = lerp(a[n] as number, b[n] as number, k);
  const la = <T extends number[]>(x: T, y: T) => x.map((v, i) => lerp(v, y[i], k)) as T;
  o.aL = la(a.aL, b.aL); o.aR = la(a.aR, b.aR); o.lL = la(a.lL, b.lL); o.lR = la(a.lR, b.lR);
  return o;
}

type Ctx = {f: number; t: number; lf: number; s: number; view: View; pace: number; dir: number; pointUp: boolean; scale: number};
const blinkAt = (f: number, s: number) => {
  const per = 78 + Math.floor(hash(s * 3.1) * 64), ph = (f + Math.floor(hash(s + 9) * per)) % per, cyc = Math.floor((f + Math.floor(hash(s + 9) * per)) / per);
  return ph < 3 || (hash(cyc * 1.7 + s) > 0.65 && ph >= 6 && ph < 8);
};
// hands-to-target helpers (front view, torso frame relative to hips)
const armIK = (tx: number, ty: number, bend: 1 | -1, side: View = 'front'): Arm => {
  const sx = side === 'side' ? 0.02 : SK.SX; const [a, b] = ik(tx, ty, sx, SK.SY, SK.UA, SK.FA, bend); return [a, b, 0];
};
const HIP_HAND: Arm = armIK(0.2, 0.03, 1);

function legSide(ph: number, amp: number, knee = 0.9): Leg {
  const th = amp * Math.sin(ph), sw = pos(Math.cos(ph));
  return [th, -(0.05 + knee * sw * sw), -0.45 * pos(-Math.sin(ph)) * pos(Math.cos(ph) + 0.2), 0];
}
const legFront = (ph: number, lift = 0.3): Leg => [0.035, 0, 0, lift * Math.pow(pos(Math.cos(ph)), 2)];

function idle(c: Ctx): Pose {
  const p = base(), t = c.t, s = c.s;
  const br = Math.sin((TAU * t) / 3.3 + s), ws = Math.sin((TAU * t) / 6.4 + s * 2.3);
  p.tsy = 1 + 0.014 * br; p.sh = 0.005 * br; p.hy = 0.004 * br;
  p.x = 0.01 * ws; p.tilt = -0.02 * ws; p.hd = 0.03 * Math.sin((TAU * t) / 4.7 + s * 1.7) + 0.02 * ws;
  const la = Math.sin((TAU * t) / 3.3 + s - 0.7);           // arms follow the breath with a lag
  p.aL = [0.09 + 0.02 * la, 0.08 + 0.02 * la, 0]; p.aR = [0.09 + 0.02 * la, 0.08 + 0.02 * la, 0];
  p.lL = [0.035, 0, 0, 0.035 * pos(ws)]; p.lR = [0.035, 0, 0, 0.035 * pos(-ws)];
  if (c.view === 'side') { p.lL = [0.06, -0.06, 0, 0]; p.lR = [-0.05 + 0.02 * ws, -0.04, 0, 0]; p.aL = [-0.08, 0.15, 0]; p.aR = [0.06 + 0.02 * la, 0.18, 0]; }
  const g = Math.floor((c.f + s * 40) / 70); p.look = (hash(g + s) - 0.5) * 0.8 * (hash(g * 3 + s) > 0.5 ? 1 : 0);   // occasional glances
  p.blink = blinkAt(c.f, s);
  return p;
}
function walk(c: Ctx, amp = 1, pace = c.pace): Pose {
  const p = idle(c), ph = TAU * pace * c.t + c.s * 2;
  p.look = 0;
  if (c.view === 'side') {
    p.lR = legSide(ph, 0.44 * amp); p.lL = legSide(ph + Math.PI, 0.44 * amp);
    p.aR = [-0.55 * amp * Math.sin(ph - 0.3), 0.18 + 0.45 * pos(-Math.sin(ph - 0.7)), 0];
    p.aL = [0.55 * amp * Math.sin(ph - 0.3), 0.18 + 0.45 * pos(Math.sin(ph - 0.7)), 0];
    p.lean = 0.06 * amp; p.hd = -0.035 * Math.sin(2 * ph - 0.9);
  } else {
    p.lR = legFront(ph, 0.3 * amp); p.lL = legFront(ph + Math.PI, 0.3 * amp);
    p.x = 0.018 * Math.sin(ph); p.tilt = -0.035 * Math.sin(ph);
    p.aR = [0.12 + 0.07 * Math.sin(ph - 0.3), 0.22 + 0.18 * Math.sin(ph + 0.2), 0]; p.aL = [0.12 - 0.07 * Math.sin(ph - 0.3), 0.22 - 0.18 * Math.sin(ph + 0.2), 0];
    p.hd = 0.045 * Math.sin(ph - 0.6);
  }
  p.y = 0.014 * amp * pos(Math.cos(2 * ph));           // spring at the passing position
  p.hat = 0.012 * Math.sin(2 * ph - 1.5);             // hat lags the head bob (follow-through)
  p.hy = -0.006 * Math.cos(2 * ph - 0.8);
  p.tsy = 1 + 0.018 * Math.cos(2 * ph + 0.4);
  return p;
}
const ACTS: Record<ActName, (c: Ctx) => Pose> = {
  idle,
  walk: (c) => walk(c),
  pull: (c) => { const p = walk(c); if (c.view !== 'side') { p.aR = [0.42, -0.08, 0]; p.hR = 'fist'; } else p.aL = [-0.7, 0.1, 0]; return p; },
  talk: (c) => {
    const p = idle(c), B = 16, q = c.f + c.s * 7, bi = Math.floor(q / B), bt = (q % B) / B;
    const G: [number, number][] = [[0.35, 1.3], [0.65, 1.75], [0.25, 0.8], [0.5, 1.05], [0.8, 2.0], [0.4, 1.55]];
    const g0 = G[Math.floor(hash(bi - 1 + c.s) * G.length)], g1 = G[Math.floor(hash(bi + c.s) * G.length)], e = backOut(bt * 2.4);
    p.aR = [lerp(g0[0], g1[0], e), lerp(g0[1], g1[1], e), 0.25]; p.hR = 'open';
    const h2 = Math.sin(q * 0.11); p.aL = h2 > 0.3 ? HIP_HAND : [0.2 + 0.15 * pos(Math.sin(q * 0.17)), 0.6 + 0.6 * pos(Math.sin(q * 0.17)), 0]; p.hL = h2 > 0.3 ? 'fist' : 'open';
    p.lean = 0; p.tilt += 0.02 * Math.sin(q * 0.09);
    return p;
  },
  push: (c) => {
    const p = walk(c, 0.9), hy = (1.05 / c.scale) - (SK.T + SK.S + SK.FH);   // FACES: handle height relative to the (shorter) hip
    if (c.view === 'side') { p.aR = armIK(0.36, hy, -1, 'side'); p.aL = armIK(0.34, hy + 0.01, -1, 'side'); p.lean = 0.13; }
    else if (c.view === 'front') { p.aR = armIK(0.13, 0.27, 1); p.aL = armIK(0.13, 0.27, 1); p.tilt *= 0.5; }
    else { p.aR = armIK(0.16, 0.3, 1); p.aL = armIK(0.16, 0.3, 1); }
    p.hd *= 0.6; p.hR = p.hL = 'fist'; return p;
  },
  point: (c) => {
    const p = idle(c), e = backOut(c.lf / 9), jab = 0.07 * Math.pow(pos(Math.sin(c.f * 0.26 + c.s)), 6);
    p.aR = c.pointUp ? [2.75 * e + jab, 0.05, 0] : [1.52 * e + jab, 0.04 + 0.1 * (1 - e), 0]; p.hR = 'point';
    p.aL = HIP_HAND; p.turn = 0.25 * e; p.look = 0.8 * e; p.tilt -= 0.03 * e; p.brow = 0.008;
    return p;
  },
  cross: (c) => {
    const p = idle(c), e = sm(c.lf / 8);
    p.aR = blendArm(p.aR, armIK(-0.11, 0.24, 1), e); p.aL = blendArm(p.aL, armIK(-0.08, 0.21, 1), e);
    p.hd = 0.07 + 0.02 * Math.sin(c.t * 2); p.tilt = 0.025;
    p.lR = [0.06, 0, 0, 0.07 * Math.pow(pos(Math.sin(c.f * 0.55)), 2)];   // impatient foot tap
    return p;
  },
  flex: (c) => {
    const p = idle(c), e = backOut(c.lf / 8), pumpL = Math.pow(pos(Math.sin(c.f * 0.2)), 2), pumpR = Math.pow(pos(Math.sin(c.f * 0.2 + Math.PI)), 2);
    p.aL = blendArm(p.aL, [1.4 + 0.08 * pumpL, 1.9 - 0.25 * pumpL, 0], e); p.aR = blendArm(p.aR, [1.4 + 0.08 * pumpR, 1.9 - 0.25 * pumpR, 0], e);
    p.tilt = 0.04 * (pumpL - pumpR); p.tsy = 1.03 + 0.015 * (pumpL + pumpR); p.hd = -0.05 * (pumpL - pumpR);
    p.lL = [0.12, 0, 0, 0]; p.lR = [0.12, 0, 0, 0]; p.y = 0.008 * (pumpL + pumpR);
    return p;
  },
  shrug: (c) => {
    const p = idle(c), u = (c.lf % 40) / 40, k = sm(u / 0.2) * (1 - sm((u - 0.7) / 0.25));
    p.sh = 0.045 * k; p.hy = -0.03 * k; p.hd = 0.13 * k; p.brow = 0.02 * k;
    p.aL = [0.35 + 0.3 * k, 0.4 + 1.0 * k, 0.3]; p.aR = [0.35 + 0.3 * k, 0.4 + 1.0 * k, 0.3]; p.hL = p.hR = 'open';
    return p;
  },
  slump: (c) => {
    const p = idle(c), sigh = Math.pow(pos(Math.sin((TAU * c.t) / 2.8 + c.s)), 4);
    p.tsy = 0.96 + 0.025 * sigh; p.sh = -0.025 + 0.02 * sigh; p.hy = -0.03; p.lookY = -0.025; p.hd = 0.05;
    p.aL = [0.02, 0.03, 0]; p.aR = [0.02, 0.03, 0]; p.stL = p.stR = 1.05;
    p.lL = [0.04, 0, 0, 0.05]; p.lR = [0.04, 0, 0, 0.05]; p.tilt = 0.02 * Math.sin(c.t);
    return p;
  },
  bounce: (c) => {
    const p = idle(c), P = 17, u = ((c.f + c.s * 5) % P) / P, air = u < 0.72 ? Math.sin((Math.PI * u) / 0.72) : 0, land = u >= 0.72 ? Math.sin((Math.PI * (u - 0.72)) / 0.28) : 0;
    p.y = 0.13 * air; p.sq = 1 + 0.07 * air - 0.12 * land;
    const arm = 2.35 + 0.25 * Math.sin(TAU * u - 0.8);           // arms lag the body (overlap)
    p.aL = [arm, 0.25 + 0.2 * land, 0]; p.aR = [arm, 0.25 + 0.2 * land, 0]; p.hL = p.hR = 'open';
    p.lL = [0.06, 0, 0, 0.18 * air]; p.lR = [0.06, 0, 0, 0.18 * air]; p.hat = 0.025 * land; p.brow = 0.012;
    return p;
  },
  cheer: (c) => {
    const p = idle(c), w = Math.sin(c.f * 0.4 + c.s), e = backOut(c.lf / 8);
    p.aL = blendArm(p.aL, [2.5 + 0.12 * w, 0.3, 0], e); p.aR = blendArm(p.aR, [2.5 - 0.12 * w, 0.3, 0], e); p.hL = p.hR = 'open';
    p.y = 0.02 * pos(Math.sin(c.f * 0.4)); p.hd = 0.05 * w; return p;
  },
  tired: (c) => {
    const p = idle(c), pant = Math.sin((TAU * c.t) / 1.05 + c.s);
    p.tsy = 0.98 + 0.026 * pant; p.sh = 0.012 * pant - 0.02; p.hy = -0.02 + 0.008 * pant;
    p.aR = [0.0, 0.0, 0]; p.stR = 1.16; p.aL = [0.05, 0.04, 0]; p.stL = 1.04;
    p.tilt = -0.1 + 0.01 * Math.sin(c.t * 1.7); p.hd = 0.13; p.lookY = -0.012; p.x = -0.02 + 0.008 * Math.sin((TAU * c.t) / 1.6);
    p.lL = [0.06, 0, 0, 0.06]; p.lR = [0.02, 0, 0, 0.02]; p.sweat = 1; p.swing = 0.04 * Math.sin((TAU * c.t) / 1.6 + 1);
    if (c.view === 'side') { p.lean = 0.12; p.tilt = 0; p.hd = -0.1; p.aR = [-0.04, 0, 0]; p.lL = [0.05, -0.12, 0, 0]; p.lR = [-0.05, -0.12, 0, 0]; }
    return p;
  },
  tiredWalk: (c) => {
    const pace = c.pace * 0.62, p = walk(c, 0.72, pace), ph = TAU * pace * c.t + c.s * 2;
    p.tsy = 0.98 + 0.02 * Math.cos(2 * ph); p.sweat = 1; p.stR = 1.16; p.lookY = -0.015;
    if (c.view === 'side') { p.lean = 0.17; p.hd = -0.12 - 0.03 * Math.sin(2 * ph); p.aR = [-0.12 + 0.05 * Math.sin(ph), 0.02, 0]; p.aL = [0.3 * Math.sin(ph - 0.3), 0.15, 0]; }
    else { p.tilt = -0.09 + 0.03 * Math.sin(ph); p.hd = 0.12; p.aR = [0.0, 0.0, 0]; }
    p.swing = 0.12 * Math.sin(ph - 0.8);                 // basket swings behind the step
    p.y *= 0.4; return p;
  },
  wink: (c) => {
    const p = idle(c), e = backOut(c.lf / 7);
    p.aR = blendArm(p.aR, [0.8, 1.55, 0], e); p.hR = e > 0.4 ? 'thumb' : 'fist'; p.aL = HIP_HAND;
    p.hd = 0.11 * sm(c.lf / 6) + 0.02 * Math.sin(c.t * 2); p.turn = 0.12; p.look = 0.25; p.tilt = 0.03;
    p.y = 0.03 * Math.sin(Math.PI * cl(c.lf / 7)) * (c.lf < 7 ? 1 : 0);
    return p;
  },
  lookSide: (c) => { const p = idle(c), d = c.dir; p.turn = 0.4 * d; p.look = 0.9 * d; p.hd = -0.05 * d + 0.02 * Math.sin(c.t * 1.3); return p; },
  think: (c) => {
    const p = idle(c), e = sm(c.lf / 8);
    p.aR = blendArm(p.aR, armIK(0.04, SK.NECK + SK.HC - SK.RY * 0.92, 1), e); p.aL = blendArm(p.aL, armIK(-0.13, 0.17, 1), e);
    p.hd = 0.09 + 0.025 * Math.sin(c.f * 0.15); p.look = 0.7; p.lookY = 0.012; p.turn = 0.12;
    return p;
  },
  present: (c) => {
    const p = idle(c), e = backOut(c.lf / 9), w = Math.sin(c.f * 0.18 + c.s);
    p.aL = blendArm(p.aL, [1.05 + 0.08 * w, 0.5, 0.2], e); p.aR = blendArm(p.aR, [1.05 - 0.08 * w, 0.5, 0.2], e); p.hL = p.hR = 'open';
    p.tsy = 1.02; p.hd = 0.06 * w; p.y = 0.04 * Math.sin(Math.PI * cl(c.lf / 9)) * (c.lf < 9 ? 1 : 0);
    return p;
  },
  proud: (c) => {
    const p = idle(c), b = pos(Math.sin((TAU * c.t) / 1.3 + c.s));
    p.aL = HIP_HAND; p.aR = HIP_HAND; p.tsy = 1.03 + 0.01 * b; p.y = 0.012 * b; p.hd = 0.06; p.lL = [0.09, 0, 0, 0]; p.lR = [0.09, 0, 0, 0];
    return p;
  },
  eureka: (c) => {
    const p = idle(c), e = backOut(c.lf / 7);
    p.aR = blendArm(p.aR, [2.95, 0.05, 0], e); p.hR = 'point'; p.aL = HIP_HAND;
    p.y = 0.09 * Math.sin(Math.PI * cl(c.lf / 9)) * (c.lf < 9 ? 1 : 0); p.sq = 1 + 0.06 * Math.sin(Math.PI * cl(c.lf / 9));
    p.lookY = 0.015; p.look = 0.4; p.brow = 0.015; p.hat = 0.03 * Math.sin(Math.PI * cl((c.lf - 4) / 8));
    return p;
  },
  wave: (c) => { const p = idle(c), e = backOut(c.lf / 8); p.aR = blendArm(p.aR, [2.3, 0.35 + 0.4 * Math.sin(c.f * 0.55), 0], e); p.hR = 'open'; p.hd = 0.05; return p; },
};
function blendArm(a: Arm, b: Arm, k: number): Arm { return [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)]; }


/** both hands on the cart handle bar (world), solved per view by 2-bone IK; weight c.hold.k blends from the action's own arms */
function applyGrip(p: Pose, c: PersonP, view: View, dir: number, cam: THREE.Vector3, S: number) {
  const yaw = Math.atan2(cam.x - c.p[0], cam.z - c.p[2]), h = c.hold!, sc = (h.sc ?? 1) * CART_K, k = h.k ?? 1; if (k <= 0) return;
  const side = view === 'side', sq = Math.sqrt(p.sq), sx = dir * S / sq, sy = S * p.sq;
  const drop = (l: Leg) => SK.T * (1 - l[3]) * Math.cos(l[0]) + SK.S * Math.cos(l[0] + l[1]) + SK.FH;
  const hipY = Math.max(drop(p.lL), drop(p.lR)) + p.y, tr = -p.lean + p.tilt;
  const right = [Math.cos(yaw), -Math.sin(yaw)], r = h.ry;
  const hx = h.p[0] - 0.3 * sc * Math.cos(r), hz = h.p[2] + 0.3 * sc * Math.sin(r), bz = [Math.sin(r), Math.cos(r)];
  const local = (t: number): [number, number] => {
    let wx = hx + bz[0] * t * sc, wz = hz + bz[1] * t * sc, wy = 1.0 * sc;
    // billboard parallax: slide the handle point along the camera ray onto the character's (vertical) plane -> hand and bar coincide on screen
    const nx = Math.sin(yaw), nz = Math.cos(yaw), den = (wx - cam.x) * nx + (wz - cam.z) * nz;
    if (Math.abs(den) > 1e-4) { const k2 = Math.min(3, Math.max(0.3, ((c.p[0] - cam.x) * nx + (c.p[2] - cam.z) * nz) / den)); wx = cam.x + (wx - cam.x) * k2; wz = cam.z + (wz - cam.z) * k2; wy = cam.y + (wy - cam.y) * k2; }
    wx -= c.p[0]; wz -= c.p[2];
    const x = (wx * right[0] + wz * right[1]) / sx - p.x, y = (wy + 0.03) / sy - hipY;
    return [x * Math.cos(-tr) - y * Math.sin(-tr), x * Math.sin(-tr) + y * Math.cos(-tr)];
  };
  let a = local(-0.12), b = local(0.12);
  if (a[0] > b[0]) [a, b] = [b, a];                       // a = left-most (screen), b = right-most
  if (side) { a = b = local(0); }
  const solve = (t: [number, number], s: number, shx: number, st: number): Arm => {
    const [u, e] = ik(s * t[0], t[1], s * shx, SK.SY * p.tsy + p.sh, SK.UA * st, SK.FA * st, side ? -1 : 1); return [u, e, 0];
  };
  const hL = solve(a, side ? 1 : -1, side ? -0.025 : -SK.SX, p.stL), hR = solve(b, 1, side ? 0.02 : SK.SX, p.stR);
  p.aL = blendArm(p.aL, hL, k); p.aR = blendArm(p.aR, hR, k); p.hL = p.hR = 'fist';
}

/** § K40 v1.1 CARRY: a carried basket never goes into the floor. If the hanging hand would put the basket bottom (hand - 0.34,
 *  same point as camera.charPts basket) below 2 cm, the carrying arm bends (2-bone IK) to lift the hand just enough. */
function applyCarry(p: Pose, c: PersonP, view: View, S: number) {
  const side = view === 'side', sy = S * p.sq, tr = -p.lean + p.tilt;
  const drop = (l: Leg) => SK.T * (1 - l[3]) * Math.cos(l[0]) + SK.S * Math.cos(l[0] + l[1]) + SK.FH;
  const hipY = Math.max(drop(p.lL), drop(p.lR)) + p.y;
  const rot = (x: number, y: number, a: number): [number, number] => [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)];
  const shx = side ? 0.02 : SK.SX, shY = SK.SY * p.tsy + p.sh, a = p.aR, st = p.stR;
  // FK of the right hand (hip-relative, same as camera.charPts)
  const sh = rot(shx, shY, tr); let ang = tr + a[0];
  const el = rot(0, -SK.UA * st, ang); ang += a[1];
  const wr = rot(0, -SK.FA * st, ang); ang += a[2];
  const hd = rot(0, -0.035, ang);
  const hx = sh[0] + el[0] + wr[0] + hd[0], hy = hipY + sh[1] + el[1] + wr[1] + hd[1];
  const need = 0.34 + (0.02 - c.p[1]) / sy;
  if (hy >= need) return;
  // target wrist point in the torso frame, relative to the hips
  const ty = need + 0.035 - hipY, t = rot(hx, ty, -tr);
  const [u, e] = ik(t[0], t[1], shx, shY, SK.UA * st, SK.FA * st, side ? -1 : 1);
  p.aR = [u, e, 0];
}

function viseme(f: number, s: number): Vis {
  const k = Math.floor((f + s * 5) / 3), h = hash(k * 7.13 + s);
  if (Math.floor((f + s * 11) / 3) % 6 === 5) return 'M';
  return h < 0.12 ? 'M' : h < 0.55 ? 'A' : h < 0.8 ? 'E' : 'O';
}
export function computePose(c: PersonP, f: number, view: View, dir: number, cam?: THREE.Vector3): Pose {
  const L = LOOKS[c.who], s = c.seed ?? (c.who.length * 1.37 + c.p[0] * 3.1 + c.p[2] * 1.7);
  const ctx: Ctx = {f, t: f / 30, lf: c.lf ?? f, s, view, pace: c.pace ?? 1.45, dir, pointUp: !!c.pointUp, scale: L.scale ?? 1};
  let p = ACTS[c.act ?? 'idle'](ctx); p.expr = c.expr ?? 'neutral';
  if (c.from && (c.k ?? 1) < 1) {
    const q = ACTS[c.from.act]({...ctx, lf: 999}); q.expr = c.from.expr ?? p.expr;
    p = blend(q, p, sm(c.k ?? 1));
  }
  if (c.talk) { p.vis = viseme(f, s); p.hd += 0.03 * Math.sin(f * 0.37 + s); p.hy += 0.005 * Math.abs(Math.sin(f * 0.5 + s)); p.brow += 0.012 * Math.pow(pos(Math.sin(f * 0.21 + s)), 3); }
  if (c.hold && cam) applyGrip(p, c, view, dir, cam, L.scale ?? 1);
  if (c.basket && !c.hold) applyCarry(p, c, view, L.scale ?? 1);
  if (c.sit) { if (view === 'side') { p.lL = [-1.45, 1.4, 0, 0]; p.lR = [-1.4, 1.35, 0, 0]; } else { p.lL = [0.16, 0, 0, 0.82]; p.lR = [0.16, 0, 0, 0.82]; }
    // FACES: hips stay on the chair seat (0.5 m) with the short legs dangling, independent of leg length
    const dr = (l: Leg) => SK.T * (1 - l[3]) * Math.cos(l[0]) + SK.S * Math.cos(l[0] + l[1]) + SK.FH; p.y += SEAT_HIP - Math.max(dr(p.lL), dr(p.lR)); }
  // FACES: gaze -> pupils + 3/4 turn + head roll (RC: 7/10 faces look off-lens toward the partner/object, heads tilt 5-15 deg)
  if (view !== 'side') {
    let g: number | null = null;
    if (c.gaze === 'cam') g = 0;
    else if (c.gaze && cam) { const yaw = Math.atan2(cam.x - c.p[0], cam.z - c.p[2]), dx = (c.gaze[0] - c.p[0]) * Math.cos(yaw) - (c.gaze[2] - c.p[2]) * Math.sin(yaw);
      g = cl(dx / 0.9, -1, 1) * dir * (view === 'back' ? -1 : 1); }
    const a = c.from && (c.k ?? 1) < 1 ? sm(c.k ?? 1) : 1;
    if (g !== null) { p.look = lerp(p.look, g, a); p.turn = lerp(p.turn, 0.55 * g, a); p.hd += -0.13 * g + (c.gaze === 'cam' ? 0.05 * (hash(s) - 0.5) : 0); }
    else { const d0 = hash(s * 1.9) > 0.5 ? 1 : -1; p.turn += 0.22 * d0; p.look += 0.35 * d0; p.hd += -0.05 * d0; }   // never dead-front symmetric
  }
  if (c.look !== undefined) p.look = c.look;
  if (c.turn !== undefined) p.turn = c.turn;
  if (c.sweat) p.sweat = 1;
  return p;
}

const SEAT_HIP = 0.5;   // chair seat (§ K21: top at 0.47) + cushion of the body sack

// ---------- rendering ----------
const NOINK = 3;
const unit = new THREE.PlaneGeometry(1, 1);
const blobGeo = new THREE.CircleGeometry(1, 28);
const blobMat = new THREE.MeshBasicMaterial({color: '#000', transparent: true, opacity: 0.26, depthWrite: false});
const mats = new Map<string, THREE.MeshBasicMaterial>();
const TINT = new THREE.Color('#ffffff');
const FAR = 0.74;
/** FACES: heads + face layers take only FACE_LIT of the scene tint (RC faces stay white in every light) */
const FACE_LIT = 0.2, WHITE = new THREE.Color('#ffffff');
const isFace = (k: string) => /^(head|eyes|brows|mouth|acc)/.test(k);
const tintOf = (m: THREE.MeshBasicMaterial, k: string) => { const far = k.endsWith('#far'); if (isFace(k)) m.color.copy(WHITE).lerp(TINT, FACE_LIT).multiplyScalar(far ? 0.93 : 1); else m.color.copy(TINT).multiplyScalar(far ? FAR : 1); };
/** global light tint of all characters (mood: warm store -> blue night) */
export function setCharTint(c: THREE.Color) { TINT.copy(c); mats.forEach((m, k) => tintOf(m, k)); }
/** FACE-AGENT: head + hat cards get the per-frame face light (§ K11): head-centred texture frame, head radii, hat brim */
const BRIM: Record<string, {y: number; R: number}> = {fedora: {y: 0.58, R: 1.42}, boater: {y: 0.58, R: 1.34}, cap: {y: 0.36, R: 1.28}, cloche: {y: 0.32, R: 1.15}};
function faceDims(p: PartTex): FaceDims | null {
  const m = /^(head|hat):([a-z0-9]+):(front|side|back)(\|inkM)?$/.exec(p.key); if (!m) return null;   // v17: mirrored rigs (|inkM) get the face light too
  const who = m[2] as Who, L = LOOKS[who], k = L.headK ?? 1, S = SHAPES[who];
  const brim = m[1] === 'head' && L.hat && m[3] !== 'back' ? BRIM[L.hat] : undefined;
  return {w: p.w, h: p.h, ax: p.ax, ay: p.ay, rx: SK.RX * k * S.w, ry: SK.RY * k * S.h, kind: m[1] as 'head' | 'hat', brim};
}
function mat(p: PartTex, far = false) {
  const k = p.key + (far ? '#far' : ''); let m = mats.get(k);
  if (!m) {
    const fd = faceDims(p);   // FACE-AGENT
    m = fd ? faceMaterial(p.tex, fd, !isFace(k)) as unknown as THREE.MeshBasicMaterial
      : new THREE.MeshBasicMaterial({map: p.tex, alphaTest: 0.5, alphaToCoverage: true, side: THREE.DoubleSide, toneMapped: !isFace(k)});   // FACES: toneMapped off -> no tone-map grey on white faces
    tintOf(m, k); mats.set(k, m);
  }
  return m;
}
const Part: React.FC<{p: PartTex; x?: number; y?: number; z?: number; sx?: number; sy?: number; far?: boolean}> = ({p, x = 0, y = 0, z = 0, sx = 1, sy = 1, far}) =>
  <mesh geometry={unit} material={mat(p, far)} position={[(p.w / 2 - p.ax) * sx + x, (p.ay - p.h / 2) * sy + y, z]} scale={[p.w * sx, p.h * sy, 1]} layers={NOINK} />;
const IF: React.FC<{t: InkFill; sy?: number; far?: boolean; z?: number}> = ({t, sy = 1, far, z = 0}) => <><Part p={t.ink} sy={sy} far={far} z={z} /><Part p={t.fill} sy={sy} far={far} z={z + 0.0015} /></>;

const ZT: Record<View, {lL: number; lR: number; body: number; aL: number; aR: number; head: number}> = {
  front: {lL: 0, lR: 0.0004, body: 0.012, aL: 0.02, aR: 0.026, head: 0.036},
  side: {lL: -0.009, lR: 0.004, body: 0.012, aL: -0.004, aR: 0.026, head: 0.036},
  back: {lL: 0, lR: 0.0004, body: 0.012, aL: 0.003, aR: 0.006, head: 0.036},
};

export const Character: React.FC<{c: PersonP; f: number; cam: THREE.Vector3; vel?: THREE.Vector3 | null}> = ({c, f, cam, vel}) => {
  const L = LOOKS[c.who], S = L.scale ?? 1, hk = L.headK ?? 1, big = !!L.bigArms;
  const yaw = Math.atan2(cam.x - c.p[0], cam.z - c.p[2]);
  // ---- view from motion relative to the camera: across = side view (facing the way it moves), toward = front, away = back
  let view: View = c.view && c.view !== 'auto' ? c.view : 'front', dir = c.dir ?? 1;
  const sp = vel ? Math.hypot(vel.x, vel.z) : 0;
  if (vel && sp > 0.0015) {
    const vx = (vel.x * Math.cos(yaw) - vel.z * Math.sin(yaw)) / sp, vz = (vel.x * Math.sin(yaw) + vel.z * Math.cos(yaw)) / sp;
    if (!c.view || c.view === 'auto') view = Math.abs(vx) > 0.6 ? 'side' : vz >= 0 ? 'front' : 'back';
    if (c.dir === undefined) dir = vx >= 0 ? 1 : -1;
  }
  if (view !== 'side' && c.dir === undefined) dir = 1;
  const p = computePose(c, f, view, dir, cam);
  const side = view === 'side', back = view === 'back', sg = side ? 1 : -1, Z = ZT[view];
  setInkFlip(dir);   // LINE-AGENT: mirrored rigs (dir < 0) get textures whose heavy ink side stays at the screen lower-right
  // ---- textures (cached)
  const thigh = limbTex('leg', SK.T), shin = limbTex('shin', SK.S),   /* SHAPE: tapered lower segments */ foot = footTex(side ? 'side' : 'front', L.shoe ?? '#2a1d1a', L.outfit === 'dress');
  const ua = limbTex(big ? 'bigU' : 'arm', SK.UA, FACE), fa = limbTex(big ? 'bigF' : 'fore', SK.FA, FACE);
  const ex = EXPR[p.expr], eyeK = p.blink && ex.e !== 'closed' && ex.e !== 'happy' ? (ex.e === 'wink' ? 'wink' : 'blink') : ex.e;
  // ---- ground solve: the lower foot stays on the floor
  const drop = (l: Leg) => SK.T * (1 - l[3]) * Math.cos(l[0]) + SK.S * Math.cos(l[0] + l[1]) + SK.FH;
  const hipY = Math.max(drop(p.lL), drop(p.lR)) + p.y;
  const torsoRot = -p.lean + p.tilt;
  const leg = (l: Leg, s: number, x: number, z: number, far: boolean) => (
    <group position={[x, 0, z]} rotation={[0, 0, s * l[0]]}>
      <IF t={thigh} sy={1 - l[3]} far={far} />
      <group position={[0, -SK.T * (1 - l[3]), 0]} rotation={[0, 0, s * l[1]]}>
        <IF t={shin} far={far} />
        <group position={[0, -SK.S, 0]} rotation={[0, 0, -s * (l[0] + l[1]) + s * l[2]]}><IF t={foot} far={far} z={0.0002} /></group>
      </group>
    </group>);
  const arm = (a: Arm, s: number, x: number, z: number, far: boolean, st: number, hand: HandK, basket: boolean) => {
    const ht = handTex(hand, big, FACE), comp = -(torsoRot + s * (a[0] + a[1] + a[2]));
    return (
      <group position={[x, SK.SY * p.tsy + p.sh, z]} rotation={[0, 0, s * a[0]]}>
        <IF t={ua} sy={st} far={far} />
        <group position={[0, -SK.UA * st, 0]} rotation={[0, 0, s * a[1]]}>
          <IF t={fa} sy={st} far={far} />
          <group position={[0, -SK.FA * st, 0]} rotation={[0, 0, s * a[2]]}>
            <IF t={ht} far={far} z={0.0004} />
            {basket && <group rotation={[0, 0, comp + p.swing]}><Part p={basketTex()} z={-0.0012} far={far} /></group>}
          </group>
        </group>
      </group>);
  };
  const shx = side ? [-0.025, 0.02] : [-SK.SX, SK.SX], hipx = side ? [-0.012, 0.012] : [-SK.HX, SK.HX];
  const turn = side ? 1.15 : p.turn, rx = SK.RX * hk, ry = SK.RY * hk;
  const hat = hatTex(c.who, view);
  const drip = (f * 0.004) % 0.09;
  const el = (   // LINE-AGENT: built while setInkFlip(dir) is active, then reset
    <group position={c.p} rotation={[0, yaw, 0]}>
      <mesh geometry={blobGeo} material={blobMat} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.006, 0]} scale={[0.27 * S, 0.15 * S, 1]} />
      <group scale={[dir * S / Math.sqrt(p.sq), S * p.sq, S]}>
        <group position={[0, hipY, 0]}>
          {leg(p.lL, sg, hipx[0], Z.lL, side)}
          {leg(p.lR, 1, hipx[1], Z.lR, false)}
          <group position={[p.x, 0, 0]} rotation={[0, 0, torsoRot]}>
            <Part p={bodyTex(c.who, view)} z={Z.body} sy={p.tsy} />
            {arm(p.aL, sg, shx[0], Z.aL, side, p.stL, p.hL, false)}
            {arm(p.aR, 1, shx[1], Z.aR, false, p.stR, p.hR, !!c.basket)}
            <group position={[0, SK.NECK * p.tsy + p.sh * 0.6 + p.hy, Z.head]} rotation={[0, 0, p.hd]}>
              <group position={[0, SK.HC * hk, 0]}>
                <Part p={headTex(c.who, view)} />
                {/* FACES: 3/4 turn - features slide up to ~0.16 m*turn toward the look side and compress; eyes sit low and close under the brows */}
                {!back && <group position={[(side ? 0.12 : 0.16) * turn * hk, p.lookY * hk, 0.002]} scale={[hk * (1 - 0.22 * Math.min(1, Math.abs(turn))), hk, 1]}>
                  <Part p={eyesTex(eyeK, p.look * 2.2)} x={p.look * 0.024} y={-0.004} z={0.001} />
                  <Part p={browsTex(ex.b)} x={p.look * 0.014} y={0.066 + p.brow} z={0.0015} />
                  <Part p={mouthTex(ex.m, p.vis)} x={p.look * 0.016 + (side ? 0.012 : 0)} y={-0.112} z={0.001} />
                  <Part p={accTex(c.who)} z={0.002} />
                </group>}
                {hat && <Part p={hat} y={p.hat} x={side ? 0.01 : 0} z={0.006} />}
                {p.sweat > 0.5 && !back && <Part p={sweatTex()} x={rx * 0.92} y={ry * 0.45 - drip} z={0.008} />}
              </group>
            </group>
          </group>
        </group>
      </group>
    </group>
  );
  setInkFlip(1);   // LINE-AGENT
  return el;
};
```

## K16 — ricks-clips-studio/code/src/engine/check/check_framing.ts

```text
// AUTOMATIC FRAMING CHECKER (camera v3).  Run:  npx tsx src/cart/§ K16 [step=2] [--v]
// For every `step`-th REAL frame it rebuilds the actual camera (camAt + applyCam, incl. kicks), takes the staging at the
// warped old frame, projects the subject's key points (FK of the cut-out rig: head top incl. hat, chin, cheeks, eyes,
// mouth, hands, feet; cart boxes; props) and flags:
//   CROP   subject head/face partly outside the frame (unless the setup is marked ecu)
//   HANDS  'arms:' subject hands outside the frame         FEET  FS/WS subject feet outside the frame
//   SIZE   subject smaller/larger than its target size     OFFC  subject centre off its screen placement
//   OCCL   subject face/centre hidden behind set geometry, a cart or another person in front
//   CAMIN  camera inside set geometry / under the floor    CAPT  CU/MCU eyes or mouth under the caption band
//   SIGN   a text sign sharp in the eye zone (or very big)  EDGE  a standing non-subject face half cut by the frame edge
//   FGBLOCK a non-subject in the foreground covering the subject; OCCL by passing people only counts if it lasts >= 5 frames
import * as THREE from 'three';
import {camAt, applyCam, oldF, setupAt, charPts, findPerson, inWhip, ASPECT, Setup, propBox, KICKS} from '../camera/camera';
import {TOTAL, type V3} from '../core/clock';
import {stage, velocities} from '../core/staging';
import {SOLIDS} from '@story/solids';
import {CART_K} from '../chars/charparts';
const camV2 = (_f: number): any => { throw new Error('v2 camera compare removed in the engine'); };

type Box = [number, number, number, number, number, number, string]; // x0 x1 y0 y1 z0 z1 name
const B = (x0: number, x1: number, y0: number, y1: number, z0: number, z1: number, n: string): Box => [x0, x1, y0, y1, z0, z1, n];
// solid set geometry the camera must not enter / that hides subjects (story: '@story/solids')
const SET: Box[] = SOLIDS;
const cartBoxOf = (c: {p: V3; ry?: number; sc?: number}): Box => { const r = c.ry ?? 0, k = (c.sc ?? 1) * CART_K, hx = k * (Math.abs(0.33 * Math.cos(r)) + Math.abs(0.24 * Math.sin(r))), hz = k * (Math.abs(0.33 * Math.sin(r)) + Math.abs(0.24 * Math.cos(r)));
  return [c.p[0] - hx, c.p[0] + hx, 0, 1.05 * k, c.p[2] - hz, c.p[2] + hz, 'cart']; };
const V3v = (p: V3) => new THREE.Vector3(p[0], 1.0, p[2]);
const inside = (p: THREE.Vector3, b: Box, m = 0.04) => p.x > b[0] - m && p.x < b[1] + m && p.y > b[2] - m && p.y < b[3] + m && p.z > b[4] - m && p.z < b[5] + m;
/** does segment a->b hit the box (ignoring the last `tail` metres near b)? slab test */
function segHits(a: THREE.Vector3, b: THREE.Vector3, bx: Box, tail = 0.05) {
  const d = b.clone().sub(a), L = d.length(); let t0 = 0, t1 = 1 - tail / Math.max(L, 1e-6);
  const A = [a.x, a.y, a.z], D = [d.x, d.y, d.z], lo = [bx[0], bx[2], bx[4]], hi = [bx[1], bx[3], bx[5]];
  for (let i = 0; i < 3; i++) {
    if (Math.abs(D[i]) < 1e-9) { if (A[i] < lo[i] || A[i] > hi[i]) return false; continue; }
    let u = (lo[i] - A[i]) / D[i], v = (hi[i] - A[i]) / D[i]; if (u > v) [u, v] = [v, u];
    t0 = Math.max(t0, u); t1 = Math.min(t1, v); if (t0 > t1) return false;
  }
  return true;
}
// text signs in the set (Cart.tsx): back-wall ads, aisle-top ads, side-wall ads, HELP WANTED, backbar
const SIGNS: [V3, string][] = [];
const SINGLE_HW: Record<string, number> = {ECU: 1.0, CU: 0.8, MCU: 0.6, MS: 0.46};

export type Issue = {f: number; t: number; key: string; kind: string; msg: string};
export function check(step = 2, from = 0, to = TOTAL, v2 = false) {
  const cam = new THREE.PerspectiveCamera(40, ASPECT, 0.05, 80), out: Issue[] = [];
  for (let fr = from; fr < to; fr += step) {
    const rt = fr / 30; if (inWhip(rt)) continue;
    const c = camAt(rt);
    if (v2) { const o = camV2(oldF(rt)); c.p = o.p; c.anchor = c.anchor; cam.position.copy(o.p); cam.up.set(0, 1, 0); cam.lookAt(o.l); cam.rotateZ(o.roll); cam.fov = o.fov; cam.updateProjectionMatrix(); cam.updateMatrixWorld(true); }
    else applyCam(cam, c);
    const {s, t0, moving} = setupAt(rt) as ReturnType<typeof setupAt> & {moving?: boolean}, lt = rt - t0, settling = lt < (s.settle?.[1] ?? 0.45) && (s.settle?.[0] ?? 0) > 0.15, f = oldF(rt), st = stage(f), vel = velocities(f, st);
    const add = (kind: string, msg: string) => out.push({f: fr, t: +rt.toFixed(2), key: c.key, kind, msg});
    const P = (v: THREE.Vector3) => v.clone().project(cam);
    const isIn = (n: THREE.Vector3, m = 0) => n.z < 1 && Math.abs(n.x) <= 1 - m && Math.abs(n.y) <= 1 - m;
    // camera inside geometry
    if (c.p.y < 0.05) add('CAMIN', `camera under floor y=${c.p.y.toFixed(2)}`);
    for (const b of SET) if (inside(c.p, b)) add('CAMIN', `camera inside ${b[6]}`);
    st.carts.forEach((ct) => { if (inside(c.p, cartBoxOf(ct), 0.02)) add('CAMIN', 'camera inside a cart'); });
    const CARS: Box[] = st.cars.map((k, j) => { const r = k.ry ?? 0, hx = Math.abs(2.16 * Math.cos(r)) + Math.abs(0.95 * Math.sin(r)), hz = Math.abs(2.16 * Math.sin(r)) + Math.abs(0.95 * Math.cos(r)); return [k.p[0] - hx, k.p[0] + hx, 0, 1.6, k.p[2] - hz, k.p[2] + hz, 'car ' + j] as Box; });
    for (const b of CARS) if (inside(c.p, b, 0.05)) add('CAMIN', `camera inside ${b[6]}`);
    if (moving) continue;   // takes v4: travelling between two subjects - only the camera-position checks apply
    const MET: Box[] = st.meters.map((m, j) => [m.p[0] - 0.12, m.p[0] + 0.12, 0, 1.45, m.p[2] - 0.1, m.p[2] + 0.1, 'meter ' + j] as Box);
    const subjChars = new Set<number>(); const subjCarts = new Set<number>();
    const single = s.sub.length === 1 && !s.sub[0].includes(':');
    let bb = [1e9, -1e9, 1e9, -1e9];
    const grow = (n: THREE.Vector3) => { bb = [Math.min(bb[0], n.x), Math.max(bb[1], n.x), Math.min(bb[2], n.y), Math.max(bb[3], n.y)]; };
    for (const sub of s.sub) {
      const [k, arg] = sub.includes(':') ? sub.split(':') : ['char', sub];
      if (k === 'char' || k === 'arms' || k === 'hand') {
        const i = findPerson(st, arg); if (i < 0) { add('MISS', `subject ${arg} not in staging`); continue; }
        subjChars.add(i);
        const q = charPts(st.people[i], f, c.p, vel[i]);
        if (k === 'hand') { const pts = [q.handR, ...(q.basket ? [q.basket] : [])]; pts.map(P).forEach((n, j) => { grow(n); if (!isIn(n)) add('CROP', `${arg} ${j ? 'basket' : 'hand'} out (${n.x.toFixed(2)},${n.y.toFixed(2)})`); }); continue; }
        const face: [string, THREE.Vector3][] = [['top', q.top], ['chin', q.chin], ['cheekL', q.cheekL], ['cheekR', q.cheekR], ['eyes', q.eyes], ['mouth', q.mouth]];
        for (const [n, v] of face) { const pn = P(v); grow(pn); if (!s.ecu && !isIn(pn, n === 'top' ? 0 : 0.01)) add('CROP', `${arg} ${n} out (${pn.x.toFixed(2)},${pn.y.toFixed(2)})`);
          else if (!s.ecu && n === 'top' && pn.y > 0.95 && pn.z < 1) add('HEADROOM', `${arg} head top touches the frame top (y=${pn.y.toFixed(2)})`); }
        if (k === 'arms') for (const [n, v] of [['handL', q.handL], ['handR', q.handR]] as [string, THREE.Vector3][]) { const pn = P(v); if (v.y < q.hips.y + 0.15) continue; /* hanging hands may leave an MCU */ grow(pn); if (!(pn.z < 1 && Math.abs(pn.x) < 1.15 && Math.abs(pn.y) < 1.05)) /* a fingertip past the edge mid-swing is fine */ add('HANDS', `${arg} ${n} out (${pn.x.toFixed(2)},${pn.y.toFixed(2)})`); }
        if (s.size === 'FS' || s.size === 'WS' || s.size === 'EWS') { const pn = P(q.feet); grow(pn); if (!isIn(pn)) add('FEET', `${arg} feet out (${pn.x.toFixed(2)},${pn.y.toFixed(2)})`); }
        if (single && SINGLE_HW[s.size]) { const w = Math.abs(P(q.cheekR).x - P(q.cheekL).x) / 2, tgt = SINGLE_HW[s.size] * ((s.push ?? 1.05) > 1 ? 1 : 1);
          if (w < tgt * 0.72 && !settling) add('SIZE', `${arg} head ${(w * 100).toFixed(0)}% of width < target ${(tgt * 100).toFixed(0)}%`);
          if (w > tgt * 1.5 && !s.ecu) add('SIZE', `${arg} head ${(w * 100).toFixed(0)}% of width > target ${(tgt * 100).toFixed(0)}%`);
          const cx = (P(q.cheekR).x + P(q.cheekL).x) / 2; if (Math.abs(cx - (s.sx ?? 0)) > 0.3) add('OFFC', `${arg} head centre x=${cx.toFixed(2)}`); }
        if (s.size === 'CU' || s.size === 'MCU') for (const [n, v] of [['eyes', q.eyes], ['mouth', q.mouth]] as [string, THREE.Vector3][]) { const y = P(v).y; if (y > -0.47 && y < -0.34) add('CAPT', `${arg} ${n} under caption (y=${y.toFixed(2)})`); }
        // occlusion of the face
        for (const v of [q.eyes, q.head, q.cheekL.clone().lerp(q.head, 0.35), q.cheekR.clone().lerp(q.head, 0.35)]) {   // centre + both sides of the face
          for (const b of [...SET, ...CARS, ...MET]) if (!inside(V3v(st.people[i].p), b, 0.02) && segHits(c.p, v, b)) { add('OCCL', `${arg} face behind ${b[6]}`); break; }
          st.carts.forEach((ct, j) => { if (segHits(c.p, v, cartBoxOf(ct), 0.25)) add('OCCL', `${arg} face behind cart ${j}`); });
        }
        const ep = P(q.eyes), dEye = q.eyes.distanceTo(c.p);
        st.people.forEach((o, j) => { if (j === i) return; const r = charPts(o, f, c.p, vel[j]); if (r.head.distanceTo(c.p) > dEye - 0.15) return; const fw = new THREE.Vector3(); cam.getWorldDirection(fw); if (r.head.clone().sub(c.p).dot(fw) < 0.2) return;
          // occluder silhouette: head ellipse + torso box (stick arms / legs are too thin to hide a face)
          const hc = P(r.head), hl = P(r.cheekL), hr = P(r.cheekR), t = P(r.top), ch = P(r.chin), rxs = Math.abs(hr.x - hl.x) / 2, rys = Math.max(1e-4, (t.y - ch.y) / 2);
          const inHead = hc.z < 1 && ((ep.x - hc.x) / Math.max(rxs, 1e-4)) ** 2 + ((ep.y - (t.y + ch.y) / 2) / rys) ** 2 < 1;
          const sh = P(r.shoulders), hp = P(r.hips), bw = rxs * 0.75, inBody = sh.z < 1 && Math.abs(ep.x - (sh.x + hp.x) / 2) < bw && ep.y < sh.y && ep.y > hp.y - 0.05;
          const sp = (v: THREE.Vector3 | null | undefined) => (v ? Math.hypot(v.x, v.z) : 0), moving = sp(vel[j]) > 0.01 || sp(vel[i]) > 0.01;
          if (inHead || inBody) add(moving ? 'OCCLP' : 'OCCL', `${arg} face behind ${o.who}${moving ? ' (passing)' : ''}`); });
      } else if (k === 'car' || k === 'meter') {
        const o = k === 'car' ? st.cars[+arg] : st.meters[+arg]; if (!o) { add('MISS', `${sub} missing`); continue; }
        const ctr = new THREE.Vector3(o.p[0], k === 'car' ? 0.9 : 1.1, o.p[2]), pn = P(ctr); grow(pn);
        if (k === 'car') { const r = (o as any).ry ?? 0; for (const x of [-2.1, 2.1]) for (const z of [-0.9, 0.9]) for (const y of [0, 1.66]) grow(P(new THREE.Vector3(o.p[0] + x * Math.cos(r) + z * Math.sin(r), y, o.p[2] - x * Math.sin(r) + z * Math.cos(r)))); } if (!isIn(pn, 0.05)) add('CROP', `${sub} centre out`);
        if (!s.occOK) for (const sb of [...SET, ...CARS.filter((b) => !inside(ctr, b, 0.3))]) if (segHits(c.p, ctr, sb, 0.3)) { add('OCCL', `${sub} behind ${sb[6]}`); break; }
      } else if (k === 'cart') {
        const j = +arg; subjCarts.add(j); const ct = st.carts[j]; if (!ct) { add('MISS', `cart ${j} missing`); continue; }
        const b = cartBoxOf(ct); for (const x of [b[0], b[1]]) for (const y of [b[2], b[3]]) for (const z of [b[4], b[5]]) grow(P(new THREE.Vector3(x, y, z)));
        const ctr = new THREE.Vector3(ct.p[0], 0.6, ct.p[2]); const pn = P(ctr); if (!isIn(pn)) add('CROP', `cart ${j} centre out`);
        for (const sb of SET) if (segHits(c.p, ctr, sb, 0.3)) { add('OCCL', `cart ${j} behind ${sb[6]}`); break; }
      } else {
        const [pp, h] = propBox(k, arg);
        const ctr = new THREE.Vector3(...pp), pn = P(ctr); if (!isIn(pn, 0.05)) add('CROP', `${sub} centre out`);
        for (const d of [[h[0], 0, 0], [-h[0], 0, 0], [0, h[1], 0], [0, -h[1], 0]]) grow(P(ctr.clone().add(new THREE.Vector3(d[0], d[1], d[2]))));
        for (const sb of [...SET, ...CARS.filter((b) => !inside(ctr, b, 0.3))]) if (segHits(c.p, ctr, sb, 0.3)) { add('OCCL', `${sub} behind ${sb[6]}`); break; }
      }
    }
    // text signs (ads / plaques) must not compete with the subject: flag a sign inside the frame that is nearly sharp
    for (const [sp, name] of SIGNS) { const v = new THREE.Vector3(...sp), n = P(v); if (!(n.z < 1 && Math.abs(n.x) < 0.95 && Math.abs(n.y) < 0.95)) continue;
      const fw = new THREE.Vector3(); cam.getWorldDirection(fw); const d = v.clone().sub(c.p).dot(fw), coc = Math.abs(c.cInf * (1 - c.focus / Math.max(d, 0.01)));
      const backWall = sp[2] < -13.9;   // back-wall signs hang above the 2 m aisle slabs, so aisle boxes don't hide them
      let hidden = false; for (const b of SET) if (!(backWall && b[6].startsWith('aisle shelf')) && segHits(c.p, v, b, 0.15)) { hidden = true; break; }
      const central = Math.abs(n.x) < 0.55 && n.y > -0.3 && n.y < 0.6, big = 1.0 / (d * Math.tan(c.fov * Math.PI / 360) * ASPECT) > 0.6;   // the eye zone / a sign wider than 30 % of the frame
      const loud = name === 'COFFEE' && 1.3 / (d * Math.tan(c.fov * Math.PI / 360) * ASPECT) > 0.2 && coc < (central ? 14 : 14);   /* the big red COFFEE ad: must be out of frame or very soft */   // big red ad: soft in the corners, very soft near the centre   // the big red COFFEE ad (user complaint): not anywhere in frame unless very soft
      if (!hidden && ((coc < 6 && (central || big)) || loud) && !s.sub.includes('prop:' + name)) add('SIGN', `${name} sign sharp in the ${central ? 'centre' : 'frame'} (blur ${coc.toFixed(1)} px)`); }
    // other people: a non-subject face half cut by the frame edge (EDGE), or a non-subject person in front of the subject
    // covering a big part of the frame (FGBLOCK)
    { const fw = new THREE.Vector3(); cam.getWorldDirection(fw);
      const subjD = c.anchor.clone().sub(c.p).dot(fw);
      st.people.forEach((o, j) => { if (subjChars.has(j)) return; const r = charPts(o, f, c.p, vel[j]); const dz = r.head.clone().sub(c.p).dot(fw); if (dz < 0.1) return;
        const pts = [r.top, r.chin, r.cheekL, r.cheekR].map(P), nin = pts.filter((n) => isIn(n)).length;
        const still = !vel[j] || Math.hypot(vel[j]!.x, vel[j]!.z) < 0.004;   // walkers entering / leaving the frame are fine
        if (still && nin > 0 && nin < 4 && dz < subjD * 1.6) add('EDGE', `${o.who} face cut by the frame edge`);
        if (dz < subjD - 0.3 && !(o.bg && dz > 8)) { const ys = [r.top, r.feet].map(P), xs = [r.cheekL, r.cheekR].map(P); const x0 = Math.max(-1, Math.min(xs[0].x, xs[1].x)), x1 = Math.min(1, Math.max(xs[0].x, xs[1].x)), y0 = Math.max(-1, ys[1].y), y1 = Math.min(1, ys[0].y);
          const area = Math.max(0, x1 - x0) * Math.max(0, y1 - y0) / 4, an = P(c.anchor), covers = an.x > x0 && an.x < x1 && an.y > y0 && an.y < y1;
          if (area > 0.12 && covers) add('FGBLOCK', `${o.who} in the foreground covers the subject (${(area * 100).toFixed(0)}% of the frame)`); } }); }
    // group / prop framing: bbox of the subject should fill a sensible part of the frame and be roughly centred
    if (!single && bb[0] < 1e8) { const w = bb[1] - bb[0], h = bb[3] - bb[2];
      if (Math.max(w / 2, h / 2) < 0.22 && s.size !== 'EWS' && s.size !== 'WS') add('SIZE', `subject box only ${(w * 50).toFixed(0)}%x${(h * 50).toFixed(0)}% of frame`);
      const cx = (bb[0] + bb[1]) / 2; if (Math.abs(cx - (s.sx ?? 0)) > 0.35) add('OFFC', `subject box centre x=${cx.toFixed(2)}`); }
  }
  // a moving person crossing in front of the subject is a wipe: fine if it lasts < 5 frames (~0.17 s); longer = OCCL
  const runs = new Map<string, Issue[]>(); for (const i of out.filter((x) => x.kind === 'OCCLP')) { const k = i.key + i.msg; if (!runs.has(k)) runs.set(k, []); runs.get(k)!.push(i); }
  const keep = new Set<Issue>();
  for (const l of runs.values()) { let a = 0; for (let b = 1; b <= l.length; b++) if (b === l.length || l[b].f - l[b - 1].f > step) { if ((l[b - 1].f - l[a].f) / step + 1 >= 5) for (let q = a; q < b; q++) keep.add(l[q]); a = b; } }
  return out.filter((x) => x.kind !== 'OCCLP' || keep.has(x)).map((x) => (x.kind === 'OCCLP' ? {...x, kind: 'OCCL'} : x));
}

/** camera smoothness per setup, same metric as the reference study (tools/refjit.py): image motion of the static world at
 *  the focus distance, px @1080x1920; jitter = rms residual of the cumulative motion vs an 11-frame local quadratic fit. */
export function jitter(v2 = false) {
  const camA = new THREE.PerspectiveCamera(40, ASPECT, 0.05, 80), camB = camA.clone();
  const set = (cm: THREE.PerspectiveCamera, fr: number) => { const rt = fr / 30, c = camAt(rt);
    if (v2) { const o = camV2(oldF(rt)); cm.position.copy(o.p); cm.up.set(0, 1, 0); cm.lookAt(o.l); cm.rotateZ(o.roll); cm.fov = o.fov; cm.updateProjectionMatrix(); cm.updateMatrixWorld(true); return {key: v2 ? 'v2:' + c.shot + (o as any).key : c.key, focus: c.focus}; }
    applyCam(cm, c); return {key: c.key, focus: c.focus}; };
  const segs = new Map<string, [number, number][]>();
  for (let fr = 0; fr + 1 < TOTAL; fr++) {
    const rt = fr / 30; if (inWhip(rt) || inWhip(rt + 1 / 30) || KICKS.some((k) => rt > k.t - 0.05 && rt < k.t + 0.4)) continue;
    const a = set(camA, fr), b = set(camB, fr + 1); if (a.key !== b.key) continue;
    const fw = new THREE.Vector3(); camA.getWorldDirection(fw);
    const P = camA.position.clone().addScaledVector(fw, Math.min(a.focus, 6)), n0 = P.clone().project(camA), n1 = P.clone().project(camB);
    if (!segs.has(a.key)) segs.set(a.key, []); segs.get(a.key)!.push([(n1.x - n0.x) * 540, (n1.y - n0.y) * 960]);
  }
  const res: {key: string; n: number; speed: number; jit: number; acc: number}[] = [];
  for (const [key, v] of segs) { if (v.length < 12) continue;
    const px: number[] = [], py: number[] = []; let x = 0, y = 0; for (const d of v) { x += d[0]; y += d[1]; px.push(x); py.push(y); }
    const fit = (arr: number[], i: number) => { const lo = Math.max(0, i - 5), hi = Math.min(arr.length, i + 6); const n = hi - lo; if (n < 7) return null;
      let s0 = 0, s1 = 0, s2 = 0, s3 = 0, s4 = 0, b0 = 0, b1 = 0, b2 = 0; for (let k = lo; k < hi; k++) { const t = k - i, t2 = t * t; s0++; s1 += t; s2 += t2; s3 += t2 * t; s4 += t2 * t2; b0 += arr[k]; b1 += arr[k] * t; b2 += arr[k] * t2; }
      const M = [[s0, s1, s2], [s1, s2, s3], [s2, s3, s4]], B = [b0, b1, b2]; const det = (m: number[][]) => m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
      const D = det(M); const M0 = M.map((r, ri) => [B[ri], r[1], r[2]]); return det(M0) / D; };
    let r2 = 0, nr = 0; for (let i = 0; i < px.length; i++) { const fx = fit(px, i), fy = fit(py, i); if (fx === null || fy === null) continue; r2 += (px[i] - fx) ** 2 + (py[i] - fy) ** 2; nr++; }
    let a2 = 0; for (let i = 1; i < v.length; i++) a2 += (v[i][0] - v[i - 1][0]) ** 2 + (v[i][1] - v[i - 1][1]) ** 2;
    res.push({key, n: v.length, speed: v.reduce((s, d) => s + Math.hypot(d[0], d[1]), 0) / v.length, jit: Math.sqrt(r2 / Math.max(1, nr)), acc: Math.sqrt(a2 / (v.length - 1))});
  }
  return res;
}

if (process.argv[1] && process.argv[1].includes('check_framing') && process.argv.includes('--jitter')) {
  const r = jitter(process.argv.includes('--v2'));
  for (const x of r) console.log(`${x.key.padEnd(14)} n${String(x.n).padStart(4)}  speed ${x.speed.toFixed(2)} px/f  jitter ${x.jit.toFixed(2)} px  accel ${x.acc.toFixed(2)} px/f2${x.jit > 1 || x.acc > 2 ? '   <-- JITTER' : ''}`);
  const md = (a: number[]) => a.sort((p, q) => p - q)[Math.floor(a.length / 2)];
  console.log(`median jitter ${md(r.map((x) => x.jit)).toFixed(2)} px, max ${Math.max(...r.map((x) => x.jit)).toFixed(2)}; median accel ${md(r.map((x) => x.acc)).toFixed(2)}, max ${Math.max(...r.map((x) => x.acc)).toFixed(2)}  (reference clean shots: jitter 0.15-0.8, accel 0.3-1.5)`);
  process.exit(0);
}
if (process.argv[1] && process.argv[1].includes('check_framing')) {
  const step = +(process.argv.find((a) => /^\d+$/.test(a)) ?? 2), verbose = process.argv.includes('--v');
  const t0 = Date.now(), iss = check(step, 0, TOTAL, process.argv.includes('--v2'));
  const byKey = new Map<string, Issue[]>();
  for (const i of iss) { const k = i.key + ' ' + i.kind; if (!byKey.has(k)) byKey.set(k, []); byKey.get(k)!.push(i); }
  const kinds: Record<string, number> = {}; for (const i of iss) kinds[i.kind] = (kinds[i.kind] ?? 0) + 1;
  const frames = new Set(iss.map((i) => i.f)).size;
  for (const [k, l] of byKey) console.log(`${k.padEnd(22)} x${String(l.length).padStart(3)}  frames ${l[0].f}-${l[l.length - 1].f}  e.g. t=${l[0].t} ${l[0].msg}` + (verbose ? '\n    ' + l.slice(0, 6).map((x) => `${x.f}:${x.msg}`).join(' | ') : ''));
  console.log(`\nchecked every ${step} frame(s) of ${TOTAL}: ${iss.length} issues on ${frames} frames  ${JSON.stringify(kinds)}  (${((Date.now() - t0) / 1000).toFixed(1)} s)`);
}
```

## K17 — ricks-clips-studio/code/src/engine/check/check_logic.ts

```text
// LOGIC CHECKER (street): per real frame, staging footprints.  npx tsx src/meter/§ K17 [--list]
// PP person-person, PCAR person inside a car (not flagged for people sitting in one), CC car-car (oriented boxes),
// PS person in a building / street furniture, PM person through a meter, PT person through the card table/horse.
import {shotAt, TOTAL} from '../core/clock';
import {stage} from '../core/staging';
import {LOOKS, CART_K} from '../chars/charparts';
import type {CarP} from '../kits/downtown/street';
import {LOGIC_SOLIDS} from '@story/solids';
type OB = {x: number; z: number; ax: [number, number]; az: [number, number]; hl: number; hw: number};
const cartB = (c: {p: [number, number, number]; ry?: number; sc?: number}): OB => { const r = c.ry ?? 0, k = (c.sc ?? 1) * CART_K; return {x: c.p[0], z: c.p[2], ax: [Math.cos(r), -Math.sin(r)], az: [Math.sin(r), Math.cos(r)], hl: 0.33 * k, hw: 0.24 * k}; };
const carB = (c: CarP): OB => { const r = c.ry ?? 0; return {x: c.p[0], z: c.p[2], ax: [Math.cos(r), -Math.sin(r)], az: [Math.sin(r), Math.cos(r)], hl: 2.12, hw: 0.88}; };
const circB = (x: number, z: number, r: number, b: OB) => { const dx = x - b.x, dz = z - b.z, u = dx * b.ax[0] + dz * b.ax[1], v = dx * b.az[0] + dz * b.az[1];
  return Math.hypot(u - Math.max(-b.hl, Math.min(b.hl, u)), v - Math.max(-b.hw, Math.min(b.hw, v))) < r; };
const bb = (a: OB, b: OB) => { for (const d of [a.ax, a.az, b.ax, b.az]) { const pr = (o: OB) => Math.abs(d[0] * o.ax[0] + d[1] * o.ax[1]) * o.hl + Math.abs(d[0] * o.az[0] + d[1] * o.az[1]) * o.hw;
  if (Math.abs((b.x - a.x) * d[0] + (b.z - a.z) * d[1]) > pr(a) + pr(b)) return false; } return true; };
const SOL = LOGIC_SOLIDS;
export type LogicIssue = {kind: string; f: number; shot: string; msg: string};
/** all logic issues (old frames) */
export function logic(): LogicIssue[] {
  const res: LogicIssue[] = [];
  const note = (k: string, f: number, d: string) => res.push({kind: k, f, shot: shotAt(f).name, msg: `${k} ${d}`});
for (let f = 0; f < TOTAL; f++) {
  const st = stage(f), P = st.people, K = st.cars.map(carB), R = (w: string) => 0.2 * ((LOOKS as any)[w]?.scale ?? 1);
  P.forEach((a, j) => {
    for (let k = j + 1; k < P.length; k++) if (!a.inCar && !P[k].inCar && Math.hypot(a.p[0] - P[k].p[0], a.p[2] - P[k].p[2]) < R(a.who) + R(P[k].who)) note('PP', f, `${a.who}/${P[k].who}${a.bg || P[k].bg ? ' (bg)' : ''}`);
    if (!a.inCar) K.forEach((b, k) => { if (circB(a.p[0], a.p[2], R(a.who), b)) note('PCAR', f, `${a.who}${a.bg ? '(bg)' : ''}/car${k}`); });
    for (const b of SOL) if (a.p[0] > b[0] - R(a.who) * 0.8 && a.p[0] < b[1] + R(a.who) * 0.8 && a.p[2] > b[4] - R(a.who) * 0.8 && a.p[2] < b[5] + R(a.who) * 0.8 && !(b[6].startsWith('bldg') && false)) { note('PS', f, `${a.who}${a.bg ? '(bg)' : ''} in ${b[6]}`); break; }
    st.meters.forEach((m, k) => { if (Math.hypot(a.p[0] - m.p[0], a.p[2] - m.p[2]) < R(a.who) + 0.1) note('PM', f, `${a.who}/meter${k}`); });
    const t = st.things.table; if (t && !a.sit && Math.abs(a.p[0] - t.p[0]) < 0.45 + R(a.who) && Math.abs(a.p[2] - t.p[2]) < 0.45 + R(a.who)) note('PT', f, `${a.who} through the table`);
    const h = st.things.horse; if (h && Math.abs(a.p[0] - h.p[0]) < 1.2 && Math.abs(a.p[2] - h.p[2]) < 0.35 + R(a.who)) note('PT', f, `${a.who} through the horse`);
  });
  // § K40 v1.1: shopping carts - a person through a cart they do not hold (PC), carts through each other (CK)
  const CT = st.carts.map(cartB);
  P.forEach((a) => { if (a.inCar) return; CT.forEach((b, k) => { if (a.hold?.id === k) return; if (circB(a.p[0], a.p[2], R(a.who) * 0.8, b)) note('PC', f, `${a.who}${a.bg ? '(bg)' : ''}/cart${k}`); }); });
  for (let j = 0; j < CT.length; j++) for (let k = j + 1; k < CT.length; k++) if (bb(CT[j], CT[k])) note('CK', f, `cart${j}/cart${k}`);
  for (let j = 0; j < K.length; j++) for (let k = j + 1; k < K.length; k++) if (bb(K[j], K[k])) note('CC', f, `car${j}/car${k} @${K[j].x.toFixed(1)},${K[j].z.toFixed(1)}`);
}
  return res;
}
if (process.argv[1] && process.argv[1].includes('check_logic')) {
  const list = process.argv.includes('--list'), cnt: Record<string, number> = {}, first: Record<string, string> = {};
  for (const i of logic()) { cnt[i.kind] = (cnt[i.kind] ?? 0) + 1; const key = i.kind + ':' + i.shot; cnt[key] = (cnt[key] ?? 0) + 1; if (!first[key]) first[key] = `f${i.f} ${i.msg.slice(i.kind.length + 1)}`; }
  console.log('TOTAL', ['PP', 'PCAR', 'CC', 'PS', 'PM', 'PT', 'PC', 'CK'].map((k) => `${k}=${cnt[k] ?? 0}`).join(' '));
  for (const k of Object.keys(cnt).filter((k) => k.includes(':')).sort()) console.log(k, cnt[k], list ? first[k] : first[k]);
}
```

## K18 — ricks-clips-studio/code/src/engine/check/gates.ts

```text
// § K40 GATES: a version may only be rendered / sent when every gate is 0 (or explicitly waived by the story with a reason).
//   npx tsx --tsconfig src/videos/<id>/§ K48 src/engine/check/§ K18        (§ K05 runs it first)
// Gates
//   LOGIC     people through people / cars / buildings / meters / tables (check_logic: PP PCAR CC PS PM PT)
//   FLOOR     a standing person, cart or car not on the floor (sunk or floating); a carried basket below the floor
//   CAMIN     camera inside set geometry, a car or a cart, or under the floor (check_framing)
//   CAMFACE   camera closer than 0.5 m to any character's head that is in view (camera inside / grazing a face)
//   CROP      the subject's face cut by the frame (unless the setup is marked ecu)
//   OCCL      the subject hidden behind set geometry / a car / a person for >= 5 frames
//   FGBLOCK   a non-subject in the foreground covering the subject
// Soft warnings (printed, never block): EDGE, OFFC, SIZE, HANDS, FEET, HEADROOM, CAPT, SIGN, MISS
import * as THREE from 'three';
import {TOTAL} from '../core/clock';
import {stage, velocities} from '../core/staging';
import {camAt, applyCam, oldF, charPts, ASPECT} from '../camera/camera';
import {check} from './check_framing';
import {logic} from './check_logic';
import {GATE_WAIVERS} from '@story/solids';

const HARD = ['LOGIC', 'FLOOR', 'CAMIN', 'CAMFACE', 'CROP', 'OCCL', 'FGBLOCK'];
type G = {kind: string; key: string; f: number; msg: string};
const out: G[] = [];

// ---- LOGIC ----
for (const i of logic()) out.push({kind: 'LOGIC', key: i.shot, f: i.f, msg: i.msg});

// ---- FLOOR + CAMFACE (every real frame) ----
const cam = new THREE.PerspectiveCamera(40, ASPECT, 0.05, 80);
for (let fr = 0; fr < TOTAL; fr++) {
  const rt = fr / 30, f = oldF(rt), st = stage(f), vel = velocities(f, st), c = camAt(rt); applyCam(cam, c);
  st.people.forEach((p, i) => {
    if (!p.inCar && !p.sit && Math.abs(p.p[1]) > 0.02) out.push({kind: 'FLOOR', key: c.key, f: fr, msg: `${p.who} ${p.p[1] > 0 ? 'floating' : 'sunk'} y=${p.p[1].toFixed(2)}`});
    if (p.bg && Math.abs(p.p[0] - c.p.x) > 32) return;
    const q = charPts(p, f, c.p, vel[i]);
    if (q.basket && q.basket.y < -0.04) out.push({kind: 'FLOOR', key: c.key, f: fr, msg: `${p.who} basket sinks into the floor (bottom y=${q.basket.y.toFixed(2)})`});   // q.basket = basket bottom; <= 4 cm graze is invisible
    const d = q.head.distanceTo(c.p), n = q.head.clone().project(cam);
    if (d < 0.5 && n.z < 1 && Math.abs(n.x) < 1.3 && Math.abs(n.y) < 1.3) out.push({kind: 'CAMFACE', key: c.key, f: fr, msg: `camera ${d.toFixed(2)} m from ${p.who}'s head`});
  });
  st.carts.forEach((k, j) => { if (Math.abs(k.p[1]) > 0.02) out.push({kind: 'FLOOR', key: c.key, f: fr, msg: `cart ${j} y=${k.p[1].toFixed(2)}`}); });
  st.cars.forEach((k, j) => { if (Math.abs(k.p[1]) > 0.02) out.push({kind: 'FLOOR', key: c.key, f: fr, msg: `car ${j} y=${k.p[1].toFixed(2)}`}); });
}

// ---- framing (every 2nd real frame) ----
for (const i of check(2, 0, TOTAL)) out.push({kind: i.kind, key: i.key, f: i.f, msg: i.msg});

// ---- report ----
const waived = (g: G) => GATE_WAIVERS.some((w) => w.key === g.key && w.kind === g.kind);
const groups = new Map<string, G[]>();
for (const g of out) { const k = `${g.kind} ${g.key}`; if (!groups.has(k)) groups.set(k, []); groups.get(k)!.push(g); }
let hard = 0, soft = 0, wv = 0;
const lines: string[] = [];
for (const [k, l] of groups) {
  const g = l[0], isHard = HARD.includes(g.kind), w = isHard && waived(g);
  if (isHard && !w) hard += l.length; else if (w) wv += l.length; else soft += l.length;
  lines.push(`${isHard ? (w ? 'WAIVED' : 'FAIL  ') : 'warn  '} ${k.padEnd(22)} x${String(l.length).padStart(3)}  f${l[0].f}-${l[l.length - 1].f}  ${g.msg}`);
}
lines.sort();
console.log(lines.join('\n'));
console.log(`\nGATES: ${hard === 0 ? 'PASS' : 'FAIL'}  hard=${hard}  waived=${wv}  warnings=${soft}`);
process.exit(hard === 0 ? 0 : 1);
```

## K19 — ricks-clips-studio/code/src/engine/core/clock.ts

```text
// § K40 core/clock: time helpers shared by every video. Story timing comes from '@story/timeline'
// (generated from the real voice: WORDS, CAPS, SHOT_START, OLD_TOTAL, SHOT_REAL, WORDS_REAL, END_REAL, VOICE_END, WARP, warp).
import * as THREE from 'three';
import {SHOT_START, OLD_TOTAL, SHOT_REAL, WORDS_REAL, END_REAL, VOICE_END, WARP, warp} from '@story/timeline';
export const FPS = 30;
export const TOTAL = Math.ceil(VOICE_END * 30);

// ---------- math ----------
export const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const ease = (t: number) => { t = cl(t); return t * t * (3 - 2 * t); };
export const sm01 = ease;
export const pop = (t: number) => { t = cl(t); return t < 1 ? 1 + 2.2 * Math.pow(t - 1, 3) + 1.2 * Math.pow(t - 1, 2) : 1; }; // overshoot 0->1
export const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
export type V3 = [number, number, number];
export const lerp3 = (a: V3, b: V3, t: number) => V(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t);
const norm = (s: string) => s.toLowerCase().replace(/[^a-z0-9']/g, '');

// ---------- staging clock (old frames) ----------
export const SH = Object.entries(SHOT_START).sort((a, b) => a[1] - b[1]);
export const shotAt = (f: number) => { let i = 0; while (i + 1 < SH.length && SH[i + 1][1] <= f) i++; const a = SH[i][1], b = i + 1 < SH.length ? SH[i + 1][1] : OLD_TOTAL; return {name: SH[i][0], lf: f - a, len: b - a, t: (f - a) / (b - a)}; };
export const S = (n: string) => SHOT_START[n];
/** local frame (in shot `shot`) at which `word` starts */
export const W = (shot: string, word: string) => { const a = SHOT_REAL[shot]; const w = WORDS_REAL.find((q) => q[1] >= a - 0.01 && norm(q[0]) === norm(word)); if (!w) throw new Error('word ' + word); return Math.round((w[1] - a) * 30); };

// ---------- real clock (voice seconds) ----------
export const oldF = (rt: number) => warp(rt) * 30;
/** old-timeline seconds -> real seconds (inverse of warp) */
export const realOf = (os: number) => {
  const A = WARP; if (os <= 0) return 0;
  for (let i = 1; i < A.length; i++) if (os <= A[i][1]) { const [a0, b0] = A[i - 1], [a1, b1] = A[i]; return a0 + (a1 - a0) * (os - b0) / Math.max(1e-6, b1 - b0); }
  return A[A.length - 1][0] + (os - A[A.length - 1][1]);
};
/** real-time span [first, last frame] (seconds) during which the STAGING shows each shot */
let SPAN: Record<string, [number, number]> | null = null;
export const span = (n: string) => { if (!SPAN) { SPAN = {}; for (let i = 0; i < TOTAL; i++) { const k = shotAt(oldF(i / 30)).name; if (!SPAN[k]) SPAN[k] = [i / 30, i / 30]; SPAN[k][1] = i / 30; } } return SPAN[n]; };
const SHOTS = Object.entries(SHOT_REAL).sort((a, b) => a[1] - b[1]);
export const shotEndReal = (n: string) => { const i = SHOTS.findIndex((s) => s[0] === n); return i + 1 < SHOTS.length ? SHOTS[i + 1][1] : END_REAL; };
/** real start time of the n-th occurrence of `word` inside shot `shot` */
export const T = (shot: string, word: string, n = 1) => {
  const a = SHOT_REAL[shot], b = shotEndReal(shot); let k = 0;
  for (const w of WORDS_REAL) if (w[1] >= a - 0.01 && w[1] < b - 0.01 && norm(w[0]) === norm(word) && ++k === n) return w[1];
  throw new Error(`word ${word}#${n} not in shot ${shot}`);
};
export {SHOT_REAL, END_REAL, warp};
```

## K20 — ricks-clips-studio/code/src/engine/core/staging.ts

```text
// § K40 core/staging: generic staging helpers (paths, cars on paths, seats, auto gaze, velocities).
// The story's stage(f) lives in '@story/stage' and uses these.
import * as THREE from 'three';
import {shotAt, TOTAL, sm01, type V3} from './clock';
import type {PersonP} from '../chars/rig';
import {LEG_DROP} from '../chars/charparts';
import type {CarP, MeterP} from '../kits/downtown/street';
import {stage} from '@story/stage';

/** car path: list of [frame, x, z] keys, smooth-stepped between keys; yaw follows the path tangent (front = (cos ry, -sin ry)) */
export type Key = [number, number, number];
export function pathAt(keys: Key[], lf: number): [number, number] {
  if (lf <= keys[0][0]) return [keys[0][1], keys[0][2]];
  for (let i = 1; i < keys.length; i++) if (lf <= keys[i][0]) { const [a, x0, z0] = keys[i - 1], [b, x1, z1] = keys[i], u = (lf - a) / (b - a);
    // x: constant speed inside a segment (eased only at the path ends), z: smooth lane change
    const ux = i === keys.length - 1 ? 1 - (1 - u) * (1 - u) : i === 1 && keys.length > 2 ? u * u : u;
    return [x0 + (x1 - x0) * ux, z0 + (z1 - z0) * sm01(u)]; }
  const k = keys[keys.length - 1]; return [k[1], k[2]];
}
export function carOn(keys: Key[], lf: number, col: string, base = Math.PI, driver?: string): CarP {
  const [x, z] = pathAt(keys, lf), [x2, z2] = pathAt(keys, lf + 1), [xb, zb] = pathAt(keys, lf - 1), dx = x2 - xb, dz = z2 - zb, mv = Math.hypot(dx, dz) > 1e-4;
  let ry = mv ? Math.atan2(-dz, dx) : base; if (mv && Math.cos(ry - base) < 0) ry += Math.PI;   // reversing keeps the nose
  let d = 0, px = keys[0][1], pz = keys[0][2]; for (let f = keys[0][0] + 1; f <= Math.min(lf, keys[keys.length - 1][0]); f++) { const q = pathAt(keys, f); d += Math.hypot(q[0] - px, q[1] - pz); px = q[0]; pz = q[1]; }
  return {p: [x, 0, z], ry, col, spin: d / 0.36, driver};
}
/** driver seat in world coordinates for a car pose (driver on the left = street side for a -x heading car) */
export const SEAT_Y = -0.07 + LEG_DROP;
export const seatOf = (c: CarP, side = 1): V3 => { const r = c.ry ?? 0, lx = -0.25, lz = -0.3 * side; return [c.p[0] + lx * Math.cos(r) + lz * Math.sin(r), SEAT_Y, c.p[2] - lx * Math.sin(r) + lz * Math.cos(r)]; };

/** story people without an explicit gaze look at the nearest scene partner (<= 4 m), else a meter close by (<= 2.5 m);
 *  people in cars and background walkers keep the rig default (off-centre resting turn). */
export function autoGaze(P: PersonP[], Mt: MeterP[]) {
  P.forEach((a) => {
    if (a.gaze || a.bg || a.inCar || a.look !== undefined) return;
    let best: V3 | undefined, bd = 4;
    for (const b of P) { if (b === a || b.bg) continue; const d = Math.hypot(b.p[0] - a.p[0], b.p[2] - a.p[2]); if (d < bd) { bd = d; best = [b.p[0], 1, b.p[2]]; } }
    if (!best) for (const m of Mt) { const d = Math.hypot(m.p[0] - a.p[0], m.p[2] - a.p[2]); if (d < Math.min(bd, 2.5)) { bd = d; best = [m.p[0], 1, m.p[2]]; } }
    if (best) a.gaze = best;
  });
}
export type Stage = ReturnType<typeof stage>;
/** per-person velocity (m/frame) from the neighbouring frame of the same shot -> walk direction / view choice */
export function velocities(f: number, st: Stage) {
  const name = shotAt(f).name, nf = shotAt(f + 1).name === name && f + 1 < TOTAL ? f + 1 : f - 1, o = stage(nf), sgn = nf > f ? 1 : -1;
  return st.people.map((p, i) => { const q = o.people[i]; if (!q || q.who !== p.who) return null;
    const v = new THREE.Vector3((q.p[0] - p.p[0]) * sgn, 0, (q.p[2] - p.p[2]) * sgn); return v.length() > 1 ? new THREE.Vector3() : v; });
}
export {stage};
```

## K21 — ricks-clips-studio/code/src/engine/kits/downtown/street.tsx

```text
// Street kit for the parking-meter short: 1930s cars, Park-O-Meters, horse (2D card), card table, newspaper, ticket, placards.
// Reusable for any 1930s street story.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {LOOK_RAMP as ramp, lookToon} from '../../look/look';   // LOOK

export type V3 = [number, number, number];
export type CarP = {p: V3; ry?: number; col?: string; spin?: number; door?: number; driver?: string};
export type MeterP = {p: V3; flag?: number; coin?: number; rise?: number};
export type Things = {table?: {p: V3; k?: number; chairs?: number[]; lift?: number}; bulb?: {p: V3; k: number}; rope?: [V3, V3]; horse?: {p: V3; dir?: 1 | -1; bob?: number; rope?: V3}; paper?: {p: V3; t: number; ry?: number};
  ticket?: {p: V3; ry?: number; s?: number; hand?: string}; placards?: {p: V3; text: string; tilt?: number}[]; coins?: {p: V3; n: number; t: number; hand?: string}[]};

const toon = lookToon;   // LOOK
const INK = '#241726';
const cv = (w: number, h: number) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const tex = (c: HTMLCanvasElement) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
const FONT = '"Archivo Black", Impact, sans-serif';

// ---------- painted textures ----------
const meterFace = () => { const c = cv(256, 320), g = c.getContext('2d')!;
  g.fillStyle = '#2f5a3a'; g.fillRect(0, 0, 256, 320);
  g.fillStyle = '#e9e2cc'; g.beginPath(); g.arc(128, 120, 92, Math.PI, 0); g.lineTo(220, 200); g.lineTo(36, 200); g.closePath(); g.fill();
  g.lineWidth = 8; g.strokeStyle = INK; g.stroke();
  g.fillStyle = INK; g.font = `900 30px ${FONT}`; g.textAlign = 'center'; g.fillText('PARK-O-METER', 128, 245); g.font = `900 40px ${FONT}`; g.fillStyle = '#f2c23a'; g.fillText('5¢  1 HR', 128, 295);
  g.strokeStyle = INK; g.lineWidth = 4; for (let i = 0; i <= 6; i++) { const a = Math.PI + (i / 6) * Math.PI; g.beginPath(); g.moveTo(128 + Math.cos(a) * 70, 150 + Math.sin(a) * 70); g.lineTo(128 + Math.cos(a) * 84, 150 + Math.sin(a) * 84); g.stroke(); }
  return tex(c); };
const paperTex = () => { const c = cv(512, 640), g = c.getContext('2d')!;
  g.fillStyle = '#efe6d0'; g.fillRect(0, 0, 512, 640); g.fillStyle = INK; g.textAlign = 'center';
  g.font = `900 46px ${FONT}`; g.fillText('THE DAILY NEWS', 256, 62); g.fillRect(24, 78, 464, 6);
  g.font = `900 92px ${FONT}`; ['METER', 'WAR', 'IN COURT!'].forEach((t, i) => { let fs = 92; while (g.measureText(t).width > 470) { fs -= 4; g.font = `900 ${fs}px ${FONT}`; } g.fillText(t, 256, 180 + i * 100); g.font = `900 92px ${FONT}`; });
  g.fillStyle = '#9a917c'; for (let r = 0; r < 9; r++) for (const x0 of [24, 264]) g.fillRect(x0, 470 + r * 18, 224, 8);
  return tex(c); };
const ticketTex = () => { const c = cv(256, 384), g = c.getContext('2d')!;
  g.fillStyle = '#f6efd8'; g.fillRect(0, 0, 256, 384); g.fillStyle = '#b2391f'; g.fillRect(0, 0, 256, 70);
  g.fillStyle = '#fff'; g.font = `900 34px ${FONT}`; g.textAlign = 'center'; g.fillText('TICKET', 128, 48);
  g.fillStyle = INK; g.font = `900 30px ${FONT}`; g.fillText('No. 1', 128, 118); g.fillStyle = '#9a917c'; for (let r = 0; r < 8; r++) g.fillRect(28, 150 + r * 26, 200 - (r % 3) * 30, 10);
  g.lineWidth = 8; g.strokeStyle = INK; g.strokeRect(4, 4, 248, 376); return tex(c); };
const placardTex = (t: string) => { const c = cv(512, 256), g = c.getContext('2d')!;
  g.fillStyle = '#f4ecd6'; g.fillRect(0, 0, 512, 256); g.lineWidth = 14; g.strokeStyle = INK; g.strokeRect(7, 7, 498, 242);
  g.fillStyle = '#b2391f'; g.textAlign = 'center'; g.textBaseline = 'middle'; let fs = 110; g.font = `900 ${fs}px ${FONT}`; while (g.measureText(t).width > 460) { fs -= 4; g.font = `900 ${fs}px ${FONT}`; }
  g.fillText(t, 256, 132); return tex(c); };
const cardTex = () => { const c = cv(64, 96), g = c.getContext('2d')!; g.fillStyle = '#fbf7ee'; g.fillRect(0, 0, 64, 96); g.strokeStyle = INK; g.lineWidth = 4; g.strokeRect(2, 2, 60, 92);
  g.fillStyle = '#b2391f'; g.font = `900 40px ${FONT}`; g.textAlign = 'center'; g.fillText('♥', 32, 62); return tex(c); };
const coinTex = () => { const c = cv(128, 128), g = c.getContext('2d')!; g.beginPath(); g.arc(64, 64, 56, 0, 7); g.fillStyle = '#d8d8d0'; g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke();
  g.fillStyle = '#8a8a82'; g.font = `900 64px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('5', 64, 68); return tex(c); };
/** flat 2D side-view horse (matches the cut-out characters), 512x420, hooves at the bottom */
const horseTex = () => { const c = cv(512, 420), g = c.getContext('2d')!; g.lineJoin = g.lineCap = 'round';
  const f = (col: string, lw = 9) => { g.fillStyle = col; g.fill(); g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); };
  const body = '#8a5530', dark = '#5a3420';
  for (const [x, back] of [[150, 1], [190, 0], [345, 1], [385, 0]] as [number, number][]) { g.beginPath(); g.roundRect(x - 13, 230, 26, 170, 12); f(back ? dark : body); g.beginPath(); g.roundRect(x - 16, 388, 32, 24, 6); f('#2a1d18', 6); }
  g.beginPath(); g.moveTo(108, 200); g.bezierCurveTo(120, 280, 120, 330, 80, 360); g.lineWidth = 26; g.strokeStyle = INK; g.stroke(); g.lineWidth = 16; g.strokeStyle = dark; g.stroke();   // tail
  g.beginPath(); g.ellipse(265, 205, 160, 72, 0, 0, 7); f(body);
  g.beginPath(); g.moveTo(360, 175); g.lineTo(420, 60); g.lineTo(470, 70); g.lineTo(420, 210); g.closePath(); f(body);   // neck
  g.beginPath(); g.ellipse(455, 85, 50, 30, 0.5, 0, 7); f(body);   // head
  g.beginPath(); g.moveTo(425, 45); g.lineTo(432, 18); g.lineTo(445, 46); g.closePath(); f(body, 6);   // ear
  g.beginPath(); g.moveTo(405, 55); g.bezierCurveTo(380, 110, 370, 150, 360, 185); g.lineWidth = 22; g.strokeStyle = dark; g.stroke();   // mane
  g.beginPath(); g.arc(452, 72, 7, 0, 7); g.fillStyle = INK; g.fill(); g.beginPath(); g.arc(495, 100, 4, 0, 7); g.fill();
  g.beginPath(); g.ellipse(250, 170, 60, 22, 0, 0, 7); g.fillStyle = 'rgba(255,255,255,0.12)'; g.fill();
  g.beginPath(); g.moveTo(255, 140); g.lineTo(255, 270); g.lineWidth = 8; g.strokeStyle = '#3a2a22'; g.stroke(); g.beginPath(); g.roundRect(215, 125, 90, 40, 10); f('#a8743a', 6);   // saddle
  return tex(c); };

const bulbTex = () => { const c = cv(256, 256), g = c.getContext('2d')!; g.lineJoin = 'round';
  g.fillStyle = 'rgba(255,236,150,.35)'; g.beginPath(); g.arc(128, 104, 112, 0, 7); g.fill();
  g.strokeStyle = '#ffe28a'; g.lineWidth = 10; for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; g.beginPath(); g.moveTo(128 + Math.cos(a) * 82, 104 + Math.sin(a) * 82); g.lineTo(128 + Math.cos(a) * 112, 104 + Math.sin(a) * 112); g.stroke(); }
  g.beginPath(); g.arc(128, 100, 58, Math.PI * 0.8, Math.PI * 2.2); g.lineTo(150, 170); g.lineTo(106, 170); g.closePath(); g.fillStyle = '#fff3a8'; g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke();
  g.fillStyle = '#9a917c'; g.fillRect(104, 172, 48, 34); g.strokeRect(104, 172, 48, 34); g.beginPath(); g.moveTo(112, 130); g.lineTo(122, 112); g.lineTo(134, 130); g.lineTo(144, 112); g.lineWidth = 5; g.stroke(); return tex(c); };
// ---------- materials (built once) ----------
const MAT = (() => { if (typeof document === 'undefined') return null as any; return {
  body: (c: string) => toon({color: c}, 1), chrome: toon({color: '#d8dde4', emissive: '#30343c'}, 1.5), tire: toon({color: '#26222a'}), white: toon({color: '#efe9dc'}),
  glass: new THREE.MeshBasicMaterial({color: '#9fc4e0', transparent: true, opacity: 0.22, depthWrite: false, side: THREE.DoubleSide}), lamp: new THREE.MeshBasicMaterial({color: new THREE.Color(1.6, 1.45, 1.1)}),
  iron: toon({color: '#2c3a30'}), meterHead: toon({color: '#3a6a48'}, 0.7), face: new THREE.MeshToonMaterial({gradientMap: ramp, map: meterFace()}), flag: toon({color: '#d8342a'}, 0.6),
  wood: toon({color: '#9a6a3a'}), cloth: toon({color: '#2f6f53'}), card: new THREE.MeshBasicMaterial({map: cardTex(), side: THREE.DoubleSide}),
  paper: new THREE.MeshToonMaterial({gradientMap: ramp, map: paperTex(), side: THREE.DoubleSide}), ticket: new THREE.MeshBasicMaterial({map: ticketTex(), side: THREE.DoubleSide}),
  horse: new THREE.MeshBasicMaterial({map: horseTex(), transparent: true, alphaTest: 0.5, side: THREE.DoubleSide}), coin: new THREE.MeshBasicMaterial({map: coinTex(), transparent: true, alphaTest: 0.5, side: THREE.DoubleSide}),
  blob: new THREE.MeshBasicMaterial({color: '#000', transparent: true, opacity: 0.3, depthWrite: false}), stick: toon({color: '#b08a5a'}), skin: toon({color: '#f3d9c0'}), rope: toon({color: '#c9a068'}),
  bulb: new THREE.MeshBasicMaterial({map: bulbTex(), transparent: true, alphaTest: 0.3, side: THREE.DoubleSide}),
  placard: new Map<string, THREE.Material>(),
}; })();
const placardMat = (t: string) => { if (!MAT.placard.has(t)) MAT.placard.set(t, new THREE.MeshToonMaterial({gradientMap: ramp, map: placardTex(t), side: THREE.DoubleSide})); return MAT.placard.get(t)!; };
const bodyMats = new Map<string, THREE.Material>(); const bodyMat = (c: string) => { if (!bodyMats.has(c)) bodyMats.set(c, MAT.body(c)); return bodyMats.get(c)!; };

// ---------- geometry ----------
const taper = new THREE.CylinderGeometry(0.6, 1, 1, 20), flare = new THREE.CylinderGeometry(0.45, 1, 1, 20);   // SHAPE: tapered post + flared foot
const box = new THREE.BoxGeometry(1, 1, 1), cyl = new THREE.CylinderGeometry(1, 1, 1, 20), sph = new THREE.SphereGeometry(1, 16, 12), plane = new THREE.PlaneGeometry(1, 1), circ = new THREE.CircleGeometry(1, 24);
/** 1930s sedan side silhouette (x = length, y = up), extruded across the width */
const WIN: [number, number][] = [[-0.9, 1.14], [-0.8, 1.5], [0.22, 1.5], [0.58, 1.14]];
const carGeo = (() => {
  const sh = new THREE.Shape(); // SHAPE: forward attitude - raked windshield, roof crowned toward the back, hood dipping to the grille, rounded tail (was level)
  const P: [number, number][] = [[-2.0, 0.42], [-2.08, 0.64], [-1.98, 0.9], [-1.66, 1.05], [-1.14, 1.1], [-1.0, 1.54], [-0.8, 1.68], [-0.2, 1.69], [0.26, 1.65], [0.42, 1.58], [0.8, 1.1], [1.7, 1.0], [2.04, 0.86], [2.1, 0.62], [2.02, 0.42]];
  sh.moveTo(...P[0]); for (const q of P.slice(1)) sh.lineTo(...q); sh.closePath();
  const hole = new THREE.Path(); hole.moveTo(...WIN[0]); for (const q of WIN.slice(1)) hole.lineTo(...q); hole.closePath(); sh.holes.push(hole);   /* see-through cabin */
  const g = new THREE.ExtrudeGeometry(sh, {depth: 1.42, bevelEnabled: true, bevelThickness: 0.08, bevelSize: 0.06, bevelSegments: 3, curveSegments: 6}); g.translate(0, 0, -0.71); return g; })();
const winGeo = (() => { const sh = new THREE.Shape(); sh.moveTo(...WIN[0]); for (const q of WIN.slice(1)) sh.lineTo(...q); sh.closePath(); return new THREE.ShapeGeometry(sh); })();
const fenderGeo = new THREE.SphereGeometry(1, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2);

export const Car: React.FC<{c: CarP}> = ({c}) => {
  const col = bodyMat(c.col ?? '#7a2f2a'), sp = c.spin ?? 0;
  return (
    <group position={c.p} rotation={[0, c.ry ?? 0, 0]}>
      <mesh geometry={circ} material={MAT.blob} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, 0]} scale={[2.3, 0.95, 1]} />
      <mesh geometry={carGeo} material={col} castShadow receiveShadow />
      {[-0.8, 0.8].map((z) => <mesh key={'w' + z} geometry={winGeo} material={MAT.glass} position={[0, 0, z]} />)}
      {[-1.3, 1.32].map((x) => [-0.78, 0.78].map((z) => <group key={x + '_' + z}>
        <mesh geometry={fenderGeo} material={col} position={[x, 0.5, z * 1.03]} scale={[0.62, 0.42, 0.26]} castShadow />
        <group position={[x, 0.36, z * 1.06]} rotation={[Math.PI / 2, sp, 0]}>
          <mesh geometry={cyl} material={MAT.tire} scale={[0.36, 0.22, 0.36]} castShadow /><mesh geometry={cyl} material={MAT.white} scale={[0.25, 0.23, 0.25]} />
          <mesh geometry={cyl} material={MAT.chrome} scale={[0.13, 0.24, 0.13]} /><mesh geometry={box} material={MAT.tire} scale={[0.04, 0.245, 0.2]} />
        </group></group>))}
      {[-0.8, 0.8].map((z) => <mesh key={z} geometry={box} material={MAT.tire} position={[0, 0.34, z * 1.02]} scale={[2.2, 0.05, 0.22]} />)}
      {[-2.16, 2.16].map((x) => <mesh key={x} geometry={box} material={MAT.chrome} position={[x, 0.46, 0]} scale={[0.08, 0.1, 1.7]} castShadow />)}
      <mesh geometry={box} material={MAT.chrome} position={[2.1, 0.76, 0]} scale={[0.06, 0.32, 0.62]} />
      {[-0.5, 0.5].map((z) => <group key={z}><mesh geometry={sph} material={MAT.chrome} position={[2.0, 1.02, z]} scale={0.13} /><mesh geometry={circ} material={MAT.lamp} position={[2.12, 1.02, z]} rotation={[0, Math.PI / 2, 0]} scale={0.1} /></group>)}
      <mesh geometry={sph} material={MAT.chrome} position={[2.06, 1.1, 0]} scale={[0.05, 0.08, 0.05]} />
      {c.driver && <group position={[-0.25, 0, -0.3]}>
        <mesh geometry={sph} material={MAT.skin} position={[0, 1.3, 0]} scale={[0.15, 0.17, 0.15]} />
        <mesh geometry={cyl} material={bodyMat(c.driver)} position={[0, 1.44, 0]} scale={[0.13, 0.1, 0.13]} /><mesh geometry={cyl} material={bodyMat(c.driver)} position={[0, 1.4, 0]} scale={[0.22, 0.02, 0.22]} />
        <mesh geometry={box} material={bodyMat(c.driver)} position={[0, 1.02, 0]} scale={[0.3, 0.36, 0.4]} /></group>}
    </group>
  );
};

/** Park-O-Meter on a post: flag 0..1 = red "expired" flag up; coin 0..1 = nickel dropping into the slot; rise 0..1 = pop-in */
export const Meter: React.FC<{c: MeterP}> = ({c}) => {
  const fl = c.flag ?? 0, r = c.rise ?? 1;
  return (
    <group position={c.p} scale={[1, r, 1]}>
      <mesh geometry={circ} material={MAT.blob} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, 0]} scale={0.22} />
      <mesh geometry={taper} material={MAT.iron} position={[0, 0.55, 0]} scale={[0.042, 1.1, 0.042]} castShadow />
      <mesh geometry={flare} material={MAT.iron} position={[0, 0.05, 0]} scale={[0.085, 0.1, 0.085]} castShadow />
      <group position={[0, 1.22, 0]}>
        <mesh geometry={box} material={MAT.meterHead} scale={[0.22, 0.28, 0.16]} castShadow />
        <mesh geometry={cyl} material={MAT.meterHead} position={[0, 0.14, 0]} rotation={[Math.PI / 2, 0, 0]} scale={[0.11, 0.16, 0.11]} castShadow />
        <mesh geometry={plane} material={MAT.face} position={[0, 0.02, 0.0805]} scale={[0.2, 0.26, 1]} />
        <mesh geometry={plane} material={MAT.face} position={[0, 0.02, -0.0805]} rotation={[0, Math.PI, 0]} scale={[0.2, 0.26, 1]} />
        <mesh geometry={box} material={MAT.iron} position={[0.0, 0.0, 0.083]} rotation={[0, 0, -1.2 + 2.0 * (1 - fl) * (c.coin !== undefined ? Math.min(1, c.coin * 1.4) : 1) * (fl > 0 ? 0 : 1)]} scale={[0.006, 0.07, 0.004]} />
        <mesh geometry={box} material={MAT.iron} position={[0.07, 0.1, 0.0]} scale={[0.04, 0.012, 0.03]} />
        {fl > 0.01 && <group position={[0.0, -0.02, 0]} rotation={[0, 0, -Math.PI / 2 * (1 - fl)]} scale={0.3 + 0.7 * Math.min(1, fl * 1.6)}>
          <mesh geometry={box} material={MAT.flag} position={[0, 0.17, 0.09]} scale={[0.012, 0.18, 0.012]} />
          <mesh geometry={box} material={MAT.flag} position={[0.05, 0.24, 0.09]} scale={[0.1, 0.07, 0.006]} />
        </group>}
        {c.coin !== undefined && c.coin > 0 && c.coin < 1 && <mesh geometry={plane} material={MAT.coin} position={[0.07, 0.34 - c.coin * 0.24, 0.02]} rotation={[0, Math.PI / 2 - 0.3, 0]} scale={0.06} />}
      </group>
    </group>
  );
};

export const ThingsView: React.FC<{t: Things; f: number; cam: THREE.Vector3}> = ({t, f, cam}) => {
  const face = (p: V3) => Math.atan2(cam.x - p[0], cam.z - p[2]);
  return (<>
    {t.table && <group position={t.table.p} scale={t.table.k ?? 1}>
      <mesh geometry={circ} material={MAT.blob} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, 0]} scale={0.8} /><group position={[0, t.table.lift ?? 0, 0]}>
      <mesh geometry={box} material={MAT.cloth} position={[0, 0.74, 0]} scale={[0.9, 0.04, 0.9]} castShadow />
      {[[-0.4, -0.4], [0.4, -0.4], [-0.4, 0.4], [0.4, 0.4]].map(([x, z], i) => <mesh key={i} geometry={box} material={MAT.wood} position={[x, 0.37, z]} scale={[0.04, 0.74, 0.04]} />)}
      </group>{[[0, 0.75], [0.75, 0], [0, -0.75], [-0.75, 0]].map(([x, z], i) => (t.table!.chairs ?? [0, 1, 2, 3]).includes(i) && <group key={'c' + i} position={[x, 0, z]} rotation={[0, Math.atan2(-x, -z), 0]}>
        <mesh geometry={box} material={MAT.wood} position={[0, 0.45, 0]} scale={[0.42, 0.04, 0.4]} castShadow />
        <mesh geometry={box} material={MAT.wood} position={[0, 0.72, -0.19]} scale={[0.42, 0.5, 0.04]} castShadow />
        {[[-0.18, -0.17], [0.18, -0.17], [-0.18, 0.17], [0.18, 0.17]].map(([a, b], j) => <mesh key={j} geometry={box} material={MAT.wood} position={[a, 0.22, b]} scale={[0.03, 0.45, 0.03]} />)}
      </group>)}
      {(t.table.lift ?? 0) === 0 && Array.from({length: 7}, (_, i) => <mesh key={'k' + i} geometry={plane} material={MAT.card} position={[Math.cos(i * 1.7) * 0.22, 0.765 + i * 0.001, Math.sin(i * 2.3) * 0.22]} rotation={[-Math.PI / 2, 0, i * 0.9]} scale={[0.09, 0.13, 1]} />)}
    </group>}
    {t.horse && <group position={t.horse.p}>
      <mesh geometry={circ} material={MAT.blob} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, 0]} scale={[1.2, 0.45, 1]} />
      <mesh geometry={plane} material={MAT.horse} position={[0, 0.98 + (t.horse.bob ?? 0), 0]} rotation={[0, face(t.horse.p), 0]} scale={[2.4 * (t.horse.dir ?? 1), 1.97, 1]} />
    </group>}
    {t.horse?.rope && (() => { const h = t.horse!, th = face(h.p), d = h.dir ?? 1; const end: V3 = [h.p[0] + Math.cos(th) * 0.86 * d, 1.42 + (h.bob ?? 0), h.p[2] - Math.sin(th) * 0.86 * d];
      return <ThingsView t={{rope: [h.rope!, end]}} f={f} cam={cam} />; })()}
    {t.paper && (() => { const u = Math.min(1, t.paper.t), s = 0.15 + 0.85 * (1 - Math.pow(1 - u, 3));
      return <mesh geometry={plane} material={MAT.paper} position={t.paper.p} rotation={[0, (t.paper.ry ?? 0) + (1 - u) * 9.4, (1 - u) * 1.2]} scale={[0.8 * s, 1.0 * s, 1]} />; })()}
    {t.bulb && t.bulb.k > 0 && <mesh geometry={plane} material={MAT.bulb} position={t.bulb.p} rotation={[0, face(t.bulb.p), 0]} scale={0.5 * t.bulb.k} />}
    {t.rope && (() => { const a = new THREE.Vector3(...t.rope[0]), b = new THREE.Vector3(...t.rope[1]), m = a.clone().lerp(b, 0.5).add(new THREE.Vector3(0, -0.12, 0));
      return [[a, m], [m, b]].map(([p, q], i) => { const d = q.clone().sub(p), L = d.length(); return <mesh key={'r' + i} geometry={cyl} material={MAT.rope} position={p.clone().lerp(q, 0.5)} quaternion={new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize())} scale={[0.012, L, 0.012]} />; }); })()}
    {t.ticket && <mesh geometry={plane} material={MAT.ticket} position={t.ticket.p} rotation={[0, t.ticket.ry ?? face(t.ticket.p), 0]} scale={[0.14 * (t.ticket.s ?? 1), 0.21 * (t.ticket.s ?? 1), 1]} />}
    {t.placards?.map((q, i) => <group key={'pl' + i} position={q.p} rotation={[0, face(q.p), q.tilt ?? Math.sin(f * 0.25 + i) * 0.12]}>
      <mesh geometry={box} material={MAT.stick} position={[0, -0.45, -0.01]} scale={[0.04, 0.9, 0.02]} />
      <mesh geometry={plane} material={placardMat(q.text)} scale={[0.7, 0.35, 1]} />
    </group>)}
    {t.coins?.map((c, i) => Array.from({length: c.n}, (_, j) => <mesh key={i + '_' + j} geometry={plane} material={MAT.coin} position={[c.p[0] + (j - (c.n - 1) / 2) * 0.05, c.p[1] + Math.sin(c.t * 6 + j) * 0.01, c.p[2]]} rotation={[0, face(c.p), 0]} scale={0.05} />))}
  </>);
};
```

## K22 — ricks-clips-studio/code/src/engine/kits/downtown/town.tsx

```text
// The 1930s downtown block: parametric storefronts on both sides, towers, painted sky, street surfaces + furniture.
// All static geometry is merged into a handful of meshes (one per material) and built once; layout lives in § K23.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {LOOK_SKY, LOOK_RAMP as ramp, lookColor, lookToon, lookHex, LOOK_PREM, X, V5, lookPal, type Tod} from '../../look/look';   // LOOK
import {drawBrick, drawAsphalt, drawSidewalk} from '../../look/draw';
import {UNITS, Unit, unitH, GF, FLH, DEPTH, NEAR_Z, FAR_Z, CURB_N, CURB_F, TOWERS, LAMPS_N, LAMPS_F, CLOCK, HYDRANTS, MAILBOX, BINS} from './townData';

const INK = '#241726', FONT = '"Archivo Black", Impact, sans-serif';
const cv = (w: number, h: number) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const tex = (c: HTMLCanvasElement, rep = false) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };
const R = (s: number) => () => ((s = (s * 16807 + 11) % 2147483647) / 2147483647);
const toon = lookToon;   // LOOK: soft ramp + harmonised colours

// ---------------- atlas: signs (32 slots 512x128), shop displays (8 slots 512x384), doors, upper windows (16 slots 128x256) ----------------
const AW = 2048;
type UVR = [number, number, number, number];   // u0 v0 u1 v1 (v up)
const px2uv = (x: number, y: number, w: number, h: number): UVR => [x / AW, 1 - (y + h) / AW, (x + w) / AW, 1 - y / AW];
const signSlot = (i: number) => px2uv((i % 4) * 512, Math.floor(i / 4) * 128, 512, 128);
const dispSlot = (i: number) => px2uv((i % 4) * 512, 1024 + Math.floor(i / 4) * 384, 512, 384);
const winSlot = (i: number) => px2uv((i % 16) * 128, 1792, 128, 256);
const SIGNS: string[] = [];   // index = slot
const signIndex = (t: string) => { let i = SIGNS.indexOf(t); if (i < 0) { SIGNS.push(t); i = SIGNS.length - 1; } return i; };
const SIGN_STYLE = new Map<string, [string, string]>();
function paintAtlas() {
  const c = cv(AW, AW), g = c.getContext('2d')!; g.lineJoin = 'round';
  // signs
  SIGNS.forEach((t, i) => { const x = (i % 4) * 512, y = Math.floor(i / 4) * 128, [bg, fg] = SIGN_STYLE.get(t) ?? ['#241726', '#f2e3c0'];
    g.fillStyle = bg; g.fillRect(x, y, 512, 128); g.lineWidth = 10; g.strokeStyle = fg; g.strokeRect(x + 9, y + 9, 494, 110); g.lineWidth = 4; g.strokeStyle = INK; g.strokeRect(x + 2, y + 2, 508, 124);
    g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; let fs = 78; g.font = `900 ${fs}px ${FONT}`; while (g.measureText(t).width > 450) { fs -= 3; g.font = `900 ${fs}px ${FONT}`; }
    g.fillText(t, x + 256, y + 68); });
  // shop displays: warm interior, shelves, goods silhouettes, glass reflection
  const goods: ((x: number, y: number, r: () => number) => void)[] = [
    (x, y, r) => { for (let k = 0; k < 9; k++) { g.fillStyle = ['#d0532f', '#f2b234', '#3f8a86', '#7aa04a'][k % 4]; g.fillRect(x + 40 + (k % 3) * 150, y + 120 + Math.floor(k / 3) * 80, 110, 50); } },
    (x, y, r) => { for (let k = 0; k < 6; k++) { const cx = x + 90 + (k % 3) * 165, cy = y + 150 + Math.floor(k / 3) * 120; g.fillStyle = ['#5a3a2a', '#2b2a33', '#8a6a48', '#2f4f6a'][k % 4];
      g.beginPath(); g.ellipse(cx, cy + 22, 62, 14, 0, 0, 7); g.fill(); g.fillRect(cx - 38, cy - 30, 76, 52); g.fillStyle = '#b2391f'; g.fillRect(cx - 38, cy + 6, 76, 10); g.fillStyle = '#7a5a3a'; g.fillRect(cx - 6, cy + 30, 12, 60); } },
    (x, y, r) => { for (let k = 0; k < 5; k++) { g.save(); g.translate(x + 70 + k * 92, y + 180 + (k % 2) * 30); g.rotate((r() - 0.5) * 0.4); g.fillStyle = '#efe6d0'; g.fillRect(-40, -60, 80, 110); g.fillStyle = INK; g.fillRect(-32, -50, 64, 12); for (let l = 0; l < 6; l++) g.fillRect(-32, -30 + l * 12, 64 - (l % 2) * 20, 5); g.restore(); } },
    (x, y, r) => { for (let k = 0; k < 14; k++) { const bx = x + 40 + (k % 7) * 64, by = y + 130 + Math.floor(k / 7) * 110; g.fillStyle = ['#4d8f5a', '#b8742a', '#5b8fb5', '#c8432a', '#8a4a3a'][k % 5]; g.fillRect(bx, by, 34, 70); g.fillRect(bx + 10, by - 20, 14, 22); g.fillStyle = '#f2e3c0'; g.fillRect(bx + 4, by + 28, 26, 18); } },
    (x, y, r) => { g.fillStyle = 'rgba(30,20,30,.55)'; g.fillRect(x, y, 512, 384); g.fillStyle = '#e9b64a'; g.font = `900 64px ${FONT}`; g.textAlign = 'center'; g.fillText('BANK', x + 256, y + 170); g.fillStyle = '#b8a070'; for (let k = 0; k < 5; k++) g.fillRect(x + 60 + k * 90, y + 220, 14, 120); },
    (x, y, r) => { for (let k = 0; k < 8; k++) { const cx = x + 70 + (k % 4) * 120, cy = y + 160 + Math.floor(k / 4) * 110; g.fillStyle = ['#5a3420', '#2a1d18', '#b2391f', '#7a3b22'][k % 4]; g.beginPath(); g.moveTo(cx - 40, cy + 20); g.lineTo(cx + 45, cy + 20); g.lineTo(cx + 45, cy + 5); g.lineTo(cx - 5, cy - 5); g.lineTo(cx - 10, cy - 30); g.lineTo(cx - 40, cy - 30); g.closePath(); g.fill(); } },
    (x, y, r) => { for (let k = 0; k < 6; k++) { const cx = x + 90 + (k % 3) * 165, cy = y + 170 + Math.floor(k / 3) * 110; g.fillStyle = '#f2e3c0'; g.fillRect(cx - 60, cy + 20, 120, 8); g.fillStyle = ['#e8b868', '#d9a04a', '#f0c8d0', '#c4863a'][k % 4]; g.beginPath(); g.ellipse(cx, cy, 52, 26, 0, Math.PI, 0); g.fill(); g.fillRect(cx - 52, cy, 104, 20); } },
    (x, y, r) => { g.fillStyle = '#8a2a2a'; g.fillRect(x + 20, y + 40, 90, 344); g.fillRect(x + 402, y + 40, 90, 344); g.fillStyle = '#f6d890'; g.beginPath(); g.arc(x + 256, y + 150, 40, 0, 7); g.fill(); g.fillStyle = '#6a4a3a'; g.fillRect(x + 160, y + 250, 190, 70); },
  ];
  for (let i = 0; i < 8; i++) { const x = (i % 4) * 512, y = 1024 + Math.floor(i / 4) * 384, rnd = R(31 + i);
    const gr = g.createLinearGradient(0, y, 0, y + 384); gr.addColorStop(0, '#7a5a48'); gr.addColorStop(0.5, '#c89a6a'); gr.addColorStop(1, '#8a6040'); g.fillStyle = gr; g.fillRect(x, y, 512, 384);
    g.fillStyle = 'rgba(255,230,180,.35)'; g.beginPath(); g.ellipse(x + 256, y + 60, 220, 70, 0, 0, 7); g.fill();
    g.fillStyle = '#5a3a2a'; g.fillRect(x, y + 330, 512, 54); goods[i](x, y, rnd);
    g.fillStyle = 'rgba(255,255,255,.22)'; g.beginPath(); g.moveTo(x + 300, y); g.lineTo(x + 380, y); g.lineTo(x + 180, y + 384); g.lineTo(x + 100, y + 384); g.closePath(); g.fill();
    g.fillStyle = 'rgba(255,255,255,.12)'; g.beginPath(); g.moveTo(x + 420, y); g.lineTo(x + 450, y); g.lineTo(x + 250, y + 384); g.lineTo(x + 220, y + 384); g.closePath(); g.fill(); }
  // door slot = display slot 8 region is out of the atlas: doors use upper-window slot 15 (dark glass with a lettered panel) -> painted below
  // upper windows: sky reflection + curtains / blinds / plants
  for (let i = 0; i < 16; i++) { const x = i * 128, y = 1792, rnd = R(97 + i * 7);
    const gr = g.createLinearGradient(0, y, 0, y + 256); gr.addColorStop(0, i === 15 ? '#2a2430' : '#6f9cc8'); gr.addColorStop(1, i === 15 ? '#4a3a40' : '#2c3a58'); g.fillStyle = gr; g.fillRect(x, y, 128, 256);
    if (i === 15) { g.fillStyle = 'rgba(255,220,160,.25)'; g.fillRect(x + 14, y + 20, 100, 150); g.fillStyle = '#e9b64a'; g.fillRect(x + 30, y + 120, 68, 6); continue; }
    const k = i % 5, cc = ['#c8432a', '#f2e3c0', '#2f6f73', '#e9b64a', '#8a3a5a'][Math.floor(rnd() * 5)];
    if (k === 0 || k === 3) { g.fillStyle = cc; g.fillRect(x, y, 34, 256); g.fillRect(x + 94, y, 34, 256); g.fillRect(x, y, 128, 26); }
    if (k === 1) { g.fillStyle = '#efe2c0'; g.fillRect(x, y, 128, 60 + rnd() * 100); g.fillStyle = 'rgba(0,0,0,.15)'; for (let l = 0; l < 12; l++) g.fillRect(x, y + l * 12, 128, 2); }
    if (k === 2) { g.fillStyle = '#3a6a3a'; g.beginPath(); g.ellipse(x + 64, y + 200, 34, 26, 0, 0, 7); g.fill(); g.fillStyle = '#b8742a'; g.fillRect(x + 46, y + 214, 36, 40); }
    if (k === 4) { g.fillStyle = 'rgba(255,220,150,.5)'; g.fillRect(x, y, 128, 256); g.fillStyle = cc; g.fillRect(x, y, 128, 30); }
    g.fillStyle = 'rgba(255,255,255,.25)'; g.beginPath(); g.moveTo(x + 70, y); g.lineTo(x + 100, y); g.lineTo(x + 40, y + 256); g.lineTo(x + 10, y + 256); g.closePath(); g.fill(); }
  return tex(c);
}
// awnings: 8 slots 1024x128 (stripes 0-100, scallops 100-128)
function paintAwnings(pairs: [string, string][]) {
  const c = cv(1024, 1024), g = c.getContext('2d')!;
  pairs.forEach(([a, b], i) => { const y = i * 128; for (let k = 0; k < 16; k++) { g.fillStyle = k % 2 ? b : a; g.fillRect(k * 64, y, 64, 100); }
    g.fillStyle = 'rgba(0,0,0,.12)'; for (let k = 0; k < 16; k++) g.fillRect(k * 64 + 54, y, 10, 100); g.fillStyle = 'rgba(255,255,255,.18)'; g.fillRect(0, y, 1024, 8);
    for (let k = 0; k < 16; k++) { g.fillStyle = k % 2 ? b : a; g.beginPath(); g.moveTo(k * 64, y + 100); g.lineTo(k * 64 + 64, y + 100); g.lineTo(k * 64 + 64, y + 108); g.arc(k * 64 + 32, y + 108, 32, 0, Math.PI); g.closePath(); g.fill();
      g.strokeStyle = INK; g.lineWidth = 3; g.beginPath(); g.arc(k * 64 + 32, y + 108, 32, 0, Math.PI); g.stroke(); } });
  return tex(c);
}
const awnUV = (i: number, valance: boolean): UVR => valance ? [0, 1 - (i * 128 + 128) / 1024, 1, 1 - (i * 128 + 100) / 1024] : [0, 1 - (i * 128 + 100) / 1024, 1, 1 - i * 128 / 1024];
function paintTower() {   // one window bay (3 m x 3.4 m) on a light wall; tinted per tower by vertex colour
  const c = cv(256, 256), g = c.getContext('2d')!; g.fillStyle = '#ece6dc'; g.fillRect(0, 0, 256, 256);
  g.fillStyle = 'rgba(0,0,0,.06)'; for (let y = 0; y < 256; y += 16) g.fillRect(0, y, 256, 2);
  g.fillStyle = '#d8d0c4'; g.fillRect(0, 236, 256, 20); const gr = g.createLinearGradient(0, 50, 0, 200); gr.addColorStop(0, '#8fb0d8'); gr.addColorStop(1, '#3a4a68'); g.fillStyle = gr; g.fillRect(70, 50, 116, 150);
  g.fillStyle = '#f4efe6'; g.fillRect(64, 200, 128, 10); g.fillRect(124, 50, 8, 150); g.fillStyle = 'rgba(255,255,255,.25)'; g.fillRect(140, 50, 18, 150); return tex(c, true);
}
function paintSky(SK: (typeof LOOK_SKY)['day']) {
  const c = cv(2048, 512), g = c.getContext('2d')!, rnd = R(5), gr = g.createLinearGradient(0, 0, 0, 512);
  SK.stops.forEach(([k, c]) => gr.addColorStop(k, c)); g.fillStyle = gr; g.fillRect(0, 0, 2048, 512);   // LOOK sky
  if (SK.glow) { const gl = g.createLinearGradient(0, 512 * (SK.glow[0] - 0.22), 0, 512 * (SK.glow[0] + 0.06)); gl.addColorStop(0, 'rgba(0,0,0,0)'); gl.addColorStop(0.8, SK.glow[1]); gl.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gl; g.fillRect(0, 0, 2048, 512); }
  for (let i = 0; i < 22; i++) { const x = rnd() * 2048, y = 40 + rnd() * 200, s = 0.6 + rnd() * 1.2; g.fillStyle = SK.cloud;
    for (let k = 0; k < 6; k++) { g.beginPath(); g.ellipse(x + k * 34 * s, y - Math.sin(k / 5 * Math.PI) * 18 * s, 44 * s, 26 * s, 0, 0, 7); g.fill(); } g.fillStyle = SK.cloudShade; g.fillRect(x - 40 * s, y + 8 * s, 240 * s, 10 * s); }
  // distant skyline: two hazy layers (Colour v2: denser blue haze colours, LOOK_SKY.skyline)
  const layers: [number, number, string][] = [[0.5, 300, SK.skyline[0]], [1, 360, SK.skyline[1]]];
  for (const [a, top, col] of layers) { let x = 0; g.fillStyle = col;
    while (x < 2048) { const w = 30 + rnd() * 70, h = (40 + rnd() * 120) * a + (rnd() < 0.12 ? 90 : 0); g.fillRect(x, top + 120 - h, w, 512); if (rnd() < 0.3) g.fillRect(x + w * 0.4, top + 120 - h - 30, w * 0.2, 30); x += w + rnd() * 6; } }
  return tex(c, true);
}

// ---------------- geometry builder ----------------
type Bucket = THREE.BufferGeometry[];
const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _e = new THREE.Euler(), _c = new THREE.Color();
function fin(g: THREE.BufferGeometry, col: string, uvMode: 'world' | 'keep', mat: THREE.Matrix4, uvr?: UVR, uvScale: [number, number] = [1, 1]) {
  let c = g.index ? g.toNonIndexed() : g; c.applyMatrix4(mat);
  const n = c.attributes.position.count, P = c.attributes.position, N = c.attributes.normal, colA = new Float32Array(n * 3); _c.copy(lookColor(col));   // LOOK
  for (let i = 0; i < n; i++) colA.set([_c.r, _c.g, _c.b], i * 3);
  c.setAttribute('color', new THREE.BufferAttribute(colA, 3));
  const uv = c.attributes.uv as THREE.BufferAttribute;
  if (uvMode === 'world') for (let i = 0; i < n; i++) { const nx = Math.abs(N.getX(i)), ny = Math.abs(N.getY(i)); const x = P.getX(i), y = P.getY(i), z = P.getZ(i);
    if (ny > 0.7) uv.setXY(i, x / uvScale[0], z / uvScale[1]); else if (nx > 0.7) uv.setXY(i, z / uvScale[0], y / uvScale[1]); else uv.setXY(i, x / uvScale[0], y / uvScale[1]); }
  else if (uvr) for (let i = 0; i < n; i++) uv.setXY(i, uvr[0] + uv.getX(i) * (uvr[2] - uvr[0]), uvr[1] + uv.getY(i) * (uvr[3] - uvr[1]));
  return c;
}
// SHAPE: street furniture uses tapered / flared solids instead of straight cylinders (same part count, no added detail)
const TAPER = new THREE.CylinderGeometry(0.55, 1, 1, 14), FLARE = new THREE.CylinderGeometry(0.4, 1, 1, 14), BUCKET = new THREE.CylinderGeometry(1, 0.8, 1, 14);
const BOX = new THREE.BoxGeometry(1, 1, 1), PLANE = new THREE.PlaneGeometry(1, 1), CYL = new THREE.CylinderGeometry(1, 1, 1, 14), SPH = new THREE.SphereGeometry(1, 12, 8), CONE = new THREE.CylinderGeometry(0.3, 1, 1, 14, 1, true);
class Build {
  B: Record<string, Bucket> = {}; base = new THREE.Matrix4();
  at(p: [number, number, number], s: [number, number, number], r: [number, number, number] = [0, 0, 0]) { _m.compose(new THREE.Vector3(...p), _q.setFromEuler(_e.set(...r)), new THREE.Vector3(...s)); return this.base.clone().multiply(_m); }
  push(k: string, g: THREE.BufferGeometry) { (this.B[k] ??= []).push(g); }
  box(k: string, col: string, p: [number, number, number], s: [number, number, number], r?: [number, number, number], uvs?: [number, number]) { this.push(k, fin(BOX, col, 'world', this.at(p, s, r), undefined, uvs)); }
  quad(k: string, uvr: UVR, p: [number, number, number], s: [number, number], r?: [number, number, number], col = '#ffffff') { this.push(k, fin(PLANE, col, 'keep', this.at(p, [s[0], s[1], 1], r), uvr)); }
  geo(k: string, g: THREE.BufferGeometry, col: string, p: [number, number, number], s: [number, number, number], r?: [number, number, number]) { this.push(k, fin(g, col, 'keep', this.at(p, s, r), [0, 0, 0.001, 0.001])); }
}
const dark = (c: string, k = 0.55) => '#' + new THREE.Color(c).multiplyScalar(k).getHexString();

function storefront(b: Build, u: Unit, awnI: number) {
  const w = u.x1 - u.x0, cx = (u.x0 + u.x1) / 2, H = unitH(u), wallK = u.wall.startsWith('brick') ? u.wall : 'col', wallC = u.wall.startsWith('brick') ? '#ffffff' : u.wall, tr = u.trim, rnd = R(Math.round(cx * 13 + u.side * 7 + 1000));
  b.base = new THREE.Matrix4().makeTranslation(cx, 0, u.side === 1 ? NEAR_Z : FAR_Z); if (u.side === -1) b.base.multiply(new THREE.Matrix4().makeRotationY(Math.PI));
  // body (interior units: only a facade slab, the room behind is a hand-built set)
  if (u.interior) { b.box(wallK, wallC, [0, H / 2, -0.1], [w, H, 0.2]); b.box(wallK, wallC, [0, (H + 3.2) / 2, -DEPTH / 2], [w, H - 3.2, DEPTH]); }
  else b.box(wallK, wallC, [0, H / 2, -DEPTH / 2], [w, H, DEPTH]);
  for (const s of [-1, 1]) b.box('col', tr, [s * (w / 2 - 0.18), H / 2, 0.06], [0.36, H, 0.14]);   // pilasters
  // ground floor
  const dx = u.door ?? 0, sd = dark(u.signBg, 0.8);
  b.box('col', dark(u.signBg, 0.7), [0, 0.3, 0.06], [w - 0.7, 0.6, 0.12]);
  b.quad('glassA', winSlot(15), [dx, 1.2, 0.035], [1.2, 2.3]);   // door
  for (const [x, ww] of [[dx - 0.66, 0.1], [dx + 0.66, 0.1]] as [number, number][]) b.box('col', sd, [x, 1.2, 0.07], [ww, 2.4, 0.1]);
  b.box('col', sd, [dx, 2.4, 0.07], [1.42, 0.1, 0.1]); b.box('col', '#b8864e', [dx + 0.42, 1.15, 0.09], [0.04, 0.3, 0.04]);
  const L0 = -w / 2 + 0.4, L1 = dx - 0.75, R0 = dx + 0.75, R1 = w / 2 - 0.4;
  for (const [a, c] of [[L0, L1], [R0, R1]]) { if (c - a < 0.6) continue; const m = (a + c) / 2, ww = c - a;
    b.quad('glassA', dispSlot(u.disp), [m, 1.68, 0.03], [ww, 2.15]);
    b.box('col', sd, [m, 2.8, 0.07], [ww + 0.1, 0.1, 0.1]); b.box('col', sd, [m, 0.62, 0.08], [ww + 0.14, 0.06, 0.18]);
    for (const x of [a, c]) b.box('col', sd, [x, 1.7, 0.07], [0.08, 2.2, 0.1]);
    const nm = Math.max(0, Math.round(ww / 1.3) - 1); for (let i = 1; i <= nm; i++) b.box('col', sd, [a + (ww * i) / (nm + 1), 1.7, 0.07], [0.05, 2.2, 0.08]); }
  b.box('col', tr, [0, 2.95, 0.05], [w - 0.7, 0.18, 0.1]);   // transom band
  b.box('col', dark(u.signBg, 0.6), [0, 3.62, 0.05], [w - 1.0, 0.9, 0.1]); b.quad('sign', signSlot(signIndex(u.sign)), [0, 3.62, 0.105], [w - 1.2, 0.74]);
  b.box('col', tr, [0, GF - 0.12, 0.1], [w, 0.2, 0.3]);
  if (u.awn) { const ww = w - 0.5, d = 1.25, dy = 0.55, L = Math.hypot(d, dy), ang = Math.atan2(dy, d);
    b.quad('awn', awnUV(awnI, false), [0, 3.05 - dy / 2, d / 2], [ww, L], [-Math.PI / 2 + ang, 0, 0]);
    b.quad('awn', awnUV(awnI, true), [0, 3.05 - dy - 0.14, d], [ww, 0.28]); b.box('col', INK, [0, 3.05 - dy, d], [ww, 0.03, 0.03]); }
  // upper floors
  const n = Math.max(1, Math.floor((w - 0.6) / 1.55)), sp = (w - 0.6) / n;
  for (let k = 1; k < u.floors; k++) { const y0 = GF + (k - 1) * FLH; if (k > 1) b.box('col', tr, [0, y0, 0.06], [w, 0.14, 0.12]);
    for (let i = 0; i < n; i++) { const x = -w / 2 + 0.3 + sp * (i + 0.5), y = y0 + 1.6, ww = 0.9, hh = 1.7;
      b.quad('glassA', winSlot(Math.floor(rnd() * 15)), [x, y, 0.02], [ww, hh]);
      b.box('col', tr, [x, y + hh / 2 + 0.05, 0.05], [ww + 0.2, 0.1, 0.1]); b.box('col', tr, [x, y - hh / 2 - 0.05, 0.08], [ww + 0.3, 0.08, 0.2]);
      for (const s of [-1, 1]) b.box('col', tr, [x + s * (ww / 2 + 0.04), y, 0.05], [0.08, hh, 0.08]);
      b.box('col', tr, [x, y + 0.1, 0.04], [ww, 0.05, 0.05]);
      if (rnd() < 0.18) b.box('col', '#7aa04a', [x, y - hh / 2 - 0.02, 0.2], [ww, 0.14, 0.22]); } }
  // cornice
  b.box('col', tr, [0, H - 0.55, 0.06], [w, 0.3, 0.12]); b.box('col', tr, [0, H - 0.22, 0.18], [w + 0.1, 0.24, 0.42]); b.box('col', dark(tr, 0.8), [0, H + 0.03, -0.1], [w, 0.14, 0.4]);
  if (u.blade && u.floors > 1) { const x = w / 2 - 0.7, y = GF + 1.7, si = signIndex(u.blade), uv = signSlot(si);
    b.box('col', dark(u.signBg, 0.6), [x, y, 0.75], [0.12, 2.5, 1.05]);
    for (const s of [-1, 1]) b.quad('sign', uv, [x + s * 0.065, y, 0.75], [2.3, 0.85], [0, s * Math.PI / 2, s * Math.PI / 2]);
    b.box('col', INK, [x, y + 0.9, 0.2], [0.04, 0.04, 0.5]); }
  if (u.tank) { const x = -w / 4, z = -3; b.geo('col', CYL, '#8a6040', [x, H + 1.6, z], [0.9, 1.4, 0.9]); b.geo('col', CONE, '#5a3a2a', [x, H + 2.5, z], [0.95, 0.4, 0.95]);
    for (const [a, c] of [[-0.6, -0.6], [0.6, -0.6], [-0.6, 0.6], [0.6, 0.6]]) b.box('col', INK, [x + a, H + 0.45, z + c], [0.08, 0.9, 0.08]); }
}

const Lamp = (b: Build, x: number, z: number) => { b.base = new THREE.Matrix4();
  b.geo('col', TAPER, '#2e2a33', [x, 1.7, z], [0.065, 3.4, 0.065]); b.geo('col', FLARE, '#2e2a33', [x, 0.25, z], [0.16, 0.5, 0.16]);
  b.geo('col', CONE, '#2f6f73', [x, 3.5, z], [0.5, 0.25, 0.5]); b.geo('lamp', SPH, '#ffffff', [x, 3.38, z], [0.1, 0.1, 0.1]); };

export const Town: React.FC<{tod?: Tod}> = ({tod = 'day'}) => {
  const meshes = useMemo(() => {
    const b = new Build(), awnPairs: [string, string][] = [];
    UNITS.forEach((u) => { let ai = 0; if (u.awn) { ai = awnPairs.findIndex((p) => p[0] === u.awn![0] && p[1] === u.awn![1]); if (ai < 0) { awnPairs.push(u.awn); ai = awnPairs.length - 1; } }
      SIGN_STYLE.set(u.sign, [lookPal(u.signBg), u.signFg]); if (u.blade) SIGN_STYLE.set(u.blade, [lookPal(u.signBg), u.signFg]); storefront(b, u, ai % 8); });
    b.base = new THREE.Matrix4();
    // grocery: upper storey + side returns so it sits in the row
    // towers
    // COLOUR v2: towers become a lower distant skyline (x0.5 height, min 11 m) so sky opens above the rows (v5: they filled the top of almost every frame)
    TOWERS.forEach((t, i) => { const h = V5 ? t[4] : Math.max(11, t[4] * 0.5); b.box('tower', ['#e8c8a8', '#d8dce4', '#c8a890', '#e4d8c0', '#b8c4cc'][i % 5], [(t[0] + t[1]) / 2, h / 2, (t[2] + t[3]) / 2], [t[1] - t[0], h, t[3] - t[2]], undefined, [3, 3.4]); });
    // ground: sidewalks, curbs, asphalt, cross streets
    const g = (k: string, col: string, x0: number, x1: number, z0: number, z1: number, y: number, h: number, uvs?: [number, number]) => b.box(k, col, [(x0 + x1) / 2, y - h / 2, (z0 + z1) / 2], [x1 - x0, h, z1 - z0], undefined, uvs);
    g('walk', '#ffffff', -46, 46, 4.2, CURB_N, 0, 0.06, [1.4, 1.4]); g('walk', '#ffffff', -46, 46, CURB_F, 22.2, 0, 0.06, [1.4, 1.4]);
    g('col', '#b8ad98', -46, 46, CURB_N - 0.15, CURB_N + 0.15, 0.02, 0.18); g('col', '#b8ad98', -46, 46, CURB_F - 0.15, CURB_F + 0.15, 0.02, 0.18);
    g('street', '#ffffff', -80, 80, CURB_N, CURB_F, -0.03, 0.06, [3, 3]);
    for (const s of [-1, 1]) { g('street', '#ffffff', s > 0 ? 46 : -52, s > 0 ? 52 : -46, -60, 80, -0.03, 0.06, [3, 3]); g('walk', '#ffffff', s > 0 ? 52 : -66, s > 0 ? 66 : -52, -60, 80, -0.01, 0.06, [1.4, 1.4]); }
    g('col', '#c9b48e', -300, 300, -300, 300, -0.12, 0.05);
    for (let x = -44; x < 44; x += 4) g('col', '#e9d79a', x, x + 2.2, 13.0, 13.1, 0.003, 0.01);   // centre dashes
    for (let x = -36; x <= 36; x += 4.5) { g('col', '#ece6d6', x - 0.04, x + 0.04, CURB_N + 0.15, 10.5, 0.003, 0.01); }
    // furniture
    LAMPS_N.forEach((x) => Lamp(b, x, 7.9)); LAMPS_F.forEach((x) => Lamp(b, x, 18.5));
    b.base = new THREE.Matrix4();
    HYDRANTS.forEach((h) => { b.geo('col', TAPER, '#c8432a', [h[0], 0.3, h[2]], [0.14, 0.56, 0.14]); b.geo('col', SPH, '#c8432a', [h[0], 0.58, h[2]], [0.1, 0.11, 0.1]); b.box('col', '#c8432a', [h[0], 0.36, h[2]], [0.32, 0.07, 0.07]); b.geo('col', CYL, '#2e2a33', [h[0], 0.04, h[2]], [0.15, 0.08, 0.15]); });
    { const [x, , z] = MAILBOX; b.box('col', '#2a5f9a', [x, 0.75, z], [0.5, 0.7, 0.44]); b.geo('col', CYL, '#2a5f9a', [x, 1.1, z], [0.25, 0.5, 0.22], [0, 0, Math.PI / 2]); for (const a of [-0.2, 0.2]) b.box('col', INK, [x + a, 0.2, z], [0.06, 0.4, 0.3]); b.box('col', '#f2e3c0', [x, 0.85, z + 0.225], [0.3, 0.08, 0.01]); }
    BINS.forEach((p) => { b.geo('col', BUCKET, '#3f6a4a', [p[0], 0.4, p[2]], [0.25, 0.8, 0.25]); b.geo('col', CYL, '#2e5a4a', [p[0], 0.82, p[2]], [0.26, 0.05, 0.26]); });
    { const [x, , z] = CLOCK; b.geo('col', TAPER, '#27493f', [x, 1.5, z], [0.1, 3.0, 0.1]); b.geo('col', FLARE, '#27493f', [x, 0.25, z], [0.2, 0.5, 0.2]); b.geo('col', CYL, '#b8864e', [x, 3.0, z], [0.12, 0.1, 0.12]);
      b.geo('col', CYL, '#27493f', [x, 3.42, z], [0.42, 0.28, 0.42], [Math.PI / 2, 0, 0]); b.geo('col', SPH, '#b8864e', [x, 3.9, z], [0.08, 0.08, 0.08]); }
    // materials
    const atlas = paintAtlas(), awn = paintAwnings(awnPairs.map(([p, q]) => [lookPal(p), lookPal(q)] as [string, string]).concat(Array(Math.max(0, 8 - awnPairs.length)).fill(['#c8432a', '#f2e3c0'])));   // COLOUR v2 palette
    const br = (a: string, m: string) => toon({map: drawBrick(lookHex(a), lookHex(m)), vertexColors: true});   // LOOK
    const asph = drawAsphalt(LOOK_PREM.asphalt), walk = drawSidewalk(LOOK_PREM.sidewalk);   // PREMIUM: neutral-warm asphalt (v4 slate turned shaded street blue) asph.wrapS = asph.wrapT = walk.wrapS = walk.wrapT = THREE.RepeatWrapping;
    const MATS: Record<string, THREE.Material> = {
      brickR: br('#a84a2a', '#cdbb98'), brickY: br('#c99a5a', '#e8dcc0'), brickD: br('#6e3b2a', '#b8a888'), col: toon({vertexColors: true}),
      sign: toon({map: atlas, vertexColors: true}), glassA: new THREE.MeshBasicMaterial({map: atlas, color: new THREE.Color(0.95, 0.9, 0.86)}),
      awn: toon({map: awn, side: THREE.DoubleSide, transparent: true, alphaTest: 0.5}), tower: toon({map: paintTower(), vertexColors: true}),
      walk: toon({map: walk, vertexColors: true}), street: toon({map: asph, vertexColors: true}), lamp: new THREE.MeshBasicMaterial({color: new THREE.Color(1.9, 1.5, 0.9)}),
    };
    const out: THREE.Mesh[] = [];
    for (const [k, list] of Object.entries(b.B)) { const geo = mergeGeometries(list.map((g) => { g.deleteAttribute('uv1'); return g; }))!; const m = new THREE.Mesh(geo, MATS[k]);
      m.castShadow = !['walk', 'street', 'glassA', 'sign', 'lamp'].concat(V5 ? [] : ['tower']).includes(k);   // COLOUR v2: towers = hazy skyline, cast no shadow (a low golden sun would blanket the street)
      m.receiveShadow = !['glassA', 'lamp'].includes(k); m.frustumCulled = false; out.push(m); }
    // COLOUR v2: one painted sky per time of day (day blue / golden lavender-peach), swapped per frame; X('skydbg') paints the sky magenta (sky-share measurement)
    const skyT = {day: paintSky(LOOK_SKY.day), golden: V5 ? null : paintSky(LOOK_SKY.golden)}; skyT.day.repeat.set(2, 1); skyT.golden?.repeat.set(2, 1);
    const sky = new THREE.Mesh(new THREE.CylinderGeometry(190, 190, 150, 48, 1, true), new THREE.MeshBasicMaterial({map: X('skydbg') ? null : skyT.day, color: X('skydbg') ? '#ff00ff' : '#ffffff', side: THREE.BackSide, fog: false}));
    sky.position.set(0, 55, 10); out.push(sky);
    const cap = new THREE.Mesh(new THREE.CircleGeometry(190, 32), new THREE.MeshBasicMaterial({color: X('skydbg') ? '#ff00ff' : LOOK_SKY.day.cap, side: THREE.DoubleSide, fog: false})); cap.rotation.x = Math.PI / 2; cap.position.set(0, 130, 10); out.push(cap);
    return {out, sky, cap, skyT};
  }, []);
  if (!X('skydbg')) { const gold = tod === 'golden' && meshes.skyT.golden; const sm = meshes.sky.material as THREE.MeshBasicMaterial, cm = meshes.cap.material as THREE.MeshBasicMaterial;
    const want = gold ? meshes.skyT.golden! : meshes.skyT.day; if (sm.map !== want) { sm.map = want; sm.needsUpdate = true; } cm.color.set(gold ? LOOK_SKY.golden.cap : LOOK_SKY.day.cap); }
  return <group>{meshes.out.map((o, i) => <primitive key={i} object={o} />)}</group>;
};

// street clock faces + hands (hours as a float, 0..12)
const faceTex = (() => { if (typeof document === 'undefined') return null as any; const c = cv(256, 256), g = c.getContext('2d')!;
  g.beginPath(); g.arc(128, 128, 124, 0, 7); g.fillStyle = '#fbf3e0'; g.fill(); g.lineWidth = 10; g.strokeStyle = '#b8864e'; g.stroke();
  g.fillStyle = INK; g.font = `900 34px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (let i = 1; i <= 12; i++) { const a = (i / 12) * Math.PI * 2; g.fillText(String(i), 128 + Math.sin(a) * 92, 128 - Math.cos(a) * 92); }
  return tex(c); })();
const CM = (() => { if (typeof document === 'undefined') return null as any; return {face: new THREE.MeshToonMaterial({gradientMap: ramp, map: faceTex}), hand: new THREE.MeshBasicMaterial({color: INK})}; })();
export const StreetClock: React.FC<{hours: number}> = ({hours}) => {
  const [x, , z] = CLOCK, hA = -(hours / 12) * Math.PI * 2, mA = -(hours % 1) * Math.PI * 2;
  return <group position={[x, 3.42, z]}>{[1, -1].map((s) => <group key={s} rotation={[0, s > 0 ? 0 : Math.PI, 0]}>
    <mesh geometry={new THREE.CircleGeometry(0.36, 32)} material={CM.face} position={[0, 0, 0.145]} />
    <group position={[0, 0, 0.155]} rotation={[0, 0, hA]}><mesh geometry={PLANE} material={CM.hand} position={[0, 0.1, 0]} scale={[0.04, 0.2, 1]} /></group>
    <group position={[0, 0, 0.16]} rotation={[0, 0, mA]}><mesh geometry={PLANE} material={CM.hand} position={[0, 0.14, 0]} scale={[0.025, 0.28, 1]} /></group>
  </group>)}</group>;
};
```

## K23 — ricks-clips-studio/code/src/engine/kits/downtown/townData.ts

```text
// 1930s downtown block layout (pure data, no three/React) -> used by § K22 (render), § K45 (background life) and the checkers.
// Street cross-section (z): near facades 4.12 | near sidewalk 4.25-8.3 | parking 8.3-10.6 (cars z 9.45) | lane E 11.7 | lane W 14.4 |
// far parking (cars z 16.95) | far curb 18.15 | far sidewalk 18.3-22 | far facades 22.  x: block runs -42..42, cross streets, end towers at |x| 52+.
export type V3 = [number, number, number];
export type Unit = {x0: number; x1: number; side: 1 | -1; floors: number; wall: 'brickR' | 'brickY' | 'brickD' | string; trim: string;
  sign: string; signBg: string; signFg: string; awn?: [string, string]; door?: number; disp: number; blade?: string; interior?: boolean; tank?: boolean};
export const NEAR_Z = 4.12, FAR_Z = 22.0, CURB_N = 8.3, CURB_F = 18.15, LANE_E = 11.7, LANE_W = 14.4, PARK_F = 16.95;
const U = (x0: number, x1: number, side: 1 | -1, floors: number, wall: string, trim: string, sign: string, signBg: string, signFg: string, o: Partial<Unit> = {}): Unit =>
  ({x0, x1, side, floors, wall, trim, sign, signBg, signFg, disp: 0, ...o});
export const UNITS: Unit[] = [
  // near side (the grocery -4.1..4.1 is the hand-built set in Cart.tsx)
  U(4.1, 9.6, 1, 2, 'brickY', '#f2e3c0', 'HATS & DRY GOODS', '#27493f', '#f6e7b4', {awn: ['#2f6f53', '#f2e3c0'], disp: 1, door: 0.4}),
  U(9.6, 14.4, 1, 3, 'brickD', '#e8d8b0', 'THE OKLAHOMA NEWS', '#241726', '#f2e3c0', {disp: 2, interior: true, blade: 'NEWS', door: -0.6}),
  U(14.4, 19.4, 1, 2, '#efe0c0', '#b2391f', 'DRUG STORE', '#b2391f', '#fbf3e0', {awn: ['#c8432a', '#fbf3e0'], disp: 3, blade: 'DRUGS'}),
  U(19.4, 25.4, 1, 3, '#d8cdb4', '#8a8070', 'FIRST NATIONAL BANK', '#3a4a5a', '#f2e3c0', {disp: 4, tank: true}),
  U(25.4, 30.4, 1, 2, 'brickR', '#f2e3c0', 'SHOES', '#2a5f9a', '#f6e7b4', {awn: ['#2a5f9a', '#f2e3c0'], disp: 5}),
  U(30.4, 36, 1, 1, '#3f8a86', '#f2e3c0', 'CAFE', '#f2992a', '#241726', {awn: ['#f2992a', '#fbf3e0'], disp: 6}),
  U(36, 42, 1, 4, 'brickR', '#f2e3c0', 'HOTEL LEE', '#241726', '#e9b64a', {disp: 7, blade: 'HOTEL', tank: true}),
  U(-9.6, -4.1, 1, 2, '#e9b0a0', '#f8efe0', 'BAKERY', '#8a3a5a', '#fbf3e0', {awn: ['#d0607a', '#fbf3e0'], disp: 6, door: -0.5}),
  U(-14.6, -9.6, 1, 2, 'brickR', '#f2e3c0', 'HARDWARE', '#2e5a4a', '#f6e7b4', {awn: ['#2e5a4a', '#f2e3c0'], disp: 5, blade: 'TOOLS'}),
  U(-20, -14.6, 1, 1, '#a8d0b8', '#f8efe0', 'BARBER SHOP', '#b2391f', '#fbf3e0', {awn: ['#c8432a', '#fbf3e0'], disp: 3}),
  U(-25.4, -20, 1, 3, 'brickY', '#f2e3c0', 'FIVE & DIME', '#c8432a', '#f6e7b4', {awn: ['#c8432a', '#f6e7b4'], disp: 1, blade: '5¢ 10¢'}),
  U(-31, -25.4, 1, 3, 'brickD', '#e8d8b0', 'RIALTO', '#5a3a5a', '#f2c23a', {disp: 4, blade: 'RIALTO', tank: true}),
  U(-36, -31, 1, 2, '#efe0c0', '#2f6f73', 'TAILOR', '#2f6f73', '#fbf3e0', {awn: ['#2f6f73', '#fbf3e0'], disp: 2}),
  U(-42, -36, 1, 4, 'brickR', '#f2e3c0', 'HOTEL KINGKADE', '#241726', '#e9b64a', {disp: 7, blade: 'HOTEL'}),
  // far side (facades face -z)
  U(-42, -35.5, -1, 3, 'brickD', '#e8d8b0', 'FURNITURE', '#5a3a2a', '#f2e3c0', {awn: ['#7a3b22', '#f2e3c0'], disp: 4}),
  U(-35.5, -30, -1, 2, '#e9b0a0', '#f8efe0', 'JEWELER', '#241726', '#e9b64a', {disp: 7, blade: 'WATCHES'}),
  U(-30, -24, -1, 2, 'brickR', '#f2e3c0', "MEN'S WEAR", '#27493f', '#f6e7b4', {awn: ['#27493f', '#f2e3c0'], disp: 1}),
  U(-24, -18.5, -1, 1, '#f2d27a', '#7a3b22', 'RADIO SHOP', '#7a3b22', '#fbf3e0', {awn: ['#b2391f', '#f6e7b4'], disp: 2}),
  U(-18.5, -12, -1, 3, 'brickY', '#f2e3c0', 'DEPARTMENT STORE', '#b2391f', '#fbf3e0', {awn: ['#c8432a', '#fbf3e0'], disp: 3, blade: 'KERR\'S', tank: true}),
  U(-12, -6.5, -1, 2, '#3f8a86', '#f2e3c0', 'DINER', '#e8483a', '#fbf3e0', {awn: ['#e8483a', '#fbf3e0'], disp: 6}),
  U(-6.5, -1, -1, 2, 'brickR', '#f2e3c0', 'LAUNDRY', '#2a5f9a', '#fbf3e0', {awn: ['#5b8fb5', '#fbf3e0'], disp: 5}),
  U(-1, 5, -1, 3, 'brickD', '#e8d8b0', 'BOOKS', '#2e5a4a', '#f6e7b4', {awn: ['#2e5a4a', '#f2e3c0'], disp: 4}),
  U(5, 10.5, -1, 2, '#efe0c0', '#8a3a5a', 'MUSIC', '#8a3a5a', '#fbf3e0', {awn: ['#8a3a5a', '#fbf3e0'], disp: 2, blade: 'RECORDS'}),
  U(10.5, 16, -1, 1, '#a8d0b8', '#f8efe0', 'TOYS', '#f2b234', '#241726', {awn: ['#f2b234', '#fbf3e0'], disp: 6}),
  U(16, 22, -1, 3, 'brickY', '#f2e3c0', 'OFFICE SUPPLY', '#241726', '#f2e3c0', {disp: 1}),
  U(22, 28, -1, 2, 'brickR', '#f2e3c0', 'FLORIST', '#3f6a4a', '#fbf3e0', {awn: ['#3f6a4a', '#fbf3e0'], disp: 3}),
  U(28, 35, -1, 4, '#d8cdb4', '#8a8070', 'INSURANCE', '#3a4a5a', '#f2e3c0', {disp: 7, tank: true}),
  U(35, 42, -1, 2, 'brickD', '#e8d8b0', 'GARAGE', '#c8432a', '#fbf3e0', {disp: 5, blade: 'GAS'}),
];
export const GF = 4.6, FLH = 3.4;   // ground floor height, upper floor height
export const unitH = (u: Unit) => GF + (u.floors - 1) * FLH + 0.7;
export const DEPTH = 6;
/** towers that close the vistas / fill the skyline: [x0,x1,z0,z1,h] */
export const TOWERS: [number, number, number, number, number][] = [
  [50, 66, -14, 40, 26], [-66, -50, -14, 40, 30],
  [-30, -18, -26, -12, 22], [-6, 6, -30, -14, 34], [16, 30, -24, -10, 20], [34, 46, -30, -16, 28], [-48, -36, -24, -10, 18],
  [-24, -10, 30, 44, 24], [4, 18, 32, 46, 30], [26, 40, 30, 44, 20], [-46, -32, 30, 42, 26],
];
// street furniture
export const LAMPS_N: number[] = [-33.75, -24.75, -15.75, -6.75, 15.75, 24.75, 33.75];
export const LAMPS_F: number[] = [-38.25, -29.25, -20.25, -11.25, -2.25, 6.75, 15.75, 24.75, 33.75];
export const CLOCK: V3 = [10.6, 0, 7.75];
export const HYDRANTS: V3[] = [[-11.6, 0, 7.6], [-18.6, 0, 7.6], [20.5, 0, 7.6], [-8.6, 0, 18.75], [12.4, 0, 18.75]];
export const MAILBOX: V3 = [-12.5, 0, 7.55];
export const BINS: V3[] = [[13.1, 0, 7.6], [-27.6, 0, 7.6], [2.6, 0, 18.75], [-23.5, 0, 18.75]];
/** far-side parked cars (static) */
export const FAR_CARS: {x: number; col: string}[] = [-36, -30.5, -19.5, -14, -3, 2.5, 8, 19, 24.5, 35.5].map((x, i) => ({x, col: ['#5a3a5a', '#2f4f6a', '#c9a24a', '#3f6a4a', '#7a2f2a', '#2b2a33', '#a8443a', '#2f4f6a', '#3f6a4a', '#c9a24a'][i]}));
/** near-side parked cars outside the four story spaces (x of space centres) */
export const OUTER_SPACES = [-33.75, -29.25, -24.75, -20.25, -15.75, -11.25, 11.25, 15.75, 20.25, 24.75, 29.25, 33.75];
export const OUTER_METERS = [-18, -13.5, 13.5, 18, 22.5];   // the meter district ends at x = -18: the spots further west are still free

// ---------- solids for the checkers (x0,x1,y0,y1,z0,z1,name) ----------
export type Box = [number, number, number, number, number, number, string];
export function townSolids(): Box[] {
  const o: Box[] = [];
  for (const u of UNITS) {
    const h = unitH(u);
    if (u.side === 1) { if (u.interior) o.push([u.x0, u.x1, 0, h, NEAR_Z - 0.2, NEAR_Z + 0.15, 'facade ' + u.sign], [u.x0, u.x1, 3.2, h, NEAR_Z - DEPTH, NEAR_Z, 'upper ' + u.sign]);
      else o.push([u.x0, u.x1, 0, h, NEAR_Z - DEPTH, NEAR_Z + 0.15, 'bldg ' + u.sign]); }
    else o.push([u.x0, u.x1, 0, h, FAR_Z - 0.15, FAR_Z + DEPTH, 'bldg ' + u.sign]);
    if (u.awn) o.push(u.side === 1 ? [u.x0, u.x1, 2.4, 3.05, NEAR_Z, NEAR_Z + 1.25, 'awning ' + u.sign] : [u.x0, u.x1, 2.4, 3.05, FAR_Z - 1.25, FAR_Z, 'awning ' + u.sign]);
  }
  for (const t of TOWERS) o.push([t[0], t[1], 0, t[4], t[2], t[3], 'tower']);
  for (const x of LAMPS_N) o.push([x - 0.12, x + 0.12, 0, 3.6, 7.78, 8.02, 'lamp']);
  for (const x of LAMPS_F) o.push([x - 0.12, x + 0.12, 0, 3.6, 18.38, 18.62, 'lamp']);
  o.push([CLOCK[0] - 0.14, CLOCK[0] + 0.14, 0, 3.0, CLOCK[2] - 0.14, CLOCK[2] + 0.14, 'clock post'], [CLOCK[0] - 0.42, CLOCK[0] + 0.42, 3.0, 3.85, CLOCK[2] - 0.2, CLOCK[2] + 0.2, 'clock']);
  for (const h of HYDRANTS) o.push([h[0] - 0.16, h[0] + 0.16, 0, 0.62, h[2] - 0.12, h[2] + 0.12, 'hydrant']);
  for (const b of BINS) o.push([b[0] - 0.25, b[0] + 0.25, 0, 0.8, b[2] - 0.25, b[2] + 0.25, 'bin']);
  o.push([MAILBOX[0] - 0.28, MAILBOX[0] + 0.28, 0, 1.2, MAILBOX[2] - 0.25, MAILBOX[2] + 0.25, 'mailbox']);
  for (const c of FAR_CARS) o.push([c.x - 2.2, c.x + 2.2, 0, 1.66, PARK_F - 0.95, PARK_F + 0.95, 'far car']);
  return o;
}
```

## K24 — ricks-clips-studio/code/src/engine/kits/grocery/store.tsx

```text
// § K40 kit "grocery": the 1930s corner grocery (shell, shelves, products, price cards, counter, door, awning) + the
// folding-chair shopping cart + small story extras (calendar, tumbleweed, bulb, coins). Built for video 1, used as the shop in video 2.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {LOOK_RAMP as ramp, lookToon, LOOK_PREM, X} from '../../look/look';
import {drawSign, drawTiles, drawWallpaper, drawWire, drawAwning, drawValance, drawCalendar, drawCoin, drawBulb, drawWood, drawBrick, drawMatcap, drawTin, drawAsphalt, drawSidewalk, drawBurlap, drawCanLabel, drawBoxLabel, drawPrices, drawPlaque, drawChalk, drawDay, drawDisplay, drawInterior, drawSkyBack, drawPegboard, drawRegister, drawTag, drawDial, drawClock, drawBarrelEnd} from '../../look/draw';
import {shotAt, ease, pop, V, type V3} from '../../core/clock';
import {CART_K} from '../../chars/charparts';
/** shopping cart pose */
export type CartP = {p: V3; ry?: number; wood?: number; wheels?: number; b1?: number; b2?: number; fill?: number; dust?: number; spin?: number; sc?: number};
/** mood: 0 = warm store, 1 = blue night (video 1 day 3); the parking-meter story keeps 0 */
import {MOOD} from '@story/look';
export const moodAt = MOOD;
// ---------- geometry helpers (merged, built once) ----------
const cylS = new THREE.CylinderGeometry(1, 1, 1, 10), sph = new THREE.SphereGeometry(1, 10, 8), cyl16 = new THREE.CylinderGeometry(0.5, 0.5, 1, 16), sph12 = new THREE.SphereGeometry(0.5, 12, 9);
const cone = new THREE.CylinderGeometry(0.3, 1, 1, 18, 1, true);
const _m4 = new THREE.Matrix4(), _q4 = new THREE.Quaternion(), _e4 = new THREE.Euler();
const ni = (g: THREE.BufferGeometry) => (g.index ? g.toNonIndexed() : g);
const place = (g: THREE.BufferGeometry, p: V3, s: V3, r: V3 = [0, 0, 0]) => { const c = ni(g.clone()); _m4.compose(V(...p), _q4.setFromEuler(_e4.set(r[0], r[1], r[2])), V(...s)); c.applyMatrix4(_m4); return c; };
const tubeG = (a: V3, b: V3, r: number, sq = false) => {
  const d = V(b[0] - a[0], b[1] - a[1], b[2] - a[2]), len = d.length(), q = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), d.normalize());
  const c = ni((sq ? box : cylS).clone()); _m4.compose(V((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2), q, sq ? V(r * 2, len, r * 2) : V(r, len, r)); c.applyMatrix4(_m4); return c;
};
const sphG = (p: V3, r: number) => place(sph, p, [r, r, r]);
const merge = (gs: THREE.BufferGeometry[]) => mergeGeometries(gs)!;
const GC: Record<string, THREE.BufferGeometry> = {};
const lazy = (k: string, f: () => THREE.BufferGeometry) => (GC[k] ??= f());
const planeUV = (uv: [number, number]) => { const c = plane.clone(); const a = c.attributes.uv; for (let i = 0; i < a.count; i++) a.setXY(i, a.getX(i) * uv[0], a.getY(i) * uv[1]); return c; };

// cart frame: scissor-X sides, rails, axles, handle. Same skeleton for the chrome cart and the wooden folding chair.
const frameG = (wood: boolean) => lazy(wood ? 'frW' : 'frC', () => {
  const gs: THREE.BufferGeometry[] = [], r = wood ? 0.015 : 0.0105, T = (a: V3, b: V3, rr = r) => gs.push(tubeG(a, b, rr, wood));
  for (const z of [-0.2, 0.2]) {
    T([-0.26, 0.07, z], [-0.3, 1.0, z]); T([0.26, 0.07, z], [0.26, 0.64, z]);
    T([-0.26, 0.08, z], [0.26, 0.62, z]); T([0.26, 0.08, z], [-0.26, 0.62, z]);
    T([-0.27, 0.62, z], [0.27, 0.62, z]); T([-0.27, 0.2, z], [0.27, 0.2, z]);
    if (!wood) { gs.push(sphG([0, 0.35, z], 0.019), sphG([0.26, 0.64, z], 0.015), sphG([-0.3, 1.0, z], 0.017), sphG([-0.27, 0.62, z], 0.013), sphG([0.27, 0.2, z], 0.013), sphG([-0.27, 0.2, z], 0.013)); }
  }
  for (const x of [-0.26, 0.26]) T([x, 0.08, -0.2], [x, 0.08, 0.2]);
  for (const x of [-0.27, 0.27]) { T([x, 0.62, -0.2], [x, 0.62, 0.2]); T([x, 0.2, -0.2], [x, 0.2, 0.2]); }
  T([-0.3, 1.0, -0.2], [-0.3, 1.0, 0.2], wood ? 0.016 : 0.013);
  return merge(gs);
});
const seatG = () => lazy('seat', () => {
  const gs: THREE.BufferGeometry[] = [];
  for (let i = 0; i < 6; i++) gs.push(place(box, [-0.24 + i * 0.096, 0.645, 0], [0.082, 0.026, 0.43]));
  for (const z of [-0.17, 0.17]) gs.push(place(box, [0, 0.615, z], [0.58, 0.025, 0.03]));
  for (const y of [0.76, 0.85, 0.94]) gs.push(place(box, [-0.26 - 0.04 * (y - 0.07) / 0.93 - 0.012, y, 0], [0.022, 0.075, 0.4]));
  return merge(gs);
});
const basketMetalG = () => lazy('bkM', () => {
  const gs: THREE.BufferGeometry[] = [], r = 0.0085, T = (a: V3, b: V3) => gs.push(tubeG(a, b, r));
  for (const y of [0.12, -0.12]) { for (const z of [-0.17, 0.17]) T([-0.25, y, z], [0.25, y, z]); for (const x of [-0.25, 0.25]) T([x, y, -0.17], [x, y, 0.17]); }
  for (const x of [-0.25, 0.25]) for (const z of [-0.17, 0.17]) { T([x, -0.12, z], [x, 0.12, z]); gs.push(sphG([x, 0.12, z], 0.0125)); }
  for (let i = -2; i <= 2; i++) T([i * 0.1, -0.12, -0.17], [i * 0.1, -0.12, 0.17]);
  return merge(gs);
});
const basketWireG = () => lazy('bkW', () => merge([
  place(planeUV([2, 1]), [0, 0, 0.17], [0.5, 0.24, 1]), place(planeUV([2, 1]), [0, 0, -0.17], [0.5, 0.24, 1]),
  place(planeUV([1.4, 1]), [0.25, 0, 0], [0.34, 0.24, 1], [0, Math.PI / 2, 0]), place(planeUV([1.4, 1]), [-0.25, 0, 0], [0.34, 0.24, 1], [0, Math.PI / 2, 0]),
  place(planeUV([2, 1.4]), [0, -0.115, 0], [0.5, 0.34, 1], [-Math.PI / 2, 0, 0]),
]));
const pyramidG = () => lazy('pyr', () => { const gs: THREE.BufferGeometry[] = []; for (let l = 0; l < 4; l++) for (let i = 0; i < 4 - l; i++) for (let j = 0; j < 4 - l; j++) gs.push(place(cyl16, [(i - (3 - l) / 2) * 0.11, 0.065 + l * 0.125, (j - (3 - l) / 2) * 0.11], [0.1, 0.12, 0.1])); return merge(gs); });

// ---------- materials ----------
const toon = lookToon;   // LOOK
const useMats = () => useMemo(() => {
  const wp = drawWallpaper(1.333); wp.repeat.set(6, 1);
  const wpS = drawWallpaper(2); wpS.repeat.set(9, 1);
  const tiles = drawTiles(); tiles.repeat.set(8, 18);
  const wireT = drawWire(), brick = drawBrick(); brick.repeat.set(8.2, 4.6);
  const mc = (k: 'chrome' | 'brass') => new THREE.MeshMatcapMaterial({matcap: drawMatcap(k)});
  const wd = (c: string, o: any = {}, rx = 1, ry = 1) => { const t = drawWood(c, o); t.repeat.set(rx, ry); return toon({map: t}); };
  const plq = (l: [string, number, string?][], o: any = {}) => toon({map: drawPlaque(l, o), emissive: '#3a2410'});
  const planks = drawWood('#a87a48', {planks: 5, seed: 8}); planks.repeat.set(3, 3.6);
  const workWall = drawWood('#8a6a48', {planks: 6, vertical: true, seed: 17}); workWall.repeat.set(3, 1);
  const asphalt = drawAsphalt(LOOK_PREM.asphalt); asphalt.repeat.set(10, 4); const walk = drawSidewalk(); walk.repeat.set(10, 3);
  const tin = drawTin(); tin.repeat.set(8, 18);
  const prices = drawPrices();
  const mats = {
    floor: toon({map: tiles}), wall: toon({map: wp}), wallS: toon({map: wpS}),
    wood: wd('#a86f3e', {planks: 4, seed: 1}), woodD: wd('#6e3b22', {planks: 3, seed: 2}), shelf: wd('#c98a4a', {planks: 4, vertical: true, seed: 3}, 4, 1),
    shelfBoard: wd('#d29a58', {planks: 2, vertical: true, seed: 5}, 1, 6), crate: wd('#c79a5c', {planks: 3, seed: 14}),
    woodFrame: wd('#9a6a3c', {planks: 2, seed: 7}), woodFloor: toon({map: planks}), workWall: toon({map: workWall}),
    chrome: mc('chrome'), brass: mc('brass'), rubber: toon({color: '#2a2430'}), tire: toon({color: '#1f1a26'}),
    wire: new THREE.MeshToonMaterial({gradientMap: ramp, map: wireT, transparent: true, alphaTest: 0.4, side: THREE.DoubleSide, color: '#ffffff'}),
    facade: toon({map: brick}), brickS: toon({map: drawBrick('#a84a2a', '#cdbb98')}), trim: toon({color: '#f2e3c0'}), stone: toon({color: '#d8cdb4'}), green: toon({color: '#2e5a4a'}), greenD: toon({color: '#234639'}), iron: toon({color: '#2e2a33'}),
    glass: new THREE.MeshBasicMaterial({map: drawInterior(), color: new THREE.Color(0.9, 0.85, 0.8)}),
    street: toon({map: asphalt}), walk: toon({map: walk}), curb: toon({color: '#b8ad98'}), roof: toon({color: '#4a4650'}),
    counter: wd('#7a3b22', {planks: 3, seed: 21}), counterTop: toon({color: '#4a2416'}), counterP: wd('#8d4a2a', {planks: 2, seed: 22}), register: toon({color: '#b8b0a0'}),
    lamp: new THREE.MeshBasicMaterial({color: new THREE.Color(1.9, 1.5, 0.9), toneMapped: true}),
    shade: toon({color: '#2f6f73', side: THREE.DoubleSide}), cloth: toon({color: '#b2391f'}), cream: toon({color: '#f4ecd2'}), red: toon({color: '#c8432a'}), tin: toon({map: tin}),
    blob: new THREE.MeshBasicMaterial({color: '#000', transparent: true, opacity: 0.28, depthWrite: false}),
    dust: new THREE.MeshBasicMaterial({color: '#f6ead0', transparent: true, opacity: 0.7, depthWrite: false}),
    awning: toon({map: drawAwning(), side: THREE.DoubleSide}), valance: toon({map: drawValance(), side: THREE.DoubleSide, transparent: true, alphaTest: 0.5}),
    sign: plq([['GROCERY', 3, '#f6e7b4'], ['FRESH  ·  CANNED  ·  DRY GOODS', 0.8, '#e9b64a']], {w: 1024, h: 288, bg: '#27493f', border: '#c8432a', inner: '#e9b64a', rivets: true}),
    sign2: plq([['OKLAHOMA CITY', 1.2, '#f2e3c0'], ['1937', 1.6, '#f2e3c0']], {w: 512, h: 640, bg: '#2f6f73', border: '#f2e3c0'}),
    chalk: toon({map: drawChalk()}),
    open: plq([['OPEN', 1, '#f6e7b4']], {w: 256, h: 128, bg: '#b2391f', border: '#f6e7b4'}),
    help: toon({map: drawPlaque([['HELP WANTED', 1, '#b2391f'], ['CART PUSHERS', 1, '#b2391f'], ['APPLY WITHIN', 0.6, '#241726']], {w: 1024, h: 512, bg: '#f2e3c0', border: '#b2391f', inner: '#241726'})}),
    doormat: plq([['WELCOME', 1, '#f2e3c0']], {w: 512, h: 256, bg: '#7a2a22', border: '#f2e3c0'}),
    ad: [
      plq([['COFFEE', 2, '#f6e7b4'], ['FRESH ROASTED  25¢ LB', 0.8, '#f6e7b4']], {w: 1024, h: 384, bg: '#b2391f', border: '#f6e7b4', rivets: true}),
      plq([['FRESH BREAD', 1.6, '#b2391f'], ['BAKED DAILY', 1, '#241726']], {w: 1024, h: 384, bg: '#f2e3c0', border: '#b2391f', inner: '#b2391f'}),
      plq([['IN GOD WE TRUST', 1, '#f6e7b4'], ['ALL OTHERS PAY CASH', 1, '#e9b64a']], {w: 1024, h: 384, bg: '#27493f', border: '#e9b64a'}),
      plq([['ICE COLD', 1, '#f6e7b4'], ['SODA  5¢', 1.5, '#f6e7b4']], {w: 1024, h: 384, bg: '#2a5f9a', border: '#f6e7b4', rivets: true}),
      plq([['FLOUR · SUGAR', 1, '#241726'], ['SALT · LARD', 1, '#b2391f']], {w: 1024, h: 384, bg: '#e9b64a', border: '#241726'}),
      plq([['TEA', 2, '#f6e7b4'], ['ORANGE PEKOE', 0.8, '#f6e7b4']], {w: 1024, h: 384, bg: '#2f6f73', border: '#f6e7b4'}),
    ],
    day: new THREE.MeshBasicMaterial({map: drawDay(), color: new THREE.Color(1.25, 1.2, 1.1)}),
    disp: new THREE.MeshBasicMaterial({map: drawDisplay(), color: new THREE.Color(0.95, 0.9, 0.85)}),
    sky: new THREE.MeshBasicMaterial({map: drawSkyBack(), fog: false}),
    peg: toon({map: drawPegboard()}), dial: toon({map: drawDial()}), clock: toon({map: drawClock()}), regKeys: toon({map: drawRegister()}), regTag: new THREE.MeshBasicMaterial({map: drawTag()}),
    barrel: toon({map: drawBarrelEnd()}), burlap: toon({map: drawBurlap()}),
    canLab: toon({map: drawCanLabel()}), boxLab: toon({map: drawBoxLabel()}), plain: toon({color: '#fff'}), prices: toon({map: prices, transparent: true, alphaTest: 0.5}),
    apple: toon({color: '#d83a2a'}), orange: toon({color: '#f2992a'}), cabbage: toon({color: '#7aa04a'}), bread: toon({color: '#d9a04a'}), bottle: toon({color: '#5b9aa0'}), paint: toon({color: '#2f6f73'}),
    weed: new THREE.MeshToonMaterial({gradientMap: ramp, color: '#a8783a', wireframe: true}), weedS: toon({color: '#8a5a28'}),
    coin: new THREE.MeshBasicMaterial({map: drawCoin(), transparent: true, alphaTest: 0.5}),
    bulb: new THREE.MeshBasicMaterial({map: drawBulb(), transparent: true, alphaTest: 0.3, side: THREE.DoubleSide}),
    cal: [1, 2, 3].map((d) => toon({map: drawCalendar(d)})),
  };
  return mats;
}, []);
type Mats = ReturnType<typeof useMats>;
const box = new THREE.BoxGeometry(1, 1, 1), cyl = new THREE.CylinderGeometry(1, 1, 1, 14), plane = new THREE.PlaneGeometry(1, 1), circ = new THREE.CircleGeometry(1, 24);
const weedG = [new THREE.IcosahedronGeometry(0.2, 1), new THREE.TorusGeometry(0.2, 0.012, 4, 14), new THREE.TorusGeometry(0.19, 0.012, 4, 14), new THREE.TorusGeometry(0.21, 0.012, 4, 14)];

// ---------- shelf runs: products (instanced) ----------
type Run = {ax: 'x' | 'z'; u0: number; len: number; base: number; dir: 1 | -1; levels: number; yb: number; pitch: number; seed: number; depth?: number; top?: boolean; cx?: number};
const RUNS: Run[] = [
  {ax: 'z', u0: -11.85, len: 9.6, base: -1.3, dir: 1, levels: 4, yb: 0.2, pitch: 0.48, seed: 7, top: true},
  {ax: 'z', u0: -11.85, len: 9.6, base: 1.3, dir: -1, levels: 4, yb: 0.2, pitch: 0.48, seed: 31, top: true},
  {ax: 'x', u0: -3.9, len: 1.15, base: -13.7, dir: 1, levels: 4, yb: 0.2, pitch: 0.48, seed: 5},
  {ax: 'x', u0: -0.8, len: 4.7, base: -13.7, dir: 1, levels: 4, yb: 0.2, pitch: 0.48, seed: 9},
  {ax: 'z', u0: 0.55, len: 2.1, base: -3.72, dir: 1, levels: 3, yb: 0.95, pitch: 0.42, seed: 13},
];
const wpos = (r: Run, u: number, v: number, y: number): V3 => (r.ax === 'z' ? [r.base + r.dir * v, y, u] : [u, y, r.base + r.dir * v]);
const wsz = (r: Run, su: number, sy: number, sv: number): V3 => (r.ax === 'z' ? [sv, sy, su] : [su, sy, sv]);
type It = {p: V3; s: V3; c: string};
const inst = (g: THREE.BufferGeometry, mat: THREE.Material, items: It[], shadow = false) => {
  const m = new THREE.InstancedMesh(g, mat, Math.max(items.length, 1)); m.count = items.length; const o = new THREE.Object3D();
  items.forEach((it, i) => { o.position.set(...it.p); o.scale.set(...it.s); o.updateMatrix(); m.setMatrixAt(i, o.matrix); m.setColorAt(i, new THREE.Color(it.c)); });
  m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; m.frustumCulled = false; m.castShadow = shadow; return m;
};
const CANS = ['#d0532f', '#f2b234', '#3f8a86', '#e9a090', '#b2391f', '#5b7fb5', '#7aa04a', '#e8483a', '#c9b25a'];
const BOXC = ['#f2c050', '#e8483a', '#5b9ac5', '#f2e3c0', '#7aa04a', '#d0532f', '#e08a5a', '#9a7ab5'];
const JARC = ['#b2391f', '#e8a02a', '#7aa04a', '#c9a068', '#8a3a5a'], BOTC = ['#4d8f5a', '#b8742a', '#5b8fb5', '#f2efe6', '#8a4a3a'], PRODC = ['#d83a2a', '#f2992a', '#e6d23a', '#8fb04a', '#d83a2a'];
const Products: React.FC<{m: Mats}> = ({m}) => {
  const meshes = useMemo(() => {
    const B: Record<string, It[]> = {can: [], box: [], sack: [], crate: [], jarB: [], jarL: [], botB: [], botN: [], prod: [], loaf: [], card: []};
    for (const r of RUNS) {
      let k = r.seed; const rnd = () => ((k = (k * 16807) % 2147483647) / 2147483647), pk = <T,>(a: T[]) => a[Math.floor(rnd() * a.length)];
      const put = (b: string, u: number, y: number, su: number, sy: number, sv: number, c: string) => B[b].push({p: wpos(r, u, 0.14 - sv / 2 - 0.012, y), s: wsz(r, su, sy, sv), c});
      for (let l = 0; l < r.levels; l++) {
        const yb = r.yb + l * r.pitch; let u = r.u0 + 0.03; const end = r.u0 + r.len - 0.05;
        const pool = l === 0 && r.yb < 0.5 ? ['sack', 'crate', 'sack', 'crate', 'box', 'can'] : l === r.levels - 1 ? ['box', 'box', 'loaf', 'jar', 'can', 'bottle'] : ['can', 'can', 'box', 'jar', 'bottle', 'bigtin', 'box'];
        while (u < end - 0.1) {
          const t = pk(pool); let adv = 0.2;
          if (t === 'can' || t === 'bigtin') { const big = t === 'bigtin', d = big ? 0.17 : 0.075 + rnd() * 0.03, h = big ? 0.2 : 0.11 + rnd() * 0.04, n = big ? 2 + Math.floor(rnd() * 2) : 3 + Math.floor(rnd() * 4), st = Math.min(3, Math.floor(0.39 / h)), c = pk(CANS), stacks = big ? 1 + Math.floor(rnd() * 2) : Math.max(1, st - Math.floor(rnd() * 2));
            for (let i = 0; i < n; i++) for (let s = 0; s < stacks; s++) put('can', u + d / 2 + i * (d + 0.004), yb + h / 2 + s * h, d, h, d, i % 3 === 2 && rnd() < 0.5 ? pk(CANS) : c); adv = n * (d + 0.004) + 0.03; }
          else if (t === 'box') { const n = 2 + Math.floor(rnd() * 3), w = 0.1 + rnd() * 0.05, h = 0.2 + rnd() * 0.17, dp = 0.08 + rnd() * 0.07, c = pk(BOXC); for (let i = 0; i < n; i++) put('box', u + w / 2 + i * (w + 0.006), yb + h / 2, w, h, dp, i % 2 ? pk(BOXC) : c); adv = n * (w + 0.006) + 0.03; }
          else if (t === 'jar') { const n = 2 + Math.floor(rnd() * 2), c = pk(JARC); for (let i = 0; i < n; i++) { const x = u + 0.06 + i * 0.125; put('jarB', x, yb + 0.075, 0.1, 0.15, 0.1, c); put('jarL', x, yb + 0.16, 0.105, 0.03, 0.105, i % 2 ? '#c9d1da' : '#b2391f'); } adv = n * 0.125 + 0.04; }
          else if (t === 'bottle') { const n = 3 + Math.floor(rnd() * 3), c = pk(BOTC); for (let i = 0; i < n; i++) { const x = u + 0.04 + i * 0.085; put('botB', x, yb + 0.08, 0.065, 0.16, 0.065, c); put('botN', x, yb + 0.2, 0.03, 0.08, 0.03, c); } adv = n * 0.085 + 0.04; }
          else if (t === 'sack') { const w = 0.3 + rnd() * 0.08, h = 0.28 + rnd() * 0.1; put('sack', u + w / 2, yb + h / 2, w, h, 0.26, pk(['#ffffff', '#f2e3c0', '#e9d0a8', '#ffffff'])); adv = w + 0.04; }
          else if (t === 'crate') { const w = 0.42, h = 0.17; put('crate', u + w / 2, yb + h / 2, w, h, 0.28, '#ffffff'); const c = pk(PRODC), big = rnd() < 0.25;
            for (let a = 0; a < 4; a++) for (let b = 0; b < 2; b++) B.prod.push({p: wpos(r, u + 0.06 + a * 0.1, 0.14 - 0.07 - b * 0.1, yb + h + 0.03), s: wsz(r, 0.11, 0.1, 0.11), c: big ? '#8fb04a' : c});
            for (let a = 0; a < 3; a++) B.prod.push({p: wpos(r, u + 0.11 + a * 0.1, 0.14 - 0.12, yb + h + 0.1), s: wsz(r, 0.1, 0.1, 0.1), c: big ? '#7aa04a' : pk(PRODC)}); adv = w + 0.05; }
          else if (t === 'loaf') { const n = 2 + Math.floor(rnd() * 2); for (let i = 0; i < n; i++) B.loaf.push({p: wpos(r, u + 0.12 + i * 0.25, 0.14 - 0.07, yb + 0.05), s: wsz(r, 0.22, 0.1, 0.12), c: pk(['#d9a04a', '#c4863a', '#e8b868'])}); adv = n * 0.25 + 0.04; }
          u += adv;
        }
      }
      // overstock boxes on top of the shelving (aisle runs)
      if (r.top) for (let u = r.u0 + 0.1; u < r.u0 + r.len - 0.3;) { const w = 0.25 + rnd() * 0.3, h = 0.14 + rnd() * 0.14; if (rnd() < 0.55) B.card.push({p: wpos(r, u + w / 2, -0.04, r.yb + r.levels * r.pitch + 0.1 + h / 2), s: wsz(r, w, h, 0.22), c: pk(['#c9a068', '#b8864e', '#d8b078', '#a8683a'])}); u += w + 0.08 + rnd() * 0.3; }
    }
    return [
      inst(cyl16, m.canLab, B.can), inst(box, m.boxLab, B.box), inst(sph12, m.burlap, B.sack, true), inst(box, m.crate, B.crate, true),
      inst(cyl16, m.plain, B.jarB), inst(cyl16, m.plain, B.jarL), inst(cyl16, m.plain, B.botB), inst(cyl16, m.plain, B.botN), inst(sph12, m.plain, B.prod), inst(sph12, m.plain, B.loaf), inst(box, m.plain, B.card, true),
    ];
  }, [m]);
  return <group>{meshes.map((o, i) => <primitive key={i} object={o} />)}</group>;
};

// ---------- the set ----------
const M: React.FC<{g?: THREE.BufferGeometry; m: THREE.Material; p: V3; s: V3; r?: V3; sh?: boolean; rc?: boolean}> = ({g = box, m, p, s, r, sh = true, rc = true}) =>
  <mesh geometry={g} material={m} position={p} scale={s} rotation={r} castShadow={sh} receiveShadow={rc} />;
const Tb: React.FC<{a: V3; b: V3; r?: number; m: THREE.Material; sq?: boolean}> = ({a, b, r = 0.012, m, sq}) => {
  const d = V(b[0] - a[0], b[1] - a[1], b[2] - a[2]), len = d.length(), q = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), d.normalize());
  return <mesh geometry={sq ? box : cyl} material={m} position={[(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2]} quaternion={q} scale={sq ? [r * 2, len, r * 2] : [r, len, r]} castShadow />;
};
/** window with daylight glass, frame, mullions, sill. +z of the group = the side the frame/sill stick out to. */
const Win: React.FC<{m: Mats; p: V3; ry?: number; w: number; h: number; gx?: number; gy?: number; frame?: THREE.Material; glass?: THREE.Material; curtain?: boolean}> = ({m, p, ry = 0, w, h, gx = 2, gy = 3, frame, glass, curtain}) => {
  const fm = frame ?? m.trim, t = 0.09, mu: React.ReactNode[] = [];
  for (let i = 1; i < gx; i++) mu.push(<M key={'v' + i} m={fm} p={[-w / 2 + (w * i) / gx, 0, 0.03]} s={[0.035, h, 0.05]} sh={false} />);
  for (let i = 1; i < gy; i++) mu.push(<M key={'h' + i} m={fm} p={[0, -h / 2 + (h * i) / gy, 0.03]} s={[w, 0.035, 0.05]} sh={false} />);
  return (
    <group position={p} rotation={[0, ry, 0]}>
      <M m={glass ?? m.day} g={plane} p={[0, 0, 0.005]} s={[w, h, 1]} sh={false} rc={false} />
      <M m={fm} p={[0, h / 2 + t / 2, 0.04]} s={[w + 2 * t, t, 0.09]} /><M m={fm} p={[0, -h / 2 - t / 2, 0.04]} s={[w + 2 * t, t, 0.09]} />
      <M m={fm} p={[-w / 2 - t / 2, 0, 0.04]} s={[t, h, 0.09]} /><M m={fm} p={[w / 2 + t / 2, 0, 0.04]} s={[t, h, 0.09]} />
      <M m={fm} p={[0, -h / 2 - t - 0.02, 0.1]} s={[w + 0.34, 0.05, 0.2]} />
      {mu}
      {curtain && <><M m={m.cloth} p={[-w / 2 + 0.06, 0, 0.14]} s={[0.2, h * 0.96, 0.05]} sh={false} /><M m={m.cloth} p={[w / 2 - 0.06, 0, 0.14]} s={[0.2, h * 0.96, 0.05]} sh={false} /><M m={m.cloth} p={[0, h / 2 - 0.08, 0.15]} s={[w + 0.1, 0.2, 0.06]} sh={false} /></>}
    </group>
  );
};
/** glazed shop door: kick panels, rails, brass push bar. z0 = plane of the glass, dz = +1 faces +z (street), -1 faces -z (store) */
const DoorFace: React.FC<{m: Mats; z: number; dz: number; fm: THREE.Material; gl: THREE.Material}> = ({m, z, dz, fm, gl}) => (
  <group position={[0, 0, z]} scale={[1, 1, dz]}>
    <M m={gl} g={plane} p={[0, 1.45, 0]} s={[2.34, 1.7, 1]} sh={false} rc={false} /><M m={gl} g={plane} p={[0, 2.45, 0]} s={[2.34, 0.3, 1]} sh={false} rc={false} />
    <M m={fm} p={[0, 0.3, 0.03]} s={[2.4, 0.6, 0.07]} />
    {[-1.2, -0.55, 0.55, 1.2].map((x) => <M key={x} m={fm} p={[x, 1.3, 0.04]} s={[0.1, 2.6, 0.09]} />)}
    <M m={fm} p={[0, 2.3, 0.04]} s={[2.4, 0.1, 0.09]} /><M m={fm} p={[0, 0.62, 0.04]} s={[2.4, 0.08, 0.09]} /><M m={fm} p={[0, 2.62, 0.04]} s={[2.5, 0.1, 0.09]} />
    {[0.4, -0.4].map((x) => <Tb key={x} a={[x, 0.85, 0.12]} b={[x, 1.35, 0.12]} r={0.016} m={m.brass} />)}
    <M m={m.brass} p={[0.0, 0.3, 0.075]} s={[1.0, 0.16, 0.01]} sh={false} />
  </group>
);
const Pendant: React.FC<{m: Mats; p: V3; s?: number}> = ({m, p, s = 1}) => (
  <group position={p} scale={s}>
    <M m={m.iron} g={cyl} p={[0, 0.3, 0]} s={[0.008, 0.6, 0.008]} sh={false} rc={false} /><M m={m.iron} g={cyl} p={[0, 0.6, 0]} s={[0.05, 0.03, 0.05]} sh={false} rc={false} />
    <M m={m.shade} g={cone} p={[0, 0.1, 0]} s={[0.46, 0.2, 0.46]} sh={false} rc={false} /><M m={m.iron} g={cyl} p={[0, 0.21, 0]} s={[0.025, 0.04, 0.025]} sh={false} rc={false} />
    <M m={m.lamp} g={circ} p={[0, 0.0, 0]} s={[0.2, 0.2, 1]} r={[Math.PI / 2, 0, 0]} sh={false} rc={false} /><M m={m.lamp} g={sph} p={[0, -0.04, 0]} s={[0.07, 0.07, 0.07]} sh={false} rc={false} />
  </group>
);
const PriceCards: React.FC<{m: Mats}> = ({m}) => {
  const meshes = useMemo(() => {
    const out: THREE.InstancedMesh[] = [], k0 = [[], [], [], []] as {p: V3; ry: number}[][]; let k = 99; const rnd = () => ((k = (k * 16807) % 2147483647) / 2147483647);
    for (const r of RUNS.slice(0, 2)) for (let l = 0; l < 4; l++) for (let u = r.u0 + 0.2; u < r.u0 + r.len - 0.1; u += 0.5 + rnd() * 0.7) k0[Math.floor(rnd() * 4)].push({p: wpos(r, u, 0.17, r.yb + l * r.pitch - 0.0 + 0.0), ry: r.ax === 'z' ? -r.dir * Math.PI / 2 * -1 : 0});
    k0.forEach((arr, i) => { const g = plane.clone(); const a = g.attributes.uv; for (let j = 0; j < a.count; j++) a.setX(j, i * 0.25 + a.getX(j) * 0.25); const mm = new THREE.InstancedMesh(g, m.prices, Math.max(1, arr.length)); mm.count = arr.length; const o = new THREE.Object3D();
      arr.forEach((it, j) => { o.position.set(it.p[0], it.p[1] - 0.075, it.p[2]); o.rotation.set(0, it.ry, 0); o.scale.set(0.11, 0.065, 1); o.updateMatrix(); mm.setMatrixAt(j, o.matrix); }); mm.frustumCulled = false; out.push(mm); });
    return out;
  }, [m]);
  return <group>{meshes.map((o, i) => <primitive key={i} object={o} />)}</group>;
};
const ShelfUnits: React.FC<{m: Mats}> = ({m}) => (
  <group>
    {RUNS.map((r, ri) => {
      const aisle = !!r.top, uc = r.u0 + r.len / 2, y0 = r.yb - 0.02, H = r.levels * r.pitch, els: React.ReactNode[] = [];
      for (let l = 0; l <= r.levels; l++) { els.push(<M key={'b' + l} m={m.shelfBoard} p={wpos(r, uc, -0.03, y0 + l * r.pitch)} s={wsz(r, r.len, 0.04, 0.36)} />);
        if (l < r.levels) els.push(<M key={'l' + l} m={m.trim} p={wpos(r, uc, 0.158, y0 + l * r.pitch + 0.0275)} s={wsz(r, r.len, 0.055, 0.02)} sh={false} />); }
      const n = Math.round(r.len / 1.6);
      for (let i = 0; i <= n; i++) els.push(<M key={'u' + i} m={m.woodD} p={wpos(r, r.u0 + (r.len * i) / n, 0.18, y0 + H / 2 + 0.03)} s={wsz(r, 0.05, H + 0.1, 0.05)} />);
      if (aisle) {
        els.push(<M key="slab" m={m.shelf} p={[r.base * (1.5 / 1.3), 1.0, -7.1]} s={[0.12, 2.0, 9.8]} />);
        els.push(<M key="cor" m={m.trim} p={wpos(r, uc, 0.03, y0 + H + 0.08)} s={wsz(r, r.len + 0.05, 0.1, 0.46)} />);
        els.push(<M key="cor2" m={m.woodD} p={wpos(r, uc, 0.255, y0 + H + 0.06)} s={wsz(r, r.len + 0.05, 0.06, 0.03)} sh={false} />);
        [0, 1, 2, 3].forEach((i) => els.push(<M key={'ad' + i} m={m.ad[(i + ri * 2 + 1) % 6]} p={wpos(r, -11.0 + i * 2.5, 0.12, y0 + H + 0.35)} s={wsz(r, 0.95, 0.36, 0.035)} />));
        els.push(<M key="endcap" m={m.woodD} p={wpos(r, r.u0 + r.len + 0.03, -0.03, y0 + H / 2 + 0.03)} s={wsz(r, 0.05, H + 0.1, 0.4)} />);
      } else els.push(<M key="panel" m={m.shelf} p={wpos(r, uc, -0.2, y0 + H / 2 + 0.03)} s={wsz(r, r.len, H + 0.1, 0.03)} />);
      return <group key={ri}>{els}</group>;
    })}
  </group>
);

const Set: React.FC<{m: Mats; f: number}> = ({m, f}) => {
  const k = moodAt(f);
  m.day.color.setRGB(1.25 - 1.0 * k, 1.2 - 0.88 * k, 1.1 - 0.5 * k); m.disp.color.setRGB(0.95 - 0.55 * k, 0.9 - 0.5 * k, 0.85 - 0.3 * k); m.sky.color.setRGB(1 - 0.78 * k, 1 - 0.72 * k, 1 - 0.55 * k);
  m.chrome.color.set('#ffffff').lerp(new THREE.Color('#8091c8'), k); m.brass.color.set('#ffffff').lerp(new THREE.Color('#8091c8'), k);
  const pend: V3[] = [[0, 2.95, -10], [0, 2.95, -6], [0, 2.95, -2], [0, 2.95, 1.5], [-2.4, 2.95, 1.6], [2.6, 2.95, 1.5]];
  return (
    <group>
      {/* ---- store shell ---- */}
      <M m={m.floor} g={plane} p={[0, 0, -5]} s={[8, 18, 1]} r={[-Math.PI / 2, 0, 0]} sh={false} />
      <M m={m.wall} p={[0, 1.8, -14]} s={[8, 3.6, 0.1]} />
      <M m={m.wallS} p={[-4, 1.8, -5]} s={[0.1, 3.6, 18]} /><M m={m.wallS} p={[4, 1.8, -5]} s={[0.1, 3.6, 18]} />
      <M m={m.wall} p={[-2.6, 1.8, 4]} s={[2.8, 3.6, 0.1]} /><M m={m.wall} p={[2.6, 1.8, 4]} s={[2.8, 3.6, 0.1]} /><M m={m.wall} p={[0, 3.1, 4]} s={[2.4, 1.0, 0.1]} />
      <M m={m.tin} g={plane} p={[0, 3.6, -5]} s={[8, 18, 1]} r={[Math.PI / 2, 0, 0]} sh={false} rc={false} />
      {[-13, -10, -7, -4, -1, 2].map((z) => <M key={z} m={m.woodD} p={[0, 3.5, z]} s={[8, 0.2, 0.26]} sh={false} rc={false} />)}
      <M m={m.woodD} p={[0, 3.5, -13.95]} s={[8, 0.2, 0.1]} sh={false} rc={false} />
      <M m={m.roof} p={[0, 3.72, -5]} s={[8.2, 0.2, 18.4]} sh={false} />
      {pend.map((p, i) => <Pendant key={i} m={m} p={p} s={i > 3 ? 0.8 : 1} />)}
      <M m={m.woodD} p={[-3.95, 0.07, -5]} s={[0.1, 0.14, 18]} sh={false} /><M m={m.woodD} p={[3.95, 0.07, -5]} s={[0.1, 0.14, 18]} sh={false} />
      {/* ---- shelving, products, ads ---- */}
      <ShelfUnits m={m} /><Products m={m} /><PriceCards m={m} />
      {/* side-wall decor above the shelves (visible from the aisle) */}
      {[-11, -7.5, -4].map((z, i) => <group key={z}>
        <M m={m.ad[(i + 3) % 6]} p={[-3.93, 2.95, z]} s={[0.04, 0.5, 1.3]} sh={false} /><M m={m.ad[(i + 1) % 6]} p={[3.93, 2.95, z + 0.6]} s={[0.04, 0.5, 1.3]} sh={false} />
        <M m={m.woodD} p={[-3.94, 2.95, z]} s={[0.03, 0.58, 1.38]} sh={false} /><M m={m.woodD} p={[3.94, 2.95, z + 0.6]} s={[0.03, 0.58, 1.38]} sh={false} />
      </group>)}
      <Win m={m} p={[-3.93, 1.75, -1.2]} ry={Math.PI / 2} w={1.3} h={1.2} gx={2} gy={2} curtain /><Win m={m} p={[3.93, 1.75, 0.5]} ry={-Math.PI / 2} w={1.3} h={1.2} gx={2} gy={2} curtain />
      {/* pyramids of cans at the end-caps */}
      <mesh geometry={pyramidG()} material={m.red} position={[-2.2, 0, -1.4]} castShadow /><mesh geometry={pyramidG()} material={m.shade} position={[2.2, 0, -1.4]} castShadow />
      <M m={m.ad[3]} p={[-2.2, 0.62, -1.4]} s={[0.5, 0.2, 0.03]} sh={false} r={[0, 0.3, 0]} /><M m={m.ad[0]} p={[2.2, 0.62, -1.4]} s={[0.5, 0.2, 0.03]} sh={false} r={[0, -0.3, 0]} />
      {/* ---- checkout counter + register ---- */}
      <M m={m.counter} p={[-2.4, 0.45, 1.6]} s={[1.6, 0.9, 0.7]} /><M m={m.counterTop} p={[-2.4, 1.015, 1.6]} s={[1.72, 0.07, 0.84]} />
      <M m={m.woodD} p={[-2.4, 0.04, 1.6]} s={[1.64, 0.08, 0.74]} />
      {[0, 1, 2, 3].map((i) => <group key={i}><M m={m.counterP} p={[-2.4 - 0.6 + i * 0.4, 0.46, 1.955]} s={[0.32, 0.62, 0.03]} /><M m={m.woodD} p={[-2.4 - 0.6 + i * 0.4, 0.46, 1.945]} s={[0.36, 0.66, 0.02]} sh={false} /></group>)}
      <Tb a={[-3.15, 0.16, 2.0]} b={[-1.65, 0.16, 2.0]} r={0.018} m={m.brass} />
      <group position={[-2.6, 1.05, 1.6]}>
        <M m={m.brass} p={[0, 0.1, 0]} s={[0.5, 0.2, 0.42]} /><M m={m.cream} p={[0, 0.07, 0.215]} s={[0.4, 0.04, 0.012]} sh={false} /><M m={m.iron} p={[0, 0.07, 0.222]} s={[0.04, 0.025, 0.01]} sh={false} />
        <M m={m.brass} p={[0, 0.27, -0.02]} s={[0.46, 0.15, 0.34]} /><M m={m.regKeys} g={plane} p={[0, 0.27, 0.16]} s={[0.42, 0.14, 1]} r={[-0.5, 0, 0]} sh={false} />
        <M m={m.brass} p={[0, 0.4, -0.04]} s={[0.34, 0.14, 0.14]} /><M m={m.regTag} g={plane} p={[0, 0.41, 0.032]} s={[0.28, 0.1, 1]} sh={false} /><M m={m.brass} p={[0, 0.49, -0.04]} s={[0.38, 0.035, 0.18]} />
        <mesh geometry={sph} material={m.brass} position={[0, 0.52, -0.04]} scale={0.03} /><Tb a={[0.26, 0.3, 0.0]} b={[0.34, 0.38, 0.0]} r={0.012} m={m.brass} /><mesh geometry={sph} material={m.red} position={[0.34, 0.39, 0]} scale={0.03} />
      </group>
      <group position={[-1.95, 1.05, 1.62]}>
        <M m={m.iron} g={cyl} p={[0, 0.02, 0]} s={[0.14, 0.04, 0.14]} /><M m={m.cream} p={[0, 0.2, -0.02]} s={[0.14, 0.34, 0.1]} /><M m={m.dial} g={plane} p={[0, 0.3, 0.04]} s={[0.2, 0.2, 1]} sh={false} /><M m={m.chrome} g={cyl} p={[0, 0.4, 0]} s={[0.14, 0.015, 0.14]} />
      </group>
      {[[-1.78, 0], [-1.9, 1], [-1.72, 2]].map(([x, i], j) => <group key={j} position={[x as number, 1.05, 1.95 - (j % 2) * 0.1]}><M m={m.plain} g={cyl16} p={[0, 0.08, 0]} s={[0.11, 0.16, 0.11]} sh={false} /><M m={[m.red, m.green, m.bread][i as number]} g={cyl16} p={[0, 0.17, 0]} s={[0.115, 0.035, 0.115]} sh={false} /></group>)}
      <M m={m.bread} p={[-3.05, 1.12, 1.8]} s={[0.22, 0.14, 0.14]} /><M m={m.bread} p={[-3.05, 1.26, 1.8]} s={[0.2, 0.1, 0.13]} />
      {/* backbar on the left wall */}
      <M m={m.ad[2]} p={[-3.93, 2.7, 1.7]} s={[0.04, 0.4, 1.3]} sh={false} /><M m={m.clock} g={circ} p={[-3.9, 2.35, 0.8]} s={[0.25, 0.25, 1]} r={[0, Math.PI / 2, 0]} sh={false} rc={false} />
      <M m={m.chalk} g={plane} p={[-3.9, 1.85, 3.3]} s={[0.9, 0.68, 1]} r={[0, Math.PI / 2, 0]} sh={false} rc={false} />
      {/* ---- front wall interior: daylight windows + glazed door ---- */}
      <Win m={m} p={[-2.4, 1.5, 3.94]} ry={Math.PI} w={2.0} h={1.5} gx={3} gy={2} curtain /><Win m={m} p={[2.4, 1.5, 3.94]} ry={Math.PI} w={2.0} h={1.5} gx={3} gy={2} curtain />

      <M m={m.doormat} p={[0, 0.012, 3.35]} s={[1.5, 0.024, 0.8]} sh={false} />

      {/* pickle barrel + produce crates by the entrance */}
      <group position={[3.6, 0, 3.55]}><M m={m.barrel} g={cyl16} p={[0, 0.3, 0]} s={[0.56, 0.6, 0.56]} /><Tb a={[-0.28, 0.12, 0]} b={[0.28, 0.12, 0]} r={0.0001} m={m.iron} />
        {[0.12, 0.48].map((y) => <M key={y} m={m.iron} g={cyl16} p={[0, y, 0]} s={[0.585, 0.035, 0.585]} sh={false} />)}<M m={m.cream} g={cyl16} p={[0, 0.61, 0]} s={[0.52, 0.02, 0.52]} sh={false} /></group>
      {[[-3.45, 3.5, 0], [-3.45, 3.5, 1], [-3.35, 3.55, 2]].map(([x, z, i], j) => <group key={j}><M m={m.crate} p={[x as number, 0.1 + (i as number === 2 ? 0.2 : 0), (z as number) - (i as number === 1 ? 0.45 : 0)]} s={[0.55, 0.2, 0.4]} />
        {[0, 1, 2, 3].map((a) => <mesh key={a} geometry={sph12} material={[m.apple, m.orange, m.cabbage][i as number]} position={[(x as number) - 0.2 + a * 0.13, 0.25 + (i as number === 2 ? 0.2 : 0), (z as number) - (i as number === 1 ? 0.45 : 0) + (a % 2) * 0.04]} scale={0.14} castShadow />)}</group>)}
      {/* ---- back wall: delivery door, sconce, stacked stock ---- */}
      <M m={m.woodD} p={[-2.2, 1.1, -13.93]} s={[1.0, 2.2, 0.06]} />
      <M m={m.green} p={[-2.2, 1.14, -13.9]} s={[0.92, 2.12, 0.04]} />
      {[0.55, -0.45].map((y, i) => <M key={i} m={m.greenD} p={[-2.2, 1.1 + y * 0.8, -13.88]} s={[0.66, i ? 0.7 : 0.8, 0.03]} sh={false} />)}
      <M m={m.trim} p={[-2.2, 2.28, -13.9]} s={[1.3, 0.1, 0.1]} /><M m={m.trim} p={[-2.78, 1.1, -13.9]} s={[0.1, 2.3, 0.1]} /><M m={m.trim} p={[-1.62, 1.1, -13.9]} s={[0.1, 2.3, 0.1]} />
      <mesh geometry={sph} material={m.brass} position={[-1.88, 1.0, -13.86]} scale={0.04} /><M m={m.ad[4]} p={[-2.2, 2.62, -13.93]} s={[1.0, 0.26, 0.03]} sh={false} />
      <Tb a={[-1.3, 1.9, -13.9]} b={[-1.3, 1.9, -13.75]} r={0.012} m={m.iron} /><M m={m.lamp} g={sph} p={[-1.3, 1.9, -13.72]} s={[0.09, 0.09, 0.09]} sh={false} rc={false} />
      <M m={m.clock} g={circ} p={[1.4, 2.95, -13.92]} s={[0.3, 0.3, 1]} sh={false} rc={false} /><M m={m.ad[0]} p={[-0.6 + 0.0, 2.95, -13.93]} s={[1.3, 0.46, 0.04]} sh={false} /><M m={m.ad[5]} p={[3.0, 2.95, -13.93]} s={[1.3, 0.46, 0.04]} sh={false} />
      {[[-1.3, 0], [-1.3, 1]].map(([x, i], j) => <M key={j} m={m.crate} p={[x as number, 0.15 + (i as number) * 0.3, -13.6]} s={[0.55, 0.28, 0.42]} />)}
      <M m={m.burlap} g={sph12} p={[-0.95, 0.15, -13.55]} s={[0.4, 0.3, 0.3]} />
      {/* ---- exterior facade ---- */}
      {[-1, 1].map((sx) => <group key={'fc' + sx}><M m={m.facade} p={[sx * 2.65, 2.3, 4.12]} s={[2.9, 4.6, 0.12]} />
        <M m={m.green} p={[sx * 2.65, 0.3, 4.22]} s={[2.9, 0.6, 0.1]} /><M m={m.stone} p={[sx * 2.65, 0.63, 4.24]} s={[2.9, 0.06, 0.16]} /></group>)}
      <M m={m.facade} p={[0, 3.6, 4.12]} s={[2.4, 2.0, 0.12]} />
      <Win m={m} p={[-2.4, 1.55, 4.2]} w={2.0} h={1.6} gx={3} gy={1} frame={m.greenD} glass={m.disp} /><Win m={m} p={[2.4, 1.55, 4.2]} w={2.0} h={1.6} gx={3} gy={1} frame={m.greenD} glass={m.disp} />
      {/* front door propped open (people walk in): two leaves swung inward */}
      {[-1, 1].map((sx) => <group key={sx} position={[sx * 1.17, 0, 4.1]} rotation={[0, sx * -1.35, 0]}><M m={m.greenD} p={[-sx * 0.58, 1.3, 0]} s={[1.16, 2.6, 0.06]} /><M m={m.glass} g={plane} p={[-sx * 0.58, 1.5, 0.035]} s={[0.9, 1.6, 1]} sh={false} rc={false} /></group>)}
      <M m={m.greenD} p={[0, 2.62, 4.2]} s={[2.5, 0.1, 0.12]} />
      <M m={m.stone} p={[0, 0.03, 4.55]} s={[2.7, 0.06, 0.7]} />
      {[-4.0, 4.0].map((x) => <M key={x} m={m.stone} p={[x, 2.2, 4.23]} s={[0.3, 4.2, 0.18]} />)}
      <M m={m.stone} p={[0, 4.46, 4.26]} s={[8.4, 0.14, 0.22]} /><M m={m.stone} p={[0, 4.66, 4.3]} s={[8.6, 0.18, 0.4]} /><M m={m.trim} p={[0, 4.78, 4.12]} s={[8.4, 0.14, 0.14]} />
      {Array.from({length: 18}, (_, i) => <M key={i} m={m.trim} p={[-3.85 + i * 0.45, 4.54, 4.32]} s={[0.12, 0.12, 0.12]} sh={false} />)}
      <M m={m.iron} p={[0, 3.7, 4.2]} s={[3.85, 1.02, 0.05]} /><M m={m.sign} p={[0, 3.7, 4.235]} s={[3.6, 0.9, 0.05]} />
      {[-1.4, 1.4].map((x) => <group key={x}><Tb a={[x, 4.3, 4.24]} b={[x, 4.36, 4.55]} r={0.012} m={m.iron} /><M m={m.shade} g={cone} p={[x, 4.3, 4.56]} s={[0.26, 0.14, 0.26]} sh={false} /><M m={m.lamp} g={sph} p={[x, 4.24, 4.56]} s={[0.05, 0.05, 0.05]} sh={false} rc={false} /></group>)}
      <M m={m.awning} g={plane} p={[0, 2.75, 4.7]} s={[8.2, 1.1, 1]} r={[-0.95, 0, 0]} /><M m={m.valance} g={plane} p={[0, 2.31, 5.16]} s={[8.2, 0.26, 1]} sh={false} />
      <Tb a={[-4.05, 2.43, 5.15]} b={[4.05, 2.43, 5.15]} r={0.02} m={m.iron} />
      {[-3.95, 3.95].map((x) => <Tb key={x} a={[x, 2.43, 5.15]} b={[x, 0.0, 5.15]} r={0.03} m={m.iron} />)}
      {/* A-frame boards on the pavement */}
      {[[2.6, -0.25, 'sign2'], [-2.7, 0.3, 'chalk']].map(([x, ry, mk]) => <group key={mk as string} position={[x as number, 0, 4.85]} rotation={[0, ry as number, 0]}>
        <mesh geometry={box} material={[m.woodD, m.woodD, m.woodD, m.woodD, (m as any)[mk as string], m.woodD]} position={[0, 0.46, 0.0]} rotation={[-0.12, 0, 0]} scale={[0.64, 0.92, 0.05]} castShadow />
        <M m={m.woodD} p={[0, 0.43, -0.2]} s={[0.58, 0.88, 0.03]} r={[0.2, 0, 0]} /></group>)}
      {/* street */}
      {/* street surfaces, lamps, hydrants and the neighbouring blocks live in § K22 */}
      <group position={[-3.7, 0, 4.75]}><M m={(m as any).sign2} p={[0, 0.9, 0]} s={[0.4, 0.5, 0.4]} /><M m={m.iron} p={[0, 0.3, 0]} s={[0.06, 0.6, 0.06]} /></group>
      {/* ---- workshop (x = 12) ---- */}
      <M m={m.woodFloor} g={plane} p={[12, 0, 0.85]} s={[4.2, 4.7, 1]} r={[-Math.PI / 2, 0, 0]} sh={false} />
      <M m={m.workWall} p={[12, 1.6, -1.5]} s={[4.2, 3.2, 0.1]} /><M m={m.workWall} p={[9.95, 1.6, 1.25]} s={[0.1, 3.2, 5.5]} /><M m={m.workWall} p={[14.05, 1.6, 1.25]} s={[0.1, 3.2, 5.5]} /><M m={m.woodFloor} g={plane} p={[12, 0.002, 3.6]} s={[4.2, 0.9, 1]} r={[-Math.PI / 2, 0, 0]} sh={false} />
      <M m={m.woodD} p={[12, 3.15, 0.85]} s={[4.2, 0.12, 0.2]} sh={false} /><M m={m.woodD} p={[12, 0.08, -1.42]} s={[4.2, 0.16, 0.06]} sh={false} />
      <M m={m.help} p={[3.94, 1.9, -1.0]} s={[0.04, 0.6, 1.2]} />
      <M m={m.peg} g={plane} p={[11.35, 1.85, -1.44]} s={[2.2, 1.1, 1]} sh={false} /><M m={m.woodD} p={[11.35, 2.43, -1.44]} s={[2.3, 0.06, 0.05]} sh={false} /><M m={m.woodD} p={[11.35, 1.27, -1.44]} s={[2.3, 0.06, 0.05]} sh={false} />
      <Win m={m} p={[13.25, 2.3, -1.44]} w={0.9} h={0.8} gx={2} gy={2} frame={m.woodD} />
      <group position={[11.4, 0, -1.1]}>
        <M m={m.wood} p={[0, 0.88, 0]} s={[2.3, 0.07, 0.72]} />{[[-1.05, -0.3], [1.05, -0.3], [-1.05, 0.3], [1.05, 0.3]].map(([x, z], i) => <M key={i} m={m.woodD} p={[x, 0.42, z]} s={[0.09, 0.84, 0.09]} />)}
        <M m={m.woodD} p={[0, 0.25, 0]} s={[2.1, 0.04, 0.62]} /><M m={m.woodD} p={[0, 0.78, 0.33]} s={[2.1, 0.1, 0.03]} />
        <M m={m.iron} p={[-1.0, 0.99, 0.2]} s={[0.14, 0.14, 0.16]} /><M m={m.chrome} p={[-1.0, 1.04, 0.31]} s={[0.1, 0.1, 0.04]} />
        {[-0.5, -0.28, -0.06, 0.16].map((x, i) => <group key={i}><M m={m.tire} g={cyl} p={[x, 1.0, -0.1]} s={[0.07, 0.04, 0.07]} r={[Math.PI / 2, 0, 0]} sh={false} /><M m={m.chrome} g={cyl} p={[x, 1.0, -0.1]} s={[0.03, 0.05, 0.03]} r={[Math.PI / 2, 0, 0]} sh={false} /></group>)}
        <Tb a={[0.1, 0.945, 0.15]} b={[0.9, 0.945, 0.15]} r={0.012} m={m.chrome} /><Tb a={[0.1, 0.945, 0.2]} b={[0.8, 0.945, 0.2]} r={0.012} m={m.chrome} /><Tb a={[0.3, 0.945, 0.25]} b={[0.9, 0.945, 0.25]} r={0.012} m={m.chrome} />
        <M m={m.paint} g={cyl16} p={[0.6, 0.98, -0.2]} s={[0.12, 0.14, 0.12]} /><M m={m.red} g={cyl16} p={[0.78, 0.97, -0.15]} s={[0.1, 0.12, 0.1]} />
        <M m={m.cream} p={[0.2, 0.92, -0.2]} s={[0.46, 0.006, 0.32]} r={[0, 0.2, 0]} sh={false} /><M m={m.iron} g={circ} p={[-0.3, 0.925, 0.2]} s={[0.1, 0.1, 1]} r={[-Math.PI / 2, 0, 0]} sh={false} />
        <M m={m.shade} g={cone} p={[0.3, 2.45, 0.7]} s={[0.4, 0.2, 0.4]} sh={false} /><M m={m.iron} g={cyl} p={[0.3, 2.85, 0.7]} s={[0.008, 0.8, 0.008]} sh={false} /><M m={m.lamp} g={sph} p={[0.3, 2.34, 0.7]} s={[0.09, 0.09, 0.09]} sh={false} rc={false} />
      </group>
      <group position={[13.3, 0, -1.15]}>
        {[0.05, 0.6, 1.15, 1.7].map((y, i) => <M key={i} m={m.woodD} p={[0, y, 0]} s={[1.1, 0.04, 0.5]} />)}<M m={m.woodD} p={[-0.54, 0.85, 0]} s={[0.05, 1.7, 0.5]} /><M m={m.woodD} p={[0.54, 0.85, 0]} s={[0.05, 1.7, 0.5]} />
        <group position={[0, 0.0, 0.0]}><Basket m={m} p={[-0.15, 0.78, 0]} fill={0} /><Basket m={m} p={[0.2, 0.75, 0.0]} fill={0} /></group>
        {[-0.35, -0.15, 0.05, 0.25, 0.42].map((x, i) => <M key={i} m={[m.paint, m.red, m.cream, m.paint, m.red][i]} g={cyl16} p={[x, 1.24, 0]} s={[0.14, 0.16, 0.14]} />)}
        {[-0.3, 0.0, 0.3].map((x, i) => <M key={i} m={m.crate} p={[x, 0.17, 0]} s={[0.28, 0.2, 0.36]} />)}
      </group>
      <group position={[10.5, 0, 0.9]}>{[-0.4, 0.4].map((x) => <group key={x}><Tb a={[x, 0.0, -0.18]} b={[x, 0.72, 0]} r={0.035} m={m.wood} sq /><Tb a={[x, 0.0, 0.18]} b={[x, 0.72, 0]} r={0.035} m={m.wood} sq /></group>)}<M m={m.woodFrame} p={[0, 0.76, 0]} s={[1.3, 0.05, 0.24]} /></group>
      <M m={m.cream} g={cone} p={[10.9, 0.05, -0.5]} s={[0.4, 0.1, 0.4]} sh={false} /><M m={m.crate} p={[13.55, 0.2, 0.9]} s={[0.5, 0.35, 0.4]} /><M m={m.crate} p={[13.5, 0.5, 0.9]} s={[0.45, 0.25, 0.38]} r={[0, 0.3, 0]} />
    </group>
  );
};

// ---------- the cart (folding chair + wheels + two wire baskets) ----------
const Basket: React.FC<{m: Mats; p: V3; fill: number}> = ({m, p, fill}) => (
  <group position={p}>
    <mesh geometry={basketWireG()} material={m.wire} />
    <mesh geometry={basketMetalG()} material={m.chrome} castShadow />
    {fill > 0 && <>
      {[[0, 0, 0.05], [0.06, 0, -0.05], [-0.06, 0.01, -0.03], [0, 0.09, 0]].map(([x, y, z], i) => <mesh key={i} geometry={sph12} material={m.apple} position={[-0.14 + x, -0.02 + y, z]} scale={0.12} castShadow />)}
      {fill * 3 > 1 && <><mesh geometry={cyl16} material={m.bread} position={[0.04, 0.04, -0.02]} rotation={[Math.PI / 2, 0, 0.25]} scale={[0.1, 0.3, 0.1]} castShadow /><mesh geometry={cyl16} material={m.bottle} position={[0.04, 0.02, 0.09]} scale={[0.07, 0.3, 0.07]} castShadow /></>}
      {fill * 3 > 2 && <mesh geometry={sph12} material={m.cabbage} position={[0.16, 0.02, 0]} scale={0.18} castShadow />}
    </>}
  </group>
);
const Cart: React.FC<{m: Mats; c: CartP; f: number}> = ({m, c, f}) => {
  const wood = (c.wood ?? 0) > 0.5, w = c.wheels ?? 1, b1 = c.b1 ?? 1, b2 = c.b2 ?? 1;
  return (
    <group position={c.p} rotation={[0, c.ry ?? 0, 0]} scale={(c.sc ?? 1) * CART_K}>
      <mesh geometry={circ} material={m.blob} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.004, 0]} scale={[0.42, 0.3, 1]} />
      <mesh geometry={frameG(wood)} material={wood ? m.woodFrame : m.chrome} castShadow receiveShadow />
      {!wood && <M m={m.rubber} g={cyl} p={[-0.3, 1.0, 0]} s={[0.021, 0.27, 0.021]} r={[Math.PI / 2, 0, 0]} />}
      {wood && b1 < 0.05 && <mesh geometry={seatG()} material={m.woodFrame} castShadow receiveShadow />}
      {w > 0.001 && [[-0.26, -0.2], [-0.26, 0.2], [0.26, -0.2], [0.26, 0.2]].map(([x, z], i) => <group key={i}>
        <M m={m.tire} g={cyl} p={[x, 0.055, z]} s={[0.055 * pop(w), 0.034 * pop(w), 0.055 * pop(w)]} r={[Math.PI / 2, 0, (c.spin ?? 0)]} />
        <M m={m.chrome} g={cyl} p={[x, 0.055, z]} s={[0.026 * pop(w), 0.04 * pop(w), 0.026 * pop(w)]} r={[Math.PI / 2, 0, (c.spin ?? 0)]} sh={false} />
        {!wood && <M m={m.chrome} p={[x, 0.11, z]} s={[0.04, 0.03, 0.045]} sh={false} />}</group>)}
      {b1 > 0.001 && <Basket m={m} p={[0, 0.62 + 0.14 + (1 - ease(b1)) * 1.4, 0]} fill={c.fill ?? 0} />}
      {b2 > 0.001 && <Basket m={m} p={[0, 0.2 + 0.12 + (1 - ease(b2)) * 1.4, 0]} fill={0} />}
      {(c.dust ?? 0) > 0 && Array.from({length: 26}, (_, i) => {
        const a = i * 2.39, r = 0.15 + (i % 5) * 0.06, y = 0.3 + ((i * 0.137 + f * 0.0012) % 1) * 0.9;
        return <mesh key={'d' + i} geometry={circ} material={m.dust} position={[Math.cos(a) * r, y, Math.sin(a) * r]} scale={0.006 + (i % 3) * 0.003} />;
      })}
    </group>
  );
};


// ---------- extras ----------
const Extras: React.FC<{m: Mats; f: number; x: string[]}> = ({m, f, x}) => {
  const s = shotAt(f);
  return (<>
    {x.map((e) => e.startsWith('cal') && <group key={e} position={[3.93, 1.8, 2.4]} rotation={[0, 0, Math.sin(s.lf * 0.6) * 0.05 * Math.max(0, 1 - s.lf / 15)]}>
      <mesh geometry={box} material={m.cal[+e[3] - 1]} position={[0, -0.25, 0]} scale={[0.04, 0.5, 0.4]} castShadow />
      <mesh geometry={box} material={m.cream} position={[0.02, -0.26, 0]} scale={[0.02, 0.5, 0.38]} />
      <mesh geometry={box} material={m.red} position={[-0.01, 0.03, 0]} scale={[0.07, 0.06, 0.46]} />
      <mesh geometry={sph} material={m.iron} position={[-0.05, 0.1, 0]} scale={0.018} />
    </group>)}
    {x.includes('weed') && <group position={[3.3 - s.lf * 0.06, 0.22 + Math.abs(Math.sin(s.lf * 0.25)) * 0.12, 1.9]} rotation={[0, 0, s.lf * 0.23]}>
      <mesh geometry={weedG[0]} material={m.weed} />{[0, 1, 2].map((i) => <mesh key={i} geometry={weedG[1 + i]} material={m.weedS} rotation={[i * 1.1, i * 0.7, i * 1.9]} />)}
    </group>}
    {x.includes('bulb') && <mesh geometry={plane} material={m.bulb} position={[-2.4, 2.0 + Math.sin(s.lf * 0.3) * 0.03, -0.3]} scale={0.36 * pop(s.lf / 8)} rotation={[0, 0.9, 0]} />}
    {x.includes('coins') && Array.from({length: 7}, (_, i) => { const t = (s.lf * 0.035 + i * 0.14) % 1;
      return <mesh key={i} geometry={plane} material={m.coin} position={[-2.4 + (i % 2 ? 0.45 : -0.45) + Math.sin(i * 2.1) * 0.1, 2.3 - t * 1.6, -13.0]} scale={0.12} rotation={[0, 0.6, t * 6]} />; })}
  </>);
};

export {useMats, Set, Cart, Extras};
export type {Mats};
```

## K25 — ricks-clips-studio/code/src/engine/kits/streetcar/streetcar.tsx

```text
// § K40 kit "streetcar" (video 2, Mary Anderson): a 1902 open-platform electric streetcar (outside + inside), rails and
// trolley wire, falling snow / rain, snow on the ground, a windshield wiper that fits the downtown Car, and story papers
// (the wiper sketch, the patent, the rejection letter, a wall calendar). Same style as the other kits: flat toon materials,
// dark ink outlines (automatic), canvas-painted textures, all a pure function of the frame.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {lookToon} from '../../look/look';
import type {CarP} from '../downtown/street';
export type V3 = [number, number, number];

const INK = '#241726';
const FONT = '"Archivo Black", Impact, sans-serif';
const toon = lookToon;
const cv = (w: number, h: number) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const tex = (c: HTMLCanvasElement) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
const hash = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sm = (t: number) => { t = cl(t); return t * t * (3 - 2 * t); };

// ---------- geometry ----------
const box = new THREE.BoxGeometry(1, 1, 1), cyl = new THREE.CylinderGeometry(1, 1, 1, 20), sph = new THREE.SphereGeometry(1, 16, 12), plane = new THREE.PlaneGeometry(1, 1), circ = new THREE.CircleGeometry(1, 20);

// ---------- painted textures ----------
/** route board along the side of the car */
const boardTex = (t: string, bg: string, fg: string) => { const c = cv(1024, 96), g = c.getContext('2d')!;
  g.fillStyle = bg; g.fillRect(0, 0, 1024, 96); g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
  let fs = 64; g.font = `900 ${fs}px ${FONT}`; while (g.measureText(t).width > 960) { fs -= 4; g.font = `900 ${fs}px ${FONT}`; } g.fillText(t, 512, 52);
  g.lineWidth = 8; g.strokeStyle = INK; g.strokeRect(4, 4, 1016, 88); return tex(c); };
/** wet snow stuck on glass: soft white blobs, transparent */
const snowGlassTex = () => { const c = cv(256, 256), g = c.getContext('2d')!;
  for (let i = 0; i < 260; i++) { const x = hash(i) * 256, y = 256 - Math.pow(hash(i + 50), 0.6) * 256, r = 4 + hash(i + 9) * 16;
    const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, 'rgba(255,255,255,0.95)'); gr.addColorStop(1, 'rgba(240,246,255,0)'); g.fillStyle = gr; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
  g.fillStyle = 'rgba(250,252,255,0.85)'; g.fillRect(0, 226, 256, 30); return tex(c); };
/** rain drops on glass */
const rainGlassTex = () => { const c = cv(256, 256), g = c.getContext('2d')!; g.fillStyle = 'rgba(160,196,224,0.35)'; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 140; i++) { const x = hash(i * 3) * 256, y = hash(i * 7) * 256, r = 2 + hash(i) * 5; g.fillStyle = 'rgba(255,255,255,0.55)'; g.beginPath(); g.ellipse(x, y, r * 0.8, r, 0, 0, 7); g.fill();
    if (hash(i + 3) > 0.6) { g.fillRect(x - 1, y, 2, 10 + hash(i + 5) * 22); } } return tex(c); };
/** patchy snow on the ground (tiles) */
const snowGroundTex = () => { const c = cv(512, 512), g = c.getContext('2d')!;
  for (let i = 0; i < 420; i++) { const x = hash(i * 1.3) * 512, y = hash(i * 2.9) * 512, r = 10 + hash(i + 4) * 46;
    const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, 'rgba(250,250,255,0.75)'); gr.addColorStop(0.6, 'rgba(244,246,252,0.45)'); gr.addColorStop(1, 'rgba(240,244,252,0)');
    g.fillStyle = gr; for (const dx of [-512, 0, 512]) for (const dy of [-512, 0, 512]) { g.save(); g.translate(dx, dy); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); } }
  const t = tex(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };
/** paper base: cream sheet with a deckle edge and ink border */
const sheet = (w: number, h: number, col = '#f4ecd6') => { const c = cv(w, h), g = c.getContext('2d')!; g.fillStyle = col; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 600; i++) { g.fillStyle = `rgba(120,90,50,${0.02 + hash(i) * 0.03})`; g.fillRect(hash(i * 3) * w, hash(i * 5) * h, 2, 2); }
  g.lineWidth = 10; g.strokeStyle = INK; g.strokeRect(5, 5, w - 10, h - 10); return {c, g}; };
const lines = (g: CanvasRenderingContext2D, x: number, y: number, w: number, n: number, gap = 26) => { g.fillStyle = '#9a917c'; for (let r = 0; r < n; r++) g.fillRect(x, y + r * gap, w - (r % 3) * w * 0.12, 9); };
/** pencil sketch of a streetcar window with a blade on an arm (the blade itself is a separate mesh so it can sweep) */
const sketchTex = () => { const {c, g} = sheet(640, 512, '#f6efdc'); g.lineCap = g.lineJoin = 'round'; g.strokeStyle = '#3a3448';
  g.lineWidth = 12; g.strokeRect(110, 70, 420, 300); g.lineWidth = 4; g.beginPath(); g.moveTo(320, 70); g.lineTo(320, 60); g.stroke();
  g.strokeStyle = 'rgba(58,52,72,0.35)'; for (let i = 0; i < 16; i++) { g.beginPath(); g.moveTo(130 + i * 25, 95 + (i % 3) * 30); g.lineTo(140 + i * 25, 110 + (i % 3) * 30); g.stroke(); }   // sleet marks
  g.strokeStyle = '#3a3448'; g.lineWidth = 10; g.beginPath(); g.moveTo(320, 370); g.lineTo(320, 440); g.lineTo(380, 470); g.stroke();   // lever down into the car
  g.beginPath(); g.arc(380, 470, 12, 0, 7); g.stroke(); g.font = `900 40px ${FONT}`; g.fillStyle = '#3a3448'; g.textAlign = 'left'; g.fillText('LEVER', 404, 486);
  g.fillText('RUBBER BLADE', 120, 426); g.beginPath(); g.moveTo(250, 400); g.lineTo(290, 360); g.lineWidth = 3; g.stroke();
  g.beginPath(); g.arc(320, 370, 9, 0, 7); g.fillStyle = '#3a3448'; g.fill(); return tex(c); };
const patentTex = () => { const {c, g} = sheet(512, 680); g.textAlign = 'center'; g.fillStyle = INK;
  g.font = `900 30px ${FONT}`; g.fillText('UNITED STATES', 256, 70); g.fillText('PATENT OFFICE', 256, 106); g.fillRect(40, 124, 432, 5);
  g.font = `900 78px ${FONT}`; g.fillStyle = '#b2391f'; g.fillText('No. 743,801', 256, 220);
  g.font = `900 34px ${FONT}`; g.fillStyle = INK; g.fillText('WINDOW-CLEANING', 256, 288); g.fillText('DEVICE', 256, 326);
  g.font = `900 26px ${FONT}`; g.fillText('MARY ANDERSON', 256, 376); g.fillText('NOV. 10, 1903', 256, 410);
  g.strokeStyle = INK; g.lineWidth = 5; g.strokeRect(150, 440, 212, 140); g.beginPath(); g.moveTo(256, 580); g.lineTo(200, 470); g.stroke();
  g.beginPath(); g.arc(470, 620, 34, 0, 7); g.fillStyle = '#c8432a'; g.fill(); g.stroke(); return tex(c); };
const letterTex = () => { const {c, g} = sheet(512, 680); g.textAlign = 'left'; g.fillStyle = INK;
  g.font = `900 30px ${FONT}`; g.textAlign = 'center'; g.fillText('DINNING & ECKENSTEIN', 256, 66); g.font = `900 22px ${FONT}`; g.fillText('MONTREAL  ·  1905', 256, 98); g.fillRect(40, 114, 432, 4);
  g.textAlign = 'left'; g.font = `900 30px ${FONT}`; g.fillText('Dear Madam,', 48, 170); lines(g, 48, 200, 416, 3);
  g.font = `900 40px ${FONT}`; g.fillStyle = '#b2391f'; g.fillText('not of such', 48, 330); g.fillText('COMMERCIAL', 48, 384); g.fillText('VALUE', 48, 438);
  lines(g, 48, 478, 416, 3); g.fillStyle = INK; g.font = `900 26px ${FONT}`; g.fillText('We regret...', 48, 600); return tex(c); };
const calTex = (year: number) => { const {c, g} = sheet(384, 512, '#fbf3e0'); g.fillStyle = '#b2391f'; g.fillRect(10, 10, 364, 110);
  g.fillStyle = '#fbf3e0'; g.textAlign = 'center'; g.font = `900 40px ${FONT}`; g.fillText('JANUARY', 192, 82);
  g.fillStyle = INK; g.font = `900 120px ${FONT}`; g.fillText(String(year), 192, 270);
  g.fillStyle = '#9a917c'; for (let r = 0; r < 4; r++) for (let k = 0; k < 7; k++) g.fillRect(40 + k * 44, 330 + r * 40, 28, 22); return tex(c); };

// ---------- materials (built once) ----------
const MAT = (() => { if (typeof document === 'undefined') return null as any; return {
  red: toon({color: '#b8402c'}, 0.8), redD: toon({color: '#8a2e22'}, 0.6), cream: toon({color: '#f2e3c0'}), roof: toon({color: '#3d4a66'}), roofD: toon({color: '#2c3449'}),
  iron: toon({color: '#2b2a33'}), brass: toon({color: '#d8a040', emissive: '#3a2a10'}, 1.2), wood: toon({color: '#8a5a32'}), rattan: toon({color: '#d8ae6a'}), floor: toon({color: '#6b5240'}),
  wheel: toon({color: '#26222a'}), rail: toon({color: '#8a8a92'}, 1.0), lamp: new THREE.MeshBasicMaterial({color: new THREE.Color(1.8, 1.55, 1.1)}),
  glass: new THREE.MeshBasicMaterial({color: '#bcd6ea', transparent: true, opacity: 0.16, depthWrite: false, side: THREE.DoubleSide}),
  snowGlass: new THREE.MeshBasicMaterial({map: snowGlassTex(), transparent: true, depthWrite: false, side: THREE.DoubleSide}),
  snowGlass2: new THREE.MeshBasicMaterial({map: snowGlassTex(), transparent: true, depthWrite: false, side: THREE.DoubleSide}),
  rainGlass: new THREE.MeshBasicMaterial({map: rainGlassTex(), transparent: true, depthWrite: false, side: THREE.DoubleSide}),
  snowGround: new THREE.MeshBasicMaterial({map: snowGroundTex(), transparent: true, depthWrite: false, opacity: 1}),
  side: toon({map: boardTex('BROADWAY  ·  42ND ST', '#f2e3c0', '#8a2e22')}), dest: toon({map: boardTex('BROADWAY', '#241726', '#f2c23a')}),
  rubber: toon({color: '#1e1a22'}), arm: toon({color: '#3a3644'}, 1.0),
  flake: new THREE.MeshBasicMaterial({color: '#ffffff', transparent: true, opacity: 0.9, depthWrite: false, fog: false, side: THREE.DoubleSide}),
  drop: new THREE.MeshBasicMaterial({color: '#dbe8f6', transparent: true, opacity: 0.55, depthWrite: false, fog: false, side: THREE.DoubleSide}),
  sketch: new THREE.MeshToonMaterial({map: sketchTex(), color: '#cfc5b0', side: THREE.DoubleSide}), patent: new THREE.MeshToonMaterial({map: patentTex(), color: '#cfc5b0', side: THREE.DoubleSide}),
  letter: new THREE.MeshToonMaterial({map: letterTex(), color: '#cfc5b0', side: THREE.DoubleSide}), pencil: new THREE.MeshBasicMaterial({color: '#3a3448'}),
  cal: new Map<number, THREE.Material>(),
}; })();
const calMat = (y: number) => { if (!MAT.cal.has(y)) MAT.cal.set(y, new THREE.MeshToonMaterial({map: calTex(y), color: '#e6dccb'})); return MAT.cal.get(y)!; };

const M: React.FC<{m: THREE.Material; p: V3; s: V3; r?: V3; g?: THREE.BufferGeometry; sh?: boolean; rc?: boolean}> = ({m, p, s, r = [0, 0, 0], g = box, sh = true, rc = true}) =>
  <mesh geometry={g} material={m} position={p} scale={s} rotation={r} castShadow={sh} receiveShadow={rc} />;

// ---------- streetcar ----------
/** streetcar pose. Local frame: x = length (front at +x), z = width, floor at FLOOR. snowL / snowR = wet snow on the two halves of
 *  the middle windscreen pane (0..1). */
export type TramP = {p: V3; ry?: number; snowL?: number; snowR?: number; spin?: number; cut?: -1 | 0 | 1};   // cut = hide the side wall at local z<0 / z>0 (cutaway view inside)
export const TRAM_FLOOR = 0.38;
export const TRAM_HALF: [number, number] = [4.5, 1.27];   // half length, half width
/** local -> world (yaw only) */
export const tramToWorld = (t: TramP, l: V3): V3 => { const r = t.ry ?? 0, c = Math.cos(r), s = Math.sin(r); return [t.p[0] + l[0] * c + l[2] * s, t.p[1] + l[1], t.p[2] - l[0] * s + l[2] * c]; };
const FL = TRAM_FLOOR, BL = 3.6, HL = 4.5, HW = 1.22, SILL = 1.25, TOP = 2.25, EAVE = 2.55;

export const Streetcar: React.FC<{t: TramP}> = ({t}) => {
  const m = MAT, sp = t.spin ?? 0, posts = Array.from({length: 9}, (_, i) => -BL + i * 0.9);
  return (
    <group position={t.p} rotation={[0, t.ry ?? 0, 0]}>
      {/* running gear */}
      <M m={m.iron} p={[0, 0.24, 0]} s={[6.6, 0.18, 2.0]} />
      {[-2.6, -1.8, 1.8, 2.6].map((x) => [-0.72, 0.72].map((z) => <group key={x + '_' + z} position={[x, 0.3, z * 1.06]} rotation={[Math.PI / 2, sp, 0]}>
        <mesh geometry={cyl} material={m.wheel} scale={[0.32, 0.1, 0.32]} castShadow /><mesh geometry={cyl} material={m.rail} scale={[0.12, 0.12, 0.12]} /><mesh geometry={box} material={m.rail} scale={[0.04, 0.125, 0.5]} /></group>))}
      <M m={m.wood} p={[0, FL - 0.04, 0]} s={[2 * HL, 0.08, 2 * HW + 0.06]} />
      {/* floor + benches + ceiling (inside) */}
      <M m={m.floor} p={[0, FL + 0.005, 0]} s={[2 * BL, 0.01, 2 * HW - 0.1]} sh={false} />
      {[-1, 1].map((sd) => <group key={'b' + sd}>
        <M m={m.rattan} p={[0, FL + 0.43, sd * 0.94]} s={[2 * BL - 0.4, 0.07, 0.46]} /><M m={m.wood} p={[0, FL + 0.2, sd * 1.0]} s={[2 * BL - 0.4, 0.4, 0.3]} />
        {sd !== (t.cut ?? 0) && <M m={m.rattan} p={[0, FL + 0.72, sd * 1.15]} s={[2 * BL - 0.4, 0.5, 0.06]} r={[sd * 0.12, 0, 0]} />}</group>)}
      <M m={m.cream} g={plane} p={[0, EAVE - 0.02, 0]} s={[2 * BL, 2 * HW, 1]} r={[Math.PI / 2, 0, 0]} sh={false} />
      {[-2.4, 0, 2.4].map((x) => <mesh key={'l' + x} geometry={sph} material={m.lamp} position={[x, EAVE - 0.1, 0]} scale={0.07} />)}
      {/* body sides */}
      {[-1, 1].filter((sd) => sd !== (t.cut ?? 0)).map((sd) => <group key={'s' + sd}>
        <M m={m.red} p={[0, (FL + SILL) / 2, sd * HW]} s={[2 * BL, SILL - FL, 0.08]} />
        <M m={m.redD} p={[0, FL + 0.12, sd * (HW + 0.045)]} s={[2 * BL + 0.02, 0.1, 0.02]} sh={false} />
        <M m={m.cream} p={[0, SILL + 0.03, sd * HW]} s={[2 * BL + 0.04, 0.08, 0.14]} />
        {posts.map((x) => <M key={x} m={m.cream} p={[x, (SILL + TOP) / 2, sd * HW]} s={[0.1, TOP - SILL, 0.09]} />)}
        {posts.slice(0, -1).map((x) => <mesh key={'g' + x} geometry={plane} material={m.glass} position={[x + 0.45, (SILL + TOP) / 2 + 0.15, sd * HW]} scale={[0.8, 0.62, 1]} />)}
        <M m={m.cream} p={[0, (TOP + EAVE) / 2, sd * HW]} s={[2 * BL + 0.04, EAVE - TOP, 0.09]} />
        <mesh geometry={plane} material={m.side} position={[0, (TOP + EAVE) / 2, sd * (HW + 0.05)]} rotation={[0, sd > 0 ? 0 : Math.PI, 0]} scale={[4.6, 0.24, 1]} />
      </group>)}
      {/* bulkheads with doorways */}
      {[-1, 1].map((e) => <group key={'k' + e}>{[-1, 1].map((sd) => <M key={sd} m={m.red} p={[e * BL, (FL + EAVE) / 2, sd * 0.86]} s={[0.08, EAVE - FL, 0.72]} />)}
        <M m={m.red} p={[e * BL, (2.1 + EAVE) / 2, 0]} s={[0.08, EAVE - 2.1, 1.0]} /></group>)}
      {/* platforms: dash, windscreen, controller, headlamp */}
      {[-1, 1].map((e) => <group key={'p' + e}>
        <M m={m.red} p={[e * (HL - 0.04), (FL + SILL) / 2, 0]} s={[0.08, SILL - FL, 2.0]} />
        {[-1, 1].map((sd) => <M key={sd} m={m.red} p={[e * (HL - 0.2), (FL + SILL) / 2, sd * 1.02]} s={[0.4, SILL - FL, 0.08]} r={[0, sd * e * 0.5, 0]} />)}
        <M m={m.cream} p={[e * (HL - 0.04), SILL + 0.03, 0]} s={[0.12, 0.08, 2.04]} />
        {[-1.0, -0.42, 0.42, 1.0].map((z) => <M key={z} m={m.cream} p={[e * (HL - 0.04), (SILL + TOP) / 2, z]} s={[0.09, TOP - SILL, 0.08]} />)}
        <M m={m.cream} p={[e * (HL - 0.04), TOP + 0.04, 0]} s={[0.1, 0.08, 2.04]} />
        {[-0.71, 0.71].map((z) => <mesh key={z} geometry={plane} material={m.glass} position={[e * (HL - 0.04), (SILL + TOP) / 2, z]} rotation={[0, Math.PI / 2, 0]} scale={[0.5, 0.92, 1]} />)}
        <mesh geometry={plane} material={m.glass} position={[e * (HL - 0.04), (SILL + TOP) / 2, 0]} rotation={[0, Math.PI / 2, 0]} scale={[0.8, 0.92, 1]} />
        <mesh geometry={plane} material={m.dest} position={[e * (HL + 0.03), (TOP + EAVE) / 2 + 0.02, 0]} rotation={[0, e * Math.PI / 2, 0]} scale={[1.6, 0.22, 1]} />
        <M m={m.cream} p={[e * (HL - 0.04), (TOP + EAVE) / 2, 0]} s={[0.08, EAVE - TOP, 2.04]} />
        <mesh geometry={sph} material={m.lamp} position={[e * (HL + 0.05), 0.95, 0]} scale={0.1} /><M m={m.brass} g={cyl} p={[e * (HL + 0.02), 0.95, 0]} s={[0.14, 0.08, 0.14]} r={[0, 0, Math.PI / 2]} sh={false} />
        <M m={m.iron} p={[e * (HL - 0.35), FL + 0.5, -0.45]} s={[0.22, 1.0, 0.26]} /><M m={m.brass} g={cyl} p={[e * (HL - 0.35), FL + 1.04, -0.45]} s={[0.1, 0.06, 0.1]} sh={false} />
        <M m={m.iron} p={[e * (HL + 0.12), 0.42, 0]} s={[0.24, 0.12, 1.6]} />
      </group>)}
      {/* wet snow on the front windscreen (two halves of the middle pane) */}
      {(t.snowL ?? 0) > 0.01 && <mesh geometry={plane} material={(m.snowGlass.opacity = t.snowL!, m.snowGlass)} position={[HL + 0.005, (SILL + TOP) / 2, -0.2]} rotation={[0, Math.PI / 2, 0]} scale={[0.4, 0.92, 1]} renderOrder={2} />}
      {(t.snowR ?? 0) > 0.01 && <mesh geometry={plane} material={(m.snowGlass2.opacity = t.snowR!, m.snowGlass2)} position={[HL + 0.005, (SILL + TOP) / 2, 0.2]} rotation={[0, Math.PI / 2, 0]} scale={[0.4, 0.92, 1]} renderOrder={2} />}
      {/* roof: deck + monitor + trolley pole */}
      <M m={m.roof} p={[0, EAVE + 0.05, 0]} s={[2 * HL + 0.2, 0.1, 2 * HW + 0.24]} sh={false} />
      <M m={m.roofD} p={[0, EAVE + 0.2, 0]} s={[2 * BL - 0.4, 0.22, 1.2]} sh={false} />
      <M m={m.cream} p={[0, EAVE + 0.2, 0]} s={[2 * BL - 0.6, 0.12, 1.22]} sh={false} />
      <M m={m.iron} p={[-1.0, EAVE + 0.38, 0]} s={[0.3, 0.14, 0.3]} sh={false} />
      <mesh geometry={cyl} material={m.iron} position={[-2.3, EAVE + 1.62, 0]} rotation={[0, 0, Math.atan2(2.6, 2.5)]} scale={[0.025, 3.6, 0.025]} />
      <mesh geometry={sph} material={m.brass} position={[-3.6, EAVE + 2.86, 0]} scale={0.06} />
    </group>
  );
};

/** rails along the street (x) at the tram's centre line and the trolley wire overhead */
export const Rails: React.FC<{z: number; wireY?: number}> = ({z, wireY = 5.45}) => (<>
  {[-0.72, 0.72].map((d) => <mesh key={d} geometry={box} material={MAT.rail} position={[0, -0.022, z + d]} scale={[180, 0.03, 0.09]} receiveShadow />)}
  <mesh geometry={cyl} material={MAT.iron} position={[0, wireY, z]} rotation={[0, 0, Math.PI / 2]} scale={[0.012, 180, 0.012]} />
  {Array.from({length: 9}, (_, i) => -40 + i * 10).map((x) => <group key={x}>
    <mesh geometry={cyl} material={MAT.iron} position={[x, wireY + 0.02, (z + 18.6) / 2]} rotation={[Math.PI / 2, 0, 0]} scale={[0.008, 18.6 - z, 0.008]} />
  </group>)}
</>);

/** patchy snow over the street and sidewalks (k = 0..1) */
export const SnowGround: React.FC<{k: number}> = ({k}) => {
  if (k <= 0.01) return null;
  const mt = MAT.snowGround as THREE.MeshBasicMaterial; mt.opacity = k; mt.map!.repeat.set(14, 2.4);
  return <mesh geometry={plane} material={mt} position={[0, 0.006, 13.2]} rotation={[-Math.PI / 2, 0, 0]} scale={[120, 20, 1]} renderOrder={1} />;
};

// ---------- weather ----------
/** falling snow / rain around a centre point. Deterministic per frame. `skip` = boxes (x0,x1,z0,z1,ytop) the particles stay out of
 *  (inside a streetcar). Particles are depthWrite-off cards, so the ink pass leaves them alone. */
export type WeatherP = {kind: 'snow' | 'rain'; amt: number; c: V3; skip?: [number, number, number, number, number][]};
const N_WEATHER = 1400;
export const Weather: React.FC<{w: WeatherP | null; f: number; cam: THREE.Vector3}> = ({w, f, cam}) => {
  const mesh = useMemo(() => { const g = new THREE.InstancedMesh(plane, MAT.flake, N_WEATHER); g.frustumCulled = false; g.renderOrder = 5; return g; }, []);
  const flakes = useMemo(() => { const g = new THREE.InstancedMesh(circ, MAT.flake, N_WEATHER); g.frustumCulled = false; g.renderOrder = 5; return g; }, []);
  if (!w || w.amt <= 0.01) return null;
  const snow = w.kind === 'snow', t = f / 30, H = 9, R = snow ? 7 : 8, o = new THREE.Object3D(), n = Math.floor(N_WEATHER * cl(w.amt));
  const im = snow ? flakes : mesh; im.material = snow ? MAT.flake : MAT.drop; im.count = n;
  const yaw = Math.atan2(cam.x - w.c[0], cam.z - w.c[2]);
  for (let i = 0; i < n; i++) {
    const hx = hash(i * 1.17), hz = hash(i * 2.31), hy = hash(i * 3.77), sp = snow ? 0.9 + hash(i * 5.1) * 0.6 : 9 + hash(i * 5.1) * 3;
    let x = w.c[0] + (hx - 0.5) * 2 * R, z = w.c[2] + (hz - 0.5) * 2 * R;
    const y = H - ((t * sp + hy * H) % H);
    if (snow) { x += Math.sin(t * 1.3 + i) * 0.25 + t * 0.35; z += Math.cos(t * 0.9 + i * 0.7) * 0.2; x = w.c[0] - R + ((x - (w.c[0] - R)) % (2 * R) + 2 * R) % (2 * R); }
    let hide = Math.hypot(x - cam.x, y - cam.y, z - cam.z) < (snow ? 1.6 : 0.8); for (const b of w.skip ?? []) if (x > b[0] && x < b[1] && z > b[2] && z < b[3] && y < b[4]) { hide = true; break; }
    o.position.set(x, y, z); o.rotation.set(0, Math.atan2(cam.x - x, cam.z - z), snow ? t * 2 + i : -0.12);
    const s = hide ? 0 : snow ? 0.035 + hash(i * 7.3) * 0.03 : 1;
    o.scale.set(snow ? s * 0.5 : 0.014 * s, snow ? s * 0.5 : 0.34 * s, 1); o.updateMatrix(); im.setMatrixAt(i, o.matrix);
  }
  im.instanceMatrix.needsUpdate = true; void yaw;
  return <primitive object={im} />;
};

// ---------- the hero: a windscreen wiper for the downtown Car ----------
/** windscreen glass + one wiper arm on a downtown Car. a = sweep 0..1 (0 = parked flat), wet = rain on the glass. */
export type WiperP = {c: CarP; a: number; wiper: boolean; wet?: number};
const PHI = Math.atan2(0.38, 0.48);   // windscreen rake (car local): up-the-glass direction u = (-sin PHI, cos PHI)
export const CarGlass: React.FC<{w: WiperP}> = ({w}) => {
  const c = w.c, th = 0.12 + w.a * 1.75;
  return (
    <group position={c.p} rotation={[0, c.ry ?? 0, 0]}>
      <group position={[0.68, 1.3, 0]} rotation={[0, 0, PHI]}>
        {(w.wet ?? 0) > 0.01 && <mesh geometry={plane} material={MAT.rainGlass} position={[0.075, 0.05, 0]} rotation={[0, Math.PI / 2, 0]} scale={[1.3, 0.56, 1]} />}
        {w.wiper && [-0.45, 0.12].map((z) => <group key={z} position={[0.085, -0.22, z]} rotation={[-th, 0, 0]}>
          <mesh geometry={box} material={MAT.arm} position={[0, 0, 0.2]} scale={[0.025, 0.025, 0.42]} castShadow />
          <mesh geometry={box} material={MAT.rubber} position={[0.012, 0, 0.26]} scale={[0.03, 0.05, 0.36]} />
          <mesh geometry={sph} material={MAT.iron} scale={0.035} />
        </group>)}
      </group>
    </group>
  );
};

// ---------- story papers ----------
/** a sheet held up / on a desk: kind picks the page; s = size (m, height); k = pop-in 0..1; sweep = sketch blade 0..1 */
export type PaperP = {kind: 'sketch' | 'patent' | 'letter'; p: V3; ry: number; rx?: number; s?: number; k?: number; sweep?: number};
export const Paper: React.FC<{q: PaperP}> = ({q}) => {
  const h = (q.s ?? 0.3) * sm(q.k ?? 1), sk = q.kind === 'sketch', w = sk ? h * 1.25 : h * 0.753, mt = sk ? MAT.sketch : q.kind === 'patent' ? MAT.patent : MAT.letter;
  if (h < 0.005) return null;
  const sw = q.sweep ?? 0, ang = Math.PI * 0.08 + sw * Math.PI * 0.84;   // blade pivot at the bottom middle of the drawn window
  return (
    <group position={q.p} rotation={[q.rx ?? 0, q.ry, 0]}>
      <mesh geometry={plane} material={mt} scale={[w, h, 1]} castShadow />
      {sk && <group position={[0, h * (0.5 - 370 / 512), 0.004]} rotation={[0, 0, ang]}>
        <mesh geometry={box} material={MAT.pencil} position={[w * 0.18, 0, 0]} scale={[w * 0.36, h * 0.012, 0.002]} />
        <mesh geometry={box} material={MAT.rubber} position={[w * 0.3, 0, 0.001]} scale={[w * 0.22, h * 0.03, 0.002]} />
      </group>}
    </group>
  );
};
/** wall calendar showing a year; flip 0..1 = the old page tearing away */
export const Calendar: React.FC<{p: V3; ry: number; year: number; prev?: number; flip?: number; s?: number}> = ({p, ry, year, prev, flip = 1, s = 0.6}) => (
  <group position={p} rotation={[0, ry, 0]}>
    <M m={MAT.iron} p={[0, s * 0.68, -0.01]} s={[s * 0.1, s * 0.06, 0.02]} sh={false} />
    <mesh geometry={plane} material={calMat(year)} scale={[s * 0.75, s, 1]} position={[0, 0, 0.002]} />
    {prev !== undefined && flip < 1 && <group position={[0, s * 0.5, 0.006]} rotation={[-sm(flip) * 1.9, 0, sm(flip) * 0.5]}>
      <mesh geometry={plane} material={calMat(prev)} position={[0, -s * 0.5, 0]} scale={[s * 0.75, s, 1]} /></group>}
  </group>
);
export {MAT as STREETCAR_MATS};
void circ;
```

## K26 — ricks-clips-studio/code/src/engine/look/draw.ts

```text
// Canvas2D painted textures for the shopping-cart short: flat 2D 1930s characters + in-world props.
import * as THREE from 'three';
export const INK = '#241726';
const cv = (w: number, h: number) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const tex = (c: HTMLCanvasElement) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
const rr = (g: CanvasRenderingContext2D, x: number, y: number, w: number, h: number, r: number) => {
  g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath();
};
const fillInk = (g: CanvasRenderingContext2D, col: string, lw = 7) => { g.fillStyle = col; g.fill(); g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); };

export type Who = 'goldman' | 'woman' | 'man' | 'grandma' | 'youngman' | 'youngwoman' | 'shopper' | 'shopper2' | 'kid';
type Look = {skin: string; top: string; bottom: string; hair: string; dress?: boolean; hat?: string; hatKind?: 'fedora' | 'cloche' | 'cap'; glasses?: boolean; bun?: boolean; bigArms?: boolean; tie?: string; scale?: number};
export const LOOKS: Record<Who, Look> = {
  goldman: {skin: '#f2c6a0', top: '#3d4a66', bottom: '#2c3449', hair: '#3a2a22', hat: '#5a4636', hatKind: 'fedora', glasses: true, tie: '#d0532f'},
  woman: {skin: '#f0c09a', top: '#d0532f', bottom: '#d0532f', hair: '#7a3b22', dress: true, hat: '#2f6f73', hatKind: 'cloche'},
  man: {skin: '#e6b08a', top: '#e9dcc0', bottom: '#4a4a58', hair: '#2a1f1a', bigArms: true, hat: '#4a4a58', hatKind: 'cap'},
  grandma: {skin: '#f2ccb0', top: '#8f6aa8', bottom: '#8f6aa8', hair: '#d9d6de', dress: true, bun: true, glasses: true, scale: 0.92},
  youngman: {skin: '#d9a07a', top: '#f2b234', bottom: '#384a6b', hair: '#2a1f1a', tie: '#2f6f73'},
  youngwoman: {skin: '#f5cfae', top: '#3f9a8c', bottom: '#3f9a8c', hair: '#e0a040', dress: true},
  shopper: {skin: '#f0c09a', top: '#5b7fb5', bottom: '#5b7fb5', hair: '#4a2a1e', dress: true, hat: '#d0532f', hatKind: 'cloche'},
  shopper2: {skin: '#c98d68', top: '#a8443a', bottom: '#3a3a48', hair: '#1e1612', hat: '#3a3a48', hatKind: 'fedora'},
  kid: {skin: '#f2c6a0', top: '#f2b234', bottom: '#4a6a9a', hair: '#7a4a2a', scale: 0.62},
};
export type Pose = {mouth?: boolean; smile?: 'big' | 'flat' | 'fake' | 'frown' | 'smirk'; basket?: 'heavy' | 'none'; arms?: 'down' | 'push' | 'cross' | 'up' | 'point'; sweat?: boolean; wink?: boolean; eyes?: 'side' | 'front' | 'closed'};

/** 256x512 canvas, feet at bottom centre. Character ~1.7 m when mapped to a 0.85 x 1.7 plane. */
export function drawPerson(who: Who, p: Pose = {}) {
  const c = cv(256, 512), g = c.getContext('2d')!, L = LOOKS[who];
  g.lineJoin = 'round'; g.lineCap = 'round';
  const cx = 128, s = L.scale ?? 1;
  g.translate(cx, 512); g.scale(s, s); g.translate(-cx, -512);
  // legs + shoes
  for (const dx of [-22, 22]) { rr(g, cx + dx - 13, 360, 26, 130, 8); fillInk(g, L.dress ? L.skin : L.bottom); rr(g, cx + dx - 18 + (dx > 0 ? 6 : -6), 480, 36, 20, 9); fillInk(g, INK, 4); }
  // body
  g.beginPath();
  if (L.dress) { g.moveTo(cx - 44, 205); g.lineTo(cx + 44, 205); g.lineTo(cx + 66, 400); g.quadraticCurveTo(cx, 414, cx - 66, 400); g.closePath(); }
  else { rr(g, cx - 48, 200, 96, 175, 26); }
  fillInk(g, L.top);
  if (!L.dress) { g.beginPath(); g.moveTo(cx, 205); g.lineTo(cx, 370); g.lineWidth = 4; g.strokeStyle = 'rgba(36,23,38,.45)'; g.stroke(); }
  if (L.tie) { g.beginPath(); g.moveTo(cx - 9, 208); g.lineTo(cx + 9, 208); g.lineTo(cx + 6, 290); g.lineTo(cx, 302); g.lineTo(cx - 6, 290); g.closePath(); fillInk(g, L.tie, 4); }
  if (L.dress) { g.fillStyle = 'rgba(255,255,255,.35)'; for (let i = 0; i < 18; i++) { g.beginPath(); g.arc(cx - 40 + (i * 37) % 84, 230 + ((i * 53) % 160), 5, 0, 7); g.fill(); } }
  // arms
  const arm = (side: number, ang: number, len = 150) => {
    g.save(); g.translate(cx + side * 46, 214); g.rotate(ang * side);
    const w = L.bigArms ? 40 : 26; rr(g, -w / 2, 0, w, len, w / 2); fillInk(g, L.dress ? L.skin : L.top);
    g.beginPath(); g.arc(0, len, w * 0.48, 0, 7); fillInk(g, L.skin, 5); g.restore();
  };
  const a = p.arms ?? 'down';
  if (a === 'push') { arm(-1, -1.25, 120); arm(1, -1.25, 120); }
  else if (a === 'cross') { arm(-1, -0.9, 100); arm(1, -0.9, 100); }
  else if (a === 'up') { arm(-1, 2.6, 140); arm(1, 2.6, 140); }
  else if (a === 'point') { arm(-1, 0.15); arm(1, -1.6, 140); }
  else { arm(-1, 0.18); arm(1, p.basket === 'heavy' ? 0.02 : 0.18, p.basket === 'heavy' ? 175 : 150); }
  if (p.basket === 'heavy') { // wicker basket hanging low on the right hand
    const bx = cx + 58, by = 392; rr(g, bx - 34, by, 68, 52, 8); fillInk(g, '#c8914a', 5);
    g.strokeStyle = 'rgba(36,23,38,.5)'; g.lineWidth = 3; for (let i = 1; i < 5; i++) { g.beginPath(); g.moveTo(bx - 34 + i * 13.6, by); g.lineTo(bx - 34 + i * 13.6, by + 52); g.stroke(); }
    g.beginPath(); g.arc(bx, by, 30, Math.PI, 0); g.lineWidth = 6; g.strokeStyle = INK; g.stroke();
    for (const [dx, col] of [[-20, '#e8483a'], [2, '#f2b234'], [20, '#5aa05a']] as [number, string][]) { g.beginPath(); g.arc(bx + dx, by - 4, 13, 0, 7); fillInk(g, col, 4); }
  }
  // neck + head
  rr(g, cx - 13, 176, 26, 34, 6); fillInk(g, L.skin, 5);
  g.beginPath(); g.ellipse(cx, 130, 56, 62, 0, 0, 7); fillInk(g, L.skin);
  // hair
  g.beginPath(); g.ellipse(cx, 92, 58, 34, 0, Math.PI * 1.02, Math.PI * 1.98); g.lineTo(cx + 58, 112); g.quadraticCurveTo(cx, 84, cx - 58, 112); g.closePath(); fillInk(g, L.hair, 5);
  if (L.bun) { g.beginPath(); g.arc(cx, 58, 24, 0, 7); fillInk(g, L.hair, 5); }
  if (L.dress && !L.bun && !L.hat) { g.beginPath(); g.ellipse(cx - 52, 140, 16, 34, 0.2, 0, 7); fillInk(g, L.hair, 5); g.beginPath(); g.ellipse(cx + 52, 140, 16, 34, -0.2, 0, 7); fillInk(g, L.hair, 5); }
  // face
  const ex = p.eyes === 'side' ? 10 : 0;
  for (const d of [-20, 20]) {
    if (p.eyes === 'closed' || (p.wink && d > 0)) { g.beginPath(); g.moveTo(cx + d - 9, 126); g.quadraticCurveTo(cx + d, 133, cx + d + 9, 126); g.lineWidth = 5; g.strokeStyle = INK; g.stroke(); }
    else { g.beginPath(); g.ellipse(cx + d + ex, 126, 6.5, 9, 0, 0, 7); g.fillStyle = INK; g.fill(); }
  }
  if (L.glasses) for (const d of [-20, 20]) { g.beginPath(); g.arc(cx + d, 126, 15, 0, 7); g.lineWidth = 4; g.strokeStyle = INK; g.stroke(); }
  g.fillStyle = 'rgba(230,110,90,.35)'; for (const d of [-32, 32]) { g.beginPath(); g.ellipse(cx + d, 150, 11, 7, 0, 0, 7); g.fill(); }
  g.lineWidth = 5; g.strokeStyle = INK;
  if (p.mouth) { g.beginPath(); g.ellipse(cx, 160, 13, 11, 0, 0, 7); g.fillStyle = '#6a1e24'; g.fill(); g.stroke(); }
  else {
    const sm = p.smile ?? 'flat'; g.beginPath();
    if (sm === 'big') { g.moveTo(cx - 22, 154); g.quadraticCurveTo(cx, 182, cx + 22, 154); g.closePath(); g.fillStyle = '#fff'; g.fill(); g.stroke(); }
    else if (sm === 'fake') { g.moveTo(cx - 28, 156); g.quadraticCurveTo(cx, 172, cx + 28, 156); g.lineTo(cx - 28, 156); g.fillStyle = '#fff'; g.fill(); g.stroke(); g.beginPath(); for (let i = -2; i <= 2; i++) { g.moveTo(cx + i * 10, 157); g.lineTo(cx + i * 10, 166); } g.lineWidth = 2.5; g.stroke(); }
    else if (sm === 'frown') { g.moveTo(cx - 16, 166); g.quadraticCurveTo(cx, 154, cx + 16, 166); g.stroke(); }
    else if (sm === 'smirk') { g.moveTo(cx - 14, 160); g.quadraticCurveTo(cx + 6, 166, cx + 20, 152); g.stroke(); }
    else { g.moveTo(cx - 14, 160); g.lineTo(cx + 14, 160); g.stroke(); }
  }
  if (p.sweat) { g.beginPath(); g.moveTo(cx + 62, 92); g.quadraticCurveTo(cx + 76, 112, cx + 62, 118); g.quadraticCurveTo(cx + 50, 112, cx + 62, 92); fillInk(g, '#9fd8f0', 4); }
  // hats
  if (L.hat) {
    if (L.hatKind === 'fedora') { rr(g, cx - 78, 76, 156, 16, 8); fillInk(g, L.hat, 5); rr(g, cx - 46, 34, 92, 50, 16); fillInk(g, L.hat, 5); g.fillStyle = INK; g.fillRect(cx - 46, 68, 92, 10); }
    else if (L.hatKind === 'cloche') { g.beginPath(); g.ellipse(cx, 96, 64, 46, 0, Math.PI, 0); g.lineTo(cx + 70, 104); g.lineTo(cx - 70, 104); g.closePath(); fillInk(g, L.hat, 5); g.beginPath(); g.arc(cx + 34, 70, 10, 0, 7); fillInk(g, '#f2e3c0', 4); }
    else { g.beginPath(); g.ellipse(cx, 88, 58, 30, 0, Math.PI, 0); g.closePath(); fillInk(g, L.hat, 5); rr(g, cx - 4, 82, 74, 14, 7); fillInk(g, L.hat, 5); }
  }
  return tex(c);
}

/** in-world sign: text on a painted board */
export function drawSign(lines: string[], o: {w?: number; h?: number; bg?: string; fg?: string; font?: string; border?: string} = {}) {
  const w = o.w ?? 1024, h = o.h ?? 512, c = cv(w, h), g = c.getContext('2d')!;
  g.fillStyle = o.bg ?? '#f2e3c0'; g.fillRect(0, 0, w, h);
  g.lineWidth = 18; g.strokeStyle = o.border ?? INK; g.strokeRect(9, 9, w - 18, h - 18);
  g.fillStyle = o.fg ?? INK; g.textAlign = 'center'; g.textBaseline = 'middle';
  const n = lines.length;
  lines.forEach((t, i) => {
    let fs = (h * 0.72) / n; g.font = `${o.font ?? '900'} ${fs}px "Archivo Black", Anton, Impact, sans-serif`;
    while (g.measureText(t).width > w * 0.86) { fs *= 0.94; g.font = `${o.font ?? '900'} ${fs}px "Archivo Black", Anton, Impact, sans-serif`; }
    g.fillText(t, w / 2, (h / n) * (i + 0.5) + 4);
  });
  return tex(c);
}


export function drawCalendar(day: number) {
  const c = cv(256, 320), g = c.getContext('2d')!;
  g.fillStyle = '#fbf3e0'; g.fillRect(0, 0, 256, 320); g.fillStyle = '#d0532f'; g.fillRect(0, 0, 256, 80);
  g.lineWidth = 10; g.strokeStyle = INK; g.strokeRect(5, 5, 246, 310);
  g.fillStyle = '#fff'; g.font = '900 48px "Archivo Black", Impact, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('DAY', 128, 44);
  g.fillStyle = INK; g.font = '900 190px "Archivo Black", Impact, sans-serif'; g.fillText(String(day), 128, 210);
  return tex(c);
}
export function drawSky(top: string, bot: string) {
  const c = cv(16, 256), g = c.getContext('2d')!; const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, top); gr.addColorStop(1, bot); g.fillStyle = gr; g.fillRect(0, 0, 16, 256); return tex(c);
}
export function drawCoin() {
  const c = cv(128, 128), g = c.getContext('2d')!; g.beginPath(); g.arc(64, 64, 56, 0, 7); g.fillStyle = '#f2c23a'; g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke();
  g.beginPath(); g.arc(64, 64, 42, 0, 7); g.lineWidth = 3; g.strokeStyle = '#b8821c'; g.stroke();
  g.fillStyle = '#b8821c'; g.font = '900 70px "Archivo Black", Impact, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('$', 64, 68);
  g.strokeStyle = 'rgba(255,255,255,.8)'; g.lineWidth = 6; g.beginPath(); g.arc(64, 64, 50, 3.5, 4.4); g.stroke(); return tex(c);
}
export function drawBulb() { // proper incandescent bulb, alpha cut-out
  const c = cv(256, 256), g = c.getContext('2d')!; g.lineJoin = g.lineCap = 'round';
  g.strokeStyle = '#ffd84a'; g.lineWidth = 10; for (let i = 0; i < 9; i++) { const a = -Math.PI / 2 + (i - 4) * 0.42; g.beginPath(); g.moveTo(128 + Math.cos(a) * 92, 108 + Math.sin(a) * 92); g.lineTo(128 + Math.cos(a) * 118, 108 + Math.sin(a) * 118); g.stroke(); }
  g.beginPath(); g.moveTo(98, 150); g.bezierCurveTo(60, 120, 70, 36, 128, 30); g.bezierCurveTo(186, 36, 196, 120, 158, 150); g.lineTo(158, 176); g.lineTo(98, 176); g.closePath(); fillInk(g, '#ffe98a', 7);
  g.beginPath(); g.moveTo(112, 176); g.lineTo(116, 120); g.lineTo(128, 100); g.lineTo(140, 120); g.lineTo(144, 176); g.lineWidth = 4; g.strokeStyle = '#b2391f'; g.stroke();
  rr(g, 96, 176, 64, 18, 5); fillInk(g, '#9aa2ad', 6); rr(g, 100, 196, 56, 16, 5); fillInk(g, '#7b838e', 6); rr(g, 112, 214, 32, 12, 5); fillInk(g, INK, 4);
  g.fillStyle = 'rgba(255,255,255,.85)'; g.beginPath(); g.ellipse(100, 78, 9, 22, 0.4, 0, 7); g.fill(); return tex(c);
}

// ------------------------------------------------------------------ world painters (v2)
const R = (s: number) => () => ((s = (s * 16807) % 2147483647) / 2147483647);
export const rep = (t: THREE.Texture, x = 1, y = 1) => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(x, y); return t; };
const mk = (w: number, h: number) => { const c = cv(w, h); return [c, c.getContext('2d')!] as const; };
const speck = (g: CanvasRenderingContext2D, w: number, h: number, n: number, a: number, rnd: () => number, s = 3, col = '36,23,38') => { for (let k = 0; k < n; k++) { g.fillStyle = `rgba(${col},${rnd() * a})`; g.fillRect(rnd() * w, rnd() * h, s, s); } };
const FONT = '"Archivo Black", Impact, sans-serif';

export function drawTiles() { // cream / teal checker linoleum, bevelled, scuffed. 1 tile = 1 m, 4x4 checks
  const [c, g] = mk(512, 512), rnd = R(11);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
    const teal = (i + j) % 2 === 0; g.fillStyle = teal ? '#3b8884' : '#eadfc4'; g.fillRect(i * 128, j * 128, 128, 128);
    g.fillStyle = teal ? 'rgba(255,255,255,.10)' : 'rgba(255,255,255,.35)'; g.fillRect(i * 128 + 4, j * 128 + 4, 120, 5); g.fillRect(i * 128 + 4, j * 128 + 4, 5, 120);
    g.fillStyle = 'rgba(36,23,38,.18)'; g.fillRect(i * 128 + 4, j * 128 + 119, 120, 5); g.fillRect(i * 128 + 119, j * 128 + 4, 5, 120);
    g.fillStyle = `rgba(36,23,38,${rnd() * 0.07})`; g.fillRect(i * 128, j * 128, 128, 128);
  }
  g.strokeStyle = 'rgba(36,23,38,.5)'; g.lineWidth = 4; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 128, 0); g.lineTo(i * 128, 512); g.moveTo(0, i * 128); g.lineTo(512, i * 128); g.stroke(); }
  speck(g, 512, 512, 1400, 0.09, rnd, 3);
  g.strokeStyle = 'rgba(36,23,38,.07)'; g.lineWidth = 6; for (let k = 0; k < 7; k++) { g.beginPath(); const x = rnd() * 512, y = rnd() * 512; g.moveTo(x, y); g.lineTo(x + 70 + rnd() * 60, y + rnd() * 30 - 15); g.stroke(); }
  return rep(tex(c));
}
export function drawWallpaper(wm = 1.333) { // striped + damask paper over panelled wainscot, chair rail, crown. 256 px per metre, covers the full 3.6 m height
  const w = Math.round(256 * wm), h = 922, [c, g] = mk(w, h), rnd = R(5), wain = 256, top = h - wain;
  g.fillStyle = '#e8b56a'; g.fillRect(0, 0, w, h);
  const n = Math.max(2, Math.round(w / 40)), sw = w / n;
  for (let i = 0; i < n; i++) { g.fillStyle = i % 2 ? '#e0a85a' : '#eec47e'; g.fillRect(i * sw, 0, sw, top); }
  for (let i = 0; i < n; i += 2) for (let y = 70; y < top - 20; y += 52) { const x = i * sw + sw * 1.0, yy = y + (i % 4 ? 26 : 0);
    g.fillStyle = 'rgba(160,80,40,.35)'; g.beginPath(); g.moveTo(x, yy - 12); g.lineTo(x + 8, yy); g.lineTo(x, yy + 12); g.lineTo(x - 8, yy); g.closePath(); g.fill(); g.beginPath(); g.arc(x, yy, 3, 0, 7); g.fillStyle = 'rgba(255,240,200,.5)'; g.fill(); }
  speck(g, w, top, 500, 0.05, rnd, 4);
  const vg = g.createLinearGradient(0, 0, 0, top); vg.addColorStop(0, 'rgba(60,30,10,.28)'); vg.addColorStop(0.12, 'rgba(60,30,10,0)'); g.fillStyle = vg; g.fillRect(0, 0, w, top);
  // crown moulding
  g.fillStyle = '#f2e3c0'; g.fillRect(0, 0, w, 26); g.fillStyle = '#c9b48a'; g.fillRect(0, 26, w, 6); g.fillStyle = 'rgba(36,23,38,.3)'; g.fillRect(0, 32, w, 8);
  // wainscot panelling
  g.fillStyle = '#7a3b22'; g.fillRect(0, top, w, wain);
  const np = 2, pw = w / np;
  for (let i = 0; i < np; i++) { const x = i * pw + 14, y = top + 36, ww = pw - 28, hh = wain - 78;
    g.fillStyle = '#6a3019'; g.fillRect(x, y, ww, hh); g.fillStyle = '#8b4a2b'; g.fillRect(x + 8, y + 8, ww - 16, hh - 16);
    g.fillStyle = 'rgba(255,220,170,.18)'; g.fillRect(x + 8, y + 8, ww - 16, 5); g.fillRect(x + 8, y + 8, 5, hh - 16); g.fillStyle = 'rgba(20,8,4,.3)'; g.fillRect(x + 8, y + hh - 13, ww - 16, 5); g.fillRect(x + ww - 13, y + 8, 5, hh - 16); }
  g.fillStyle = '#f2e3c0'; g.fillRect(0, top - 6, w, 22); g.fillStyle = '#d3bf92'; g.fillRect(0, top + 14, w, 5); g.fillStyle = 'rgba(36,23,38,.35)'; g.fillRect(0, top + 19, w, 8);
  g.fillStyle = '#4e2314'; g.fillRect(0, h - 26, w, 26); g.fillStyle = '#6a3019'; g.fillRect(0, h - 30, w, 5);
  return rep(tex(c));
}
export function drawWire() { // dark-outlined light wire grid, transparent
  const [c, g] = mk(256, 256); const N = 6, st = 256 / N;
  for (const [col, lw] of [['rgba(36,23,38,.9)', 16], ['#eef3f8', 8]] as [string, number][]) { g.strokeStyle = col; g.lineWidth = lw; for (let i = 0; i < N; i++) { const p = i * st + st / 2; g.beginPath(); g.moveTo(p, 0); g.lineTo(p, 256); g.moveTo(0, p); g.lineTo(256, p); g.stroke(); } }
  return rep(tex(c));
}
export function drawAwning() { // canvas stripes with folds and stitching
  const [c, g] = mk(512, 128);
  for (let i = 0; i < 16; i++) { g.fillStyle = i % 2 ? '#f4e8c8' : '#c8432a'; g.fillRect(i * 32, 0, 32, 128); g.fillStyle = 'rgba(36,23,38,.18)'; g.fillRect(i * 32, 0, 3, 128); g.fillStyle = 'rgba(255,255,255,.10)'; g.fillRect(i * 32 + 14, 0, 6, 128); }
  const gr = g.createLinearGradient(0, 0, 0, 128); gr.addColorStop(0, 'rgba(36,23,38,.28)'); gr.addColorStop(0.35, 'rgba(36,23,38,0)'); g.fillStyle = gr; g.fillRect(0, 0, 512, 128);
  return tex(c);
}
export function drawValance() { // scalloped awning skirt, alpha cut-out
  const [c, g] = mk(512, 64); g.lineJoin = 'round';
  for (let i = 0; i < 16; i++) { g.beginPath(); g.moveTo(i * 32, 0); g.lineTo(i * 32 + 32, 0); g.lineTo(i * 32 + 32, 34); g.arc(i * 32 + 16, 34, 16, 0, Math.PI); g.closePath(); g.fillStyle = i % 2 ? '#f4e8c8' : '#c8432a'; g.fill(); g.lineWidth = 4; g.strokeStyle = INK; g.stroke(); }
  g.fillStyle = 'rgba(36,23,38,.25)'; g.fillRect(0, 0, 512, 5); return tex(c);
}
export function drawWood(base: string, o: {planks?: number; vertical?: boolean; seed?: number; dark?: number; knots?: boolean} = {}) {
  const [c, g] = mk(256, 256), rnd = R(o.seed ?? 3), np = o.planks ?? 4, ph = 256 / np;
  g.save(); if (o.vertical) { g.translate(256, 0); g.rotate(Math.PI / 2); }
  g.fillStyle = base; g.fillRect(0, 0, 256, 256);
  for (let p = 0; p < np; p++) { const y0 = p * ph;
    g.fillStyle = `rgba(${rnd() < 0.5 ? '255,235,200' : '30,12,4'},${0.05 + rnd() * 0.1})`; g.fillRect(0, y0, 256, ph);
    g.lineWidth = 1.6; for (let k = 0; k < 9; k++) { const y = y0 + 4 + rnd() * (ph - 8); g.strokeStyle = `rgba(40,18,6,${0.10 + rnd() * (o.dark ?? 0.16)})`; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(70, y + (rnd() - 0.5) * 6, 160, y + (rnd() - 0.5) * 6, 256, y + (rnd() - 0.5) * 3); g.stroke(); }
    if (o.knots !== false && rnd() < 0.6) { const kx = rnd() * 256, ky = y0 + ph * (0.3 + rnd() * 0.4); g.strokeStyle = 'rgba(40,18,6,.3)'; g.lineWidth = 2; for (let r = 3; r < 10; r += 3) { g.beginPath(); g.ellipse(kx, ky, r * 1.8, r * 0.8, 0, 0, 7); g.stroke(); } }
    g.fillStyle = 'rgba(30,12,4,.55)'; g.fillRect(0, y0, 256, 2.5); g.fillStyle = 'rgba(255,230,190,.14)'; g.fillRect(0, y0 + 2.5, 256, 2);
  }
  g.restore(); return rep(tex(c));
}
export function drawBrick(base = '#b9552f', mortar = '#d8c9a8') { // 1 m tile, 4 x 10 bricks
  const [c, g] = mk(256, 256), rnd = R(9); g.fillStyle = mortar; g.fillRect(0, 0, 256, 256);
  for (let r = 0; r < 10; r++) for (let i = -1; i < 4; i++) {
    const x = i * 64 + (r % 2 ? 32 : 0), y = r * 25.6, col = new THREE.Color(base).offsetHSL((rnd() - 0.5) * 0.02, 0, (rnd() - 0.5) * 0.09);
    g.fillStyle = '#' + col.getHexString(); g.fillRect(x + 2, y + 2, 60, 21.6);
    g.fillStyle = 'rgba(255,230,200,.16)'; g.fillRect(x + 2, y + 2, 60, 3); g.fillStyle = 'rgba(30,10,5,.22)'; g.fillRect(x + 2, y + 19, 60, 4);
  }
  speck(g, 256, 256, 500, 0.12, rnd, 3); return rep(tex(c));
}
export function drawMatcap(kind: 'chrome' | 'brass') {
  const [c, g] = mk(256, 256);
  const gr = g.createLinearGradient(0, 0, 0, 256);
  if (kind === 'chrome') { [[0, '#a9d6f5'], [0.30, '#e8f6ff'], [0.46, '#ffffff'], [0.5, '#242c38'], [0.58, '#5c6c7c'], [0.8, '#c9b8a0'], [1, '#f0e2c6']].forEach(([o, col]) => gr.addColorStop(o as number, col as string)); }
  else { [[0, '#fff2b8'], [0.35, '#e9bd4a'], [0.5, '#7a4a10'], [0.7, '#c8932c'], [1, '#f4d27a']].forEach(([o, col]) => gr.addColorStop(o as number, col as string)); }
  g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
  const hl = g.createRadialGradient(92, 84, 2, 92, 84, 52); hl.addColorStop(0, 'rgba(255,255,255,.95)'); hl.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = hl; g.fillRect(0, 0, 256, 256);
  const rim = g.createRadialGradient(128, 128, 90, 128, 128, 128); rim.addColorStop(0, 'rgba(36,23,38,0)'); rim.addColorStop(1, 'rgba(36,23,38,.55)'); g.fillStyle = rim; g.fillRect(0, 0, 256, 256);
  return tex(c);
}
export function drawTin() { // pressed-tin ceiling, 1 tile = 1 m
  const [c, g] = mk(256, 256); g.fillStyle = '#eadbb2'; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { const x = i * 64, y = j * 64;
    g.strokeStyle = 'rgba(255,255,255,.7)'; g.lineWidth = 3; g.strokeRect(x + 5, y + 5, 54, 54); g.strokeStyle = 'rgba(90,60,30,.35)'; g.strokeRect(x + 8, y + 8, 54, 54);
    g.beginPath(); g.arc(x + 32, y + 32, 14, 0, 7); g.strokeStyle = 'rgba(90,60,30,.4)'; g.stroke(); g.beginPath(); g.arc(x + 32, y + 32, 3, 0, 7); g.fillStyle = 'rgba(90,60,30,.4)'; g.fill(); }
  return rep(tex(c));
}
export function drawAsphalt(base = '#5c5e6c') { const [c, g] = mk(256, 256), rnd = R(21); g.fillStyle = base; g.fillRect(0, 0, 256, 256); speck(g, 256, 256, 1800, 0.22, rnd, 2, '255,255,255'); speck(g, 256, 256, 900, 0.3, rnd, 3);
  g.strokeStyle = 'rgba(20,12,24,.4)'; g.lineWidth = 2; for (let k = 0; k < 3; k++) { g.beginPath(); let x = rnd() * 256, y = rnd() * 256; g.moveTo(x, y); for (let s = 0; s < 5; s++) { x += rnd() * 40 - 10; y += rnd() * 40 - 10; g.lineTo(x, y); } g.stroke(); } return rep(tex(c)); }
export function drawSidewalk(base = '#b9b3a8') {   // v18: 2x2 paving slabs, each its own tone + worn edges + faint stains (RC grounds are never one flat colour)
  const [c, g] = mk(256, 256), rnd = R(33); g.fillStyle = base; g.fillRect(0, 0, 256, 256);
  for (let sx = 0; sx < 2; sx++) for (let sy = 0; sy < 2; sy++) { const x = sx * 128, y = sy * 128, t = (rnd() - 0.5) * 0.16;
    g.fillStyle = t > 0 ? `rgba(255,248,236,${t})` : `rgba(60,44,40,${-t})`; g.fillRect(x, y, 128, 128);
    const gr = g.createRadialGradient(x + 64, y + 64, 20, x + 64, y + 64, 92); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(70,50,45,.16)'); g.fillStyle = gr; g.fillRect(x, y, 128, 128);
    for (let k = 0; k < 2; k++) { g.beginPath(); g.ellipse(x + 20 + rnd() * 88, y + 20 + rnd() * 88, 8 + rnd() * 18, 5 + rnd() * 10, rnd() * 3, 0, 7); g.fillStyle = 'rgba(80,60,55,.07)'; g.fill(); } }
  speck(g, 256, 256, 1400, 0.18, rnd, 2, '255,255,255'); speck(g, 256, 256, 900, 0.12, rnd, 2);
  g.strokeStyle = 'rgba(36,23,38,.5)'; g.lineWidth = 4; g.strokeRect(0, 0, 256, 256); g.beginPath(); g.moveTo(128, 0); g.lineTo(128, 256); g.moveTo(0, 128); g.lineTo(256, 128); g.lineWidth = 3; g.stroke(); return rep(tex(c)); }
export function drawBurlap() { const [c, g] = mk(128, 128), rnd = R(4); g.fillStyle = '#d6b98a'; g.fillRect(0, 0, 128, 128);
  for (let i = 0; i < 128; i += 4) { g.fillStyle = 'rgba(90,60,30,.16)'; g.fillRect(i, 0, 1.6, 128); g.fillRect(0, i, 128, 1.6); } speck(g, 128, 128, 300, 0.2, rnd, 2);
  g.fillStyle = 'rgba(90,40,30,.75)'; g.font = `900 30px ${FONT}`; g.textAlign = 'center'; g.fillText('FLOUR', 64, 66); g.font = `900 14px ${FONT}`; g.fillText('50 LBS', 64, 88); return tex(c); }
export function drawCanLabel() { // light label art; multiplied by per-instance tint
  const [c, g] = mk(256, 128), rnd = R(8); g.fillStyle = '#f6f1e4'; g.fillRect(0, 0, 256, 128);
  g.fillStyle = '#c8c2b4'; g.fillRect(0, 0, 256, 14); g.fillRect(0, 114, 256, 14); g.fillStyle = INK; g.fillRect(0, 14, 256, 3); g.fillRect(0, 111, 256, 3);
  g.fillStyle = '#b8b0a0'; g.fillRect(0, 0, 256, 3);
  for (let i = 0; i < 2; i++) { const cx = 32 + i * 128; g.beginPath(); g.ellipse(cx, 64, 40, 34, 0, 0, 7); g.fillStyle = '#ffffff'; g.fill(); g.lineWidth = 4; g.strokeStyle = INK; g.stroke();
    g.fillStyle = '#9a1f12'; g.font = `900 26px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(['PEAS', 'SOUP', 'BEAN', 'PEAR'][Math.floor(rnd() * 4)], cx, 66); }
  g.fillStyle = 'rgba(36,23,38,.55)'; for (let i = 0; i < 6; i++) g.fillRect(70 + (i % 3) * 8 + Math.floor(i / 3) * 128 - 70 * 0, 28, 0, 0);
  return tex(c);
}
export function drawBoxLabel() {
  const [c, g] = mk(128, 192), rnd = R(2); g.fillStyle = '#f6f1e4'; g.fillRect(0, 0, 128, 192); g.fillStyle = '#d9d2c0'; g.fillRect(0, 0, 128, 40); g.fillRect(0, 168, 128, 24);
  g.lineWidth = 8; g.strokeStyle = INK; g.strokeRect(4, 4, 120, 184);
  g.beginPath(); g.arc(64, 98, 34, 0, 7); g.fillStyle = '#ffffff'; g.fill(); g.lineWidth = 5; g.stroke(); g.fillStyle = '#b2391f'; g.font = `900 38px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('★', 64, 100);
  g.fillStyle = INK; g.font = `900 22px ${FONT}`; g.fillText(['OATS', 'SOAP', 'RICE', 'TEA'][Math.floor(rnd() * 4)], 64, 22); g.fillRect(24, 148, 80, 6); g.fillRect(36, 160, 56, 5);
  return tex(c);
}
export function drawCrate() { const t = drawWood('#c79a5c', {planks: 3, seed: 14}); return t; }
export function drawPrices() { // atlas of 4 shelf price cards
  const [c, g] = mk(512, 96); const L = ['5¢', '10¢', '2/25¢', '19¢'];
  L.forEach((t, i) => { const x = i * 128; g.fillStyle = '#fbf3e0'; g.fillRect(x + 3, 3, 122, 90); g.lineWidth = 6; g.strokeStyle = INK; g.strokeRect(x + 3, 3, 122, 90); g.fillStyle = '#b2391f'; g.fillRect(x + 8, 8, 112, 14);
    g.fillStyle = INK; g.font = `900 40px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(t, x + 64, 60); }); return tex(c);
}
export function drawPlaque(lines: [string, number, string?][], o: {w?: number; h?: number; bg?: string; border?: string; inner?: string; pad?: number; rivets?: boolean} = {}) {
  const w = o.w ?? 1024, h = o.h ?? 512, [c, g] = mk(w, h); g.fillStyle = o.bg ?? '#f2e3c0'; g.fillRect(0, 0, w, h);
  const bw = Math.min(w, h) * 0.05; g.lineWidth = bw; g.strokeStyle = o.border ?? INK; g.strokeRect(bw / 2, bw / 2, w - bw, h - bw);
  if (o.inner) { g.lineWidth = bw * 0.35; g.strokeStyle = o.inner; g.strokeRect(bw * 1.5, bw * 1.5, w - bw * 3, h - bw * 3); }
  if (o.rivets) { g.fillStyle = o.border ?? INK; for (const [x, y] of [[bw * 2.2, bw * 2.2], [w - bw * 2.2, bw * 2.2], [bw * 2.2, h - bw * 2.2], [w - bw * 2.2, h - bw * 2.2]]) { g.beginPath(); g.arc(x, y, bw * 0.4, 0, 7); g.fill(); } }
  const tot = lines.reduce((a, l) => a + l[1], 0); let y = h * 0.08; const H = h * 0.84; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const [t, wt, col] of lines) { const lh = (H * wt) / tot; let fs = lh * 0.86; g.font = `900 ${fs}px ${FONT}`; while (g.measureText(t).width > w * 0.82 && fs > 6) { fs *= 0.95; g.font = `900 ${fs}px ${FONT}`; } g.fillStyle = col ?? INK; g.fillText(t, w / 2, y + lh / 2 + 2); y += lh; }
  return tex(c);
}
export function drawChalk() { const [c, g] = mk(512, 384), rnd = R(6); g.fillStyle = '#2d4036'; g.fillRect(0, 0, 512, 384); speck(g, 512, 384, 900, 0.1, rnd, 5, '255,255,255');
  g.lineWidth = 18; g.strokeStyle = '#8a5a30'; g.strokeRect(9, 9, 494, 366); g.fillStyle = '#f4f1e6'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = `900 52px ${FONT}`; g.fillText("TODAY'S SPECIALS", 256, 62); g.font = `900 40px ${FONT}`; g.textAlign = 'left';
  [['EGGS', '18¢ DOZ'], ['MILK', '10¢ QT'], ['BREAD', '8¢ LOAF'], ['COFFEE', '25¢ LB']].forEach(([a, b], i) => { g.fillText(a, 50, 140 + i * 62); g.textAlign = 'right'; g.fillText(b, 462, 140 + i * 62); g.textAlign = 'left'; });
  g.strokeStyle = 'rgba(244,241,230,.5)'; g.lineWidth = 3; g.setLineDash([4, 8]); for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(200, 150 + i * 62); g.lineTo(300, 150 + i * 62); g.stroke(); } return tex(c); }
export function drawDay() { // daylight seen through a window: sky, sun glow, hazy street buildings
  const [c, g] = mk(256, 256), rnd = R(15), sk = g.createLinearGradient(0, 0, 0, 256); sk.addColorStop(0, '#8cc4ee'); sk.addColorStop(0.6, '#d8ecf4'); sk.addColorStop(1, '#fff4d4'); g.fillStyle = sk; g.fillRect(0, 0, 256, 256);
  const sun = g.createRadialGradient(190, 60, 4, 190, 60, 90); sun.addColorStop(0, 'rgba(255,250,220,1)'); sun.addColorStop(1, 'rgba(255,250,220,0)'); g.fillStyle = sun; g.fillRect(0, 0, 256, 256);
  g.fillStyle = 'rgba(255,255,255,.75)'; for (let i = 0; i < 4; i++) { const x = rnd() * 256, y = 40 + rnd() * 70; for (let k = 0; k < 4; k++) { g.beginPath(); g.ellipse(x + k * 14, y + (k % 2) * 4, 22, 11, 0, 0, 7); g.fill(); } }
  let x = 0; while (x < 256) { const w = 28 + rnd() * 36, h = 60 + rnd() * 70; g.fillStyle = `rgba(${150 + rnd() * 40},${120 + rnd() * 30},${105 + rnd() * 30},.9)`; g.fillRect(x, 256 - h - 18, w, h + 18);
    g.fillStyle = 'rgba(255,240,200,.5)'; for (let wy = 256 - h - 6; wy < 232; wy += 16) for (let wx = x + 5; wx < x + w - 8; wx += 12) g.fillRect(wx, wy, 6, 8); x += w; }
  g.fillStyle = '#9a9488'; g.fillRect(0, 238, 256, 18); return tex(c);
}
export function drawDisplay() { // painted shop-window display seen from the street: gold arch lettering, can pyramids, produce
  const [c, g] = mk(256, 208); g.lineJoin = 'round'; g.fillStyle = '#6b4a30'; g.fillRect(0, 0, 256, 208);
  const wl = g.createLinearGradient(0, 0, 0, 208); wl.addColorStop(0, '#a07040'); wl.addColorStop(1, '#4a2e1c'); g.fillStyle = wl; g.fillRect(0, 0, 256, 208);
  g.fillStyle = '#d8a860'; g.fillRect(0, 140, 256, 8); g.fillStyle = '#3a2416'; g.fillRect(0, 148, 256, 60);
  const cans = ['#d0532f', '#f2b234', '#3f8a86', '#b2391f', '#5b7fb5'];
  for (let r = 0; r < 4; r++) for (let i = 0; i < 4 - r; i++) { const x = 30 + r * 12 + i * 24, y = 138 - r * 22; g.beginPath(); g.rect(x, y - 22, 22, 22); g.fillStyle = cans[(i + r) % 5]; g.fill(); g.lineWidth = 3; g.strokeStyle = INK; g.stroke(); g.fillStyle = 'rgba(255,255,255,.7)'; g.fillRect(x + 3, y - 14, 16, 7); }
  for (let i = 0; i < 9; i++) { g.beginPath(); g.arc(150 + (i % 5) * 18 + (i > 4 ? 9 : 0), 126 - Math.floor(i / 5) * 16, 10, 0, 7); g.fillStyle = i % 3 ? '#e8483a' : '#f2a02a'; g.fill(); g.lineWidth = 3; g.strokeStyle = INK; g.stroke(); }
  g.fillStyle = '#f2e3c0'; g.fillRect(172, 150, 70, 30); g.lineWidth = 3; g.strokeStyle = INK; g.strokeRect(172, 150, 70, 30); g.fillStyle = '#b2391f'; g.font = `900 18px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('SALE 5¢', 207, 166);
  g.fillStyle = '#f2d27a'; g.font = `900 22px ${FONT}`; g.fillText('FRESH FRUITS', 128, 24); g.font = `900 16px ${FONT}`; g.fillText('& VEGETABLES', 128, 46); g.strokeStyle = '#f2d27a'; g.lineWidth = 3; g.beginPath(); g.moveTo(20, 60); g.lineTo(236, 60); g.stroke();
  const rf = g.createLinearGradient(0, 0, 256, 208); rf.addColorStop(0.3, 'rgba(255,255,255,0)'); rf.addColorStop(0.45, 'rgba(255,255,255,.22)'); rf.addColorStop(0.55, 'rgba(255,255,255,0)'); g.fillStyle = rf; g.fillRect(0, 0, 256, 208); return tex(c);
}
export function drawSkyBack() { const [c, g] = mk(512, 256), rnd = R(19), sk = g.createLinearGradient(0, 0, 0, 256); sk.addColorStop(0, '#76a8dc'); sk.addColorStop(0.55, '#f3d29a'); sk.addColorStop(1, '#f6b878'); g.fillStyle = sk; g.fillRect(0, 0, 512, 256);
  g.fillStyle = 'rgba(255,245,225,.8)'; for (let i = 0; i < 8; i++) { const x = rnd() * 512, y = 40 + rnd() * 100; for (let k = 0; k < 5; k++) { g.beginPath(); g.ellipse(x + k * 18, y + (k % 2) * 5, 34, 10, 0, 0, 7); g.fill(); } }
  let x = 0; while (x < 512) { const w = 24 + rnd() * 40, h = 20 + rnd() * 55; g.fillStyle = 'rgba(170,110,90,.55)'; g.fillRect(x, 256 - h, w, h); x += w + 2; } return tex(c); }
export function drawPegboard() { const [c, g] = mk(512, 256), rnd = R(12); g.fillStyle = '#b08850'; g.fillRect(0, 0, 512, 256);
  g.fillStyle = 'rgba(40,20,8,.55)'; for (let x = 8; x < 512; x += 16) for (let y = 8; y < 256; y += 16) { g.beginPath(); g.arc(x, y, 2.2, 0, 7); g.fill(); }
  g.lineJoin = g.lineCap = 'round'; const tool = (f: () => void) => { f(); };
  tool(() => { g.save(); g.translate(60, 40); g.rotate(-0.2); rr(g, -4, 0, 10, 80, 3); fillInk(g, '#d8b070', 4); rr(g, -22, -14, 46, 20, 4); fillInk(g, '#9aa2ad', 4); g.restore(); });
  tool(() => { g.beginPath(); g.moveTo(130, 30); g.lineTo(250, 40); g.lineTo(250, 66); g.lineTo(130, 52); g.closePath(); fillInk(g, '#c9d1da', 4); rr(g, 104, 34, 30, 24, 8); fillInk(g, '#a8683a', 4); });
  tool(() => { for (const d of [0, 1]) { g.save(); g.translate(300 + d * 30, 30); g.rotate(d ? 0.1 : -0.1); rr(g, -7, 0, 14, 90, 6); fillInk(g, d ? '#d0532f' : '#2f6f73', 4); g.restore(); } });
  tool(() => { g.beginPath(); g.arc(400, 80, 34, 0, 7); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); g.lineWidth = 3.5; g.strokeStyle = '#c9d1da'; g.stroke(); g.beginPath(); g.arc(400, 80, 34, 0, 7); g.lineWidth = 0; });
  tool(() => { g.save(); g.translate(470, 30); g.rotate(0.15); rr(g, -6, 0, 12, 100, 4); fillInk(g, '#9aa2ad', 4); g.beginPath(); g.arc(0, 4, 14, 0, 7); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); g.restore(); });
  tool(() => { g.fillStyle = 'rgba(36,23,38,.18)'; for (const [x, y, w, h] of [[40, 22, 60, 110], [128, 24, 130, 40], [282, 24, 60, 110], [364, 40, 76, 80], [446, 24, 44, 130]]) rr(g, x + 5, y + 6, w, h, 8), g.fill(); });
  speck(g, 512, 256, 300, 0.1, rnd, 3); return tex(c); }
export function drawRegister() { const [c, g] = mk(256, 192); g.fillStyle = '#d9a84a'; g.fillRect(0, 0, 256, 192);
  for (let r = 0; r < 4; r++) for (let i = 0; i < 8; i++) { g.beginPath(); g.arc(24 + i * 29, 38 + r * 38, 11, 0, 7); g.fillStyle = (i + r) % 5 === 0 ? '#b2391f' : '#f6f1e4'; g.fill(); g.lineWidth = 4; g.strokeStyle = INK; g.stroke(); g.fillStyle = INK; g.font = `900 12px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String((i + r * 3) % 10), 24 + i * 29, 39 + r * 38); }
  g.lineWidth = 8; g.strokeStyle = INK; g.strokeRect(4, 4, 248, 184); return tex(c); }
export function drawTag() { const [c, g] = mk(256, 96); g.fillStyle = '#1c1a22'; g.fillRect(0, 0, 256, 96); g.fillStyle = '#f6f1e4'; for (let i = 0; i < 3; i++) { g.fillRect(14 + i * 80, 14, 66, 68); g.fillStyle = INK; g.font = `900 52px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(['1', '9', '8'][i], 47 + i * 80, 52); g.fillStyle = '#f6f1e4'; }
  g.lineWidth = 8; g.strokeStyle = '#8a5a14'; g.strokeRect(4, 4, 248, 88); return tex(c); }
export function drawDial() { const [c, g] = mk(128, 128); g.beginPath(); g.arc(64, 64, 60, 0, 7); g.fillStyle = '#fbf3e0'; g.fill(); g.lineWidth = 7; g.strokeStyle = INK; g.stroke();
  g.lineWidth = 3; for (let i = 0; i < 24; i++) { const a = (i / 24) * 6.283; g.beginPath(); g.moveTo(64 + Math.cos(a) * 46, 64 + Math.sin(a) * 46); g.lineTo(64 + Math.cos(a) * 54, 64 + Math.sin(a) * 54); g.stroke(); }
  g.fillStyle = '#b2391f'; g.beginPath(); g.moveTo(64, 64); g.lineTo(100, 40); g.lineTo(66, 58); g.closePath(); g.fill(); g.fillStyle = INK; g.beginPath(); g.arc(64, 64, 5, 0, 7); g.fill(); return tex(c); }
export function drawClock() { const [c, g] = mk(128, 128); g.beginPath(); g.arc(64, 64, 62, 0, 7); g.fillStyle = '#fbf3e0'; g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke();
  g.lineCap = 'round'; for (let i = 0; i < 12; i++) { const a = (i / 12) * 6.283; g.lineWidth = i % 3 ? 3 : 6; g.beginPath(); g.moveTo(64 + Math.cos(a) * 46, 64 + Math.sin(a) * 46); g.lineTo(64 + Math.cos(a) * 55, 64 + Math.sin(a) * 55); g.stroke(); }
  g.lineWidth = 6; g.beginPath(); g.moveTo(64, 64); g.lineTo(64, 24); g.stroke(); g.lineWidth = 5; g.beginPath(); g.moveTo(64, 64); g.lineTo(88, 74); g.stroke(); return tex(c); }
export function drawBarrelEnd() { const [c, g] = mk(128, 128); g.fillStyle = '#b8864e'; g.fillRect(0, 0, 128, 128); g.strokeStyle = 'rgba(40,18,6,.4)'; g.lineWidth = 2; for (let i = 0; i < 8; i++) { g.beginPath(); g.moveTo(i * 18, 0); g.lineTo(i * 18, 128); g.stroke(); } return tex(c); }
export function drawCar() { const [c, g] = mk(8, 8); g.fillStyle = '#fff'; g.fillRect(0, 0, 8, 8); return tex(c); }
export function drawInterior() { // dim warm store interior seen through the shop door glass
  const [c, g] = mk(256, 256), rnd = R(40), gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, '#5a3a24'); gr.addColorStop(1, '#8a5a30'); g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
  for (let l = 0; l < 4; l++) { g.fillStyle = '#3a2416'; g.fillRect(0, 60 + l * 50, 256, 5); for (let i = 0; i < 14; i++) { g.fillStyle = ['#d0532f', '#f2b234', '#3f8a86', '#e9dcc0', '#5b7fb5'][Math.floor(rnd() * 5)]; g.fillRect(i * 19 + 2, 60 + l * 50 - 24, 15, 24); } }
  for (const x of [60, 196]) { const lg = g.createRadialGradient(x, 30, 2, x, 30, 70); lg.addColorStop(0, 'rgba(255,230,160,.95)'); lg.addColorStop(1, 'rgba(255,200,120,0)'); g.fillStyle = lg; g.fillRect(0, 0, 256, 140); }
  g.fillStyle = '#3b8884'; g.fillRect(0, 232, 256, 24); const rf = g.createLinearGradient(0, 0, 256, 256); rf.addColorStop(0.35, 'rgba(255,255,255,0)'); rf.addColorStop(0.5, 'rgba(255,255,255,.2)'); rf.addColorStop(0.6, 'rgba(255,255,255,0)'); g.fillStyle = rf; g.fillRect(0, 0, 256, 256); return tex(c);
}
```

## K27 — ricks-clips-studio/code/src/engine/look/ink.ts

```text
// OWNER: post. Post-chain building blocks (adapted from templates/bridge § K27 / lensblur.ts / grade.ts):
//  InkPass   - world ink lines (depth-jump near-side + convex crease from a world-only normal/depth render). It is a
//              Pass, so R3F's <EffectComposer> keeps it as its own pass BEFORE the lens blur (the lines blur with
//              what they belong to instead of being erased by a merged DOF).
//  LensBlur  - thin-lens gather DOF (pre + main convolution passes), CoC in px at 1080x1920 scaled by height/1920.
//  GradeEffect - display-referred tone curve / zone saturation / split tint / vignette (after tone mapping).
import * as THREE from "three";
import { Pass, Effect, EffectAttribute, BlendFunction } from "postprocessing";
import { Uniform, Vector2, Vector3 } from "three";

/** Layer for things that must never be outlined (camera-facing sprites, sky, clouds, smoke). */
export const NOINK = 3;

export type InkOptions = {
  color?: THREE.ColorRepresentation; // sRGB hex of the ink
  strength?: number; // max opacity
  widthNear?: number; // silhouette / depth-jump line width in px at distNear (1080x1920 output)
  widthFar?: number; // ... at distFar
  distNear?: number; // m
  distFar?: number; // m
  creaseScale?: number; // crease line width / silhouette line width
  depthLo?: number; // relative depth jump (1 - z_near / z_far) where lines start
  depthHi?: number; // ... where they are full strength
  angleLo?: number; // crease angle (deg) where lines start
  angleHi?: number; // ... where they are full strength
  concaveGain?: number; // strength of concave folds (object meets ground, inner corners)
  farOpacity?: number; // opacity multiplier reached at distFar
  fadeNear?: number; // m: start of the far fade-out
  fadeFar?: number; // m: lines gone
};

const DEF: Required<InkOptions> = {
  // tuned for a small stage room (camera 1.5-10 m): 3.8 px near -> 2.9 px far (round 2: steadier ~3 px) at 1080x1920
  color: "#060508", strength: 1.0,
  widthNear: 3.8, widthFar: 2.9, distNear: 1.5, distFar: 14, creaseScale: 0.9,
  depthLo: 0.012, depthHi: 0.035, angleLo: 35, angleHi: 50,
  concaveGain: 0.0, // no lines on concave joins (floor/wall, baseboards); convex creases only
  farOpacity: 0.85, fadeNear: 18, fadeFar: 30,
};

const FS_VERT = /* glsl */ `
varying vec2 vUv;
void main() { vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }`;

// world-only normal pass (scene.overrideMaterial); works for Mesh and InstancedMesh. Cut-out materials
// (map + alphaTest, e.g. the sign board, the church clock) keep their shape: see onBeforeRender in the constructor.
const NORMAL_VERT = /* glsl */ `
#include <common>
uniform mat3 cutUv;
varying vec3 vN;
varying vec3 vV;
varying vec2 vCut;
void main() {
  #include <beginnormal_vertex>
  #include <defaultnormal_vertex>
  vN = transformedNormal;
  vCut = (cutUv * vec3(uv, 1.0)).xy;
  #include <begin_vertex>
  #include <project_vertex>
  vV = mvPosition.xyz;
}`;
const NORMAL_FRAG = /* glsl */ `
uniform sampler2D tCut;
uniform float cut;
varying vec3 vN;
varying vec3 vV;
varying vec2 vCut;
void main() {
  if (cut > 0.0 && texture2D(tCut, vCut).a < cut) discard;
  vec3 n;
  if (dot(vN, vN) < 1e-8) n = normalize(cross(dFdx(vV), dFdy(vV)));   // geometry without normals
  else n = normalize(vN) * (gl_FrontFacing ? 1.0 : -1.0);            // back faces of double-sided planes
  gl_FragColor = vec4(n, 1.0);
}`;

const MASK_FRAG = /* glsl */ `
#include <packing>
uniform sampler2D tNormal;
uniform sampler2D tDepth;
uniform sampler2D tMainDepth;
uniform vec2 texel;
uniform float cNear;
uniform float cFar;
uniform float p00;
uniform float p11;
uniform float wNear;
uniform float wFar;
uniform float dNear;
uniform float dFar;
uniform float creaseScale;
uniform float depthLo;
uniform float depthHi;
uniform float cosLo;
uniform float cosHi;
uniform float concaveGain;
uniform float farOpacity;
uniform float fadeNear;
uniform float fadeFar;
uniform float strength;
uniform float useMain;
uniform float pxScale;   // output px per 1080x1920 px
uniform vec2 fogRange;   // scene fog near / far (m); far <= near = no fog tint
uniform float fogStart;  // ink stays pure black up to here (m), then tints toward the fog colour
varying vec2 vUv;

// pixel steps along x, y and both diagonals, and their length in px
const vec2 STEP[4] = vec2[4](vec2(1.0, 0.0), vec2(0.0, 1.0), vec2(1.0, 1.0), vec2(1.0, -1.0));
const float SLEN[4] = float[4](1.0, 1.0, 1.41421, 1.41421);
#define RMAX 7   // covers 5.0 px x pxScale 1.2 (+0.5 AA ramp)

// textureLod: explicit LOD inside loops (nearest-filtered targets, no derivatives needed)
float dist(sampler2D t, vec2 uv) { return -perspectiveDepthToViewZ(textureLod(t, uv, 0.0).x, cNear, cFar); }
vec3 viewPos(vec2 uv, float d) { vec2 n = uv * 2.0 - 1.0; return vec3(n.x * d / p00, n.y * d / p11, -d); }

// crease strength between this pixel (n0, P0) and a neighbour
float crease(vec3 n0, vec3 P0, float zc, vec2 uq, float zq) {
  vec4 nq = textureLod(tNormal, uq, 0.0);
  if (nq.a < 0.5 || abs(zq - zc) > zc * depthLo) return 0.0;       // sky / depth jump: not a crease
  float k = 1.0 - smoothstep(cosHi, cosLo, dot(n0, nq.xyz));
  if (dot(viewPos(uq, zq) - P0, n0) > 0.0) k *= concaveGain;        // neighbour in front of our tangent plane: concave
  return k;
}

void main() {
  vec4 nc = textureLod(tNormal, vUv, 0.0);
  if (nc.a < 0.5) { gl_FragColor = vec4(0.0); return; }          // sky / empty: ink lives on the near object only
  float zc = dist(tDepth, vUv);

  // characters, cards etc. (not in the world buffer) in front of this pixel: no world ink over them
  if (useMain > 0.5) {
    float zm = dist(tMainDepth, vUv);
    zm = min(zm, dist(tMainDepth, vUv + vec2(texel.x, 0.0)));
    zm = min(zm, dist(tMainDepth, vUv - vec2(texel.x, 0.0)));
    zm = min(zm, dist(tMainDepth, vUv + vec2(0.0, texel.y)));
    zm = min(zm, dist(tMainDepth, vUv - vec2(0.0, texel.y)));
    if (zm < zc * 0.985 - 0.03) { gl_FragColor = vec4(0.0); return; }
  }

  float t = clamp(log(zc / dNear) / log(dFar / dNear), 0.0, 1.0);
  float w = mix(wNear, wFar, t) * pxScale;           // silhouette line width (output px) at this distance, near side only
  float hc = 0.5 * w * creaseScale;                  // crease line half width (px), drawn on both faces
  float Wc = 1.0 / zc;
  vec3 n0 = nc.xyz;
  vec3 P0 = viewPos(vUv, zc);
  float eD = 0.0, eN = 0.0;
  for (int a = 0; a < 4; a++) {
    for (int r = 1; r <= RMAX; r++) {
      vec2 o = STEP[a] * texel * float(r);
      float d = (float(r) - 0.5) * SLEN[a];          // distance of this pixel's centre to an edge first seen at r
      float cw = clamp(w + 0.5 - d, 0.0, 1.0);       // continuous coverage -> no width popping, built-in AA
      float ch = clamp(hc + 0.5 - d, 0.0, 1.0);
      if (cw <= 0.0 && ch <= 0.0) break;
      float z1 = dist(tDepth, vUv - o), z2 = dist(tDepth, vUv + o);
      // depth jump: this pixel is in front of its neighbours (2nd difference of 1/z < 0; exactly 0 on planes)
      float s = (1.0 / z1 + 1.0 / z2 - 2.0 * Wc) / Wc;
      eD = max(eD, smoothstep(depthLo, depthHi, -s) * cw);
      // crease: normal turns towards a neighbour at the same depth
      if (ch > 0.0) eN = max(eN, max(crease(n0, P0, zc, vUv - o, z1), crease(n0, P0, zc, vUv + o, z2)) * ch);
    }
  }

  float ink = max(eD, eN) * strength * mix(1.0, farOpacity, t) * (1.0 - smoothstep(fadeNear, fadeFar, zc));
  float f0 = max(fogRange.x, fogStart);
  float fogK = fogRange.y > f0 ? clamp((zc - f0) / (fogRange.y - f0), 0.0, 1.0) : 0.0;
  gl_FragColor = vec4(ink, fogK, 0.0, 1.0);
}`;

const COMP_FRAG = /* glsl */ `
uniform sampler2D inputBuffer;
uniform sampler2D tMask;
uniform sampler2D tNormal;
uniform vec2 texel;
uniform vec3 inkColor;
uniform vec3 fogColor;
uniform float fogInk;   // how far fully fogged ink moves toward the fog colour (0.3)
uniform int debug;
varying vec2 vUv;
float m(float x, float y) { return texture2D(tMask, vUv + vec2(x, y) * texel).r; }
void main() {
  float a = (4.0 * m(0.0, 0.0)
    + 2.0 * (m(1.0, 0.0) + m(-1.0, 0.0) + m(0.0, 1.0) + m(0.0, -1.0))
    + m(1.0, 1.0) + m(-1.0, 1.0) + m(1.0, -1.0) + m(-1.0, -1.0)) / 16.0;   // 1-2-1 tent = anti-aliasing
  vec4 c = texture2D(inputBuffer, vUv);
  if (debug == 1) { gl_FragColor = vec4(vec3(1.0 - a), 1.0); return; }               // mask only
  if (debug == 2) { gl_FragColor = vec4(texture2D(tNormal, vUv).xyz * 0.5 + 0.5, 1.0); return; } // world normals
  // blend in display (gamma) space like Canvas2D does for the character drawings: coverage -> darkness is linear
  // on screen, so the measured line widths equal the coverage widths (a linear-light blend reads ~30 % thinner)
  float fk = texture2D(tMask, vUv).g;                       // fog amount of the line (max over the AA footprint)
  fk = max(fk, max(texture2D(tMask, vUv + vec2(texel.x, 0.0)).g, texture2D(tMask, vUv - vec2(texel.x, 0.0)).g));
  fk = max(fk, max(texture2D(tMask, vUv + vec2(0.0, texel.y)).g, texture2D(tMask, vUv - vec2(0.0, texel.y)).g));
  vec3 inkC = mix(inkColor, fogColor, fk * fogInk);
  vec3 g = pow(max(c.rgb, 0.0), vec3(1.0 / 2.2));
  gl_FragColor = vec4(pow(mix(g, pow(inkC, vec3(1.0 / 2.2)), a), vec3(2.2)), c.a);
}`;

const COPY_FRAG = /* glsl */ `
uniform sampler2D tSrc;
varying vec2 vUv;
void main() {
  gl_FragColor = texture2D(tSrc, vUv);
  #include <colorspace_fragment>
}`;

export class InkPass extends Pass {
  /** 0 = normal, 1 = show the ink mask, 2 = show the world normal buffer */
  debug = 0;
  private world: THREE.Scene;
  private cam: THREE.PerspectiveCamera;
  private rt: THREE.WebGLRenderTarget;
  private maskRT: THREE.WebGLRenderTarget;
  private tmpRT: THREE.WebGLRenderTarget;
  private normalMat: THREE.ShaderMaterial;
  private maskMat: THREE.ShaderMaterial;
  private compMat: THREE.ShaderMaterial;
  private copyMat: THREE.ShaderMaterial;
  private fsScene = new THREE.Scene();
  private fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  private quad: THREE.Mesh;
  private clearCol = new THREE.Color();

  constructor(scene: THREE.Scene, camera: THREE.PerspectiveCamera, options: InkOptions = {}) {
    super("InkPass");
    const o = { ...DEF, ...options };
    this.world = scene;
    this.cam = camera;
    this.cam.layers.enable(NOINK); // the main render still shows the NOINK layer (and its shadows)
    this.needsSwap = false; // writes back into the input buffer (keeps the composer's depth texture intact)
    this.needsDepthTexture = true;

    this.rt = new THREE.WebGLRenderTarget(1, 1, {
      type: THREE.HalfFloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter,
      generateMipmaps: false, depthBuffer: true, samples: 0,
      depthTexture: new THREE.DepthTexture(1, 1, THREE.UnsignedIntType),
    });
    this.maskRT = new THREE.WebGLRenderTarget(1, 1, {
      type: THREE.UnsignedByteType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter,
      generateMipmaps: false, depthBuffer: false,
    });
    this.tmpRT = new THREE.WebGLRenderTarget(1, 1, {
      type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter,
      generateMipmaps: false, depthBuffer: false,
    });

    this.normalMat = new THREE.ShaderMaterial({
      vertexShader: NORMAL_VERT, fragmentShader: NORMAL_FRAG, side: THREE.DoubleSide,
      uniforms: { tCut: { value: null }, cut: { value: 0 }, cutUv: { value: new THREE.Matrix3() } },
    });
    // per object: copy the original material's cut-out (map + alphaTest) so alpha-tested world planes keep their shape
    this.normalMat.onBeforeRender = (_r, _s, _c, _g, object, group) => {
      const mat = (object as THREE.Mesh).material as THREE.Material | THREE.Material[];
      const gi = (group as unknown as { materialIndex?: number } | null)?.materialIndex ?? 0; // geometry group at runtime
      const src = (Array.isArray(mat) ? mat[gi] : mat) as THREE.MeshLambertMaterial;
      const u = this.normalMat.uniforms;
      const map = src && src.alphaTest > 0 ? src.map : null;
      u.tCut.value = map; u.cut.value = map ? src.alphaTest : 0;
      if (map) { map.updateMatrix(); (u.cutUv.value as THREE.Matrix3).copy(map.matrix); }
      this.normalMat.uniformsNeedUpdate = true;
    };
    const fs = (fragmentShader: string, uniforms: Record<string, THREE.IUniform>) =>
      new THREE.ShaderMaterial({ vertexShader: FS_VERT, fragmentShader, uniforms, depthTest: false, depthWrite: false });
    const texel = new THREE.Vector2(1, 1);
    this.maskMat = fs(MASK_FRAG, {
      tNormal: { value: this.rt.texture }, tDepth: { value: this.rt.depthTexture }, tMainDepth: { value: null },
      texel: { value: texel }, cNear: { value: 0.2 }, cFar: { value: 1500 }, p00: { value: 1 }, p11: { value: 1 },
      wNear: { value: o.widthNear }, wFar: { value: o.widthFar }, dNear: { value: o.distNear }, dFar: { value: o.distFar },
      creaseScale: { value: o.creaseScale }, depthLo: { value: o.depthLo }, depthHi: { value: o.depthHi },
      cosLo: { value: Math.cos((o.angleLo * Math.PI) / 180) }, cosHi: { value: Math.cos((o.angleHi * Math.PI) / 180) },
      concaveGain: { value: o.concaveGain }, farOpacity: { value: o.farOpacity },
      fadeNear: { value: o.fadeNear }, fadeFar: { value: o.fadeFar }, strength: { value: o.strength }, useMain: { value: 0 }, pxScale: { value: 1 }, fogRange: { value: new THREE.Vector2(0, 0) }, fogStart: { value: 6 },
    });
    this.compMat = fs(COMP_FRAG, {
      inputBuffer: { value: null }, tMask: { value: this.maskRT.texture }, tNormal: { value: this.rt.texture },
      texel: { value: texel }, inkColor: { value: new THREE.Color(o.color) }, debug: { value: 0 },
      fogColor: { value: new THREE.Color() }, fogInk: { value: 0.3 },
    });
    this.copyMat = fs(COPY_FRAG, { tSrc: { value: this.tmpRT.texture } });
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.maskMat);
    this.quad.frustumCulled = false;
    this.fsScene.add(this.quad);
  }

  /** live tuning, e.g. ink.set({ widthNear: 4.2, concaveGain: 0.5 }) */
  set(options: InkOptions) {
    const u = this.maskMat.uniforms;
    const map: [keyof InkOptions, string][] = [["widthNear", "wNear"], ["widthFar", "wFar"], ["distNear", "dNear"], ["distFar", "dFar"],
      ["creaseScale", "creaseScale"], ["depthLo", "depthLo"], ["depthHi", "depthHi"], ["concaveGain", "concaveGain"],
      ["farOpacity", "farOpacity"], ["fadeNear", "fadeNear"], ["fadeFar", "fadeFar"], ["strength", "strength"]];
    for (const [k, n] of map) if (options[k] !== undefined) u[n].value = options[k];
    if (options.angleLo !== undefined) u.cosLo.value = Math.cos((options.angleLo * Math.PI) / 180);
    if (options.angleHi !== undefined) u.cosHi.value = Math.cos((options.angleHi * Math.PI) / 180);
    if (options.color !== undefined) (this.compMat.uniforms.inkColor.value as THREE.Color).set(options.color);
  }

  override setDepthTexture(depthTexture: THREE.Texture) {
    this.maskMat.uniforms.tMainDepth.value = depthTexture ?? null;
    this.maskMat.uniforms.useMain.value = depthTexture ? 1 : 0;
  }

  override setSize(width: number, height: number) {
    this.rt.setSize(width, height);
    this.maskRT.setSize(width, height);
    this.tmpRT.setSize(width, height);
    (this.maskMat.uniforms.texel.value as THREE.Vector2).set(1 / width, 1 / height);
    this.maskMat.uniforms.pxScale.value = height / 1920; // widths are specified at 1080x1920
  }

  override render(renderer: THREE.WebGLRenderer, inputBuffer: THREE.WebGLRenderTarget) {
    const scene = this.world, cam = this.cam;
    const autoClear = renderer.autoClear, shadowAuto = renderer.shadowMap.autoUpdate;
    const mask = cam.layers.mask, override = scene.overrideMaterial, background = scene.background;
    renderer.getClearColor(this.clearCol);
    const clearAlpha = renderer.getClearAlpha();
    renderer.autoClear = false;

    noInkFallback(scene); // classify every render: children mount after Post's React render
    // 1) world-only normals + depth (no characters / sprites / sky; shadow maps are not re-rendered)
    cam.layers.disable(NOINK);
    scene.overrideMaterial = this.normalMat;
    scene.background = null;
    renderer.shadowMap.autoUpdate = false;
    renderer.setClearColor(0x000000, 0);
    renderer.setRenderTarget(this.rt);
    renderer.clear(true, true, false);
    renderer.render(scene, cam);
    cam.layers.mask = mask;
    scene.overrideMaterial = override;
    scene.background = background;
    renderer.shadowMap.autoUpdate = shadowAuto;
    renderer.setClearColor(this.clearCol, clearAlpha);

    // 2) edge mask
    const u = this.maskMat.uniforms, e = cam.projectionMatrix.elements;
    u.cNear.value = cam.near; u.cFar.value = cam.far; u.p00.value = e[0]; u.p11.value = e[5];
    const fog = scene.fog as THREE.Fog | null;
    if (fog && (fog as THREE.Fog).isFog) { (u.fogRange.value as THREE.Vector2).set(fog.near, fog.far); (this.compMat.uniforms.fogColor.value as THREE.Color).copy(fog.color); }
    else (u.fogRange.value as THREE.Vector2).set(0, 0);
    this.quad.material = this.maskMat;
    renderer.setRenderTarget(this.maskRT);
    renderer.render(this.fsScene, this.fsCam);

    // 3) composite into a temp target, 4) copy back into the input buffer (colour only; depth untouched)
    this.compMat.uniforms.inputBuffer.value = inputBuffer.texture;
    this.compMat.uniforms.debug.value = this.debug;
    this.quad.material = this.compMat;
    renderer.setRenderTarget(this.tmpRT);
    renderer.render(this.fsScene, this.fsCam);
    this.quad.material = this.copyMat;
    renderer.setRenderTarget(this.renderToScreen ? null : inputBuffer);
    renderer.render(this.fsScene, this.fsCam);

    renderer.autoClear = autoClear;
  }

  override dispose() {
    this.rt.depthTexture?.dispose();
    this.rt.dispose(); this.maskRT.dispose(); this.tmpRT.dispose();
    this.normalMat.dispose(); this.maskMat.dispose(); this.compMat.dispose(); this.copyMat.dispose();
    this.quad.geometry.dispose();
  }
}

/** NOINK classification (build.tsx is not ours, so this runs every frame from Post): sprites/lines/points, anything
 *  that does not write depth (beam cone, additive glow) and every canvas-textured cut-out card (map + alphaTest: phones,
 *  jacket) goes on NOINK; a card's sibling meshes (the phone body box) follow it, so drawn outlines never get doubled. */
export function noInkFallback(root: THREE.Object3D) {
  const cards: THREE.Object3D[] = [];
  root.traverse((o) => {
    const m = o as THREE.Mesh;
    if (!(m.isMesh || (o as THREE.Sprite).isSprite || (o as THREE.Points).isPoints || (o as THREE.Line).isLine)) return;
    if (o.layers.mask === 1 << NOINK) return;
    const mats = (Array.isArray(m.material) ? m.material : [m.material]) as THREE.Material[];
    const sprite = (o as THREE.Sprite).isSprite || (o as THREE.Points).isPoints || (o as THREE.Line).isLine;
    const noDepth = mats.some((x) => x && x.depthWrite === false);
    const cut = mats.some((x) => x && x.alphaTest > 0 && !!(x as THREE.MeshBasicMaterial).map);
    if (sprite || noDepth || cut) o.layers.set(NOINK);
    if (cut) cards.push(o);
  });
  for (const c of cards) {
    const p = c.parent; if (!p) continue;
    const meshes = p.children.filter((k) => (k as THREE.Mesh).isMesh);
    if (meshes.length <= 3) for (const k of meshes) k.layers.set(NOINK); // small card group (phone = body + face)
  }
}

// ---------------- lens blur ----------------
const lensFrag = /* glsl */ `
uniform float focus;      // focus distance along the view axis (m)
uniform float cInf;       // blur-disc radius (px at 1080x1920) of things at infinity; 0 = off
uniform float nearScale;  // extra blur for things in front of the focus plane
uniform float maxCoC;     // px at 1080x1920
uniform float farDim;     // darken things far behind the focus plane (0..1), applied in the main stage only
#define GOLDEN 2.39996323

float cocAt(float d, float s) {               // signed CoC radius in output px
  float c = cInf * s * (1.0 - focus / max(d, 1e-3));
  if (c < 0.0) c *= nearScale;
  return clamp(c, -maxCoC * s, maxCoC * s);
}
float distAt(vec2 uv) { return -getViewZ(readDepth(uv)); }

void mainImage(const in vec4 inputColor, const in vec2 uv, const in float depth, out vec4 outputColor) {
  if (cInf < 0.25) { outputColor = inputColor; return; }
  float s = resolution.y / 1920.0;             // output px per 1080x1920 px
  float d0 = -getViewZ(depth);
  float r0 = abs(cocAt(d0, s));
  float R = r0 * SPREAD;
  vec3 acc = inputColor.rgb; float wsum = 1.0;
  if (R > 0.5) {
    for (int i = 0; i < TAPS; i++) {
      float rr = sqrt((float(i) + 0.5) / float(TAPS)) * R;
      float a = float(i) * GOLDEN + ROT;
      vec2 suv = uv + vec2(cos(a), sin(a)) * rr * texelSize;
      float ds = distAt(suv);
      float rs = abs(cocAt(ds, s)) * SPREAD;
      if (ds > d0) rs = min(rs, R);            // background never bleeds over a nearer pixel
      float w = clamp(rs - rr + 0.5, 0.0, 1.0); // does the sample's disc reach us?
      acc += texture2D(inputBuffer, suv).rgb * w; wsum += w;
    }
  }
  vec3 col = acc / wsum;
#if NEAR_TAPS > 0
  float M = maxCoC * s;
  vec3 fg = vec3(0.0); float fw = 0.0, cov = 0.0;
  for (int i = 0; i < NEAR_TAPS; i++) {
    float rr = sqrt((float(i) + 0.5) / float(NEAR_TAPS)) * M;
    if (rr <= R) continue;                      // already covered by the disc gather
    float a = float(i) * GOLDEN + 1.0;
    vec2 suv = uv + vec2(cos(a), sin(a)) * rr * texelSize;
    float ds = distAt(suv);
    if (ds >= d0 * 0.97) continue;              // only things in front of us
    float rs = abs(cocAt(ds, s));
    float w = clamp(rs - rr + 0.5, 0.0, 1.0);
    fg += texture2D(inputBuffer, suv).rgb * w; fw += w;
    cov += w * (M * M) / max(rs * rs, 1.0);
  }
  if (fw > 0.0) col = mix(col, fg / fw, clamp(cov / float(NEAR_TAPS), 0.0, 1.0));
#endif
  col *= 1.0 - farDim * smoothstep(1.4, 2.6, d0 / max(focus, 1e-3));
  outputColor = vec4(col, inputColor.a);
}`;

type Stage = { taps: number; spread: number; nearTaps: number; rot: number };
const PRE: Stage = { taps: 16, spread: 0.287, nearTaps: 0, rot: 0.61 };
const MAIN: Stage = { taps: 48, spread: 0.958, nearTaps: 16, rot: 0 }; // trimmed for render time

export class LensBlurEffect extends Effect {
  constructor({ maxCoC = 24, nearScale = 1.2, stage = MAIN }: { maxCoC?: number; nearScale?: number; stage?: Stage } = {}) {
    super("LensBlurEffect", lensFrag, {
      blendFunction: BlendFunction.NORMAL,
      attributes: EffectAttribute.DEPTH | EffectAttribute.CONVOLUTION,
      defines: new Map<string, string>([
        ["TAPS", String(stage.taps)], ["SPREAD", stage.spread.toFixed(4)], ["NEAR_TAPS", String(stage.nearTaps)], ["ROT", stage.rot.toFixed(4)],
      ]),
      uniforms: new Map<string, Uniform>([
        ["focus", new Uniform(10)], ["cInf", new Uniform(0)], ["nearScale", new Uniform(nearScale)], ["maxCoC", new Uniform(maxCoC)], ["farDim", new Uniform(0)],
      ]),
    });
  }
  set focus(v: number) { this.uniforms.get("focus")!.value = v; }
  get focus() { return this.uniforms.get("focus")!.value as number; }
  set cInf(v: number) { this.uniforms.get("cInf")!.value = v; }
  get cInf() { return this.uniforms.get("cInf")!.value as number; }
}

/** The pair of passes the composer needs (pre first, then main); set focus / cInf once per frame on this object. */
export class LensBlur {
  readonly pre: LensBlurEffect;
  readonly main: LensBlurEffect;
  constructor({ maxCoC = 24, nearScale = 1.2 } = {}) {
    this.pre = new LensBlurEffect({ maxCoC, nearScale, stage: PRE });
    this.main = new LensBlurEffect({ maxCoC, nearScale, stage: MAIN });
  }
  set focus(v: number) { this.pre.focus = v; this.main.focus = v; }
  set cInf(v: number) { this.pre.cInf = v; this.main.cInf = v; }
  set farDim(v: number) { this.main.uniforms.get("farDim")!.value = v; }
  dispose() { this.pre.dispose(); this.main.dispose(); }
}


// ---------------- grade ----------------
const gradeFrag = /* glsl */ `
uniform float gradeKy[7];
uniform float gradeKm[7];
uniform vec3 gradeSat;      // x = shadows, y = mids, z = highlights
uniform vec3 gradeTintS;    // zero-luma RGB offsets (sRGB-encoded units)
uniform vec3 gradeTintM;
uniform vec3 gradeTintH;
uniform vec2 gradeVig;      // x = strength k, y = start radius r0
uniform float gradeAmount;
uniform vec3 gradeBlack;   // display-referred black point (output = black + c * (1 - black))

vec3 gradeEncode(vec3 c) {   // linear -> sRGB
  c = clamp(c, 0.0, 1.0);
  return mix(c * 12.92, 1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, step(vec3(0.0031308), c));
}
vec3 gradeDecode(vec3 c) {   // sRGB -> linear
  return mix(c / 12.92, pow((c + 0.055) / 1.055, vec3(2.4)), step(vec3(0.04045), c));
}
float gradeHermite(float v, float x0, float x1, float y0, float y1, float m0, float m1) {
  float h = x1 - x0, t = (v - x0) / h, t2 = t * t, t3 = t2 * t;
  return (2.0 * t3 - 3.0 * t2 + 1.0) * y0 + (t3 - 2.0 * t2 + t) * h * m0 + (-2.0 * t3 + 3.0 * t2) * y1 + (t3 - t2) * h * m1;
}
float gradeCurve(float v) {
  v = clamp(v, 0.0, 1.0);
  if (v < 0.1)  return gradeHermite(v, 0.0, 0.1, gradeKy[0], gradeKy[1], gradeKm[0], gradeKm[1]);
  if (v < 0.25) return gradeHermite(v, 0.1, 0.25, gradeKy[1], gradeKy[2], gradeKm[1], gradeKm[2]);
  if (v < 0.5)  return gradeHermite(v, 0.25, 0.5, gradeKy[2], gradeKy[3], gradeKm[2], gradeKm[3]);
  if (v < 0.75) return gradeHermite(v, 0.5, 0.75, gradeKy[3], gradeKy[4], gradeKm[3], gradeKm[4]);
  if (v < 0.9)  return gradeHermite(v, 0.75, 0.9, gradeKy[4], gradeKy[5], gradeKm[4], gradeKm[5]);
  return gradeHermite(v, 0.9, 1.0, gradeKy[5], gradeKy[6], gradeKm[5], gradeKm[6]);
}

void mainImage(const in vec4 inputColor, const in vec2 uv, out vec4 outputColor) {
  vec3 src = gradeEncode(inputColor.rgb);
  vec3 c = vec3(gradeCurve(src.r), gradeCurve(src.g), gradeCurve(src.b));
  const vec3 W = vec3(0.2126, 0.7152, 0.0722);
  float y = dot(c, W);
  float wS = 1.0 - smoothstep(0.0, 0.55, y);
  float wH = smoothstep(0.45, 1.0, y);
  float wM = 1.0 - wS - wH;
  float s = gradeSat.y + (gradeSat.x - gradeSat.y) * wS + (gradeSat.z - gradeSat.y) * wH;
  c = vec3(y) + s * (c - vec3(y));
  c += wS * gradeTintS + wM * gradeTintM + wH * gradeTintH;
  vec2 p = uv * 2.0 - 1.0;
  float r = length(p) * 0.70710678;
  c *= 1.0 - gradeVig.x * smoothstep(gradeVig.y, 1.0, r);
  c = clamp(c, 0.0, 1.0);
  c = gradeBlack + c * (1.0 - gradeBlack);
  outputColor = vec4(gradeDecode(mix(src, c, gradeAmount)), inputColor.a);
}`;

// BT.709 zero-luma chroma basis (sRGB-encoded units): unit Cb and unit Cr as RGB offsets with Y' unchanged
const E_CB: [number, number, number] = [0.0, -0.18733, 1.8556];
const E_CR: [number, number, number] = [1.5748, -0.46813, 0.0];
export const tintRGB = (cb: number, cr: number) =>
  new Vector3(cb * E_CB[0] + cr * E_CR[0], cb * E_CB[1] + cr * E_CR[1], cb * E_CB[2] + cr * E_CR[2]);

/** Fritsch-Carlson monotone tangents for the 7 fixed knots (same as scripts/grade.py `tangents`) */
export const KX = [0, 0.1, 0.25, 0.5, 0.75, 0.9, 1];
export function monoTangents(ky: number[]): number[] {
  const n = KX.length, h: number[] = [], d: number[] = [], m = new Array(n).fill(0);
  for (let k = 0; k < n - 1; k++) { h.push(KX[k + 1] - KX[k]); d.push((ky[k + 1] - ky[k]) / h[k]); }
  m[0] = d[0]; m[n - 1] = d[n - 2];
  for (let k = 1; k < n - 1; k++) {
    if (d[k - 1] * d[k] <= 0) { m[k] = 0; continue; }
    const w1 = 2 * h[k] + h[k - 1], w2 = h[k] + 2 * h[k - 1];
    m[k] = (w1 + w2) / (w1 / d[k - 1] + w2 / d[k]);
  }
  return m;
}

export type GradeParams = {
  ky: number[];                                  // 7 curve values at KX
  sat: [number, number, number];                 // shadows, mids, highlights
  tintS: [number, number]; tintM: [number, number]; tintH: [number, number];   // (Cb, Cr) per zone
  vig: [number, number];                         // strength, start radius
};

// __GRADES__ (fitted by scripts/fit2.py, written by scripts/emit_ts.py)
export const GRADE_DAY: GradeParams = {
  ky: [0.0345, 0.1828, 0.3812, 0.6605, 0.8814, 0.9631, 1],   // tangents: [1.4831, 1.4038, 1.2198, 0.9867, 0.6608, 0.4346, 0.3693]
  sat: [0.9831, 1.2727, 1.4573],
  tintS: [-0.0291, 0.0411], tintM: [0.0376, -0.0104], tintH: [0.0144, -0.0047],
  vig: [0.1, 0.45],
};
//   shadows tint: hue 20 deg, RGB offset (+16.5, -3.5, -13.8)/255
//   mids tint: hue 230 deg, RGB offset (-4.2, -0.6, +17.8)/255
//   highlights tint: hue 228 deg, RGB offset (-1.9, -0.1, +6.8)/255
export const GRADE_GOLDEN: GradeParams = {
  ky: [0.0311, 0.1877, 0.4017, 0.6754, 0.875, 0.9582, 1],   // tangents: [1.5667, 1.498, 1.2526, 0.9235, 0.6445, 0.4724, 0.4183]
  sat: [0.8316, 0.8799, 1.7061],
  tintS: [0.0528, 0.0004], tintM: [0.0583, -0.0003], tintH: [0, 0],
  vig: [0.16, 0.4],
};
//   shadows tint: hue 246 deg, RGB offset (+0.2, -2.6, +25.0)/255
//   mids tint: hue 245 deg, RGB offset (-0.1, -2.7, +27.6)/255
//   highlights tint: hue 0 deg, RGB offset (+0.0, -0.0, +0.0)/255

export class GradeEffect extends Effect {
  constructor(p: GradeParams, amount = 1) {
    super("GradeEffect", gradeFrag, {
      blendFunction: BlendFunction.NORMAL,
      uniforms: new Map<string, Uniform>([
        ["gradeKy", new Uniform(p.ky.slice())],
        ["gradeKm", new Uniform(monoTangents(p.ky))],
        ["gradeSat", new Uniform(new Vector3(...p.sat))],
        ["gradeTintS", new Uniform(tintRGB(...p.tintS))],
        ["gradeTintM", new Uniform(tintRGB(...p.tintM))],
        ["gradeTintH", new Uniform(tintRGB(...p.tintH))],
        ["gradeVig", new Uniform(new Vector2(...p.vig))],
        ["gradeAmount", new Uniform(amount)],
        ["gradeBlack", new Uniform(new Vector3(0, 0, 0))],
      ]),
    });
  }
  /** switch preset per shot (day <-> golden) or blend two presets during a crossfade/time-of-day change */
  set(p: GradeParams, q?: GradeParams, t = 0) {
    const L = (a: number, b: number) => a + (b - a) * t;
    const r: GradeParams = q ? {
      ky: p.ky.map((v, i) => L(v, q.ky[i])),
      sat: [L(p.sat[0], q.sat[0]), L(p.sat[1], q.sat[1]), L(p.sat[2], q.sat[2])],
      tintS: [L(p.tintS[0], q.tintS[0]), L(p.tintS[1], q.tintS[1])], tintM: [L(p.tintM[0], q.tintM[0]), L(p.tintM[1], q.tintM[1])],
      tintH: [L(p.tintH[0], q.tintH[0]), L(p.tintH[1], q.tintH[1])], vig: [L(p.vig[0], q.vig[0]), L(p.vig[1], q.vig[1])],
    } : p;
    const u = this.uniforms;
    u.get("gradeKy")!.value = r.ky.slice();
    u.get("gradeKm")!.value = monoTangents(r.ky);
    (u.get("gradeSat")!.value as Vector3).set(...r.sat);
    u.get("gradeTintS")!.value = tintRGB(...r.tintS);
    u.get("gradeTintM")!.value = tintRGB(...r.tintM);
    u.get("gradeTintH")!.value = tintRGB(...r.tintH);
    (u.get("gradeVig")!.value as Vector2).set(...r.vig);
  }
  set black(v: [number, number, number]) { (this.uniforms.get("gradeBlack")!.value as Vector3).set(...v); }
  get amount() { return this.uniforms.get("gradeAmount")!.value as number; }
  set amount(v: number) { this.uniforms.get("gradeAmount")!.value = v; }
}
```

## K28 — ricks-clips-studio/code/src/engine/look/look.ts

```text
// LOOK: premium light / colour / atmosphere preset (see review_premium/PREMIUM_REPORT.md for v5 and review_look/LOOK_GUIDE.md for v4).
// Everything that sets the "look" of the short lives here so it can be ported to other videos as one file:
// lighting rig, toon ramp, fog/haze, sky, palette harmonisation, character tint, post (bloom, grade, vignette, grain, DOF).
import * as THREE from 'three';
import {getInputProps} from 'remotion';
import type {GradeParams} from './ink';
import {patchToon, type ColourOpts} from './premium';
import {TOD} from '@story/look';

/** A/B switch for look experiments: render with --props='{"exp":"noink+nobloom"}'. X('noink') is true for that render only. */
const _exp = (() => { try { return String((getInputProps() as any)?.exp ?? ''); } catch { return ''; } })().split('+');
export const X = (k: string) => _exp.includes(k);
export const XV = (k: string, def: number) => { const e = _exp.find((s) => s.startsWith(k + '=')); return e ? +e.slice(k.length + 1) : def; };

/** X('v4') renders the previous (v4) look for A/B comparisons; everything below falls back to the archived v4 values. */
export const V4 = X('v4');
/** X('v5') renders the v5 (premium, before Colour v2) look: one daylight setup, sepia-warm grade, no sky in the wides. */
export const V5 = V4 || X('v5');

/** time of day / light setup per story beat (todAt): day street, golden-hour street (later beats), practical-lit workshop interior */
/** indoor (§ K40 v1.1): daylight interior (the grocery) - day rig, calmer colour so teal/blue tiles and shelves do not clip */
export type Tod = 'day' | 'golden' | 'workshop' | 'indoor';

/** soft 5-step toon ramp (linear filtered): deep, slightly cool core shadow -> clean white. Replaces v3 `ramp` (0.47/0.75/1.0 nearest). */
export const LOOK_RAMP = (() => {
  const d = new Uint8Array([
    74, 76, 102, 255,     // core shadow side: ~0.30 of the key, violet-blue bias
    128, 128, 150, 255,
    198, 196, 204, 255,
    240, 238, 238, 255,
    255, 255, 255, 255,
  ]);
  const t = new THREE.DataTexture(d, 5, 1, THREE.RGBAFormat); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t;
})();

/** lighting rig per time of day. Intensities are three.js physical units as used by the scene (MeshToon). */
const DAY_V4 = {
  sun: '#fff0da', sunI: 4.6, sunOff: [8, 9, 7] as [number, number, number],   // 3/4 side-front, ~40 deg elevation
  skyFill: '#9dbef2', groundFill: '#c9a983', hemiI: 0.8,   // open-sky fill: makes cast shadows blue-violet
  amb: '#c9cfe6', ambI: 0.12,
  rim: '#d8e8ff', rimI: 0.9,                                    // back/rim from the far side of the street
  bounce: '#ffc890', bounceI: 0.28,                             // warm ground bounce
  shadowRadius: XV('shr', 12),
};
/** PREMIUM day rig (review_premium/PREMIUM_REPORT.md): ~38 deg sun whose shadows cover the whole visible street (LOOK_PREM.shadow),
 *  exposure +0.5 stop to pay for the new shadow area / AO, plum (not sky-blue) fill so cast shadows land on RC's plum (a+, b-) */
const DAY_PREM = {
  sun: '#fff0da', sunI: 6.4, sunOff: [8, 8.2, 7.8] as [number, number, number],
  skyFill: '#c2bcc8', groundFill: '#d6aa8a', hemiI: 1.57,   // muted plum: neutral surfaces in shade land on C* ~12 like RC (#322632 / #2e2539), not saturated violet
  amb: '#c9c2cf', ambI: 0.235,
  rim: '#e4e2ee', rimI: 0.9,   // rim has no shadow map and the toon ramp floor is 0.3, so it also fills every shadow: kept neutral and weaker
  bounce: '#ffc890', bounceI: 0.39,
  shadowRadius: XV('shr', 12),
};
/** COLOUR v2 day rig (review_look/LOOK_GUIDE.md "Colour v2"): sun a touch less yellow (lit neutrals were b* +19 vs RC +7.5), fill bluer-violet
 *  so shadows land cool (RC day shadows b* -4..-13, a* +17), ground fill / bounce less orange (they tinted every shadow and the whole frame sepia) */
const DAY_C2 = {
  sun: '#fff3e2', sunI: 6.4 * XV('sun2', 0.88),   /* v20: day sun -12 % */ sunOff: [8, 8.2, 7.8] as [number, number, number],
  skyFill: '#b4b8dc', groundFill: '#c8ae9a', hemiI: 1.57,
  amb: '#c0c2dc', ambI: 0.235,
  rim: '#e4e6f4', rimI: 0.9,
  bounce: '#ffd8b0', bounceI: 0.3,
  shadowRadius: XV('shr', 12),
};
const GOLDEN_V4 = {
  sun: '#ffc27a', sunI: 3.6, sunOff: [12, 4.5, -6] as [number, number, number],    // low, from behind-side: long shadows + rim
  skyFill: '#8f9ee0', groundFill: '#d49a6a', hemiI: 1.15,
  amb: '#b8a8d8', ambI: 0.14,
  rim: '#ffd0a0', rimI: 1.3,
  bounce: '#ffb070', bounceI: 0.35,
  shadowRadius: XV('shr', 12),
};
/** COLOUR v2 golden hour (story beats from "But then something strange happened", 39.72 s): low (~20 deg) orange sun raking down the street
 *  from the camera side, lavender sky fill so shadows go violet-blue (RC golden: warm 70 %, shadow a* +19 / b* -6), premium exposure */
const GOLDEN_C2 = {
  sun: '#ffb46c', sunI: 6.0, sunOff: [12, 5, 4.5] as [number, number, number],   // v20: deeper orange sun, less pastel fill (was #ffc690 6.6 / #b0b0d8 1.6)
  skyFill: '#9a9ccc', groundFill: '#c89478', hemiI: 1.35,
  amb: '#b8a6cc', ambI: 0.18,
  rim: '#ffd6b0', rimI: 0.8,
  bounce: '#ffb880', bounceI: 0.34,
  shadowRadius: XV('shr', 12),
};
export const LOOK_LIGHT = {
  day: V4 ? DAY_V4 : V5 ? DAY_PREM : DAY_C2,
  golden: V5 ? GOLDEN_V4 : GOLDEN_C2,
  indoor: V4 ? DAY_V4 : V5 ? DAY_PREM : DAY_C2,
  workshop: V4 ? DAY_V4 : V5 ? DAY_PREM : DAY_C2,   // interior scaling + practical lamp: LOOK_PREM.interior (Cart.tsx Lights)
};

/** atmospheric perspective: pale blue haze (day) / peach-lavender haze (golden). fog is linear near..far (m).
 *  Colour v2: haze starts closer and is bluer so the far end of the street, towers and skyline recede (scale instead of a miniature) */
export const LOOK_FOG = V5 ? {
  day: {color: '#c3d6ec', near: 26, far: 175}, golden: {color: '#f2c6a8', near: 22, far: 150}, workshop: {color: '#c3d6ec', near: 26, far: 175},
} : {
  day: {color: '#bcd2ee', near: 16, far: 120}, golden: {color: '#e8b49c', near: 30, far: 170}, workshop: {color: '#bcd2ee', near: 26, far: 175},   // v20: golden haze pushed back (was near 16 far 115 -> milky pastel street)
};

/** painted sky gradient stops (top -> bottom of the sky cylinder; the horizon sits at ~0.86) + distant skyline haze colours.
 *  Colour v2: deeper, cleaner blue zenith, brighter haze band at the horizon, skyline layers in blue haze; golden = lavender -> peach glow */
type Sky = {stops: [number, string][]; cap: string; skyline: [string, string]; cloud: string; cloudShade: string; glow?: [number, string]};
const SKY_V5: Sky = {
  stops: [[0, '#3c7fd6'], [0.42, '#7fb2e8'], [0.74, '#c9dff2'], [0.9, '#e9eef2'], [1, '#f6ead8']],
  cap: '#3c7fd6',
  skyline: ['rgba(150,172,206,.55)', 'rgba(132,150,190,.62)'],
  cloud: 'rgba(255,255,255,.95)', cloudShade: 'rgba(170,182,220,.45)',
};
// @ts-ignore  indoor is added below
export const LOOK_SKY: Record<Tod, Sky> = V5 ? {day: SKY_V5, golden: SKY_V5, workshop: SKY_V5} : {
  day: {stops: [[0, '#2f6fd0'], [0.4, '#5f9ae2'], [0.7, '#a9cdf0'], [0.84, '#d8e8f6'], [0.9, '#e8eff4'], [1, '#dfe6ee']], cap: '#2f6fd0',
    skyline: ['rgba(158,184,222,.75)', 'rgba(138,164,208,.8)'], cloud: 'rgba(255,255,255,.96)', cloudShade: 'rgba(160,178,222,.5)'},
  golden: {stops: [[0, '#3f52b0'], [0.38, '#7a74c0'], [0.62, '#d08aa4'], [0.78, '#f6a070'], [0.88, '#ffc884'], [1, '#eaa888']], cap: '#4f62b8',
    skyline: ['rgba(186,128,150,.55)', 'rgba(150,104,140,.62)'], cloud: 'rgba(255,214,186,.95)', cloudShade: 'rgba(196,128,150,.5)', glow: [0.86, 'rgba(255,226,170,.85)']},
  workshop: {} as Sky,
};
LOOK_SKY.workshop = LOOK_SKY.day;

/** characters are unlit painted billboards: give them the light colour, never a brown cast (heads must stay white). */
export const LOOK_CHAR_TINT: Record<Tod, string> = <any>{day: '#fffdf9', golden: V5 ? '#fff1e2' : '#fff2e6', workshop: V5 ? '#fffdf9' : '#fff6ec'};
/** soft halo behind characters (separates them from busy backgrounds, reads as rim) */
export const LOOK_HALO: Record<Tod, {color: string; opacity: number}> = <any>{day: {color: '#e6f0ff', opacity: 0.16}, golden: {color: '#ffd7a8', opacity: 0.22}, workshop: {color: '#ffe2b8', opacity: 0.16}};

/**
 * palette harmonisation for every authored material colour: cleans "muddy" mid browns/olives, lifts very dark
 * values to a readable floor, makes creams whiter, and keeps saturated accents (reds, blues, teals) punchy.
 */
/**
 * COLOUR v2 palette harmonisation (authored hex -> harmonised hex), applied to every authored colour that goes through lookColor and to the
 * painted awnings. Rule: warm dominant (brick, terracotta, apricot, ochre, cream) + ONE cool complementary family (teal / powder blue /
 * blue-grey stone) + red accents. Pinks, mint and purples are folded into those families (RC frames hold ~3.7 hue families, v5 4.6-4.9),
 * pale cream walls become denser apricot / sand so sunlit colour has body (sunlit chroma v5 22-25 vs RC 33-36), the far towers go hazy blue-grey.
 */
export const LOOK_PALETTE: Record<string, string> = V5 ? {} : {
  '#e9b0a0': '#e39a6e',   // salmon-pink walls (bakery, jeweler) -> apricot terracotta
  '#a8d0b8': '#6fb0bc',   // mint walls (barber, toys) -> powder teal (cool accent)
  '#f2d27a': '#e8b040',   // pale yellow (radio shop) -> ochre gold
  '#efe0c0': '#e8c49a',   // pale cream walls (drug store, tailor, music) -> warm sand
  '#d8cdb4': '#c4ccd4',   // stone (bank, insurance) -> cool blue-grey stone
  '#d0607a': '#2f7f86',   // pink awning -> teal
  '#8a3a5a': '#2a5f9a',   // plum / purple awning + sign -> blue
  '#5b8fb5': '#2f6f9a',   // pale blue awning -> denser blue
  '#e8c8a8': '#d6c2b6', '#d8dce4': '#b6c6da', '#c8a890': '#c2b2ac', '#e4d8c0': '#c6d0dc', '#b8c4cc': '#a6b8cc',   // towers: hazy, cooler
  '#c9b48e': '#b4ac9c',   // far ground: less yellow
  '#b8ad98': '#b2aca2',   // curbs: less yellow
};
export const lookPal = (c: string) => LOOK_PALETTE[c.toLowerCase()] ?? c;
const _h = {h: 0, s: 0, l: 0};
export function lookColor(c: THREE.ColorRepresentation): THREE.Color {
  const col = new THREE.Color(typeof c === 'string' ? lookPal(c) : c); col.getHSL(_h); let {h, s, l} = _h; const deg = h * 360;
  if (l > 0.82) s *= 0.55;                                              // creams -> clean warm white
  else if (deg > 15 && deg < 60 && s < 0.6 && l < 0.6) { s *= 0.82; l = Math.max(l, 0.3); }   // muddy browns/khaki
  else if (deg >= 60 && deg < 100 && s < 0.5) { h += 20 / 360; s *= 0.8; }  // olive -> fresher green
  else if (s > 0.45) s = Math.min(1, s * (V5 ? 1.08 : 1.14));            // accents (Colour v2: 1.08 -> 1.14)
  if (l < 0.16) l = 0.16 + (l - 0.16) * 0.4;                            // value floor (ink is drawn by the ink pass)
  return col.setHSL(h, s, l);
}
export const lookHex = (c: string) => '#' + lookColor(c).getHexString();

/** toon factory for the look: soft ramp + harmonised colour + premium world-space terms (§ K29). gloss: 0 matte, 1 car paint, 1.5 chrome */
export const lookToon = (o: THREE.MeshToonMaterialParameters, gloss = 0): THREE.MeshToonMaterial => {
  const col = o.color !== undefined ? {color: lookColor(o.color as THREE.ColorRepresentation)} : {};
  if (X('pbr')) { const {gradientMap: _g, ...r} = o as any; return patchToon(new THREE.MeshStandardMaterial({...r, ...col, roughness: gloss > 0 ? 0.35 : 0.8, metalness: 0}), 0) as any; }   // experiment only
  return patchToon(new THREE.MeshToonMaterial({...o, gradientMap: LOOK_RAMP, ...col}), V4 ? 0 : gloss);
};

/** post. Grade = per-zone curve/saturation/tint (v3 GradeEffect). Values tuned against Ricks Clips day frames (see guide). */
const GRADE_V5: Record<'day' | 'golden', GradeParams> = {
  // premium: highlight saturation 1.0 -> 1.2 (sunlit colours stay dense instead of pastel), shadow tint toward plum (Cr) not blue (Cb), vignette 0.4 -> 0.32
  day: V4 ? {ky: [0.0, 0.085, 0.255, 0.56, 0.84, 0.955, 1], sat: [1.15, 1.38, 1.0], tintS: [0.032, 0.012], tintM: [0.004, 0.0], tintH: [-0.004, 0.002], vig: [0.4, 0.42]}
    : {ky: [0.0, 0.085, 0.255, 0.56, 0.84, 0.955, 1], sat: [0.95, 1.38, 1.2], tintS: [0.0, 0.014], tintM: [0.004, 0.0], tintH: [-0.004, 0.002], vig: [0.32, 0.42]},
  golden: {ky: [0.0, 0.12, 0.3, 0.58, 0.83, 0.95, 1], sat: [1.0, 1.12, 1.05], tintS: [0.04, 0.012], tintM: [-0.006, 0.01], tintH: [-0.03, 0.022], vig: [0.34, 0.45]},
};
/** COLOUR v2 grade. Day: no sepia veil (mids/highlights pulled to neutral-cool with +Cb), violet-blue shadows (+Cb +Cr: "warm light, cool
 *  shadows"), saturation moved from a global highlight boost (yellowed the creams) to the hue-aware vibrance of LOOK_COLOUR.
 *  Golden: warm-peach highlights, rose mids, violet shadows. Workshop: calmer saturation, cool shadow corners around the warm lamp pool. */
// @ts-ignore  indoor is added below
export const LOOK_GRADE: Record<Tod, GradeParams> = V5 ? {...GRADE_V5, workshop: GRADE_V5.day} : {
  day: {ky: [0.0, 0.1, 0.25, 0.5, 0.76, 0.905, 0.985], sat: [1.05, 1.4, 1.22], tintS: [XV('tsb', 0.006), 0.01], tintM: [XV('tmb', 0.01), 0.002], tintH: [XV('thb', 0.006), 0.0], vig: [0.32, 0.42]}   /* v18: highlights roll off (no burnt sidewalk), lifted less-blue shadows, richer colour */,
  golden: {ky: [0.0, 0.1, 0.26, 0.51, 0.76, 0.905, 0.985], sat: [1.02, 1.3, 1.15], tintS: [0.014, 0.012], tintM: [0.0, 0.01], tintH: [-0.01, 0.012], vig: [0.34, 0.44]},   // v18
  workshop: {ky: [0.0, 0.08, 0.24, 0.53, 0.82, 0.95, 1], sat: [0.95, 1.05, 1.0], tintS: [0.028, 0.006], tintM: [0.008, 0.002], tintH: [-0.006, 0.006], vig: [0.46, 0.38]},
};
/** COLOUR v2 hue-aware vibrance (§ K29 ColourEffect). vib = [amount, chroma of full gain, fade start, fade end] (BT.709 chroma);
 *  hue = gains for [cool teal..blue, warm orange..yellow, red, pink/magenta]; hue2 = [green, highlight fade-out luma start]. null = off (v5) */
// @ts-ignore  indoor is added below
export const LOOK_COLOUR: Record<Tod, ColourOpts> | null = V5 ? null : {
  day: {vib: [XV('vib', 0.3), 0.08, 0.3, 0.5], hue: [XV('cool', 0.55), XV('warm', 0.05), XV('red', 0.0), XV('pink', -0.45)], hue2: [0.0, XV('hlf', 0.93)]},
  golden: {vib: [0.0, 0.08, 0.3, 0.5], hue: [0.4, -0.12, 0.0, -0.15], hue2: [-0.1, 0.82]},
  workshop: {vib: [0.0, 0.08, 0.3, 0.5], hue: [0.4, -0.42, -0.15, -0.2], hue2: [0.0, 0.84]},
};
export const LOOK_BLACK: [number, number, number] = [10 / 255, 9 / 255, 20 / 255];   // lifted, blue-violet black
/** premium: bloom only on real highlights (threshold .82 -> .92, intensity .55 -> .33). The old bloom was the largest single source of the milky veil. */
export const LOOK_BLOOM = V4 ? {intensity: 0.55, threshold: 0.82, smoothing: 0.25, radius: 0.75} : {intensity: 0.33, threshold: 0.92, smoothing: 0.25, radius: 0.75};
export const LOOK_NOISE = 0.035;            // overlay grain opacity
/** background blur relative to the camera solver's cInf. Colour v2: 0.6 -> 0.47 (the judge measured the background blur ~22 % above RC) */
export const LOOK_DOF = {cInfScale: V5 ? 0.6 : XV('dof', 0.47)};
export const LOOK_BG: Record<Tod, string> = <any>{day: '#c3d6ec', golden: '#f2c6a8', workshop: '#c3d6ec'};


// ---- § K40 v1.1 'indoor' = day everywhere except colour: grocery v8 frames had highlight saturation p90 0.92 vs v6 0.78 (Mahdi: "colours overdone")
(LOOK_FOG as any).indoor = (LOOK_FOG as any).day;
LOOK_SKY.indoor = LOOK_SKY.day;
LOOK_CHAR_TINT.indoor = LOOK_CHAR_TINT.day;
LOOK_HALO.indoor = LOOK_HALO.day;
LOOK_BG.indoor = LOOK_BG.day;
LOOK_GRADE.indoor = {...LOOK_GRADE.day, sat: [XV('isat0', 1.0), XV('isat1', 1.12), XV('isat2', 0.88)]};
if (LOOK_COLOUR) LOOK_COLOUR.indoor = {vib: [XV('ivib', 0.0), 0.08, 0.3, 0.5], hue: [XV('icool', 0.0), 0.0, 0.0, -0.45], hue2: [0.0, 0.85]};

/**
 * PREMIUM layer (§ K29 + Cart.tsx Lights/Post). Measured against Ricks Clips (review_premium/PREMIUM_REPORT.md).
 *  shadow   the sun's shadow map covers +-26 m around the subject and the light sits 60 m away along its direction, so buildings,
 *           awnings and cars OFF screen still throw shadows into the frame (v4: +-11 m, light 13 m away -> almost no cast shadows)
 *  cookie   soft broken sun patches (tile = size of one pattern repeat in m) - light pools on facades and street
 *  macro    +-amplitude of low-frequency albedo variation on every toon surface (painted unevenness, no flat fills)
 *  ground   darkening of vertical surfaces toward the ground (0.7 m fade): wall bases, posts, car sills
 *  ao       screen-space AO (depth only, half res, bilateral blur): contact darkness in corners, under awnings / cars / feet
 *  pool     light pool on the subject (+gain at the subject's screen position, gaussian radius in screen heights); edge darkens far from it
 *  ink      world ink fades with distance so the background reads as atmosphere and the subject plane stays crisp
 *  interior practical-lit interiors (workshop): sky / sun scaled down, a lamp spot pool with shadows
 *  asphalt  neutral-warm asphalt base (v4 slate #5c5e6c turned the whole shaded street blue-violet); sidewalk a touch darker/warmer
 *           so sunlit pavement is not a big paper-white area (near-white share 9.8 % -> RC 4.8 %)
 *  macroGround  extra gain of the macro variation on horizontal surfaces (big ground planes need more unevenness than walls)
 */
export const LOOK_PREM = V4 ? {
  shadow: {extent: 11, mapSize: 2048, dist: 0, far: 30}, cookie: {strength: 0, tile: 34}, macro: 0, ground: 0,
  ao: {strength: 0, radius: 0.9, gain: 6, color: '#2a2440', scale: 0.5}, pool: {gain: 0, edge: 0, radius: 0.45},
  ink: {farOpacity: 0.85, fadeNear: 18, fadeFar: 30}, interior: null as null | {sun: number; sky: number; amb: number; rim: number; lamp: number; cool: number}, asphalt: '#5c5e6c', sidewalk: '#b9b3a8', macroGround: 1,
} : {
  shadow: {extent: 26, mapSize: 4096, dist: 60, far: 110}, cookie: {strength: 0.3, tile: 34}, macro: 0.1, ground: 0.2,
  ao: {strength: 1.0, radius: 0.9, gain: 6, color: '#2a2440', scale: 0.5}, pool: {gain: 0.08, edge: 0.0, radius: 0.45},
  ink: {farOpacity: 0.5, fadeNear: 9, fadeFar: 26}, interior: (V5 ? {sun: 0.45, sky: 0.45, amb: 0.6, rim: 0.4, lamp: 60, cool: 0} : {sun: 0.28, sky: 0.24, amb: 0.34, rim: 0.3, lamp: 70, cool: 24}) as null | {sun: number; sky: number; amb: number; rim: number; lamp: number; cool: number},
  // Colour v2: ground less yellow-grey (part of the sepia veil): asphalt a touch cooler, sidewalk neutral grey-beige
  asphalt: V5 ? '#67616a' : '#5d5862', sidewalk: V5 ? '#b4ada0' : '#a59c92',   /* v18: warmer asphalt, darker warm sidewalk (was #625f6c / #a8a4a2) */ macroGround: 1.6,
};

/** story-driven time of day: the story lists [start seconds, tod] in '@story/look' TOD (the change always happens on a cut).
 *  X('v5') / X('allday'): day throughout; X('allgold'): golden except interiors. */
export const todAt = (f: number): Tod => {
  if (V5 || X('allday')) return 'day';
  const t = f / 30 + 1e-6; let r: Tod = 'day';
  for (const [a, k] of TOD) if (t >= a) r = k;
  if (r === 'workshop') return r;
  return X('allgold') ? 'golden' : r;
};
```

## K29 — ricks-clips-studio/code/src/engine/look/premium.ts

```text
// PREMIUM look layer (see review_premium/PREMIUM_REPORT.md). Two parts, both driven by values in § K28 (LOOK_PREM):
//  1. patchToon(material): world-space additions compiled into every MeshToon material of the look
//     - sun cookie: broken, soft sun patches (off-screen trees / clouds / roof edges) multiplied into the shadow-casting sun only
//     - macro albedo variation: low-frequency painted unevenness on big surfaces (walls, street, sidewalk) instead of one flat fill
//     - ground contact: surfaces darken toward the ground (painted "sky occlusion" at wall bases, car sills, posts)
//     - toon specular + fresnel sheen for glossy materials (userData.gloss): car paint, enamel, metal
//  2. AOPass: screen-space ambient occlusion (depth only, half res, depth-aware blur) + subject light pool and foreground
//     shade, composited before tone mapping. Corners, bases, under awnings and cars get contact darkness.
import * as THREE from 'three';
import {Pass, Effect, BlendFunction} from 'postprocessing';

// ---------------------------------------------------------------- tileable value-noise texture (R = fbm, G = blob mask)
const R = (s: number) => () => ((s = (s * 16807 + 11) % 2147483647) / 2147483647);
function noiseTex(): THREE.Texture | null {
  if (typeof document === 'undefined') return null;
  const N = 256, c = document.createElement('canvas'); c.width = c.height = N; const g = c.getContext('2d')!, img = g.createImageData(N, N);
  const rnd = R(77), lat = (p: number) => { const a = new Float32Array(p * p); for (let i = 0; i < a.length; i++) a[i] = rnd(); return a; };
  const oct = [4, 8, 16, 32].map((p) => ({p, v: lat(p)}));
  const blob = {p: 6, v: lat(6)}, blob2 = {p: 13, v: lat(13)};
  const s = (t: number) => t * t * (3 - 2 * t);
  const vn = (o: {p: number; v: Float32Array}, x: number, y: number) => { const fx = x * o.p, fy = y * o.p, x0 = Math.floor(fx), y0 = Math.floor(fy), tx = s(fx - x0), ty = s(fy - y0);
    const q = (i: number, j: number) => o.v[((j % o.p) + o.p) % o.p * o.p + ((i % o.p) + o.p) % o.p];
    return (q(x0, y0) * (1 - tx) + q(x0 + 1, y0) * tx) * (1 - ty) + (q(x0, y0 + 1) * (1 - tx) + q(x0 + 1, y0 + 1) * tx) * ty; };
  const F = new Float32Array(N * N), B = new Float32Array(N * N);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const u = x / N, v = y / N; let f = 0, w = 0, a = 1; for (const o of oct) { f += vn(o, u, v) * a; w += a; a *= 0.55; }
    F[y * N + x] = f / w; B[y * N + x] = vn(blob, u, v) * 0.65 + vn(blob2, u, v) * 0.35;
  }
  // stretch both channels to the full 0..1 range (2nd..98th percentile) so amplitudes in LOOK_PREM mean what they say
  const st = (A: Float32Array) => { const s2 = Array.from(A).sort((p, q) => p - q), lo = s2[Math.floor(A.length * 0.02)], hi = s2[Math.floor(A.length * 0.98)]; for (let i = 0; i < A.length; i++) A[i] = Math.min(1, Math.max(0, (A[i] - lo) / (hi - lo))); };
  st(F); st(B);
  for (let i = 0; i < N * N; i++) { img.data[i * 4] = Math.round(F[i] * 255); img.data[i * 4 + 1] = Math.round(B[i] * 255); img.data[i * 4 + 2] = 0; img.data[i * 4 + 3] = 255; }
  g.putImageData(img, 0, 0); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; return t;
}

/** shared uniforms of the toon patch (values set every frame from § K28 / Cart.tsx) */
export const PREM = {
  premNoise: {value: noiseTex()},
  premSunDir: {value: new THREE.Vector3(0.5, 0.6, 0.6).normalize()},   // world, toward the sun
  premCookie: {value: new THREE.Vector4(0, 34, 0.42, 0.62)},              // x strength (0 = off), y tile size (m), z..w smoothstep edges of the blob mask
  premMacro: {value: new THREE.Vector4(0, 9, 3.2, 1.6)},                   // x amplitude (0 = off), y big tile (m), z small tile (m), w gain on horizontal surfaces (ground)
  premGround: {value: new THREE.Vector3(0, 0.0, 0.7)},                     // x darkness at y = y0 (0 = off), y y0 (m), z fade height (m)
  premSky: {value: new THREE.Color('#bcd2f0')},                            // fresnel sheen colour
};

const VERT_DECL = 'varying vec3 vPremW;\n';
const VERT_BODY = /* glsl */ `
  { vec4 pw = vec4(transformed, 1.0);
  #ifdef USE_BATCHING
    pw = batchingMatrix * pw;
  #endif
  #ifdef USE_INSTANCING
    pw = instanceMatrix * pw;
  #endif
    vPremW = (modelMatrix * pw).xyz; }
`;
const FRAG_DECL = /* glsl */ `
varying vec3 vPremW;
uniform sampler2D premNoise;
uniform vec3 premSunDir;
uniform vec4 premCookie;
uniform vec4 premMacro;
uniform vec3 premGround;
uniform vec3 premSky;
uniform float premGloss;
float premCookieAt(vec3 p) {
  if (premCookie.x <= 0.0) return 1.0;
  vec3 t1 = normalize(cross(premSunDir, vec3(0.0, 1.0, 0.0)));
  vec3 t2 = cross(t1, premSunDir);
  vec2 q = vec2(dot(p, t1), dot(p, t2)) / premCookie.y;
  float b = texture2D(premNoise, q).g * 0.75 + texture2D(premNoise, q * 2.7 + 0.31).r * 0.25;
  return 1.0 - premCookie.x * (1.0 - smoothstep(premCookie.z, premCookie.w, b));
}
`;

/** compile the premium world-space terms into a MeshToon material (idempotent). gloss: 0 matte .. 1 car paint .. 1.5 chrome */
export function patchToon<T extends THREE.Material>(m: T, gloss = 0): T {
  if ((m as any).userData.premium) return m;
  (m as any).userData.premium = true; (m as any).userData.gloss = gloss;
  const gU = {value: gloss};
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, PREM, {premGloss: gU});
    sh.vertexShader = VERT_DECL + sh.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n' + VERT_BODY);
    sh.fragmentShader = FRAG_DECL + sh.fragmentShader
      // macro variation + ground contact on the albedo (after map + vertex colour)
      .replace('#include <color_fragment>', `#include <color_fragment>
  { vec3 wn = normalize((vec4(normalize(cross(dFdx(vPremW), dFdy(vPremW))), 0.0)).xyz);
    vec2 mq = abs(wn.y) > 0.7 ? vPremW.xz : vec2(vPremW.x + vPremW.z, vPremW.y);
    if (premMacro.x > 0.0) {
      float n = texture2D(premNoise, mq / premMacro.y).r * 0.65 + texture2D(premNoise, mq / premMacro.z + 0.5).r * 0.35;
      diffuseColor.rgb *= 1.0 + premMacro.x * (abs(wn.y) > 0.7 ? premMacro.w : 1.0) * (n - 0.5) * 2.0;
    }
    if (premGround.x > 0.0 && abs(wn.y) < 0.7) diffuseColor.rgb *= 1.0 - premGround.x * (1.0 - smoothstep(premGround.y, premGround.y + premGround.z, vPremW.y));
  }`)
      .replace('#include <lights_fragment_begin>', `vec3 premSpec = vec3(0.0); float premSunK = premCookieAt(vPremW);
#include <lights_fragment_begin>`)
      .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
  if (premGloss > 0.0) {
    float fr = pow(1.0 - saturate(dot(normal, normalize(vViewPosition))), 4.0);
    reflectedLight.directDiffuse += premSpec * premGloss + premSky * fr * 0.22 * premGloss;
  }`);
    // sun cookie + toon specular inside the shadowed directional light (index 0 = the sun)
    sh.fragmentShader = sh.fragmentShader.replace('#include <lights_fragment_begin>', THREE.ShaderChunk.lights_fragment_begin.replace(
      'vDirectionalShadowCoord[ i ] ) : 1.0;',
      `vDirectionalShadowCoord[ i ] ) : 1.0;
		directLight.color *= premSunK;
		if (premGloss > 0.0) { vec3 hh = normalize(directLight.direction + geometryViewDir); float sp = pow(saturate(dot(geometryNormal, hh)), 40.0); premSpec += directLight.color * smoothstep(0.35, 0.6, sp) * 0.55; }`));
  };
  m.customProgramCacheKey = () => 'prem1';
  m.needsUpdate = true;
  return m;
}

// ---------------------------------------------------------------- AO + light pool pass
const FS_VERT = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';
const DEPTH_FNS = /* glsl */ `
#include <packing>
uniform sampler2D tDepth; uniform float cNear; uniform float cFar; uniform float p00; uniform float p11;
float zAt(vec2 uv) { return -perspectiveDepthToViewZ(textureLod(tDepth, uv, 0.0).x, cNear, cFar); }
vec3 vpos(vec2 uv, float z) { vec2 n = uv * 2.0 - 1.0; return vec3(n.x * z / p00, n.y * z / p11, -z); }
`;
const AO_FRAG = DEPTH_FNS + /* glsl */ `
uniform vec2 texel;   // of the depth texture (full res)
uniform vec2 resAO;   // AO target size
uniform float radius; uniform float bias; uniform float mode; uniform float gain;
varying vec2 vUv;
#define TAPS 14
void main() {
  float d = textureLod(tDepth, vUv, 0.0).x;
  if (d >= 0.9999) { gl_FragColor = vec4(1.0); return; }
  float z = zAt(vUv); vec3 P = vpos(vUv, z);
  vec2 dx = vec2(texel.x * 2.0, 0.0), dy = vec2(0.0, texel.y * 2.0);
  vec3 r1 = vpos(vUv + dx, zAt(vUv + dx)) - P, l1 = P - vpos(vUv - dx, zAt(vUv - dx));
  vec3 u1 = vpos(vUv + dy, zAt(vUv + dy)) - P, d1 = P - vpos(vUv - dy, zAt(vUv - dy));
  vec3 N = normalize(cross(dot(r1, r1) < dot(l1, l1) ? r1 : l1, dot(u1, u1) < dot(d1, d1) ? u1 : d1));
  if (dot(N, P) > 0.0) N = -N;
  if (mode > 1.5 && mode < 2.5) { gl_FragColor = vec4(vec3(fract(z / 4.0)), 1.0); return; }
  if (mode > 0.5 && mode < 1.5) { gl_FragColor = vec4(N * 0.5 + 0.5, 1.0); return; }
  float rpx = clamp(radius * p11 * 0.5 / z * resAO.y, 3.0, 90.0);   // screen radius in AO px
  float ign = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715))));
  float occ = 0.0;
  for (int i = 0; i < TAPS; i++) {
    float rr = sqrt((float(i) + 0.5) / float(TAPS)) * rpx;
    float a = (float(i) + ign) * 2.39996323;
    vec2 suv = vUv + vec2(cos(a), sin(a)) * rr / resAO;
    float zs = zAt(suv); vec3 v = vpos(suv, zs) - P;
    float vv = dot(v, v), vn = dot(v, N);
    occ += max(0.0, vn - bias * z) * inversesqrt(vv + 1e-4) * max(0.0, 1.0 - vv / (radius * radius));
  }
  gl_FragColor = vec4(vec3(clamp(1.0 - occ / float(TAPS) * (mode > 2.5 ? 12.0 : gain), 0.0, 1.0)), 1.0);
}`;
const BLUR_FRAG = DEPTH_FNS + /* glsl */ `
uniform sampler2D tAO; uniform vec2 dir; varying vec2 vUv;
void main() {
  float z0 = zAt(vUv), s = 0.0, w = 0.0;
  for (int i = -4; i <= 4; i++) { vec2 uv = vUv + dir * float(i); float zz = zAt(uv);
    float k = exp(-float(i * i) / 10.0) * max(0.0, 1.0 - abs(zz - z0) / (0.04 * z0 + 0.02)); s += texture2D(tAO, uv).r * k; w += k; }
  gl_FragColor = vec4(vec3(s / max(w, 1e-4)), 1.0);
}`;
const COMP_FRAG = DEPTH_FNS + /* glsl */ `
uniform sampler2D inputBuffer; uniform sampler2D tAO;
uniform float aoK; uniform vec3 aoCol;
uniform vec2 subj; uniform vec3 pool;   // subject screen uv; pool: x gain at subject, y darkening far from subject, z radius (uv)
uniform vec3 fg; uniform mat3 v2w; uniform float aspect;   // fg: x darkness of ground near camera, y,z: distance band as fraction of focus
uniform float focus; uniform float dbg;
varying vec2 vUv;
void main() {
  vec4 c = texture2D(inputBuffer, vUv);
  if (dbg > 0.5) { gl_FragColor = vec4(vec3(texture2D(tAO, vUv).r), 1.0); return; }
  float d = textureLod(tDepth, vUv, 0.0).x;
  vec3 col = c.rgb;
  if (d < 0.9999) {
    float ao = texture2D(tAO, vUv).r;
    // v15: no AO on paper-white faces (cards standing close together made dark purple half-faces in crowds)
    float mxc = max(c.r, max(c.g, c.b)), mnc = min(c.r, min(c.g, c.b));
    ao = mix(ao, 1.0, smoothstep(0.72, 0.85, mxc) * (1.0 - smoothstep(0.08, 0.18, mxc - mnc)));
    col *= mix(aoCol, vec3(1.0), mix(1.0, ao, aoK));
    if (fg.x > 0.0) {
      float z = zAt(vUv); vec3 P = vpos(vUv, z);
      vec3 N = normalize(cross(dFdx(P), dFdy(P))); vec3 wn = v2w * N;
      float ground = smoothstep(0.75, 0.95, abs(wn.y));
      col *= 1.0 - fg.x * ground * (1.0 - smoothstep(fg.y * focus, fg.z * focus, z));
    }
  }
  vec2 q = (vUv - subj) * vec2(aspect, 1.0);
  float e = exp(-dot(q, q) / (pool.z * pool.z));
  col *= (1.0 - pool.y) + (pool.x + pool.y) * e;
  gl_FragColor = vec4(col, c.a);
}`;
const COPY_FRAG = 'uniform sampler2D tSrc; varying vec2 vUv; void main() { gl_FragColor = texture2D(tSrc, vUv); }';

export type AOOpts = {radius: number; strength: number; bias: number; color: string; scale: number; gain: number};
export class AOPass extends Pass {
  private cam: THREE.PerspectiveCamera;
  private aoRT: THREE.WebGLRenderTarget; private blurRT: THREE.WebGLRenderTarget; private tmpRT: THREE.WebGLRenderTarget;
  private aoMat: THREE.ShaderMaterial; private blurMat: THREE.ShaderMaterial; private compMat: THREE.ShaderMaterial; private copyMat: THREE.ShaderMaterial;
  private fsScene = new THREE.Scene(); private fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); private quad: THREE.Mesh;
  private scaleK: number;
  enabledAO = true;
  constructor(camera: THREE.PerspectiveCamera, o: AOOpts) {
    super('AOPass');
    this.cam = camera; this.needsSwap = false; this.needsDepthTexture = true; this.scaleK = o.scale;
    const rt = (lin: boolean) => new THREE.WebGLRenderTarget(1, 1, {type: THREE.HalfFloatType, minFilter: lin ? THREE.LinearFilter : THREE.NearestFilter, magFilter: lin ? THREE.LinearFilter : THREE.NearestFilter, depthBuffer: false, generateMipmaps: false});
    this.aoRT = rt(true); this.blurRT = rt(true); this.tmpRT = rt(true);
    const dU = () => ({tDepth: {value: null as THREE.Texture | null}, cNear: {value: 0.1}, cFar: {value: 100}, p00: {value: 1}, p11: {value: 1}});
    const fs = (frag: string, u: Record<string, THREE.IUniform>) => new THREE.ShaderMaterial({vertexShader: FS_VERT, fragmentShader: frag, uniforms: u, depthTest: false, depthWrite: false});
    this.aoMat = fs(AO_FRAG, {...dU(), texel: {value: new THREE.Vector2()}, resAO: {value: new THREE.Vector2()}, radius: {value: o.radius}, bias: {value: o.bias}, mode: {value: 0}, gain: {value: o.gain}});
    this.blurMat = fs(BLUR_FRAG, {...dU(), tAO: {value: null}, dir: {value: new THREE.Vector2()}});
    this.compMat = fs(COMP_FRAG, {...dU(), inputBuffer: {value: null}, tAO: {value: this.aoRT.texture}, aoK: {value: o.strength}, aoCol: {value: new THREE.Color(o.color)},
      subj: {value: new THREE.Vector2(0.5, 0.5)}, pool: {value: new THREE.Vector3(0, 0, 0.5)}, fg: {value: new THREE.Vector3(0, 0.3, 0.8)}, v2w: {value: new THREE.Matrix3()}, aspect: {value: 0.5625}, focus: {value: 5}, dbg: {value: 0}});
    this.copyMat = fs(COPY_FRAG, {tSrc: {value: this.tmpRT.texture}});
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.aoMat); this.quad.frustumCulled = false; this.fsScene.add(this.quad);
  }
  /** per frame: AO strength, subject light pool, foreground ground shade */
  set debug(v: number) { this.compMat.uniforms.dbg.value = v > 0 ? 1 : 0; this.aoMat.uniforms.mode.value = Math.max(0, v - 1); }
  set(o: {strength?: number; subj?: THREE.Vector2; pool?: [number, number, number]; fg?: [number, number, number]; focus?: number; radius?: number}) {
    const u = this.compMat.uniforms;
    if (o.strength !== undefined) u.aoK.value = o.strength;
    if (o.subj) (u.subj.value as THREE.Vector2).copy(o.subj);
    if (o.pool) (u.pool.value as THREE.Vector3).set(...o.pool);
    if (o.fg) (u.fg.value as THREE.Vector3).set(...o.fg);
    if (o.focus !== undefined) u.focus.value = o.focus;
    if (o.radius !== undefined) this.aoMat.uniforms.radius.value = o.radius;
  }
  override setDepthTexture(t: THREE.Texture) { for (const m of [this.aoMat, this.blurMat, this.compMat]) m.uniforms.tDepth.value = t; }
  override setSize(w: number, h: number) {
    const aw = Math.max(1, Math.round(w * this.scaleK)), ah = Math.max(1, Math.round(h * this.scaleK));
    this.aoRT.setSize(aw, ah); this.blurRT.setSize(aw, ah); this.tmpRT.setSize(w, h);
    (this.aoMat.uniforms.texel.value as THREE.Vector2).set(1 / w, 1 / h); (this.aoMat.uniforms.resAO.value as THREE.Vector2).set(aw, ah);
    this.compMat.uniforms.aspect.value = w / h;
  }
  override render(renderer: THREE.WebGLRenderer, inputBuffer: THREE.WebGLRenderTarget) {
    const cam = this.cam, e = cam.projectionMatrix.elements, ac = renderer.autoClear; renderer.autoClear = false;
    for (const m of [this.aoMat, this.blurMat, this.compMat]) { const u = m.uniforms; u.cNear.value = cam.near; u.cFar.value = cam.far; u.p00.value = e[0]; u.p11.value = e[5]; }
    (this.compMat.uniforms.v2w.value as THREE.Matrix3).setFromMatrix4(cam.matrixWorld);
    const draw = (m: THREE.ShaderMaterial, t: THREE.WebGLRenderTarget | null) => { this.quad.material = m; renderer.setRenderTarget(t); renderer.render(this.fsScene, this.fsCam); };
    if (this.enabledAO) {
      draw(this.aoMat, this.aoRT);
      if (this.aoMat.uniforms.mode.value > 0) { this.compMat.uniforms.inputBuffer.value = inputBuffer.texture; draw(this.compMat, this.tmpRT); draw(this.copyMat, inputBuffer); renderer.autoClear = ac; return; }
      const aw = this.aoRT.width, ah = this.aoRT.height;
      this.blurMat.uniforms.tAO.value = this.aoRT.texture; (this.blurMat.uniforms.dir.value as THREE.Vector2).set(1.5 / aw, 0); draw(this.blurMat, this.blurRT);
      this.blurMat.uniforms.tAO.value = this.blurRT.texture; (this.blurMat.uniforms.dir.value as THREE.Vector2).set(0, 1.5 / ah); draw(this.blurMat, this.aoRT);
    }
    const k = this.compMat.uniforms.aoK.value; if (!this.enabledAO) this.compMat.uniforms.aoK.value = 0;
    this.compMat.uniforms.inputBuffer.value = inputBuffer.texture;
    draw(this.compMat, this.tmpRT);
    draw(this.copyMat, this.renderToScreen ? null : inputBuffer);
    this.compMat.uniforms.aoK.value = k; renderer.autoClear = ac;
  }
  override dispose() { this.aoRT.dispose(); this.blurRT.dispose(); this.tmpRT.dispose(); for (const m of [this.aoMat, this.blurMat, this.compMat, this.copyMat]) m.dispose(); }
}

// ---------------------------------------------------------------- COLOUR v2 (review_colour/COLOUR_REPORT in LOOK_GUIDE.md)
// Display-referred colour shaping after tone mapping, before the grade. Works on BT.709 chroma (Cb, Cr) of the sRGB-encoded image:
//  - vibrance: saturation gain that peaks on mid-chroma colours (painted walls, awnings, cars) and fades to 0 on near-neutrals
//    (white heads, sidewalk, creams stay clean, no tint pumping) and on already dense colours (no clipping)
//  - hue gains: separate saturation for cool (teal..blue), warm (orange..yellow), red, pink/magenta and green families, so the
//    palette gets an orange-vs-teal structure instead of uniformly louder candy colours
//  - highlight protection: gains fade out above luma `hi` so whites stay white
// Uniforms (§ K28 LOOK_COLOUR): vib = [amount, chroma full-gain from, chroma fade start, chroma fade end],
// hue = [cool, warm, red, pink], hue2 = [green, highlight fade start, -, -]
const COLOUR_FRAG = /* glsl */ `
uniform vec4 cvVib;
uniform vec4 cvHue;
uniform vec4 cvHue2;
vec3 cvEnc(vec3 c) { c = clamp(c, 0.0, 1.0); return mix(c * 12.92, 1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, step(vec3(0.0031308), c)); }
vec3 cvDec(vec3 c) { return mix(c / 12.92, pow((c + 0.055) / 1.055, vec3(2.4)), step(vec3(0.04045), c)); }
float cvWin(float h, float c, float w) { float d = abs(mod(h - c + 540.0, 360.0) - 180.0); return 1.0 - smoothstep(0.0, w, d); }
void mainImage(const in vec4 inputColor, const in vec2 uv, out vec4 outputColor) {
  vec3 s = cvEnc(inputColor.rgb);
  float y = dot(s, vec3(0.2126, 0.7152, 0.0722));
  float cb = (s.b - y) / 1.8556, cr = (s.r - y) / 1.5748;
  float ch = length(vec2(cb, cr));
  float h = mod(degrees(atan(cr, cb)) + 360.0, 360.0);   // 0 blue, ~50 magenta, ~103 red, ~138 orange, ~175 yellow, ~230 green, ~283 cyan, ~325 sky blue
  float wc = smoothstep(0.012, cvVib.y, ch) * (1.0 - smoothstep(cvVib.z, cvVib.w, ch));   // 0 on neutrals and dense colours
  float hl = 1.0 - smoothstep(cvHue2.y, 1.0, y);
  float g = cvVib.x;
  g += cvHue.x * cvWin(h, 318.0, 62.0);   // cool: cyan .. sky .. blue
  g += cvHue.y * cvWin(h, 148.0, 40.0);   // warm: orange .. golden yellow
  g += cvHue.z * cvWin(h, 104.0, 26.0);   // red
  g += cvHue.w * cvWin(h, 50.0, 38.0);    // pink / magenta / violet
  g += cvHue2.x * cvWin(h, 228.0, 40.0);  // green
  vec3 o = vec3(y) + (s - vec3(y)) * (1.0 + g * wc * hl);
  outputColor = vec4(cvDec(clamp(o, 0.0, 1.0)), inputColor.a);
}`;
export type ColourOpts = {vib: [number, number, number, number]; hue: [number, number, number, number]; hue2: [number, number]};
export class ColourEffect extends Effect {
  constructor(o: ColourOpts) {
    super('ColourEffect', COLOUR_FRAG, {blendFunction: BlendFunction.NORMAL, uniforms: new Map<string, THREE.Uniform>([
      ['cvVib', new THREE.Uniform(new THREE.Vector4(...o.vib))], ['cvHue', new THREE.Uniform(new THREE.Vector4(...o.hue))], ['cvHue2', new THREE.Uniform(new THREE.Vector4(o.hue2[0], o.hue2[1], 0, 0))]])});
  }
  set(o: ColourOpts) {
    (this.uniforms.get('cvVib')!.value as THREE.Vector4).set(...o.vib); (this.uniforms.get('cvHue')!.value as THREE.Vector4).set(...o.hue);
    (this.uniforms.get('cvHue2')!.value as THREE.Vector4).set(o.hue2[0], o.hue2[1], 0, 0);
  }
}
```

## K30 — ricks-clips-studio/code/src/engine/render/Video.tsx

```text
// "The shopping cart nobody would touch" - Ricks-Clips-style short (formula C). v1: no voice, estimated word timings.
import '@fontsource/archivo-black/400.css';
import React, {useEffect, useMemo, useState} from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig, Audio, staticFile, delayRender, continueRender, getInputProps} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {EffectComposer} from '@react-three/postprocessing';
import {BlendFunction, BloomEffect, NoiseEffect, ToneMappingEffect, ToneMappingMode} from 'postprocessing';
import * as THREE from 'three';
import {InkPass, GradeEffect, GradeParams, LensBlur} from '../look/ink';
import {LOOK_LIGHT, LOOK_FOG, LOOK_CHAR_TINT, LOOK_HALO, LOOK_GRADE, LOOK_BLACK, LOOK_BLOOM, LOOK_NOISE, LOOK_DOF, LOOK_BG, LOOK_PREM, LOOK_COLOUR, todAt, X, XV} from '../look/look';
import {AOPass, PREM, ColourEffect} from '../look/premium';
import {TOTAL, shotAt, type V3, warp} from '../core/clock';
import {stage, velocities} from '../core/staging';
import {camAt, applyCam, flashAt, Cam} from '../camera/camera';
import {Character, setCharTint} from '../chars/rig';
import {setFaceLight, sunOffset} from '../chars/faceLight';   // engine v2: face light (no-op in the lite tier)
import {WORDS, CAPS} from '@story/timeline';
import {INTERIOR} from '@story/look';
import {AUDIO, SetBefore, SetAfter, useSetData} from '@story/set';
import {moodAt} from '../kits/grocery/store';
export {TOTAL};
const plane = new THREE.PlaneGeometry(1, 1);

// <CAM>  camera v3 lives in ./§ K08 (subject-driven framing solver, real-time clock, shot list in SHOTLIST.md)
const Rig: React.FC<{c: Cam}> = ({c}) => {
  const {camera} = useThree(); applyCam(camera as THREE.PerspectiveCamera, c);
  return null;
};
// </CAM>

// ---------- mood: 0 = warm store, 1 = blue night (day 3 + dust) ----------

// ---------- lights ----------
const col = (h: string) => new THREE.Color(h);
const mix = (a: string, b: string, k: number) => col(a).lerp(col(b), k);
const glowTex = (() => { if (typeof document === 'undefined') return null as any; const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d')!;
  const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(0.35, 'rgba(255,255,255,0.45)'); r.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = r; g.fillRect(0, 0, 128, 128); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const shaftTex = (() => { if (typeof document === 'undefined') return null as any; const c = document.createElement('canvas'); c.width = 64; c.height = 256; const g = c.getContext('2d')!;
  const v = g.createLinearGradient(0, 0, 0, 256); v.addColorStop(0, 'rgba(255,255,255,0.9)'); v.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = v; g.fillRect(0, 0, 64, 256);
  g.globalCompositeOperation = 'destination-in'; const h = g.createLinearGradient(0, 0, 64, 0); h.addColorStop(0, 'rgba(0,0,0,0)'); h.addColorStop(0.5, 'rgba(0,0,0,1)'); h.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = h; g.fillRect(0, 0, 64, 256);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const LAMPS: V3[] = [[0, 2.95, -10], [0, 2.95, -6], [0, 2.95, -2], [0, 2.95, 1.5]];

const Lights: React.FC<{f: number; extra: string[]; at: THREE.Vector3}> = ({f, extra, at}) => {
  const k = moodAt(f), spotT = useMemo(() => new THREE.Object3D(), []), keyT = useMemo(() => new THREE.Object3D(), []), poolT = useMemo(() => new THREE.Object3D(), []);
  const sh = shotAt(f), wk = !!INTERIOR && INTERIOR.shots.includes(sh.name), ox = wk ? INTERIOR.centre[0] : Math.max(-40, Math.min(40, at.x)), oz = wk ? INTERIOR.centre[1] : Math.max(2, Math.min(16, at.z));
  const sw = extra.includes('sunsweep') ? (sh.t - 0.5) * 2 : 0;   // time-lapse: the sun swings across the street
  const P = LOOK_PREM, IN = wk ? P.interior : null;   // PREMIUM: the workshop is an interior lit by its practical lamp
  keyT.position.set(ox, 0, oz); poolT.position.set(...(IN ? INTERIOR.pool : [2.6, 0, 2.7]) as V3);
  const L0 = LOOK_LIGHT[todAt(f)];   // LOOK rig
  const L = {...L0, hemiI: L0.hemiI * XV('fill', 1), ambI: L0.ambI * XV('fill', 1), sunI: L0.sunI * XV('sun', 1)};   // XV: A/B overrides only
  { const ev = XV('ev', 1); L.sunI *= ev; L.hemiI *= ev; L.ambI *= ev; L.rimI *= ev; L.bounceI *= ev; }
  if (IN) { L.sunI *= IN.sun; L.hemiI *= IN.sky; L.ambI *= IN.amb; L.rimI *= IN.rim; }
  // PREMIUM shadows: the light sits P.shadow.dist m away along the sun direction and its shadow camera covers +-extent m, so
  // off-screen buildings / awnings / cars throw their shadows into the frame (v4: dist 0 = 13 m, +-11 m)
  const SH = P.shadow.extent, SM = P.shadow.mapSize;
  const sunD = sunOffset(L.sunOff, sw); PREM.premSunDir.value.copy(sunD).normalize();
  const sd = PREM.premSunDir.value, sunP: V3 = P.shadow.dist > 0 ? [ox + sd.x * P.shadow.dist, sd.y * P.shadow.dist, oz + sd.z * P.shadow.dist] : [ox + sunD.x, sunD.y, oz + sunD.z];
  const sun = mix(L.sun, '#6d86e8', k), amb = mix(L.amb, '#4a62c8', k);
  const spot = extra.includes('spot') || extra.includes('spot2');
  spotT.position.set(...(extra.includes('spot2') ? [1.2, 0, 1.2] as V3 : [0, 0, 1.2] as V3));
  return (<>
    <primitive object={spotT} /><primitive object={keyT} /><primitive object={poolT} />
    <ambientLight intensity={L.ambI + 0.3 * k} color={amb} />
    {/* sky = warm, floor bounce = teal tile / blue at night */}
    <hemisphereLight args={[mix(L.skyFill, '#4a62c0', k), mix(L.groundFill, '#141c40', k), L.hemiI + 0.1 * k]} />
    {/* key: high warm sun (open roof, so the facade only shades the front strip) */}
    <directionalLight position={sunP} target={keyT} intensity={L.sunI - 1.8 * k} color={sun} castShadow shadow-mapSize={[SM, SM]}
      shadow-camera-left={-SH} shadow-camera-right={SH} shadow-camera-top={SH} shadow-camera-bottom={-SH} shadow-camera-near={1} shadow-camera-far={P.shadow.far} shadow-bias={-0.0004} shadow-normalBias={0.03} shadow-radius={L.shadowRadius} />
    {/* rim / back light: cool in the day, ice-blue at night */}
    <directionalLight position={[ox - 4, 4, oz - 9]} intensity={L.rimI + 0.35 * k} color={mix(L.rim, '#7fa0ff', k)} />
    {/* warm bounce from the floor side facing the camera */}
    <directionalLight position={[0, -2, 6]} intensity={L.bounceI * (1 - k)} color={L.bounce} />
    {spot && <spotLight position={[0.3, 3.4, 1.6]} target={spotT} angle={0.38} penumbra={0.9} intensity={70} color={'#fff0d4'} castShadow shadow-bias={-0.0004} />}
    {/* practical lamp pool for the blue evening */}
    {k > 0.02 && <spotLight position={[2.6, 3.0, 2.3]} target={poolT} angle={0.62} penumbra={1} decay={1.6} distance={9} intensity={22 * k} color={'#ffb35e'} />}
    {k > 0.02 && <pointLight position={[2.6, 2.6, 4.6]} intensity={4 * k} distance={7} color={'#7f9cff'} />}
    {k < 0.98 && <pointLight position={[0, 2.8, 1.5]} intensity={5 * (1 - k)} distance={9} color={'#ffcf8a'} />}
    {wk && !IN && <pointLight position={INTERIOR.warm} intensity={14} distance={9} decay={1.4} color={'#ffd9a0'} />}
    {IN && <spotLight position={INTERIOR.lamp} target={poolT} angle={0.95} penumbra={0.85} intensity={IN.lamp} distance={8} decay={1.5} color={'#ffcf8a'} castShadow shadow-bias={-0.0004} shadow-radius={4} />}
    {IN && <pointLight position={INTERIOR.lampPt} intensity={4} distance={5} decay={1.6} color={'#ffcf8a'} />}
    {/* COLOUR v2: cool daylight from the street side of the workshop (complementary to the warm lamp pool) */}
    {IN && IN.cool > 0 && <pointLight position={INTERIOR.cool} intensity={IN.cool} distance={8} decay={1.4} color={'#8eaaf0'} />}
  </>);
};

// ---------- fx: contact shadows, character halos, lamp glows, light shafts ----------
const addMat = (c: string, o: number, map: THREE.Texture) => new THREE.MeshBasicMaterial({color: c, map, transparent: true, opacity: o, depthWrite: false, blending: THREE.AdditiveBlending, fog: false});
const FX: React.FC<{f: number; people: {p: V3}[]; carts: {p: V3}[]; cam: THREE.Vector3}> = ({f, people, carts, cam}) => {
  const k = moodAt(f);
  const mats = useMemo(() => ({
    contact: new THREE.MeshBasicMaterial({color: '#0a0818', map: glowTex, transparent: true, opacity: 0.6, depthWrite: false, fog: false}),
    halo: addMat('#ffffff', 0.2, glowTex), lamp: addMat('#ffffff', 0.8, glowTex), shaft: addMat('#ffffff', 0.1, shaftTex),
  }), []);
  const H = LOOK_HALO[todAt(f)]; mats.halo.color.set(mix(H.color, '#7f9cff', k)); mats.halo.opacity = H.opacity + 0.1 * k;   // LOOK
  mats.lamp.color.set(mix('#ffd490', '#ffb060', k)); mats.lamp.opacity = 0.5 + 0.2 * k;
  mats.shaft.color.set(mix('#ffe0a8', '#6f8cff', k)); mats.shaft.opacity = 0.11 * (1 - k);
  mats.contact.opacity = 0.55 + 0.1 * k;
  const ry = (p: V3) => Math.atan2(cam.x - p[0], cam.z - p[2]);
  return (<>
    {carts.map((c, i) => <mesh key={'c' + i} geometry={plane} material={mats.contact} rotation={[-Math.PI / 2, 0, 0]} position={[c.p[0], 0.008, c.p[2]]} scale={[1.0, 0.7, 1]} renderOrder={1} />)}
    {people.map((p, i) => <group key={'p' + i}>
      <mesh geometry={plane} material={mats.contact} rotation={[-Math.PI / 2, 0, 0]} position={[p.p[0], 0.009, p.p[2]]} scale={[0.95, 0.55, 1]} renderOrder={1} />
      <mesh geometry={plane} material={mats.halo} rotation={[0, ry(p.p), 0]} position={[p.p[0] - Math.sin(ry(p.p)) * 0.12, 0.95, p.p[2] - Math.cos(ry(p.p)) * 0.12]} scale={[1.7, 2.3, 1]} renderOrder={-1} />
    </group>)}
    {LAMPS.map((l, i) => <mesh key={'l' + i} geometry={plane} material={mats.lamp} position={[l[0], l[1] - 0.12, l[2] + 0.2]} rotation={[0, ry(l), 0]} scale={1.3} />)}
    {[[-0.9, -3], [0.7, -7], [0.2, 0]].map(([x, z], i) => <mesh key={'s' + i} geometry={plane} material={mats.shaft} position={[x, 1.8, z]} rotation={[0, 0.5, 0.28]} scale={[0.9, 4, 1]} />)}
  </>);
};

// ---------- post ----------
const GRADE_DAY: GradeParams = {ky: [0.02, 0.11, 0.25, 0.52, 0.8, 0.94, 1], sat: [1.05, 1.16, 1.0], tintS: [0.022, -0.012], tintM: [0.0, 0.006], tintH: [-0.012, 0.014], vig: [0.3, 0.42]};
const GRADE_NIGHT: GradeParams = {ky: [0.02, 0.1, 0.25, 0.5, 0.78, 0.93, 1], sat: [1.1, 1.0, 0.85], tintS: [0.05, -0.02], tintM: [0.045, -0.02], tintH: [0.015, 0.0], vig: [0.42, 0.36]};
const GRADE = GRADE_DAY;
// DOF (v3): LensBlur from src/v3 after the ink pass; focus = view distance to the current camera subject, blur at
// infinity by shot size (CU 28 px .. WS 7 px @1080), so subjects are sharp and background signs go soft.
const _sv = new THREE.Vector3();
const Post: React.FC<{k: number; focus: number; cInf: number; tod: ReturnType<typeof todAt>; anchor: THREE.Vector3}> = ({k, focus, cInf, tod, anchor}) => {
  const {camera, scene} = useThree();
  const fx = useMemo(() => {
    const b = new BloomEffect({blendFunction: BlendFunction.ADD, intensity: LOOK_BLOOM.intensity, luminanceThreshold: LOOK_BLOOM.threshold, luminanceSmoothing: LOOK_BLOOM.smoothing, mipmapBlur: true, levels: 6, radius: LOOK_BLOOM.radius});   // LOOK
    const g = new GradeEffect(LOOK_GRADE.day, 1); g.black = LOOK_BLACK;
    const n = new NoiseEffect({blendFunction: BlendFunction.OVERLAY, premultiply: true}); n.blendMode.opacity.value = LOOK_NOISE;
    const tm = X('agx') ? ToneMappingMode.AGX : X('aces') ? ToneMappingMode.ACES_FILMIC : X('reinhard') ? ToneMappingMode.REINHARD2 : ToneMappingMode.NEUTRAL;
    const A = LOOK_PREM.ao, ao = new AOPass(camera as THREE.PerspectiveCamera, {radius: XV('aor', A.radius), strength: XV('ao', A.strength), bias: 0.004, color: A.color, scale: A.scale, gain: XV('aog', A.gain)});
    const cv = LOOK_COLOUR ? new ColourEffect(LOOK_COLOUR.day) : null;   // COLOUR v2 hue-aware vibrance (null = v5)
    return {ao, ink: new InkPass(scene, camera as THREE.PerspectiveCamera), bloom: b, tone: new ToneMappingEffect({mode: tm}), grade: g, noise: n, lens: new LensBlur({maxCoC: 18, nearScale: 1.1}), cv};
  }, [camera, scene]);
  fx.lens.focus = Math.max(0.3, focus); fx.lens.cInf = cInf * LOOK_DOF.cInfScale; fx.lens.farDim = 0.08;
  { const G = LOOK_GRADE[tod]; fx.grade.set({...G, sat: [G.sat[0], G.sat[1], XV('hsat', G.sat[2])]}, GRADE_NIGHT, k); } fx.bloom.intensity = LOOK_BLOOM.intensity + 0.25 * k;   // LOOK
  // PREMIUM experiments (values move to § K28 once chosen)
  const P = LOOK_PREM;
  PREM.premCookie.value.x = XV('cookie', P.cookie.strength); PREM.premCookie.value.y = XV('ck', P.cookie.tile); PREM.premMacro.value.x = XV('macro', P.macro); PREM.premMacro.value.w = XV('macroh', P.macroGround); PREM.premGround.value.x = XV('ground', P.ground);
  fx.ao.enabledAO = XV('ao', P.ao.strength) > 0; fx.ao.debug = XV('aodbg', 0);
  { camera.updateMatrixWorld(); _sv.copy(anchor).project(camera); }   // subject light pool follows the camera subject on screen
  fx.ao.set({subj: new THREE.Vector2(_sv.x * 0.5 + 0.5, _sv.y * 0.5 + 0.5), pool: [XV('pool', P.pool.gain), XV('edge', P.pool.edge), XV('poolr', P.pool.radius)], fg: [XV('fg', 0), 0.35, 0.85], focus});
  fx.bloom.luminanceMaterial.threshold = XV('bt', LOOK_BLOOM.threshold); fx.bloom.intensity *= XV('bi', 1);
  fx.ink.set(P.ink);
  if (fx.cv && LOOK_COLOUR) fx.cv.set(LOOK_COLOUR[tod]);
  if (X('nograde')) fx.grade.amount = 0; if (X('nolens')) fx.lens.cInf = 0; if (X('nonoise')) fx.noise.blendMode.opacity.value = 0; if (X('nobloom')) fx.bloom.intensity = 0;
  useEffect(() => () => { fx.ink.dispose(); fx.lens.dispose(); fx.ao.dispose(); }, [fx]);
  return useMemo(() => (
    <EffectComposer multisampling={4}>
      <primitive object={fx.ao} dispose={null} /><primitive object={fx.bloom} dispose={null} />{!X('noink') && <primitive object={fx.ink} dispose={null} />}
      <primitive object={fx.lens.pre} dispose={null} /><primitive object={fx.lens.main} dispose={null} />
      {!X('notone') && <primitive object={fx.tone} dispose={null} />}{fx.cv && !X('nocolour') && <primitive object={fx.cv} dispose={null} />}<primitive object={fx.grade} dispose={null} /><primitive object={fx.noise} dispose={null} />
    </EffectComposer>), [fx]);
};

// ---------- captions (matched to Ricks Clips: 1-3 words, lowercase, white heavy + black outline, ~74px@1080 ascender 54px, centre 70 % height, hard swap) ----------
const Caption: React.FC<{f: number; width: number; height: number}> = ({f, width, height}) => {
  const t = f / 30; let ci = -1;
  for (let i = 0; i < CAPS.length; i++) if (WORDS[CAPS[i][0]][1] <= t) ci = i;
  if (ci < 0) return null;
  const [a, b] = CAPS[ci], end = WORDS[b][2] + 0.6, next = CAPS[ci + 1] ? WORDS[CAPS[ci + 1][0]][1] : 1e9;
  if (t > Math.min(end, next)) return null;
  const txt = WORDS.slice(a, b + 1).map((w) => w[0]).join(' ').replace(/["\u201d\u201c]/g, '').toLowerCase();
  const k = width / 1080;
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: height * 0.703, transform: 'translateY(-50%)', textAlign: 'center',
      fontFamily: '"Archivo Black", Impact, sans-serif', fontSize: 74 * k, lineHeight: 1.1, color: '#fff', letterSpacing: 0.5 * k,
      WebkitTextStroke: `${11 * k}px #000`, paintOrder: 'stroke fill', textShadow: `0 ${4 * k}px 0 rgba(0,0,0,.5)`, padding: `0 ${50 * k}px`}}>{txt}</div>
  );
};

// ---------- main ----------
const fontsReady = typeof document !== 'undefined' ? document.fonts.load('400 80px "Archivo Black"').then(() => document.fonts.ready) : Promise.resolve();
/** the composition every video renders (story = @story) */
export const Video: React.FC = () => {
  const f = useCurrentFrame(), {width, height} = useVideoConfig();
  const [ready, setReady] = useState(false);
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => { fontsReady.then(() => { setReady(true); continueRender(h); }); }, [h]);
  if (!ready) return null;
  return <Inner f={warp(f / 30) * 30} rt={f / 30} width={width} height={height} />;
};
const Inner: React.FC<{f: number; rt: number; width: number; height: number}> = ({f, rt, width, height}) => {
  const d = useSetData(), st = stage(f), cc = camAt(rt), cam = cc.p, k = moodAt(f), fl = flashAt(rt), vel = velocities(f, st);
  const tod = todAt(f), FG = LOOK_FOG[tod];   // LOOK
  setCharTint(new THREE.Color(LOOK_CHAR_TINT[tod]).lerp(new THREE.Color('#a3aedb'), k));
  { const sh = shotAt(f), sw = st.extra.includes('sunsweep') ? (sh.t - 0.5) * 2 : 0; setFaceLight(tod, k, sunOffset(LOOK_LIGHT[tod].sunOff, sw)); }   // engine v2
  const bg = new THREE.Color(LOOK_BG[tod]).lerp(new THREE.Color('#1a2350'), k), fogC = new THREE.Color(FG.color).lerp(new THREE.Color('#1a2350'), k);
  const voice = (getInputProps() as any).voice !== false;
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      {voice && AUDIO.voice && <Audio src={staticFile(AUDIO.voice)} />}
      {AUDIO.bed && <Audio src={staticFile(AUDIO.bed)} />}
      <div style={{position: 'absolute', inset: 0, filter: cc.blur > 0.5 ? `blur(${cc.blur}px)` : undefined, transform: cc.blur > 0.5 ? `scale(${1 + cc.blur * 0.004})` : undefined}}>
      <ThreeCanvas width={width} height={height} shadows="percentage" gl={{antialias: false}} camera={{fov: 38, near: 0.05, far: 450}}>
        <color attach="background" args={[bg]} />
        {!X('nofog') && <fog attach="fog" args={[fogC, FG.near, FG.far]} />}
        <Rig c={cc} />
        <Lights f={f} extra={st.extra} at={cc.anchor} />
        <SetBefore d={d} f={f} st={st} cam={cam} vel={vel} tod={tod} />
        {st.people.map((p, i) => (!p.bg || Math.abs(p.p[0] - cam.x) < 32) && <Character key={i} c={p} f={f} cam={cam} vel={vel[i]} />)}
        <SetAfter d={d} f={f} st={st} cam={cam} vel={vel} tod={tod} />
        <FX f={f} people={st.people} carts={st.carts} cam={cam} />
        <Post k={k} focus={cc.focus} cInf={cc.cInf} tod={tod} anchor={cc.anchor} />
      </ThreeCanvas>
      </div>
      {fl > 0 && <AbsoluteFill style={{backgroundColor: '#fff', opacity: fl}} />}
      <Caption f={f} width={width} height={height} />
    </AbsoluteFill>
  );
};
```

## K31 — ricks-clips-studio/code/src/engine/tools/align.py

```text
import sys, json, wave
from pocketsphinx import Decoder, Config
text = sys.argv[2]
words = [w.strip('.,…?!').lower().replace("nvidia's","nvidias") for w in text.split()]
d = Decoder(lm=None, samprate=16000, loglevel='FATAL')
# add unknown words to dict
for w in set(words):
    if d.lookup_word(w) is None:
        prons = {'nvidias':'EH N V IH D IY AH Z','ai':'EY AY'}
        d.add_word(w, prons.get(w, 'AH'), True)
d.set_align_text(' '.join(words))
with wave.open(sys.argv[1],'rb') as f: raw = f.readframes(f.getnframes())
d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
d.set_alignment(); d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
out=[]
for seg in d.get_alignment():
    if seg.name in ('<s>','</s>','<sil>'): continue
    out.append({'w':seg.name,'s':round(seg.start/100,2),'e':round((seg.start+seg.duration)/100,2)})
json.dump(out, open(sys.argv[3],'w'), indent=0); print(len(out), out[:3], out[-2:])
```

## K32 — ricks-clips-studio/code/src/engine/tools/camdbg.ts

```text
import {camAt} from '../camera/camera';
for (const t of process.argv.slice(2).map(Number)) { const c = camAt(t); console.log(t.toFixed(2), c.key, 'cam', c.p.toArray().map((v) => v.toFixed(1)).join(','), 'anchor', c.anchor.toArray().map((v) => v.toFixed(1)).join(','), 'd', c.p.distanceTo(c.anchor).toFixed(1), 'fov', c.fov.toFixed(0)); }
```

## K33 — ricks-clips-studio/code/src/engine/tools/estimate_timeline.py

```text
#!/usr/bin/env python3
"""Placeholder timeline from a script, BEFORE there is a voice recording (version 1 of a video).
Script lines look like `[shot] words words.` (one staging beat per [shot]). Word durations are estimated from syllables.
  python3 src/engine/tools/§ K33 src/videos/<id>/script.txt src/videos/<id>/§ K47 [syllables_per_second]
When the voice exists, replace this with § K38 (real word timings)."""
import re, sys, json

SPOKEN = {'743,801': 'seven forty three eight oh one', '1920': 'nineteen twenty'}

def syl(w):
    w = SPOKEN.get(w.strip('.,:"'), w); n = 0
    for t in w.lower().split():
        t = re.sub(r'[^a-z]', '', t)
        n += max(1, len(re.findall(r'[aeiouy]+', t)) - (1 if t.endswith('e') and len(t) > 3 and not t.endswith('le') else 0))
    return n

src, dst = sys.argv[1], sys.argv[2]
SPS = float(sys.argv[3]) if len(sys.argv) > 3 else 6.1
words = []
for line in open(src).read().strip().splitlines():
    m = re.match(r'\[(\w+)\]\s*(.*)', line.strip())
    if not m: continue
    name, txt = m.groups()
    for t in txt.split(): words.append([t, name])
t = 0.15; W = []; start = {}
for w, name in words:
    if name not in start: start[name] = round(t, 3)
    d = max(0.16, syl(w) / SPS); W.append([w, round(t, 3), round(t + d, 3)]); t += d
    if re.search(r'[.!?]"?$', w): t += 0.3
    elif re.search(r'[,:]"?$', w): t += 0.14
end = round(W[-1][2] + 0.3, 2)
caps = []; a = 0
for i, (w, _, _) in enumerate(W):
    n = i - a + 1
    if re.search(r'[.,:!?]"?$', w) or n == 3 or i == len(W) - 1 or (n == 2 and len(w) > 8): caps.append([a, i]); a = i + 1
ss = {k: int(round(v * 30)) for k, v in start.items()}
open(dst, 'w').write(f"""// ESTIMATED word timings (no voice yet): {len(W)} words, {end:.2f} s, {len(W) / W[-1][2]:.2f} words/s. Made by § K33.
// With a real voice: python3 src/engine/tools/§ K38 script.txt words.json <voice.wav> § K47
export const FPS = 30;
export const WORDS: [string, number, number][] = {json.dumps(W)};
export const CAPS: [number, number][] = {json.dumps(caps)};
export const SHOT_START: Record<string, number> = {json.dumps(ss)};
export const SHOT_REAL: Record<string, number> = {json.dumps(start)};
export const WORDS_REAL = WORDS;
export const END_REAL = {end};
export const VOICE_END = {end};
export const OLD_TOTAL = Math.ceil(VOICE_END * 30);
export const WARP: [number, number][] = [[0, 0], [{end}, {end}]];
export const warp = (t: number) => t;
""")
print(len(W), 'words', end, 's'); print(json.dumps(start))
```

## K34 — ricks-clips-studio/code/src/engine/tools/sbs.py

```text
# usage: python3 § K34 out.jpg --ours a.jpg b.jpg --ref r1.jpg r2.jpg   (side-by-side sheet, 480 px tall)
import sys; from PIL import Image, ImageDraw
a=sys.argv; out=a[1]; i=a.index('--ours'); j=a.index('--ref')
ours=a[i+1:j]; refs=a[j+1:]
ims=[(Image.open(p).convert('RGB'),'OURS') for p in ours]+[(Image.open(p).convert('RGB'),'REF') for p in refs]
ims=[(im.resize((int(im.width*480/im.height),480)),t) for im,t in ims]
S=Image.new('RGB',(sum(im.width for im,_ in ims),500),'black'); x=0; d=ImageDraw.Draw(S)
for im,t in ims: S.paste(im,(x,20)); d.text((x+6,4),t,fill='white'); x+=im.width
S.save(out)
```

## K35 — ricks-clips-studio/code/src/engine/tools/sheet.py

```text
#!/usr/bin/env python3
"""§ K40 tool: watch a whole render without watching it in real time.
usage: python3 § K35 <video.mp4> <outdir> [every=0.5]
 -> outdir/sheet_NN.jpg  contact sheets (5x4 thumbnails, one every `every` s, timestamp burned in)
 -> outdir/motion.txt    frame-to-frame change per 1/10 s: CUT (hard change), POP (sudden local change = something
                         appears / jumps inside a take), FREEZE (> 1 s with no motion)"""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]; every = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
os.makedirs(out, exist_ok=True)
def frames(fps, w):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'fps={fps},scale={w}:-2', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    h = None
    while True:
        if h is None:
            info = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src]).decode().split(',')
            h = int(round(int(info[1]) * w / int(info[0]) / 2) * 2)
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3: break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)
th = list(frames(1 / every, 180)); n = 20
for s in range(0, len(th), n):
    chunk = th[s:s + n]; h, w = chunk[0].shape[:2]; im = Image.new('RGB', (5 * w, 4 * h), 'black'); d = ImageDraw.Draw(im)
    for k, f in enumerate(chunk):
        x, y = (k % 5) * w, (k // 5) * h; im.paste(Image.fromarray(f), (x, y)); d.rectangle([x, y, x + 46, y + 14], fill='black'); d.text((x + 2, y + 1), f'{(s + k) * every:.1f}s', fill='yellow')
    im.save(f'{out}/sheet_{s // n:02d}.jpg', quality=85)
mv = [f.astype(np.int16) for f in frames(30, 72)]
g = np.array([0.0] + [np.abs(mv[i] - mv[i - 1]).mean() for i in range(1, len(mv))])
loc = np.array([0.0] + [(np.abs(mv[i] - mv[i - 1]).mean(axis=2) > 50).mean() for i in range(1, len(mv))])
lines, still = [], 0
for i in range(2, len(g) - 2):
    nb = np.median(np.r_[g[max(1, i - 4):i], g[i + 1:i + 5]]); nl = np.median(np.r_[loc[max(1, i - 4):i], loc[i + 1:i + 5]])
    t = i / 30
    if g[i] > 18 and g[i] > 3 * nb + 4: lines.append(f'{t:6.2f}s CUT    change {g[i]:.0f} (around {nb:.0f})')
    elif loc[i] > 0.01 and loc[i] > 4 * nl + 0.006 and g[i] < 3 * nb + 4: lines.append(f'{t:6.2f}s POP    {loc[i] * 100:.1f}% of the frame jumped in one frame')
    still = still + 1 if g[i] < 0.3 else 0
    if still == 30: lines.append(f'{t - 1:6.2f}s FREEZE no motion for 1 s')
open(f'{out}/motion.txt', 'w').write('\n'.join(lines) + '\n'); print(len(th), 'thumbs,', len(lines), 'motion notes ->', out)
```

## K36 — ricks-clips-studio/code/src/engine/tools/stills.mjs

```text
// usage: node § K36 <projectDir> <entry> <compId> <outDir> <frames comma> [envVIDEO]
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import path from 'path'; import fs from 'fs';
const [dir, entry, id, out, frames] = process.argv.slice(2);
fs.mkdirSync(out, {recursive: true});
const webpackOverride = (await import(path.join(dir, 'webpack.mjs'))).default;
const serveUrl = await bundle({entryPoint: path.join(dir, entry), webpackOverride});
const opts = {browserExecutable: '/usr/bin/google-chrome', chromeMode: 'chrome-for-testing', chromiumOptions: {gl: 'swangle'}, timeoutInMilliseconds: 600000};
const composition = await selectComposition({serveUrl, id, ...opts});
for (const f of frames.split(',').map(Number)) {
  const t = Date.now();
  await renderStill({composition, serveUrl, output: path.join(out, `f${String(f).padStart(4, '0')}.png`), frame: f, ...opts});
  console.log('frame', f, ((Date.now() - t) / 1000).toFixed(1) + 's');
}
```

## K37 — ricks-clips-studio/code/src/engine/tools/stills.sh

```text
#!/bin/bash
# usage: ./§ K37 <outprefix> <frames comma> [comp] [entry]
P=$1; FR=$2; C=${3:-MemeChipsV3}; E=${4:-src/§ K39}
mkdir -p $(dirname $P)
npx remotion bundle $E --out-dir /tmp/bundle_$$ >/dev/null 2>&1 || { npx remotion bundle $E --out-dir /tmp/bundle_$$ 2>&1 | grep -i error | head; exit 1; }
for fr in ${FR//,/ }; do npx remotion still /tmp/bundle_$$ $C ${P}${fr}.jpg --frame=$fr --scale=${SCALE:-0.5} --timeout=240000 2>&1 | grep -iE "error" | head -3; done
rm -rf /tmp/bundle_$$
python3 - "$P" "$FR" <<'PY'
import sys; from PIL import Image
p,fr=sys.argv[1],sys.argv[2].split(',')
ims=[Image.open(f'{p}{f}.jpg').resize((270,480)) for f in fr]
S=Image.new('RGB',(270*len(ims),480)); [S.paste(im,(i*270,0)) for i,im in enumerate(ims)]; S.save(f'{p}sheet.jpg')
PY
```

## K38 — ricks-clips-studio/code/src/engine/tools/timeline.py

```text
#!/usr/bin/env python3
"""§ K40 tool: build src/videos/<id>/§ K47 from the real voice (identity timeline, no warp).
usage: python3 § K38 <script.txt> <words.json> <voice.wav> <out § K47>
  script.txt : the narration with [shotname] markers before the first word of each beat, e.g.
               [hook] He put a little clock on a sidewalk, [war] and the whole city declared war on it.
  words.json : Whisper word timings [{"w": "He", "s": 0.0, "e": 0.24}, ...]  (or [[w, s, e], ...])
  voice.wav  : the loudnorm'ed voice (duration = END_REAL / VOICE_END)
Captions (CAPS): 1-3 words, break after punctuation or a pause > 0.25 s (Ricks Clips: hard swaps)."""
import json, re, sys, subprocess, difflib
scr, wj, wav, out = sys.argv[1:5]
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
W = json.load(open(wj)); W = [(x['w'], x['s'], x['e']) if isinstance(x, dict) else tuple(x) for x in W]
W = [(w.strip(), round(s, 3), round(e, 3)) for w, s, e in W if w.strip()]
toks, marks = [], {}
for t in open(scr).read().split():
    m = re.fullmatch(r'\[(\w+)\]', t)
    if m: marks[len(toks)] = m.group(1)
    else: toks.append(t)
a, b = [norm(t) for t in toks], [norm(w[0]) for w in W]
sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False); idx = {}
for blk in sm.get_matching_blocks():
    for k in range(blk.size): idx[blk.a + k] = blk.b + k
def wordOf(i):   # script token i -> whisper word index (nearest matched after)
    for j in range(i, len(toks)):
        if j in idx: return idx[j]
    return len(W) - 1
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav]).decode())
shot_real = {}
for i, name in sorted(marks.items()):
    shot_real[name] = 0.0 if not shot_real else W[wordOf(i)][1]
first = min(shot_real.values()) if shot_real else 0
caps, i = [], 0
while i < len(W):
    j = i
    while j + 1 < len(W) and j - i < 2 and not re.search(r'[,.?!;:]$', W[j][0]) and W[j + 1][1] - W[j][2] <= 0.25: j += 1
    caps.append([i, j]); i = j + 1
J = lambda o: json.dumps(o)
words = [[w, s, e] for w, s, e in W]
src = f'''// GENERATED by engine/tools/§ K38 from the real voice (identity timeline: staging clock = voice clock)
export const FPS = 30;
export const OLD_TOTAL = {round(dur * 30)};
export const WORDS: [string, number, number][] = {J(words)};
export const CAPS: [number, number][] = {J(caps)};
export const SHOT_START: Record<string, number> = {J({k: round(v * 30) for k, v in shot_real.items()})};
export const SHOT_REAL: Record<string, number> = {J(shot_real)};
export const WORDS_REAL: [string, number, number][] = {J(words)};
export const END_REAL = {dur:.2f};
export const VOICE_END = {dur:.3f};
export const WARP: [number, number][] = [[0, 0], [{dur:.3f}, {dur:.3f}]];
export const warp = (t: number) => t;
'''
open(out, 'w').write(src); print('shots', len(shot_real), 'words', len(W), 'caps', len(caps), 'dur', round(dur, 2))
```

## K39 — ricks-clips-studio/code/src/index.ts

```text
import {registerRoot} from 'remotion';
import {Root} from './Root';
registerRoot(Root);
```

## K40 — ricks-clips-studio/code/src/videos/01_example/ENGINE

```text
engine v1
```

## K41 — ricks-clips-studio/code/src/videos/01_example/VERSION

```text
v1
```

## K42 — ricks-clips-studio/code/src/videos/01_example/look.ts

```text
// TEMPLATE light story: [start seconds, 'day' | 'golden' | 'workshop'] and an optional practical-lit interior.
import type {Tod} from '../../engine/look/look';
export const TOD: [number, Tod][] = [[0, 'day']];
export const INTERIOR = {shots: [] as string[], centre: [0, 0] as [number, number], pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.3, 0] as [number, number, number], lampPt: [0, 2.25, 0] as [number, number, number], cool: [0, 2.2, 0] as [number, number, number], warm: [0, 2.7, 0] as [number, number, number]};
/** night mood 0..1 (0 = none) */
export const MOOD = (_f: number) => 0;
```

## K43 — ricks-clips-studio/code/src/videos/01_example/set.tsx

```text
// TEMPLATE set: pick kits (engine/kits/*) + story props. Rendered before (SetBefore) and after (SetAfter) the characters.
import React from 'react';
import * as THREE from 'three';
import type {Tod} from '../../engine/look/look';
import {useMats, Set, type Mats} from '../../engine/kits/grocery/store';
import {Town, StreetClock} from '../../engine/kits/downtown/town';
import {Car} from '../../engine/kits/downtown/street';
import type {Stage} from './stage';
export const AUDIO: {voice: string | null; bed: string | null} = {voice: null, bed: null};
export const useSetData = () => useMats();
type P = {d: Mats; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod: Tod};
export const SetBefore: React.FC<P> = ({d, f, st, tod}) => (<>
  <Set m={d} f={f} /><Town tod={tod} /><StreetClock hours={st.clock} />
  {st.cars.map((c, i) => <Car key={i} c={c} />)}
</>);
export const SetAfter: React.FC<P> = () => null;
```

## K44 — ricks-clips-studio/code/src/videos/01_example/solids.ts

```text
// TEMPLATE solids for the checkers + gate waivers (every waiver needs a reason the user accepted).
import {townSolids} from '../../engine/kits/downtown/townData';
type Box = [number, number, number, number, number, number, string];
export const SOLIDS: Box[] = [...townSolids()];
export const LOGIC_SOLIDS: Box[] = townSolids().filter((b) => b[2] < 1.0 && !b[6].startsWith('far car'));
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [];
```

## K45 — ricks-clips-studio/code/src/videos/01_example/stage.ts

```text
// TEMPLATE staging: who / what is where per frame (old frame = real frame for identity timelines).
import {TOTAL, shotAt, W, type V3} from '../../engine/core/clock';
import {autoGaze} from '../../engine/core/staging';
import {PersonP, seq} from '../../engine/chars/rig';
import type {CarP, MeterP, Things} from '../../engine/kits/downtown/street';
import type {CartP} from '../../engine/kits/grocery/store';
export {TOTAL, shotAt};
export type Stage = {people: PersonP[]; carts: CartP[]; extra: string[]; cars: CarP[]; meters: MeterP[]; things: Things; clock: number; nStoryCars: number};
export function stage(f: number): Stage {
  const s = shotAt(f), lf = s.lf, P: PersonP[] = [], K: CarP[] = [], Mt: MeterP[] = [];
  K.push({p: [6.75, 0, 9.45], ry: Math.PI, col: '#2f4f6a'}, {p: [-6.75, 0, 9.45], ry: Math.PI, col: '#a8443a'});
  switch (s.name) {
    case 'intro': P.push({who: 'youngman', p: [-0.6, 0, 7.4], ...seq(lf, [[0, 'idle', 'happy'], [20, 'present', 'proud']]), gaze: 'cam'}); P.push({who: 'grandma', p: [0.8, 0, 7.6], act: 'idle', expr: 'smug'}); break;
    case 'wave': P.push({who: 'youngman', p: [-0.6, 0, 7.4], ...seq(lf, [[0, 'wave', 'happy'], [W('wave', 'wave') + 10, 'cheer', 'grin']]), gaze: 'cam'}); P.push({who: 'grandma', p: [0.8, 0, 7.6], act: 'idle', expr: 'happy'}); break;
  }
  autoGaze(P, Mt);
  return {people: P, carts: [], extra: [], cars: K, meters: Mt, things: {}, clock: 9 + f / 30 / 120, nStoryCars: K.length};
}
```

## K46 — ricks-clips-studio/code/src/videos/01_example/takes.ts

```text
// TEMPLATE camera: one continuous take per beat; keys name a subject + size + angle, the engine solves the framing.
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {T} from '../../engine/core/clock';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {};
export const TAKES: Take[] = [
  {name: 'intro', why: 'two people on the downtown sidewalk, push in on him', keys: [
    K(R.intro, ['youngman', 'grandma'], 'FS', 20, 8, 44, {push: 1.05}),
    K(T('intro', 'test'), 'youngman', 'MS', 15, 4, 40, {move: 'arc', lead: 0.3, dur: 0.8, push: 1.05})]},
  {name: 'wave', why: 'cut: close on the wave', keys: [K(R.wave, 'arms:youngman', 'MCU', -20, 2, 40, {push: 1.06})]},
];
export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
```

## K47 — ricks-clips-studio/code/src/videos/01_example/timeline.ts

```text
// TEMPLATE timeline (placeholder words). For a real video this file is GENERATED:
//   python3 src/engine/tools/§ K38 script.txt words.json ../../../public/<id>/voice.wav § K47
export const FPS = 30;
export const OLD_TOTAL = 150;
export const WORDS: [string, number, number][] = [['This', 0.2, 0.5], ['is', 0.5, 0.7], ['a', 0.7, 0.8], ['test.', 0.8, 1.3], ['Watch', 2.6, 3.0], ['him', 3.0, 3.2], ['wave.', 3.2, 3.8]];
export const CAPS: [number, number][] = [[0, 3], [4, 6]];
export const SHOT_START: Record<string, number> = {intro: 0, wave: 75};
export const SHOT_REAL: Record<string, number> = {intro: 0, wave: 2.5};
export const WORDS_REAL = WORDS;
export const END_REAL = 5.0;
export const VOICE_END = 5.0;
export const WARP: [number, number][] = [[0, 0], [5, 5]];
export const warp = (t: number) => t;
```

## K48 — ricks-clips-studio/code/src/videos/01_example/tsconfig.json

```text
{"extends": "../../../§ K48", "compilerOptions": {"paths": {"@story/*": ["./*"]}, "noEmit": true}, "include": ["../../engine/**/*", "./**/*", "../../§ K06", "../../§ K39"]}
```

## K49 — ricks-clips-studio/code/src/videos/_template/ENGINE

```text
engine v1
```

## K50 — ricks-clips-studio/code/src/videos/_template/VERSION

```text
v1
```

## K51 — ricks-clips-studio/code/src/videos/_template/look.ts

```text
// TEMPLATE light story: [start seconds, 'day' | 'golden' | 'workshop'] and an optional practical-lit interior.
import type {Tod} from '../../engine/look/look';
export const TOD: [number, Tod][] = [[0, 'day']];
export const INTERIOR = {shots: [] as string[], centre: [0, 0] as [number, number], pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.3, 0] as [number, number, number], lampPt: [0, 2.25, 0] as [number, number, number], cool: [0, 2.2, 0] as [number, number, number], warm: [0, 2.7, 0] as [number, number, number]};
/** night mood 0..1 (0 = none) */
export const MOOD = (_f: number) => 0;
```

## K52 — ricks-clips-studio/code/src/videos/_template/set.tsx

```text
// TEMPLATE set: pick kits (engine/kits/*) + story props. Rendered before (SetBefore) and after (SetAfter) the characters.
import React from 'react';
import * as THREE from 'three';
import type {Tod} from '../../engine/look/look';
import {useMats, Set, type Mats} from '../../engine/kits/grocery/store';
import {Town, StreetClock} from '../../engine/kits/downtown/town';
import {Car} from '../../engine/kits/downtown/street';
import type {Stage} from './stage';
export const AUDIO: {voice: string | null; bed: string | null} = {voice: null, bed: null};
export const useSetData = () => useMats();
type P = {d: Mats; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod: Tod};
export const SetBefore: React.FC<P> = ({d, f, st, tod}) => (<>
  <Set m={d} f={f} /><Town tod={tod} /><StreetClock hours={st.clock} />
  {st.cars.map((c, i) => <Car key={i} c={c} />)}
</>);
export const SetAfter: React.FC<P> = () => null;
```

## K53 — ricks-clips-studio/code/src/videos/_template/solids.ts

```text
// TEMPLATE solids for the checkers + gate waivers (every waiver needs a reason the user accepted).
import {townSolids} from '../../engine/kits/downtown/townData';
type Box = [number, number, number, number, number, number, string];
export const SOLIDS: Box[] = [...townSolids()];
export const LOGIC_SOLIDS: Box[] = townSolids().filter((b) => b[2] < 1.0 && !b[6].startsWith('far car'));
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [];
```

## K54 — ricks-clips-studio/code/src/videos/_template/stage.ts

```text
// TEMPLATE staging: who / what is where per frame (old frame = real frame for identity timelines).
import {TOTAL, shotAt, W, type V3} from '../../engine/core/clock';
import {autoGaze} from '../../engine/core/staging';
import {PersonP, seq} from '../../engine/chars/rig';
import type {CarP, MeterP, Things} from '../../engine/kits/downtown/street';
import type {CartP} from '../../engine/kits/grocery/store';
export {TOTAL, shotAt};
export type Stage = {people: PersonP[]; carts: CartP[]; extra: string[]; cars: CarP[]; meters: MeterP[]; things: Things; clock: number; nStoryCars: number};
export function stage(f: number): Stage {
  const s = shotAt(f), lf = s.lf, P: PersonP[] = [], K: CarP[] = [], Mt: MeterP[] = [];
  K.push({p: [6.75, 0, 9.45], ry: Math.PI, col: '#2f4f6a'}, {p: [-6.75, 0, 9.45], ry: Math.PI, col: '#a8443a'});
  switch (s.name) {
    case 'intro': P.push({who: 'youngman', p: [-0.6, 0, 7.4], ...seq(lf, [[0, 'idle', 'happy'], [20, 'present', 'proud']]), gaze: 'cam'}); P.push({who: 'grandma', p: [0.8, 0, 7.6], act: 'idle', expr: 'smug'}); break;
    case 'wave': P.push({who: 'youngman', p: [-0.6, 0, 7.4], ...seq(lf, [[0, 'wave', 'happy'], [W('wave', 'wave') + 10, 'cheer', 'grin']]), gaze: 'cam'}); P.push({who: 'grandma', p: [0.8, 0, 7.6], act: 'idle', expr: 'happy'}); break;
  }
  autoGaze(P, Mt);
  return {people: P, carts: [], extra: [], cars: K, meters: Mt, things: {}, clock: 9 + f / 30 / 120, nStoryCars: K.length};
}
```

## K55 — ricks-clips-studio/code/src/videos/_template/takes.ts

```text
// TEMPLATE camera: one continuous take per beat; keys name a subject + size + angle, the engine solves the framing.
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {T} from '../../engine/core/clock';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {};
export const TAKES: Take[] = [
  {name: 'intro', why: 'two people on the downtown sidewalk, push in on him', keys: [
    K(R.intro, ['youngman', 'grandma'], 'FS', 20, 8, 44, {push: 1.05}),
    K(T('intro', 'test'), 'youngman', 'MS', 15, 4, 40, {move: 'arc', lead: 0.3, dur: 0.8, push: 1.05})]},
  {name: 'wave', why: 'cut: close on the wave', keys: [K(R.wave, 'arms:youngman', 'MCU', -20, 2, 40, {push: 1.06})]},
];
export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
```

## K56 — ricks-clips-studio/code/src/videos/_template/timeline.ts

```text
// TEMPLATE timeline (placeholder words). For a real video this file is GENERATED:
//   python3 src/engine/tools/§ K38 script.txt words.json ../../../public/<id>/voice.wav § K47
export const FPS = 30;
export const OLD_TOTAL = 150;
export const WORDS: [string, number, number][] = [['This', 0.2, 0.5], ['is', 0.5, 0.7], ['a', 0.7, 0.8], ['test.', 0.8, 1.3], ['Watch', 2.6, 3.0], ['him', 3.0, 3.2], ['wave.', 3.2, 3.8]];
export const CAPS: [number, number][] = [[0, 3], [4, 6]];
export const SHOT_START: Record<string, number> = {intro: 0, wave: 75};
export const SHOT_REAL: Record<string, number> = {intro: 0, wave: 2.5};
export const WORDS_REAL = WORDS;
export const END_REAL = 5.0;
export const VOICE_END = 5.0;
export const WARP: [number, number][] = [[0, 0], [5, 5]];
export const warp = (t: number) => t;
```

## K57 — ricks-clips-studio/code/src/videos/_template/tsconfig.json

```text
{"extends": "../../../§ K48", "compilerOptions": {"paths": {"@story/*": ["./*"]}, "noEmit": true}, "include": ["../../engine/**/*", "./**/*", "../../§ K06", "../../§ K39"]}
```

## K58 — ricks-clips-studio/code/tsconfig.json

```text
{"compilerOptions":{"target":"ES2020","module":"ESNext","moduleResolution":"bundler","jsx":"react-jsx","strict":false,"skipLibCheck":true,"esModuleInterop":true}}
```

---

## H — 40 app UGC hooks (separate kit)

Unrelated to the Blender skill; a swipe file of first lines.

40 first lines that went viral for apps in 30 days. the exact words, the app, the views, and a template to steal each one.

### How to brief it

hook: [paste the line from this kit, word for word]
on screen from the first frame. no intro
the app comes in after the hook, as part of the story
phone camera, a normal room, no ad voice
if it works, post the same line again with a new clip

---

### the fake — 6

film a real person, cut in something fake

the GTA one is a real boyfriend staring at a fake game screen the app made. the reaction carries it, the app sits inside the joke.

all 6 are *Cantina*, an AI video app. it had 40 videos and 29M views this month.

**steal it:** Bought my [person] a fake [thing they're dying for] 😭😭

| hook | app | views | posted |
|---|---|---|---|
| Bought my bf a fake GTA 6 😭😭 | Cantina | 13.05M | nov 25 |
| POV: You go to Petco on Black Friday 😭 | Cantina | 2.33M | nov 29 |
| When your cat surprises you with bday cake but already ate some | Cantina | 1.59M | nov 28 |
| PRANKING grandpa by adding clips to his NFL game😂😂🚨 | Cantina | 1.31M | nov 12 |
| PRANKING gramps by showing he's WANTED on the news😭😭💀🚨 | Cantina | 1.18M | nov 13 |
| I bought my dad the knock off version of GTA 6 😂 | Cantina | 847K | nov 23 |

### the trap — 4

hide a trap, catch someone, show the proof

the teacher hides the word "turkey" in the essay prompt. the essay comes back with turkey in it 5 times and the app says 100% AI.

lena.monroe.88 posted this line *8 times* this month (once as "AI check"). 17.3M views.

**steal it:** POV : you hid [a trap] to catch [who] [doing what]

| hook | app | views | posted |
|---|---|---|---|
| POV : you hid an AI prompt to catch students cheating | GPTZero | 5.36M | nov 9 |
| let's see if students even READ the prompt before using AI to cheat... | GPTZero | 626K | nov 23 |
| Adding a HIDDEN ai check just for extra protection | GPTZero | 559K | nov 17 |
| POV: you turn all of your students AI essays into personalized quizzes they cannot pass 😂 | GPTZero | 543K | nov 22 |

### the app talks back — 6

ask the app something on camera and let it answer

rose, pink, red, brushes. the app answers rosa, rosa, roja, roza, then nails a tongue twister. the product talks the whole video.

the creator had *5.1K followers*. 4.63M views.

**steal it:** how do you say [word] in [language]? and [similar word]? and [another]? now say [all of them in one sentence]

| hook | app | views | posted |
|---|---|---|---|
| How do you say "rose" in Spanish? | Tooter | 4.63M | nov 7 |
| so I kept asking my virtual AI "what am I doing" while showing her different gestures and she caught a whole attitude | Nuance Labs | 1.73M | nov 12 |
| Hi, I'm Emma. Okay, that angle's kind of amazing. *(said, not on screen)* | Nuance Labs | 1.68M | nov 18 |
| Is that like your comfy uniform? *(said, not on screen)* | Nuance Labs | 569K | nov 19 |
| How do you say "Banana" in Chinese? | Tenmin | 547K | nov 10 |
| Hindi mein uncle ko kya kehte hain? *(said, not on screen)* | Airlearn | 505K | dec 4 |

### the proof — 3

make a claim, then show the screen that proves it

she's sad in bed: "the november theory is real". cut to the app counting her days of no contact. 2 shots, 12 seconds.

the biggest format this month: *61 videos, 33M views*, median 212K.

**steal it:** Guys I can confirm [the trend everyone's talking about] is 100% real

| hook | app | views | posted |
|---|---|---|---|
| Guys I can confirm the November theory is 100% real | Closure | 1.92M | nov 14 |
| I accidentally sent my boss my Christmas list meant for my boyfriend and this is what he responded with ???? | Gamma | 1.31M | dec 4 |
| wdym a girl from Harvard made Barbie's fashion closet irl?? 👀 | Alta Daily | 693K | nov 25 |

### the villain — 3

let the app ruin someone else's morning

her boyfriend's alarm won't stop until she types a tongue twister, says words on beat and photographs the toilet. that's the whole demo.

posted by an account with *3.8K followers*. 1.59M views.

**steal it:** my [bf / sister / roommate]'s [app] does not [turn off] until [they do something embarrassing] 😭

| hook | app | views | posted |
|---|---|---|---|
| WTH is my boyfriend's alarm 😭 | Alarmy | 1.59M | nov 7 |
| My girlfriends alarm does not shut off until she does THIS!!??? 😭😭 | PushClock | 1.3M | nov 10 |
| My sister’s alarm DOES NOT shut off until She dances the Macarena 😭😭💔 | PushClock | 906K | nov 7 |

### the feeling — 12

one line people feel, over a normal clip

no demo. text over someone driving, cooking, getting ready or lip-syncing. the app is one word in the line, or not in it at all.

text over a daily moment: *122 videos* this month, 23M views.

**steal it:** you're not [the feeling], you just haven't found [what ur app gives them] yet

| hook | app | views | posted |
|---|---|---|---|
| Diva u are not bored, u just haven't discovered Equals yet | EQUALS | 1.53M | nov 29 |
| they say hablar dos idiomas is a superpower, but nadie talks about como tu brain funciona cuando you speak dos idiomas at the mismo tiempo. | Parrot | 1.41M | nov 21 |
| marry young church every sunday travel the world together build a house with land no ipad kids raising respectful children living room family prioritizing our health keeping creed streaks | Creed | 1.21M | nov 18 |
| u think u can hurt me?? my 80 year old pastor called me out in front of my WHOLE CHURCH for using ChatGPT because a bible verse in my testimony didn't actually exist… | Creed | 1.09M | nov 15 |
| POV: trying to study before a life threatening exam | Gauth | 953K | nov 15 |
| Letting go is hard. But, staying with a man who makes you explain every day how you want to be loved is draining. | followpeek | 919K | nov 27 |
| Having to force yourself to stop liking the only guy you didn’t have to force yourself to like | RecentFollow | 879K | nov 8 |
| the best part of being home alone is making different playlists for different moods | EQUALS | 852K | nov 25 |
| Just heard a bunch of college kids at Target talking about how they CANNOT WAIT for church on Sunday. | Creed | 692K | nov 27 |
| how are couples our age paying rent + groceries buying christmas gifts for each other AND still saving??? what are we missing | Bloom | 612K | nov 16 |
| When the teacher hands out the tests and you check what the people with version 2 got | King of the Curve | 593K | nov 19 |
| Your boyfriend’s friends are not your friends. They’ll hang with his side chick too. | followpeek | 455K | nov 16 |

### the tip — 6

say it like a tip from a friend, not an ad

"how long has there been a spotify for parents" reads like she just found it. she's brushing her hair, then the app's filters on screen.

posted by an account with *255 followers*. 811K views.

**steal it:** HOW LONG has there been a [app everyone knows] FOR [ur audience]?! 🤯

| hook | app | views | posted |
|---|---|---|---|
| This dude taught the world how to learn a new language in a short amount of time, but the world didn't even use it. *(said, not on screen)* | Palteca | 1.21M | nov 12 |
| HOW LONG has there been a spotify FOR parents?! 🤯🔊 | Verso | 811K | nov 7 |
| Okay, do not move that finger. *(said, not on screen)* | Aya | 787K | nov 14 |
| You have 200 items and nothing to wear 😱 | Alta Daily | 732K | nov 14 |
| want this quality? | Kapi Cam | 502K | nov 9 |
| BIOENGINEERED foods to AVOID giving your KIDS | Olive | 456K | nov 9 |

### Notes

- views were counted dec 6, 2026 and keep growing
- lines are quoted word for word from the screen; "said" means the spoken first line
- picked from the most viewed app ugc videos posted between nov 7 and dec 6, 2026; clips with very few likes for their views (paid boosts) were dropped
- across these, the hook is on screen from the first frame and the app comes after it — in 6 of the 9 broken down, the app shows up between second 2 and second 11
- don't let creators "make it their own": the biggest teacher account here reposted one line 8 times this month
