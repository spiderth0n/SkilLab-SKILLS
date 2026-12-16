---
name: 3d-survey-scan
description: Add a replayable world-space survey pulse to an existing Three.js scene. Use for a cyan scanner that briefly traces mesh edges and passes over solid architecture, terrain or water while the camera and gameplay stay live.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, mengto-skills, mengto-skills
  tier: architecture
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/3d-survey-scan
  source_license: MIT
  source_author: 2026 Meng To
---

# 3d Survey Scan

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/3d-survey-scan) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for a cyan scanner that briefly traces mesh edges and passes over solid architecture, terrain or water while the camera and gameplay stay live.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### 3D survey scan

A survey exposes the topology of objects that are already there. In Shinonome Harbour, the wave travels from a point on the pier, traces each structure in cyan and leaves the original waterfront behind. Open the working survey and scrub the front past the end of the building.

#### Anchor the pulse in the scene

Choose a world-space origin at the instrument, player or point of impact. Capture it when the pulse fires. Update parent matrices before measuring the farthest participating bound. Start the radius below zero by the front's outer width and finish beyond the farthest bound plus the trailing width. A duration around four seconds worked across the harbour. Scale width and duration to the new scene.

Use one radius uniform and the same signed-distance function in the solid, line and optional water passes. Evaluate it at the rendered world position after mesh, instance and deformation transforms. A small, low-frequency perturbation shared by the passes gives an uneven front. Derive widths in scene units. This example uses a normalized distance in units of one rim width.

```glsl
float d = (length(worldPosition - origin) - radius) / width;
float rim = exp(-d * d * 2.8);
float trail = smoothstep(-5.0, -1.2, d) * (1.0 - smoothstep(-0.2, 0.5, d));
float wireAlpha = 0.96 * rim + 0.46 * trail;
```

#### Light the surfaces and their edges together

Keep the original PBR shading. Mix a little blue-green into the short trail and add the narrow rim before tone mapping. Derive a restrained edge cage from the actual mesh with a crease threshold suitable for the object. The wire gets the stronger signal. Draw it with depth testing, additive blending and depth writes disabled. If coplanar edges vanish, apply the smallest clip-space depth bias that works at the closest camera. Keep back edges occluded.

Parent an object-space cage to its moving object. For static grouped geometry, transform vertices into one common frame before batching. For skinned or instanced targets, reproduce their skinning or instance transforms in the edge pass, or use a dedicated animated proxy. For water that already has a custom shader, sample the same front on the displaced water surface.

#### Bound the work

Cache edges and shader variants before the first pulse in an interactive scene. Replays advance uniforms from the existing render loop. For large sites, sort edge pairs into distance bins once and submit only bins intersecting the active band. Rebuild that index if the origin or static geometry changes. For a long beam, the nearest point of a segment may lie between its endpoints. Use the closest point on the segment for the lower bound and the farther endpoint for the upper bound. Expand both by the maximum front distortion.

On completion, cancellation or scene change, retire the temporary cage and restore application-owned material and pass state. A reduced-motion path can present a scrubbed still or the resting scene immediately.

#### Verify from the moving camera

Orbit sideways during a paused pulse. The edge and surface bands should meet at the same physical points. Sweep a rotated child and a long beam whose midpoint is closest to the origin. Replay twice and cancel halfway. Check the original lighting, reflections, shadows and idle draw calls afterward. Measure both the first pulse and a warm replay at the intended pixel ratio.

[Three.js edge extraction](https://threejs.org/the upstream file EdgesGeometry.html).

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from MengTo/Skills, file agent-skills/3d/3d-survey-scan/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
