---
name: design-neoclassical-pages
description: Translate painted and engraved references into responsive neoclassical landing pages with paper surfaces, editorial type and working HTML controls. Use when the user needs a translate painted and engraved references into responsive neoclassical landing pages with paper surfaces, editorial type and working HTML controls.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/design-neoclassical-pages
  source_license: MIT
  source_author: 2026 Meng To
---

# Design Neoclassical Pages

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/design-neoclassical-pages) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a translate painted and engraved references into responsive neoclassical landing pages with paper surfaces, editorial type and working HTML controls.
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

### Neoclassical UI

Start with the story of the page. A studio ledger can borrow the space, type and thin rules of a printed account book. Choose a motif that explains the work, such as a ferry for a handoff or a harbor for a studio's incoming receipts. Reserve high contrast and fine detail for the subject and for the numbers readers need to compare.

#### Translate the composition into code

In the art reference, mark the headline baseline, the silhouette, the horizon and the empty space around them. Rebuild the layout in HTML and CSS. Export the setting as one background and separate the foreground objects when they need parallax. Render the headline, figures, labels and actions as actual text and controls. This makes the same spread work at a second width and lets readers select a figure or operate a tab.

#### Work at three type sizes

Use an oversized, tightly spaced sans heading for the chapter, a book serif for the short editorial line and small, tracked labels for account metadata. Set figures in tabular numerals. Check the longest heading on a narrow phone before choosing its minimum size. A warm ground around #efe2c8 and dark ink around #2c241b give the typography room. For a fine frame, start with a single translucent sepia rule and a second, lighter partial stroke. Look at the painting at normal reading size before strengthening either.

#### Compose a live product spread

Let the horizon and subject carry one side of the image. Place the interface over a quiet area on the other side, using a solid enough surface that every account figure remains readable. Use native buttons and visible keyboard focus. Below the width where the panel covers the subject, let it join the normal flow. Check the arrangement at 320px, at desktop width and with increased text size.

Open the harbor ledger. Change the quarter and compare the label, date and balance. The responsive example uses a single harbor plate, fine sepia rules, real buttons and selectable text.

!Preview of Neoclassical UI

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

Adapted from MengTo/Skills, file agent-skills/web-design/design-neoclassical-pages/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
