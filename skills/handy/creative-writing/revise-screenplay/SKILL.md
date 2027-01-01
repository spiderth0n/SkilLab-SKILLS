---
name: revise-screenplay
description: Review and revise a screenplay for structure, scene purpose, filmability, staging, dialogue, runtime, and page economy while keeping its scene manifest synchronized. Use when the user needs a review and revise a screenplay for structure, scene purpose, filmability, staging, dialogue, runtime, and page economy while keeping its scene manifest synchronized.
license: Apache-2.0
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/badgids/Story-Film-Skills/tree/5ec9daf3950a987424a879ab5fef583b013afa8a/skills/revise-screenplay
  source_license: Apache-2.0
  source_author: badgids
---

# Revise screenplay

> Storytelling and creative writing skill, imported from [badgids/Story-Film-Skills](https://github.com/badgids/Story-Film-Skills/tree/5ec9daf3950a987424a879ab5fef583b013afa8a/skills/revise-screenplay) (Apache-2.0, by badgids) and normalised for SkilLab.

## When to use

- Use when the user needs a review and revise a screenplay for structure, scene purpose, filmability, staging, dialogue, runtime, and page economy while keeping its scene manifest synchronized.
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

### Revise Screenplay

#### Workflow

1. Read core contract, `CHARACTER_PROFILE.md`, style rules, screenplay craft, canon, `01_story/characters.md`, current story state, full screenplay, scene manifest, and line manifest when present.
2. Diagnose in this order: structure, scene necessity, scene turn, filmability, staging, dialogue, character-voice drift, line-level economy.
3. Fix scenes that do not change state before polishing dialogue.
4. Remove action that cannot be filmed or convert it into behavior or sound.
5. Check entrances, exits, props, knowledge, and relationships after every scene move.
6. Update the scene manifest and `02_screenplay/line_manifest.jsonl` immediately after screenplay changes. Preserve existing `LINE-###` IDs for surviving units; retire or remove deleted units and assign new IDs only to genuinely new production units.
7. Mark downstream preproduction and generation artifacts stale in state.

8. Run `the upstream file screenplay_consistency.py <project>` after screenplay or line-manifest edits. Do not verify dialogue with a hand-written list of character names.
9. Apply the `project-impact` procedure after accepted screenplay changes and mark affected production artifacts stale.

#### Done

Screenplay, scene manifest, and line manifest agree, `screenplay_consistency.py` passes, accepted notes are resolved, and no stale production artifact is still marked approved.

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

Adapted from badgids/Story-Film-Skills, file skills/revise-screenplay/SKILL.md, at commit 5ec9daf3950a. Licence: Apache-2.0. Copyright badgids. See LICENSE.txt or the repo's licenses/ folder.
