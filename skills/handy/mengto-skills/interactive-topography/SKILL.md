---
name: interactive-topography
description: Create thin elevation contours for a historical map and a raised relief view with interactive years, localized hover highlights and a press-triggered seismic particle wave. Use for timeline atlases and topographic section backgrounds.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/interactive-topography
  source_license: MIT
  source_author: 2026 Meng To
---

# Interactive Topography

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/interactive-topography) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for timeline atlases and topographic section backgrounds.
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

### Interactive topography

Saltmere uses contours in two ways. The history map locates years along a route. Field Access shows the landform in relief and sends a disturbance across the background on press. Build both from one reproducible height field. Switch views in the runnable atlas.

#### Draw the land once

- Define a height function over map coordinates. Combine a few broad ridges, inlets and valleys before adding fine displacement. Sample a regular grid and cache it. When working with measured elevations, preserve the units and state the actual interval. Use illustrative labels for generated terrain.
- For a vector or Canvas implementation, intersect each triangle of the grid with equal elevation levels. Linearly interpolate each crossing along its edge. Triangulating every cell consistently avoids ambiguous four-edge saddle cases. Batch segments by elevation and keep the lines continuous across adjacent faces.
- For a GPU implementation, compute `level = elevation/interval`, `d = abs(fract(level + 0.5) - 0.5)`. Use screen-space derivatives such as `fwidth(level)` to antialias the stroke. Start near 0.5–0.7 CSS pixels for minor contours and 0.9–1.1 for every fifth index contour. Calibrate at both 1× and 2× pixel density.

#### History

Use a plan view. Keep routes, stations and year labels distinguishable from the minor contours. Drive the selected station, label emphasis and any descriptive copy from one index. Within a soft pointer radius, brighten existing lines or raise the field slightly, easing the effect back on exit. Provide keyboard-operable year buttons. Keep data labels aligned when the camera, aspect ratio or selection changes.

#### Field Access

Project the same grid into a raised relief. Shade slopes with a low raking light and draw isolines from the same heights used for the mesh. Keep a quieter contour field visible across the surrounding section. If a callout sits over the map, let its links and controls receive normal input.

On a primary press, capture the origin in normalized section coordinates. Set the maximum radius to the distance to the farthest corner. Over roughly 1.5 seconds advance a wavefront past that corner. Each seeded background grain uses its distance from the origin to determine arrival time. Give it a short outward impulse at the crest and a smaller recoil immediately behind it. Fade the wake, clear the overlay, and settle at the original positions. A new press can restart the wave at its own origin. Cache the static map so a pulse only redraws the moving layer.

#### Review

Test a press near a corner, selection by keyboard, an empty hover, resizing, and a second press during the wave. In reduced motion keep the map and year selection available with the pulse disabled. Contrast the lines at mobile and desktop sizes. [Original map and relief](https://threeui.com/saltmere)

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

Adapted from MengTo/Skills, file agent-skills/3d/interactive-topography/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
