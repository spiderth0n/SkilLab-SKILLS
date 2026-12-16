---
name: dither-ascii-ink-hover
description: Reveal warm dither dots and ASCII marks beneath the pointer on an illustration using intersecting CSS masks. Use for a printed, holographic inspection effect with a one-pass scan.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/dither-ascii-ink-hover
  source_license: MIT
  source_author: 2026 Meng To
---

# Dither Ascii Ink Hover

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/dither-ascii-ink-hover) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for a printed, holographic inspection effect with a one-pass scan.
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

### Dither and ASCII Ink Hover

Intersect a small repeating ink plate with a soft pointer-centred aperture. The plate stays fixed while the aperture moves across it. The stable registration makes the marks read as print already present in the picture.

Extracted from the Folvra studio ledger. Open the working example and its recreation prompt.

#### Make the plate

Use a transparent tile with two scales of clustered dither and a sparse alphabet such as . : + / =. Preserve empty areas and vary mark density. The specimen includes its original ledger-screen.png. For a different identity, create a matching monochrome print texture.

#### Separate the two masks

Wrap the painting in a positioned element. Cover it with a pointer-events:none pseudo-element or aria-hidden layer. Use the tile as mask-image one and a radial-gradient as mask-image two. Repeat only the tile and set mask-composite: intersect. Folvra starts with a 164 × 107 CSS-pixel ellipse, opaque around 8%, partially transparent around 42%, fading by its outside edge.

#### Aim and tint

Read the pointer against the current bounding rect. Write x and y percentages on the wrapper and reuse one animation frame for changing coordinates. Use sand on dark paint and umber on light paper. Keep the base paint visible. If strokes crawl across the image, stop moving the tile offset with the cursor.

#### Give the scan an end

Run one diagonal inspection pass on entry or explicit activation and settle to a steady ink reveal. Around 1.3–1.55 seconds fits this scale. Clear the hover state on exit or cancellation. Use a real toggle to expose a fixed comparison on touch or keyboard. Under reduced motion show the steady plate. For reflections that follow the surface angle, use Relight Painted Surfaces.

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

Adapted from MengTo/Skills, file agent-skills/web-design/dither-ascii-ink-hover/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
