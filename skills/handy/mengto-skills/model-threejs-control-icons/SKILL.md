---
name: model-threejs-control-icons
description: Model and light detailed Three.js icons for small interface controls. Use for miniature objects, physically based materials, and a reusable high-density icon atlas.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/model-threejs-control-icons
  source_license: MIT
  source_author: 2026 Meng To
---

# Model Threejs Control Icons

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/model-threejs-control-icons) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for miniature objects, physically based materials, and a reusable high-density icon atlas.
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

### Model Three.js control icons

Choose the icon’s real object and its reading angle at final display size. Preserve one useful gap or outline that identifies it: the clip on a pen, the open frame of an hourglass, or the yoke around a microphone.

#### Model for the highlight

1. Shape turned parts from a lathe profile. Include a tiny radius at each shoulder so a light strip can travel across it. Use tubes for clips, yokes and handles. Put each instrument’s pieces in a common model group.
2. Spend geometry on visible silhouettes, joints and changes in material. Suggest fine knurling, mesh and brushed finish with filtered material maps when the projected spacing falls below a pixel. Check the silhouette in grayscale at 32–64 CSS pixels.
3. Separate the reflectance of metal, enamel, rubber and glass. A polished metal part needs a reflected light source with shape. Generate a PMREM environment with a wide cool strip and a narrower warm return. Add a broad key and controlled fill. Check brushed metal and dark rubber against both pale and dark controls.

#### Deliver the icons

Use one orthographic camera and stable per-icon bounds so switching state does not change the apparent scale. A small set can share an offscreen horizontal atlas. For each cell, render into a padded viewport with transparent clear and depth, or arrange objects across an orthographic strip. Keep the largest silhouette inside its cell throughout any tilt. Match the atlas resolution to the largest displayed icon and expected device scale.

For glass composites, keep color linear through lighting and use a consistent alpha convention when filtering edges. Give mip levels enough gutter to avoid neighboring colors. Save and restore render target, viewport, scissor and clear state before returning the shared renderer. Rebuild the atlas when lighting, pose, geometry or display density changes. A stationary icon strip can reuse the previous frame.

The instrument tray shows how a turned pen, a microphone and an hourglass respond to the same rig. Inspect grooves, edge highlights, transparent gaps and baseline alignment. Select each instrument by pointer and keyboard and check that its accessible label identifies the action.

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

Adapted from MengTo/Skills, file agent-skills/3d/model-threejs-control-icons/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
