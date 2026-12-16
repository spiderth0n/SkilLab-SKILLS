---
name: scroll-scrubbed-object-handoff
description: Choreograph a reversible scroll handoff between layered illustrations, transforming a held object into multiple moving pieces that land in a second scene. Use when the user needs a choreograph a reversible scroll handoff between layered illustrations, transforming a held object into multiple moving pieces that land in a second scene.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/scroll-scrubbed-object-handoff
  source_license: MIT
  source_author: 2026 Meng To
---

# Scroll Scrubbed Object Handoff

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/scroll-scrubbed-object-handoff) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a choreograph a reversible scroll handoff between layered illustrations, transforming a held object into multiple moving pieces that land in a second scene.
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

### Scroll-Scrubbed Object Handoff

Measure the giving hand, receiving hand and destination, then calculate every layer from a single normalized scroll position. A shared source and destination make seven separate coins read as the same transferred advance.

Extracted from the Folvra studio ledger. Open the working example and its recreation prompt.

#### Register the contact

Keep arms, carried object, foreground finger, token and destination figure as separate alpha cutouts. Extend forearms beyond the viewport. Mark the string attachment and palm support in local image coordinates. Measure those points after layout and fonts settle and whenever the container changes size. Preserve the original composition at both ends.

#### Set the sequence

Pin the stage while the story is traversed. For the opening give, apply smoothstep from progress .008 to .285. Maintain contact before release begins around .325. Crossfade the opening between .45 and .69, then bring in the second painting between .54 and .84. Use these values as a reference for the approved pacing.

#### Move the same object

Place the fan’s origin at the measured purse position. Give each token a repeatable index offset. In Folvra fan motion starts around .33 and finishes near .62; tokens start landing around .58, with the last near .93. Reduce diameter as each token enters the laptop. Alternate lean, depth and roll and keep a brief interval in which the full exchange reads clearly. Reuse the minted artwork for both the cylinder faces and flat fallback.

#### Make seeking reversible

Calculate position, angle, opacity and scale directly from progress. Avoid spawning coins on scroll events. Hide and disable controls that belong to the outgoing scene, then restore their keyboard order on the return journey. Provide a static beginning, tokens and destination for reduced motion. Verify the beginning, grip, fan, arrival, a fast jump and the reverse path at desktop and phone widths.

#### Source walkthrough

The offline demo includes its runtime and artwork. Read the corresponding production modules to adapt the behavior in another project. handoff.js, engraving.js, paint-shader.js, coin-light.js.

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

Adapted from MengTo/Skills, file agent-skills/web-design/scroll-scrubbed-object-handoff/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
