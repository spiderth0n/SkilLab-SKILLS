---
name: sylva-field-guide-layout
description: Lay out a botanical editorial UI with continuous vertical rules, sparse diagonal guides, large lightweight typography and aligned chapter labels and specimen captions. Use when the user needs a lay out a botanical editorial UI with continuous vertical rules, sparse diagonal guides, large lightweight typography and aligned chapter labels and specimen captions.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/sylva-field-guide-layout
  source_license: MIT
  source_author: 2026 Meng To
---

# Sylva Field Guide Layout

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/sylva-field-guide-layout) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a lay out a botanical editorial UI with continuous vertical rules, sparse diagonal guides, large lightweight typography and aligned chapter labels and specimen captions.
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

### Sylva Field Guide Layout

Choose one responsive inset and max-width for the hero dock, copy, pricing cards and footer. Draw the continuous vertical guides on a separate pointer-transparent layer, slightly outside the inset of the readable content. Start with strokes at 10–17% opacity. Anchor a short diagonal or registration tick to an actual image or grid intersection.

Set display type in a light geometric sans such as Lexend. Use the same family for body, captions and navigation. Start display text around clamp(3rem,8vw,8.5rem), use near-solid leading and tune its tracking at the actual headline size. Keep labels 11px or larger and body copy around 16–18px. Limit the measure of prose independently of the display width.

Use a wide reading column and a narrower media or control column. Align chapter labels and folios to the same two edges, then interrupt the interior grid intentionally with a full-width landscape. On a phone, stack the figure after its text and collapse interior rules before reducing type. Reserve space for descenders and allow wrap at large text settings.

Check left-edge alignment across a light, dark and landscape section. Inspect at 320px and with enlarged text. A guide should disappear into scenery before it competes with a label.

Open the interactive study to inspect the technique.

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

Adapted from MengTo/Skills, file agent-skills/web-design/sylva-field-guide-layout/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
