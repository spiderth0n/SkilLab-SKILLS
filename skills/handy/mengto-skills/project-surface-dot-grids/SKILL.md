---
name: project-surface-dot-grids
description: Create perspective-correct dotted scans on windows, walls and floors in Three.js or tracked footage. Use for an AR reveal that stays attached to the environment during camera motion.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/project-surface-dot-grids
  source_license: MIT
  source_author: 2026 Meng To
---

# Project Surface Dot Grids

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/project-surface-dot-grids) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for an AR reveal that stays attached to the environment during camera motion.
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

### Project dotted grids onto surfaces

Choose the surface that owns the pattern. A cabin window, the pavement beyond it and a pair of moving spectacles all have different motion and occlusion. Define the grid in pane UVs or physical surface coordinates. Preserve one origin and spacing for the entire shot so dots do not crawl when the camera pans.

#### Generate and project

- On a mesh, repeat a cell in surface coordinates. A distance field around the cell center gives a round dot on the surface that naturally foreshortens on screen. Estimate the pixel footprint before taking the fractional part. As a cell approaches one pixel across, fade it toward the intended average coverage to suppress moiré.
- On a filmed planar pane, follow four well-spaced, stationary corners. Map the original plane into each new frame with a homography. Project each dot center plus one offset along each grid axis. These two projected vectors describe the screen ellipse. Use their lengths and orientation for small perspective footprints, or project and rasterize the entire disc when seen at a steep angle.
- Mask to the inside of the gasket and subtract foreground silhouettes. Clip again to the moving lens if the dots are initially visible only through spectacles. Keep separate tracks for panes that occupy different planes.

A starting fragment for mesh UVs in a derivatives-capable shader:

```glsl
vec2 grid = uv * cellCount;
vec2 pixel = max(fwidth(grid), vec2(0.0001));
float radius = 0.085; // in cell units
float d = length(fract(grid) - 0.5);
float aa = 0.5 * max(pixel.x, pixel.y);
float dotMask = 1.0 - smoothstep(radius-aa, radius+aa, d);
float unresolved = smoothstep(0.35, 1.0, max(pixel.x, pixel.y));
dotMask = mix(dotMask, 3.14159 * radius * radius, unresolved);
```

#### Time the reveal

Gate opacity against the story cue. For a two-second opening at 24 fps, frames 0–47 are available. A short fade over the last twelve frames lets the eye return to the subject. Compare the first, fastest and final frames against the unmarked shot. Watch the export for dots swimming across mullions, leaking onto a hand or forming stripes in the distance.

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

Adapted from MengTo/Skills, file agent-skills/procedural-film/project-surface-dot-grids/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
