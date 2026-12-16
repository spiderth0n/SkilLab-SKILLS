---
name: painted-product-showcase
description: Build interactive HTML product demos over expansive painted landscapes, with translucent neutral panels, sample data, and stateful charts, invoices or budgets. Use when the user needs a build interactive HTML product demos over expansive painted landscapes, with translucent neutral panels, sample data, and stateful charts, invoices or budgets.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/painted-product-showcase
  source_license: MIT
  source_author: 2026 Meng To
---

# Painted Product Showcase

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/painted-product-showcase) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a build interactive HTML product demos over expansive painted landscapes, with translucent neutral panels, sample data, and stateful charts, invoices or budgets.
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

### Painted Product Showcase

Frame a small working interface inside a much larger painting. The landscape gives scale and atmosphere while every product action in the panel updates a coherent local data model.

Extracted from the Folvra studio ledger. Open the working example and its recreation prompt.

#### Find the quiet part of the image

Place a full-width painting first. Inspect its horizon, brightest water and strongest building silhouette. Offset a compact panel into open sky or quiet water. Folvra left roughly three quarters of its harbor painting visible in a measured 1200px layout. Give the two smaller features separate landscapes and an asymmetric vertical offset.

#### Build a neutral surface

Use translucent charcoal, a subtle neutral border and a restrained shadow. Keep land and water faintly visible through the surface. Separate a high-contrast serif value from a small mono status. Avoid tinting the whole panel to match a green or warm painting. At phone width give controls room to wrap and keep part of the painting around the panel.

#### Give each scene real data

Implement live HTML buttons, tabs and status text. In the Folvra demo, available balance equals opening balance plus receipts less costs. Approve and pay a sample invoice once, then reflect the payment in the same quarter. Keep a new quarter’s data independent. A currency choice updates the amount as well as its label. A budget switch updates its whole set of values.

#### Control playback

Run a slow demonstration only while the panel is visible. Give the viewer a pause control and let manual interaction take precedence. Respect reduced motion, preserve keyboard navigation and show immediate state feedback. Verify invoice payment, switching quarter and coming back, chart inspection and currency/budget changes. Art remains visible when animation stops.

#### Source walkthrough

The offline demo includes its runtime and artwork. Read the corresponding production modules to adapt the behavior in another project. ledger.js, water.js.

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

Adapted from MengTo/Skills, file agent-skills/web-design/painted-product-showcase/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
