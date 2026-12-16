---
name: stage-3d-portraits
description: Fit and light an interactive, shoulder-cropped 3D portrait in Blender and Three.js. Use when eyes, separate fingers and accessories must survive close inspection, natural blinking, limited orbit and pointer-driven lighting.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, mengto-skills, mengto-skills
  tier: architecture
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/stage-3d-portraits
  source_license: MIT
  source_author: 2026 Meng To
---

# Stage 3d Portraits

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/stage-3d-portraits) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when eyes, separate fingers and accessories must survive close inspection, natural blinking, limited orbit and pointer-driven lighting.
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

### Stage a 3D Portrait

!The hood, fan, eyes and finger contacts seen from a three-quarter inspection view

Start with the approved face and hand gesture. In Cinder Flight, the fan hinge, exposed eye, bent fingertip and black nail create four recognizable landmarks. Match those in the cover camera before changing materials.

#### Fit the portrait in Blender

- Register the portrait reference to a camera and use an eye-to-eye measurement for scale. Block in the clavicles, deltoids and chest beneath the garment. Inspect the front and both permitted three-quarter angles under a grazing light. A rounded shoulder needs a continuous silhouette and normals through the collar opening.
- Fit the original hand as a unit first. Check the thumb opposing the bent finger, the gap through to the cheek, and the line from the nail bed through the distal joint. If the source already has a sound thumb, preserve it. Attach nail plates and fitted rings to their respective digits. Keep skin opaque and repair an actual open edge in the mesh.
- Give the hood, jaw frame and fan distinct surfaces. Pivot both fan leaves on their common pin. Compare the fan open and closed against the brow and fingertips. Separate a few tapered foreground hair strands, pin their roots, and limit wind travel across the eye. Keep a neutral copy of the approved sculpt for comparison after decimation.
- Animate the upper and lower lids over the eyeball. Pin the inner and outer corners, move the lashes with the lid margin, and check open, half-shut, contact and reopening poses. Feather the socket attachment only. A baked lash shadow in the skin can produce a second black outline as the real lashes meet. Inspect this under side lighting as well as straight on.

#### Stage the browser shot

| Surface | Starting point from the portrait |
| --- | --- |
| Shoulder skin | Dielectric, roughness 0.34, clearcoat 0.42, coat roughness 0.22. Match the cheek highlight width at the same light angle. |
| Eye | Keep the corneal highlight small. Roughness 0.225 and specular intensity 0.76 worked with this rig. |
| Hood and fittings | Start the hood near roughness 0.65. The metal rings use a tighter highlight and reflect the nearby hand and face. |

Place a broad key, an environment for the fittings, and a damped pointer light just in front of the subject. Convert the pointer to NDC. Project the focus anchor, replace its projected X/Y with the pointer, then unproject. Offset toward the camera. Smooth the light position with `1 - exp(-20 * deltaSeconds)` and fade its intensity on pointer leave. Hover can then cross the cheek at a fixed angle while a pointer-down drag orbits independently.

Define cover, eyes, hand and shoulder views. Store a local surface anchor for each. The focus helper transforms the active anchor after animation and sets camera focus from its **view-space depth**. For a skinned surface, use an animated bone anchor or an evaluated skinned point. Pass the resulting focus distance to your depth-of-field pass.

```js
import { portraitFocus } from 'the upstream file portrait-focus.mjs';
const focusAt = portraitFocus(THREE, camera);
// After the rig and camera update, with a point in the anchor's local space:
lens.uniforms.focusDistance.value = focusAt(eyeAnchor, irisCenter);
```

On Explore, interpolate from the current camera pose, extent and focus. Reapply the shoulder crop throughout the move so the bust's lower boundary stays outside the frame. The page used an 850 ms transition and orbit limits of ±0.33 rad yaw and ±0.15 rad pitch. Fit these limits to the back and sides that exist on your model. For looping clips, blend the tail toward the entry pose **and its velocity** and interpolate rotations as quaternions.

**Review the actual mesh.** In the cover and detail cameras, drag to both stops, release and move the light across the stationary model. Scrub a blink, a fan movement and the loop boundary. Check for a face seam, exposed wrist opening, joined fingers, floating jewelry or a focus jump as you return to the cover.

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

Adapted from MengTo/Skills, file agent-skills/3d/stage-3d-portraits/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
