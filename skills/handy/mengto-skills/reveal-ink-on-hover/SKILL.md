---
name: reveal-ink-on-hover
description: Build a local ink-proof reveal under the pointer on a painting or transparent cutout, with aligned artwork, soft brush edges, touch interaction and a keyboard alternative. Use when the user needs a build a local ink-proof reveal under the pointer on a painting or transparent cutout, with aligned artwork, soft brush edges, touch interaction and a keyboard alternative.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/reveal-ink-on-hover
  source_license: MIT
  source_author: 2026 Meng To
---

# Reveal Ink On Hover

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/reveal-ink-on-hover) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a build a local ink-proof reveal under the pointer on a painting or transparent cutout, with aligned artwork, soft brush edges, touch interaction and a keyboard alternative.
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

### Ink on hover

Choose an object with edges worth exposing. Folvra's steel finger joints and rivets stay recognizable when the color gives way to a drawing. Export a color plate and a registered ink proof with the same artboard, transparent padding and silhouette. Seedream 5.5 can supply isolated PNG elements. Check actual alpha on two contrasting backgrounds and remove any painted checkerboard or fringe before building the interaction.

#### Open a window into the ink

Keep a single frame responsible for layout and parallax. Stack the two impressions in that frame and give them exactly the same fitting rule and transform origin. Give the ink impression an opaque paper tone inside the subject's silhouette so the metal underneath cannot show through the drawing. Preserve transparency outside it.

Place a soft mask over the ink impression. A dense center and a broken, feathered perimeter feel like wet ink soaking into paper. In the example, a small static alpha texture moves with the pointer. Compute the pointer coordinates from the visible artwork rectangle, then ease the mask toward them in one animation loop. Recompute the rectangle during scroll or resize. Convert coordinates in the artwork's local space if a parent rotates or scales it. Keep the position and radius independent so moving slowly near a fingertip still produces a readable mark.

#### Return to the painting

On pointer exit, let the ink recede. On a touchscreen, place it at the tap without capturing a scroll gesture. For keyboard users, provide a named control that switches between the two impressions. Render the final state directly for reduced motion. Leave captions, links and controls outside the decorative mask. Verify both tips of the object and the transparent area around it. A rectangular haze usually means the ink layer lost the original alpha.

Inspect the steel hand. Move from the wrist to the fingertips, tap a joint, or use **Show ink drawing**.

!Preview of Ink on hover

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

Adapted from MengTo/Skills, file agent-skills/web-design/reveal-ink-on-hover/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
