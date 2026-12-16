---
name: sculpt-wax-seals
description: Make a floating, hand-pressed wax logo in Three.js with an incised mark, rolled edges, subtle morphs and thickness-dependent sunlight. Use when a hero emblem needs to hold up under orbit and changing light.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/sculpt-wax-seals
  source_license: MIT
  source_author: 2026 Meng To
---

# Sculpt Wax Seals

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/sculpt-wax-seals) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when a hero emblem needs to hold up under orbit and changing light.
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

### Sculpt a Wax Seal

!Vermilion sealing wax with an ivory impression and a rolled, translucent edge

The thick vermilion body, thin amber lip and pale pressed character catch light differently. Keep a slightly tilted sidewall visible in the cover composition so the material reads before the visitor drags.

#### Cast and light the mark

1. Prepare registered color and impression maps from the approved mark. The impression is a scalar mask with one at the bottom of the groove and zero at untouched wax. Sample it once into a small CPU buffer, flip V when indexing top-down image rows, and keep this data in linear space. The printed color map uses sRGB.
2. Use the closed wax geometry. Pass the Three.js namespace and a function `press(u,v)` reading that mask. It builds an 80 × 88 face, a raised lip, seven perimeter rings, a closed back, two material groups and two morph targets with their own normals. The default body spans about one scene unit and is about one tenth as thick. Increase face resolution where a narrow glyph needs more samples, or supply a fine normal map for sub-grid detail.
3. Give the face a soft highlight and polish the compressed outer edge. These starting values are from the landing page:

```js
import { makeWaxGeometry } from 'the upstream file wax-geometry.mjs';
colorMap.colorSpace = THREE.SRGBColorSpace;
const rim = new THREE.MeshPhysicalMaterial({
  color: 0xad281a, metalness: 0, roughness: 0.28,
  clearcoat: 0.67, clearcoatRoughness: 0.19, ior: 1.47
});
const face = rim.clone();
face.color.set(0xffffff);
Object.assign(face, { map: colorMap, roughness: 0.39, clearcoat: 0.42 });
const seal = new THREE.Mesh(makeWaxGeometry(THREE, press), [face, rim]);
```

4. Feed the same environment and sun used by the hero into the seal. For a lightweight subsurface approximation, transform the direction **toward** the sun into seal-local space and measure the distance from the surface point to the first slab exit along that ray. Use the current deformed point and allow a shorter path at the tapered lip. Transmitted color scales as `exp(-thickness * absorptionRGB)`. In the unit-size example, `[12, 25, 51]` absorbs blue fastest. Multiply by backlighting and the sun's shadow visibility. Reduce transmission under pale printing. The mark should dim under a branch and the thin edge should warm when the gap reopens.
5. Animate two small, independent changes to the rim. For time in seconds, try `0.48 + 0.45 * sin(0.85*t + 0.3)` for flow and `0.40 + 0.36 * sin(0.63*t - 1.4)` for sag. The glyph travels on the same UVs and vertices. Hold a composed pose under reduced motion. Place the seal relative to the neutral cover camera and let subsequent orbit reveal its sides.

**Check in motion.** Orbit from face-on to grazing, pass a light across the impression, then put the sun behind a blocker. The groove should cast a moving highlight, the rim should pick up transmitted color, and the print should stay registered at both morph extremes. Match absorption to the new object's physical scale if you resize the mesh.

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

Adapted from MengTo/Skills, file agent-skills/3d/sculpt-wax-seals/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
