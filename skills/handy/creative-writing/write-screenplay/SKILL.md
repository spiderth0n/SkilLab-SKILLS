---
name: write-screenplay
description: Write a complete Fountain screenplay, scene manifest, and stable line manifest from an approved scene plan or adaptation map, using filmable action, character-specific dialogue, and traceable scene/line IDs. Use when the user needs a write a complete Fountain screenplay, scene manifest, and stable line manifest from an approved scene plan or adaptation map, using filmable action, character-specific dialogue, and traceable scene/line IDs.
license: Apache-2.0
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/badgids/Story-Film-Skills/tree/5ec9daf3950a987424a879ab5fef583b013afa8a/skills/write-screenplay
  source_license: Apache-2.0
  source_author: badgids
---

# Write screenplay

> Storytelling and creative writing skill, imported from [badgids/Story-Film-Skills](https://github.com/badgids/Story-Film-Skills/tree/5ec9daf3950a987424a879ab5fef583b013afa8a/skills/write-screenplay) (Apache-2.0, by badgids) and normalised for SkilLab.

## When to use

- Use when the user needs a write a complete Fountain screenplay, scene manifest, and stable line manifest from an approved scene plan or adaptation map, using filmable action, character-specific dialogue, and traceable scene/line IDs.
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

### Write Screenplay

#### Workflow

1. Read core contract, `CHARACTER_PROFILE.md`, style rules, screenplay craft, canon, brief, `01_story/characters.md`, `01_story/world.md` when present, current story state, and scene outline or adaptation map.
2. Write `02_screenplay/screenplay.fountain` in present tense and filmable language.
3. Keep action paragraphs short and dialogue character-specific. Use speech signatures and current relationship state without turning profile notes into exposition.
4. Create `02_screenplay/scene_manifest.json` with one object per `SCN-###`: heading, location ID, time, characters, purpose, outcome, source beat, and approximate runtime.
5. Create `02_screenplay/line_manifest.jsonl` with stable `LINE-###` records for production-relevant dialogue, action, movement, and transitions. Preserve exact dialogue text, scene ID, order, speaker ID where applicable, and whether the unit is audible, on screen, or needs blocking.
6. Keep scene IDs in the manifest rather than cluttering screenplay dialogue or headings unless the user wants visible IDs.
7. Update `story-state` with screenplay scene order and mutable state changes that differ from the source plan or adaptation.
8. Run `the upstream file screenplay_consistency.py <project>` before checkpointing. Do not write an ad hoc dialogue parser and do not hardcode character names into a verification command.
9. Run the style checker.

#### Done

The screenplay is complete through FADE OUT or an equivalent ending, scene manifest, line manifest, and story-state scene order agree, `screenplay_consistency.py` passes, and mutable narrative facts remain traceable.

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

Adapted from badgids/Story-Film-Skills, file skills/write-screenplay/SKILL.md, at commit 5ec9daf3950a. Licence: Apache-2.0. Copyright badgids. See LICENSE.txt or the repo's licenses/ folder.
