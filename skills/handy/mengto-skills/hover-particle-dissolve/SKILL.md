---
name: hover-particle-dissolve
description: Make a hovered 3D surface break into grains around the actual pointer hit and reassemble when the pointer leaves. Use for interactive product models, hero sculptures, or specimen viewers.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/hover-particle-dissolve
  source_license: MIT
  source_author: 2026 Meng To
---

# Hover Particle Dissolve

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/hover-particle-dissolve) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for interactive product models, hero sculptures, or specimen viewers.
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

### Hover particle dissolve

In Saltmere, the pointer brushes material off the hero sculpture. The grains retain enough of its silhouette to tell where each piece came from. Use the torus knot demo as a small working example with a different shape. Open it locally and try brushing across an edge, then through a hole.

#### Build the handoff

1. Keep the original mesh as the picking surface. Convert the hit from world space into the coordinate system used by the particle homes. A simple rigid model can use mesh-local coordinates. For several meshes, transform their samples into one pivot space, including each instance transform.
2. Distribute samples by **triangle area**. Build a cumulative area table, pick a triangle by weight, and use barycentric weights `[1-u, u*(1-v), u*v]` with `u=sqrt(random())`. Save the position, interpolated normal, and a stable seed. For textured assets, sample the matching UV and color space. Reset the buffer only when the model changes.
3. Give the solid material and the point material the same erosion function. Evaluate it at the **rest position** in both passes. A practical threshold is distance to the brush divided by its radius plus a small, continuous spatial noise. Clip solid fragments when exposure passes the threshold. Fade grains in over a narrow overlapping band around the same threshold. Apply the same clipping to shadow passes if the model casts shadows.
4. Ease brush movement at about 16/s, exposure up at 7–8/s and down at 3–4/s using `1 - exp(-rate * dt)`. Seed roughly 65% of grains to stay close, 26% to drift a little, and 9% to travel farther. Combine a small outward normal offset with a slow correlated flow. Multiply all offsets by exposure so they return exactly home. Use a depth-tested point pass, soft point edges and a few warm highlights.
5. Trigger only on a hit. Pick against the intact mesh throughout the dissolve, including where the solid has disappeared. Update picking while the camera or model moves under a stationary pointer. On leave, cancel, blur, or model change, release the brush. Reduced motion should display the intact model. Offer a keyboard preview when the effect demonstrates a feature.

#### Adapt and verify

The example uses a rigid, uniformly shaded mesh with 36,000 reusable samples. Start lower for small cards. For skinned or morphing models, apply the current pose to both the solid and the samples before evaluating the brush. When mounting this in a component, cancel the frame loop, detach observers and dispose owned buffers/materials on unmount.

Test a real hit, an empty hole, a long stationary hover, a fast exit, and re-entry from the opposite side. At rest there should be one solid surface. At full exposure the local grains should remain visible without a flickering hit target. [Original interaction in Saltmere](https://threeui.com/saltmere)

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

Adapted from MengTo/Skills, file agent-skills/3d/hover-particle-dissolve/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
