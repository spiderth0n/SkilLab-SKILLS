---
name: create-photo-grid-ripples
description: Give a flat photograph a 3D appearance using a depth-warped triangular grid, hover highlights and a click or tap that scatters dots and refracts the photograph. Use for image interactions without a 3D model.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/create-photo-grid-ripples
  source_license: MIT
  source_author: 2026 Meng To
---

# Create Photo Grid Ripples

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/create-photo-grid-ripples) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for image interactions without a 3D model.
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

### Create Photo Grid Ripples

Project a triangular lattice through a depth map, then drive the image distortion and the released nodes from a single expanding wave. The image stays on one rectangular plane. For an existing mesh, use its real surface coordinates instead.

#### Register the image

Use a cutout with reliable alpha and an aligned depth map, white toward the viewer. A hand-painted soft dome with raised features works for an initial pass. See main.js. Measure the visible image rectangle after object-fit and cropping. Derive pointer UV from that rectangle. Use top-left coordinates for Canvas and invert Y once for WebGL. The demo uses a square plane. For other crops scale horizontal distance by width divided by height before measuring the radius, then undo that scale on displacement.

#### Wrap the grid

1. In ripple.js, offset UV by local depth, compress toward the temples, then calculate `cell = (42x + 21y, 36.4y)`. Use the three lane coordinates `u, v, u − v`. Tune the warp to the new subject’s landmarks.
2. Use surface-grid.js to divide distance to each lane by its screen derivative. This holds the wires near one backing pixel. Draw round nodes at crossings. Fade toward the eyes and transparent boundary.
3. Ease hover strength in a local radius of 15% of the image height, clamped to 58–135 backing pixels. Blend cool lines and warm dots with overlay math. Sample the red and blue channels about two pixels apart near the pointer. Reject hits in transparent space. Check readability over both hair and bright cheeks.

#### Release a wave

- On primary pointer-up, reject cancelled gestures, drags over 9 CSS pixels and alpha below 145/255. Start a new 860 ms clock at the hit. Offer a keyboard-accessible trigger at a known opaque point.
- For normalized time `t` use `radius = .54 * (1 − (1 − t)^1.72)` and `band = .058 + .027t`. Multiply a sine of signed distance to the front by a Gaussian envelope. Fade in over the first 7% and out after 58%. Refract the photograph along the radial slope using an index of 1.46. Sample RGBA together so the silhouette travels with the wave.
- In particles.js, invert the same warp with four short iterations at each lattice intersection. Cache solid points and their neighbors. Push them outward under the front, shorten connecting lines, then settle them to their original positions. Change both projections together when adapting the field.

#### Verify

Click a recognizable edge such as the glasses. It should bend as the dots pass and return cleanly. Check off-center clicks, quick repeats, drag scrolling, resizing and empty corners. Disable displacement and scatter for reduced motion. Keep the original photo visible without WebGL. Suspend rendering offscreen.

#### Run the example

From this skill folder, run `python3 -m http.server 4173 --bind 127.0.0.1 -d demo` and open [the local demo](http://127.0.0.1:4173/). The demo runs without a build or remote assets. See the preview and recreation prompts.

Adapted from the Stillhertz landing page. Keep the host project's typography, subject and layout. Bring over only the relevant technique. The sample is a single page. For a routed application, cancel animation frames, remove listeners, disconnect observers and dispose GPU resources on unmount.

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

Adapted from MengTo/Skills, file agent-skills/web-design/create-photo-grid-ripples/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
