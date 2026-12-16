---
name: neoclassical-ledger-ui
description: Design parchment editorial interfaces with neoclassical object paintings, ledger typography and printed rules. Use for art-directed portfolios, finance showcases, or studio case studies.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/neoclassical-ledger-ui
  source_license: MIT
  source_author: 2026 Meng To
---

# Neoclassical Ledger UI

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/neoclassical-ledger-ui) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for art-directed portfolios, finance showcases, or studio case studies.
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

### Neoclassical Ledger UI

Use the page as an illustrated ledger. Couple each financial or studio action to an object with a readable silhouette, such as a folded invoice, an open journal, or linked brass rings. Separate material, text and rules so the same visual system survives at phone size.

Extracted from the Folvra studio ledger. Open the working example and its recreation prompt.

#### Establish the paper

Start with paper #efe2c8, lighter sheet #f9eed7, ink #2c241b, body #514537, muted #695841 and rule #cdbb98. Tile a low-alpha continuous grain beneath content. Place a faint engraved impression in selected open areas. Keep the center of text blocks clean.

#### Set the hierarchy

Use one or two large sans words for a chapter, a book serif for editorial sentences and a mono face for ledger categories. The Folvra specimen uses Geist Sans, Serif and Mono. A chapter title can grow from 62px to 156px; compare its longest word with the available phone width. Start metadata at 11px. Keep each word together during letter reveals.

#### Compose the spread

Use a two-column folio for four services. Reserve one side of each entry for its cutout and the other for an index, title and brief explanation. Size the art by visible ink bounds. Preserve open paper around the fingers, rings or page edges. Use a broken ink rule between entries and one thin vertical rule at the column split. On narrow screens stack entries and place the art clear of the body copy.

#### Check paper and ink

Inspect the first and last lines of every heading at 390px. At desktop size, read each service from the title to the object to the note. Check the same page with grain disabled. If text becomes easier to read, lower the grain. Use the Painted Product Showcase skill when a moving product UI is the focus.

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

Adapted from MengTo/Skills, file agent-skills/web-design/neoclassical-ledger-ui/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
