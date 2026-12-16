---
name: align-diagonal-guides
description: Align vertical guide lines to responsive content edges. Join them with mirrored SVG diagonals, precisely centered outline squares and unobtrusive line entrances. Use when the user needs a align vertical guide lines to responsive content edges.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/align-diagonal-guides
  source_license: MIT
  source_author: 2026 Meng To
---

# Align Diagonal Guides

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/align-diagonal-guides) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a align vertical guide lines to responsive content edges.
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

### Align Diagonal Guides

!Vertical rails follow the content edges and meet mirrored diagonals at small hollow squares.

Anchor a small number of guides to elements that already form a grid. Align the first rail to the left edge of the header and lower controls, the last rail to their right edge, and the inner pair to the type or image column.

#### Lay out the connections

1. Add the guide fragment as a direct child of a positioned .guide-frame. Load guides.css. Give content a higher stacking level. The overlay ignores pointer input and is hidden from assistive technology.
2. Share --edge with the actual controls and set --inner-left and --inner-right on .guides. The right value is the inset from the right. For a centered max-width container, use the larger of its gutter and half the unused width. For measured layouts, subtract the frame rectangle before writing CSS lengths. Update after fonts, resize and breakpoint changes.
3. Start a connector half a CSS pixel inside the outer 1px rail. Its width is the inner inset minus the outer inset. Use a percentage SVG line with no viewBox so its endpoints follow the span without stretching the dash pattern. Mirror the wrapper on the right and below.
4. Center hollow 6px squares on both endpoints with a 50% translation. Use the same stroke color as the line. Keep diagonals quieter than rails and hide the affected connector if a menu or projection occupies that region.
5. For narrow frames collapse a pair if there is no usable span. Shorten the diagonal height before moving the content. Limit animation to the entry stroke and a subtle passing highlight. Honor reduced motion.

#### Check

Resize through the mobile breakpoint and a wide monitor. Compare each endpoint to the center of its rail within half a CSS pixel. Check at 125% zoom and 2× pixel density, expand a popover, and click through the diagonal. No extra horizontal scrolling should appear.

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

Adapted from MengTo/Skills, file agent-skills/web-design/align-diagonal-guides/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
