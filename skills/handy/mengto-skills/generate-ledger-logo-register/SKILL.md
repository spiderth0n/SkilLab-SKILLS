---
name: generate-ledger-logo-register
description: Generate a family of original fictional wordmarks on a Seedream contact sheet, extract transparent assets, and present them as a partner or studio logo register. Use when the user needs a generate a family of original fictional wordmarks on a Seedream contact sheet, extract transparent assets, and present them as a partner or studio logo register.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/generate-ledger-logo-register
  source_license: MIT
  source_author: 2026 Meng To
---

# Generate Ledger Logo Register

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/generate-ledger-logo-register) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a generate a family of original fictional wordmarks on a Seedream contact sheet, extract transparent assets, and present them as a partner or studio logo register.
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

### Generate a Ledger Logo Register

Design the family on one extraction sheet. Give each brand its own type construction and silhouette, then carry the independent transparent marks into a ledger with meaningful metadata.

Extracted from the Folvra studio ledger. Open the working example and its recreation prompt.

#### Prepare the commission

Write a list of invented names, exact capitalization, discipline and one distinct visual idea per name. Check that each name stays legible around 90px wide. Folvra used the primary wordmark and symbol in the first row, then six partners in three more rows. Treat supplied real brands as supplied artwork.

#### Generate for extraction

Use the exact production prompt as a replaceable template. Request black ink on pure white, two equal columns by four equal rows, generous padding and a fixed reading order. Keep sheet labels, drawn gridlines, texture and presentation mockups out of the artwork. Folvra used Seedream 5.5 in Fil. Follow the selected provider’s normal generation and cost workflow.

#### Inspect and cut

Read every name letter by letter against the manifest before cropping. Check the grid boundaries and the smallest counters. A misspelling warrants a targeted replacement of its cell. Use the upstream file extract_sheet.py with the sheet and an ordered JSON list of output stems. It estimates the ink bounds per cell, preserves antialiasing as alpha, trims the white and exports independent lossless marks. Open them over both light and dark backgrounds to check the edges.

#### Typeset the register

Use an ordered list. Give each row or folio an index, accessible brand name and its discipline. Size the logo by the shape of its ink, retaining its aspect ratio. Use the same optical band for most marks and let unusually thin or tall symbols breathe. Check the sequence on mobile and provide alt text for every identity. The Company Logos skill covers existing brands and icon libraries.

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

Adapted from MengTo/Skills, file agent-skills/web-design/generate-ledger-logo-register/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
