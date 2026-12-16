---
name: project-depth-mapped-layers
description: Build a camera-projected 2.5D scene from a still and registered depth, normals, roughness and subject mattes. Use for image-to-Blender scenes with foreground subjects, occlusion, parallax and camera-matched material passes.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/project-depth-mapped-layers
  source_license: MIT
  source_author: 2026 Meng To
---

# Project Depth Mapped Layers

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/project-depth-mapped-layers) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for image-to-Blender scenes with foreground subjects, occlusion, parallax and camera-matched material passes.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Project depth-mapped layers

Begin with the approved composition at the delivery aspect ratio. Choose the largest intended camera move before requesting maps. That move determines which hidden background pixels need painting, which silhouettes need separate meshes, and whether another photographed or generated angle is necessary.

#### Produce registered passes

Give Fil's Nano Banana 3.0 the same original still as the image input for each of these requests. Replace the subject names with landmarks in the shot.

| Pass | Prompt direction | Use |
| --- | --- | --- |
| Depth | Preserve the exact lens, crop, subject silhouettes and horizon. Encode camera distance across the rider, bike, robot, bridge, facades and sky. State the encoding and polarity. | Decode to a scalar field and calibrate the near and far planes. |
| Normals | Preserve every edge. Return only the surface directions in the agreed coordinate convention. Keep the plate at the same scale. | Direct light across armor, cloth and masonry. |
| Object IDs | Give each named subject a single flat, distinct color. Keep the spaces between spokes, railings and cables open. | Extract masks and refine soft edges against the source. |

Compare the source, encoded depth and decoded distance. Check the maps at the visor, a spoke and a distant roofline. Correct crop or perspective drift before cutting layers. Decode a known packed or rainbow depth encoding with its matching decoder before resizing; a luminance conversion discards distance. For Slipstream’s exact encoding, follow the Hilbert depth and camera-normal conversion. Use nearest sampling for categorical IDs. Keep soft coverage separate from the binary object labels.

Author roughness by material: wet asphalt and painted plates take tighter highlights than fabric, rubber and concrete. Use separate metallic and coat masks when exposed metal or clearcoat matters. Register replacement wardrobe color, normals, roughness and coverage to each angle. Record which passes were generated and which estimates were authored in post.

#### Build the scene

1. Inpaint a clean background behind the hero and middle-distance objects out to the expected disocclusion. Put each independently occluding object on its own projected surface. Matte and edge-extend its color and depth into the transparent gutter so the contour stays clean.
2. Split the road, facades and skyline wherever depth jumps abruptly. Establish relative camera distances using the horizon, feet and building contact lines; use normals to suggest finer relief. Load color as sRGB and scalar, normal and coverage maps as Non-Color.
3. Use the Blender builder for a packed, unlit starting scene. All layers share the reference-camera UV rectangle. Supply full-frame files or first place cropped atlases back at their documented UV bounds. Supply a **decoded grayscale inverse depth** (white near by default); the script interpolates in reciprocal distance. Each layer's range is in scene units.
4. Track the foreground visor or another chosen anchor across the move. Use camera shift or a subtle compensated orbit to limit its screen travel while the deeper subjects move. Check actual pixel drift and disoccluded edges at both extremes. For a reverse shot build a separately registered stage.

Example manifest; paths resolve relative to the JSON file.

```json
{
  "resolution": [3840, 2160], "horizontal_fov": 60, "grid_long_edge": 240,
  "layers": [
    {"name": "Causeway", "color": "road-clean.png", "depth": "road-depth.png", "roughness": "road-rough.png", "range": [5, 42]},
    {"name": "Rider", "color": "rider.png", "mask": "rider-coverage.png", "depth": "rider-depth.png", "normal": "rider-normal.png", "normal_space": "reference-camera", "roughness": "rider-rough.png", "range": [2.6, 3.1]}
  ]
}
```

```sh
blender --background --factory-startup --python-exit-code 1 --python the upstream file build_scene.py -- shot.json shot.blend
```

The builder uses Blender's unrotated camera looking down −Z. For reference-camera normals, convert to +X right, +Y up and +Z toward the viewer. For OpenGL tangent normals, set `normal_space` to `tangent`. Set `white_near` false for inverse-depth polarity reversal. Increase grid density around thin shapes; `max_jump` discards faces spanning a greater distance than its value in scene units. Review the resulting silhouette in clay, then add lighting and motion.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Result: <the main deliverable, following the workflow above>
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

Adapted from MengTo/Skills, file agent-skills/3d/project-depth-mapped-layers/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
