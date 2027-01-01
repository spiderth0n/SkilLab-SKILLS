---
name: structure-screenplay
description: Convert screenplays, treatments, scene drafts, or narrative prose into traceable scenes, units, beats, rhythm data, and production facts. Use when a film-production workflow needs structured story evidence, resumable breakdown stages, or a reliable upstream artifact for story planning, asset design, and shot planning.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/zhangzhangco/film-production-skills/tree/47b2a6a432235e716fa2aa0d08eefae76fdb34fd/skills/structure-screenplay
  source_license: MIT
  source_author: zhangzhangco
---

# Structure screenplay

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** break the story into structured scenes and beats, not advice about the workflow.
**REPLY TEMPLATE (copy this shape exactly, changing only the content):** write exactly these parts, in this order, and nothing else:

Summary: <one sentence>
Draft:
1. Scene: <scene> | Beat: <beat> | Unit: <story unit>
2. Scene: <scene> | Beat: <beat> | Unit: <story unit>
3. Scene: <scene> | Beat: <beat> | Unit: <story unit>
4. Scene: <scene> | Beat: <beat> | Unit: <story unit>
5. Scene: <scene> | Beat: <beat> | Unit: <story unit>
6. Scene: <scene> | Beat: <beat> | Unit: <story unit>
Rhythm: <one line on pacing>
Production facts: <one line on locations, cast and props>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

Write exactly 6 numbered scene lines, numbered 1. to 6., then the Rhythm and Production facts lines. Keep each line short. Plain text only: no code fences, no headings, no bold.

Example Draft:
1. Scene: A courier arrives at the floating city | Beat: The journey begins | Unit: Setup
2. Scene: The package hums at midnight | Beat: A mystery appears | Unit: Setup
3. Scene: Sky pirates block the bridge | Beat: First obstacle | Unit: Rising action
4. Scene: The courier learns the package holds a stolen star | Beat: Revelation | Unit: Midpoint
5. Scene: A chase across the sky docks | Beat: Climax | Unit: Climax
6. Scene: The star is returned to the lighthouse | Beat: Resolution | Unit: Ending
Rhythm: Slow opening, faster middle, quiet ending.
Production facts: Three locations, four speaking roles, one glowing prop.


> Storytelling and creative writing skill, imported from [zhangzhangco/film-production-skills](https://github.com/zhangzhangco/film-production-skills/tree/47b2a6a432235e716fa2aa0d08eefae76fdb34fd/skills/structure-screenplay) (MIT, by zhangzhangco) and normalised for SkilLab.

## When to use

- Use when a film-production workflow needs structured story evidence, resumable breakdown stages, or a reliable upstream artifact for story planning, asset design, and shot planning.
- Not for: requests outside storytelling and creative writing. Say so and suggest a better-suited skill.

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

### Structure Screenplay

Convert source text into production-oriented structure without changing story facts.

#### Inputs

Read the shared request envelope and validate `payload` against `schemas/input.schema.json`.

Require:

- `payload.script_text`
- `project.id`

Treat project metadata, target scope, and prior checkpoints as constraints, not story evidence.

#### Workflow

1. Preserve the supplied text as the authoritative source.
2. Split it into scenes using explicit headings when available and conservative inference otherwise.
3. Split each scene into narrative units when location, time, objective, or dramatic condition changes.
4. Describe the rhythm curve from observable changes in pressure, pace, emotion, and information.
5. Segment units into beats with stable IDs and source ranges.
6. Add production facts for characters, locations, props, dialogue, action, sound, and continuity.
7. Record uncertain interpretation as diagnostics instead of silently completing missing facts.
8. Preserve completed stages when later work fails or a retry targets only selected IDs.

#### Output rules

Return the shared result envelope with:

- `skill: structure-screenplay`
- `data.scenes`
- `data.units`
- `data.beats`
- `data.rhythm_curve`
- `data.progress`

Every unit and beat must include a stable ID and at least one source reference. Never discard valid earlier-stage output because a later stage is partial.

Use `completed` only when every requested stage is complete. Use `partial` when useful structure exists but detail is incomplete. Use `blocked` when required source text is absent.

#### Boundaries

- Do not rewrite dialogue or invent events.
- Do not infer visual design details that are not needed for structural clarity.
- Do not create shot choices.
- Do not merge distinct characters or locations solely because their names are similar.

Read the upstream file field-guide.md when assigning IDs, source ranges, or production facts.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Draft: <the main deliverable, following the workflow above>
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

Adapted from zhangzhangco/film-production-skills, file skills/structure-screenplay/SKILL.md, at commit 47b2a6a43223. Licence: MIT. Copyright zhangzhangco. See LICENSE.txt or the repo's licenses/ folder.
