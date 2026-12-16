---
name: design-spatial-ar-readouts
description: Design augmented-reality typography, measurement brackets, reticles and status shapes for moving first-person footage. Use when a label needs to track a real object and remain legible.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/design-spatial-ar-readouts
  source_license: MIT
  source_author: 2026 Meng To
---

# Design Spatial Ar Readouts

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/design-spatial-ar-readouts) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when a label needs to track a real object and remain legible.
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

### Design spatial AR text and shapes

Choose what the wearer is trying to learn. For a chip inspection, put a bracket around the active probe contact and give it a short state such as “Contact.” For a fruit caliper, measure the fruit's extent along the instrument axis. Compute the reading from the same object or state that drives the marker.

#### Place the information

- Use three coordinate systems deliberately. A physical label printed on a tool belongs in its material. A marker pointing to a probe starts at a world-space contact and is projected each frame. A peripheral channel name or status reading can stay at a fixed position in the viewer's display.
- Update the camera and animated object matrices before projection. When the anchor falls behind the eye, outside the frustum or behind an opaque nearer surface, hide or attenuate the marker according to the instrument's purpose. For occlusion, compare distances in the same space or raycast from the eye to the anchor.
- Use a pair of ticks to show extent, a small bracket for a contact, and a short leader when the label would cover the work. Keep the end of the leader fixed to the target while the caption moves into clear space. An elbow or fingertip crossing the label is a useful test of the layer order.

```js
const eyePoint = anchorWorld.clone().applyMatrix4(camera.matrixWorldInverse);
const ndc = anchorWorld.clone().project(camera);
const inView = eyePoint.z < 0 && Math.abs(ndc.x) <= 1 &&
  Math.abs(ndc.y) <= 1 && Math.abs(ndc.z) <= 1;
const x = (ndc.x * 0.5 + 0.5) * outputWidth;
const y = (0.5 - ndc.y * 0.5) * outputHeight;
```

Scale text and stroke widths for the actual output. Use a restrained shadow or backing only where contrast calls for it. Apply hysteresis to a flickering numeric value or unstable state change while keeping the contact marker attached to the current sample. Review the encoded clip at phone size, especially across bright metal, fast turns and temporary occlusion.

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

Adapted from MengTo/Skills, file agent-skills/procedural-film/design-spatial-ar-readouts/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
