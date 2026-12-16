---
name: slides
description: Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies. Use when the user needs a create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, nextlevelbuilder-ui-ux-pro-max-skill, nextlevelbuilder-ui-ux-pro-max-skill
  tier: handy
  category: nextlevelbuilder-ui-ux-pro-max-skill
  origin: imported
  source_url: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/4c3e245ba35b05be63768977a7e185acb95d77d4/.claude/skills/slides
  source_license: MIT
  source_author: 2024 Next Level Builder
---

# Slides

> Imported from nextlevelbuilder/ui-ux-pro-max-skill skill, imported from [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/4c3e245ba35b05be63768977a7e185acb95d77d4/.claude/skills/slides) (MIT, by 2024 Next Level Builder) and normalised for SkilLab.

## When to use

- Use when the user needs a create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies.
- Not for: requests outside imported from nextlevelbuilder/ui-ux-pro-max-skill. Say so and suggest a better-suited skill.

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

### Slides

Strategic HTML presentation design with data visualization.

#### When to Use

- Marketing presentations and pitch decks
- Data-driven slides with Chart.js
- Strategic slide design with layout patterns
- Copywriting-optimized presentation content

#### Subcommands

| Subcommand | Description | Reference |
|------------|-------------|-----------|
| `create` | Create strategic presentation slides | `the upstream file create.md` |

#### Script Paths

Script paths in this skill and its `references/` are relative to the directory that contains this SKILL.md, not to the project: `scripts/<file>` is this skill's own `scripts/` folder, and `../<skill>/scripts/<file>` is a sibling sub-skill installed alongside it. Build the full path from that directory (Claude Code reports it as the skill's base directory when the skill loads) and keep the working directory at the project root — the scripts read and write project files such as `the upstream file brand-guidelines.md`, `the upstream file design-tokens.json` or `src/` relative to it.

#### References (Knowledge Base)

| Topic | File |
|-------|------|
| Layout Patterns | `the upstream file layout-patterns.md` |
| HTML Template | `the upstream file html-template.md` |
| Copywriting Formulas | `the upstream file copywriting-formulas.md` |
| Slide Strategies | `the upstream file slide-strategies.md` |

#### Routing

1. Parse subcommand from `$ARGUMENTS` (first word)
2. Load corresponding `references/{subcommand}.md`
3. Execute with remaining arguments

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

Adapted from nextlevelbuilder/ui-ux-pro-max-skill, file .claude/skills/slides/SKILL.md, at commit 4c3e245ba35b. Licence: MIT. Copyright 2024 Next Level Builder. See LICENSE.txt or the repo's licenses/ folder.
