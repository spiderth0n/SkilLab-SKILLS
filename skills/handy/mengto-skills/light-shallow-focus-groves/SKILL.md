---
name: light-shallow-focus-groves
description: Compose a three-dimensional woodland behind a portrait or product hero. Use for sunlit leaves, canopy-cut god rays in morning mist, layered parallax and shallow focus that follows the subject.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/light-shallow-focus-groves
  source_license: MIT
  source_author: 2026 Meng To
---

# Light Shallow Focus Groves

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/light-shallow-focus-groves) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for sunlit leaves, canopy-cut god rays in morning mist, layered parallax and shallow focus that follows the subject.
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

### Light a Shallow-Focus Grove

!The face in focus against red maples, a pale opening in the canopy and backlit mist

Frame the near shoulder against a darker trunk and the floating mark against a brighter gap. The space **between** tree crowns determines where the light enters. Establish that gap with geometry before tuning the haze.

#### Plant and light the shot

1. Place a few near branches along the sides, mid-distance trees behind the subject and a distant canopy behind those. Leave clear sightlines through the face and the title. Check the composition at both orbit stops and in a narrow viewport. The three depth bands should slide at visibly different rates.
2. Instance small shoots of curved leaves. Vary their tilt, size and orientation so only some catch the sun at any instant. Give the near leaves recognizable lobes, fine veins, roughness variation and a broad clearcoat highlight. Let thin tissue transmit warm light on its backlit side. Use the same canopy shadows and wind deformation for visible and shadow-casting leaves.
3. Set a directional sun low behind the subject and slightly to one side. In a camera-depth pass keep the first visible surface. Reconstruct a view ray, march only as far as that surface, and test each world-space sample against the **sun's** shadow map. Accumulate single scattering front-to-back: for density `d` and step length `ds`, add `T * (1-exp(-d*ds)) * sunColor * visibility * phase`, then multiply transmittance `T` by `exp(-d*ds)`. Compose `scene*T + scatteredLight`. A forward-scattering lobe makes shafts strongest when looking toward the sun. Backlit haze should stop at the hood and show through spaces between leaves.
4. For season changes, update foliage color, leaf material and drifting leaves together. For time changes, update sun angle, color, ambient fill, environment reflections and mist lighting together. The reference starts at red maple and sunrise. The night preset needs a dimmer scattering source and enough fill to preserve the silhouette.

#### Set the lens in real units

Use linear camera-space depth and the depth of the selected eye or product detail. Focal length and sensor height from a Three.js camera are in millimeters. If scene units are meters, multiply both by 0.001 before combining them with world distances. The lens radius helper returns a **signed radius**, in pixels of the target being filtered. It can also serve as a CPU reference for the shader.

```js
import { lensRadius } from 'the upstream file lens-radius.mjs';
const radius = lensRadius({
  heightPx: target.height, sensorHeight: camera.getFilmHeight() * 0.001,
  focalLength: camera.getFocalLength() * 0.001, fNumber: 5.6,
  focus: eyeViewDepth, depth: leafViewDepth, maxPx: target.height * 0.013
});
```

Keep the sign through the blur pass. Positive radii place a leaf behind focus and negative radii place it in front. Gather far samples within compatible depth layers. Spread foreground coverage outward so a blurred twig can extend past its sharp silhouette. A seven-bladed aperture with 32 distributed samples gives distinct highlights. Composite the full-resolution in-focus layer back over the blur, preserving hair, eyes and narrow fan ribs. Keep light values in HDR until highlights have passed through the lens.

Drop the mist and blur render-target scales, march count and iris samples first when frame time rises. Convert the blur radius to each target's pixels. In Cinder Flight the mist used 28 steps at Ultra and nine at Low. Overlay the interface at display resolution.

**Check the optics.** Put a leaf on each side of the focus plane, then select the hand. The sharp plane should move to the fingers. Move an occluding branch across the sun: its shadow should break the shaft and dim the leaves and nearby wax. Inspect the silhouette against a white sky for bright blur leaking onto the face.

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

Adapted from MengTo/Skills, file agent-skills/3d/light-shallow-focus-groves/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
