---
name: render-polish
description: Turn a flat, toy-looking 3D render into something that reads as filmed, with 17 passes (surface cracks, scattered grass, leaf cards, translucency, weathering, real glass, soft shadows, clouds, haze, depth of field, bloom, halation, lens flare, motion blur, air particles, colour grade, film grain). Blender module plus a lens script that finishes frames from any renderer. Use when a render looks cheap, flat, plastic, low-poly or 'like a game', or when someone asks to make it look real, cinematic, polished, filmic or photographed, or to add film grain, glow, flare or depth of field.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, neochatai-super-motion-kit, neochatai-super-motion-kit
  tier: coding
  category: neochatai-super-motion-kit
  origin: imported
  source_url: https://github.com/NEOCHATAI/Super-Motion-Kit/tree/ad10827690139a56b3f5f3d860a4b334ee6a16b3/skills/render-polish
  source_license: MIT
  source_author: Super-Motion-Kit contributors
---

# Render Polish

> Discovered in NEOCHATAI/Super-Motion-Kit skill, imported from [NEOCHATAI/Super-Motion-Kit](https://github.com/NEOCHATAI/Super-Motion-Kit/tree/ad10827690139a56b3f5f3d860a4b334ee6a16b3/skills/render-polish) (MIT, by Super-Motion-Kit contributors) and normalised for SkilLab.

## When to use

- Use when a render looks cheap, flat, plastic, low-poly or "like a game", or when someone asks to make it look real, cinematic, polished, filmic or photographed, or to add film grain, glow, flare or depth of field.
- Not for: requests outside discovered in neochatai/super-motion-kit. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### render-polish

One question drives every pass: **what would a real camera see here?** A real road is cracked, a real tree is thousands of thin leaves with light coming through them, real paint wears out near the ground, real air has distance in it, and a real lens blurs, glows and adds grain.

!before and after

#### Use it
- **In Blender 5.x (Eevee):** `the upstream file polish.py`, passes 1–10, 14 and 15. One function per pass; take only what the shot needs.
  ```python
  import sys; sys.path.insert(0, r"<this skill folder>/scripts"); import polish as P
  P.crack(road); P.real_glass(window_material); P.soft_shadows(sun_object)
  ```
- **On finished frames (any renderer, a canvas film, a photo):** `the upstream file finish_lens.py`, passes 11–13, 16 and 17.
  ```
  <workspace>/.venv/Scripts/python.exe <this skill folder>/the upstream file finish_lens.py frames/ finished/ --sun sun.json
  ```
  `--sun x,y` (or a per-frame JSON) is where the light sits in the picture; leave it out for no flare. `--skip grain,flare` turns passes off. `--strength 0.6` for a quieter look.
- **See it work:** `python demo/build.py --blender <path>` renders a house on a country road, before and after, and a sheet with the passes switched on one by one. `demo/scene.py` is the worked example of every call.

#### The 17, in the order to apply them

| # | Pass | What it fixes | How | Call |
|---|---|---|---|---|
| 1 | Displacement | a road like a sheet of paper | Voronoi edge lines move the surface down and darken | `P.crack(obj)` |
| 2 | Scattering | cones standing in for grass | thousands of blade clumps with random turn, lean and size | `P.grass_clumps()`, `P.scatter()` |
| 3 | Leaf cards | a tree made of boulders | a crown of thousands of small leaves in uneven lumps | `P.leaf_crown()` |
| 4 | Translucency | leaves that look like plastic | light passes through thin surfaces | `P.translucency(mat)` |
| 5 | Weathering | everything built this morning | wear low down, in corners, in patches | `P.weather(mat)` |
| 6 | Real glass | windows painted blue | see-through, reflects more from the side; **needs something inside** | `P.real_glass(mat)` |
| 7 | Soft shadows | objects floating | the sun gets a size, edges blur with distance | `P.soft_shadows(sun)` |
| 8 | Clouds | an empty gradient | wispy layer, plus a visible sun for the lens to catch | `P.sky(..., cover, sun)` |
| 9 | Haze | far hills as sharp as the front | every surface fades to the air colour with distance | `P.haze(colour)` |
| 10 | Depth of field | everything equally sharp | focus on one thing | `P.depth_of_field(cam, target)` |
| 11 | Bloom | lights with hard edges | bright areas spill | lens script |
| 12 | Halation | digital-clean highlights | film's red-orange fringe | lens script |
| 13 | Lens flare | no lens in the lens | glow, streak and ghosts, only when the light is really visible | lens script |
| 14 | Motion blur | strobing moves | 180-degree shutter | `P.motion_blur()` |
| 15 | Air particles | sterile air | pollen or dust drifting in the light | `P.pollen(low, high)` |
| 16 | Colour grade | flat colour | S-curve, warm highlights, cool shadows, vignette | lens script |
| 17 | Grain | too smooth to be a photo | fine noise, strongest in mid tones, new every frame | lens script |

#### Order of value
If there is time for five: **2 and 3** (nothing else changes the picture as much), then **9 haze**, **8 sky and sun**, then **16 grade**. Grain is last and nearly invisible on its own, and it is what ties the layers into one photograph. Soft shadows matter only where shadows land in view.

#### Rules that stop it going wrong
- **Render before and after from the same camera, and look at full size.** Half-size previews hide broken geometry, muddy glass and rust that reads as damage.
- **Restraint.** The first test had pollen like snowfall, grain like sandpaper and rust like fire damage. If a viewer can name the effect, turn it down.
- Cracks cut into a road show whatever is underneath: keep the ground below the road, and the depth small (about 1 cm).
- Glass over an empty box looks milky. Put a wall, a lamp, a shape behind it.
- A flare needs a light in the frame. No sun in the sky, no flare.
- Weathering suits old things. Leave it off a brand-new product, a logo or anything a viewer must read.
- Stylised work (cartoon, flat design, toy bricks) is a choice, not a fault: do not "fix" it into realism.
- One heavy render at a time. A 1080x1920 frame of the demo takes about 20 s on an 8 GB laptop-class RTX card.

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
Assumptions: <anything inferred that the user should confirm>
Next options:
1. <refine or extend this result>
2. <a related follow-up task>
3. <hand off to a neighbouring SkilLab skill>
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Source and licence

Adapted from NEOCHATAI/Super-Motion-Kit, file skills/render-polish/SKILL.md, at commit ad1082769013. Licence: MIT. Copyright Super-Motion-Kit contributors. See LICENSE.txt or the repo's licenses/ folder.
