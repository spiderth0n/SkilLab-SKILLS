---
name: company-logos
description: Use Iconify Simple Icons logos (64x64) instead of text logos. Use when the user needs a use Iconify Simple Icons logos (64x64) instead of text logos.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/company-logos
  source_license: MIT
  source_author: 2026 Meng To
---

# Company Logos

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/company-logos) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a use Iconify Simple Icons logos (64x64) instead of text logos.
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

### Company Logos Skill

#### Use When
- A design needs recognizable brand marks without embedding custom SVG files or rendering company names as plain text.
- Logo rows, integrations grids, customer proof, partner lists, and tool badges need consistent icon treatment.

#### Workflow
1. Use Iconify Simple Icons as the default source for brand logos.
2. Render each logo in a 64x64 visual box, then scale the inner SVG to the composition density.
3. Keep logos monochrome by default; use brand color only when the surrounding design needs recognition more than restraint.
4. Align logos to a shared baseline or center grid so rows feel intentional.
5. Add accessible labels when logos are interactive or communicate important proof.

#### Guardrails
- Do not use typed company names as a replacement for logos unless no icon exists.
- Do not mix filled, outline, emoji, bitmap, and wordmark styles in one row.
- Do not hotlink random logo assets from search results.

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

Adapted from MengTo/Skills, file agent-skills/web-design/company-logos/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
