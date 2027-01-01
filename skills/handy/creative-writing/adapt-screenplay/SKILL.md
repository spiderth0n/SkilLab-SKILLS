---
name: adapt-screenplay
description: Map an existing story, novel, treatment, or source narrative into a screen adaptation plan that identifies what becomes action, dialogue, visual information, compression, combination, or omission. Use when the user needs a map an existing story, novel, treatment, or source narrative into a screen adaptation plan that identifies what becomes action, dialogue, visual information, compression, combination, or omission.
license: Apache-2.0
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/badgids/Story-Film-Skills/tree/5ec9daf3950a987424a879ab5fef583b013afa8a/skills/adapt-screenplay
  source_license: Apache-2.0
  source_author: badgids
---

# Adapt screenplay

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**LENGTH:** keep the Draft under 260 words and never repeat a sentence or a phrase, so the `Next options:` lines always fit in the reply.
**DO THE TASK:** write the actual story, outline, scene, poem, world sheet or revision the user asked for, not advice about how to write it and not a plan.


> Storytelling and creative writing skill, imported from [badgids/Story-Film-Skills](https://github.com/badgids/Story-Film-Skills/tree/5ec9daf3950a987424a879ab5fef583b013afa8a/skills/adapt-screenplay) (Apache-2.0, by badgids) and normalised for SkilLab.

## When to use

- Use when the user needs a map an existing story, novel, treatment, or source narrative into a screen adaptation plan that identifies what becomes action, dialogue, visual information, compression, combination, or omission.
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

### Adapt Screenplay

#### Workflow

1. Read core contract, screenplay craft, style rules, canon, and the complete source material in scope.
2. Create `02_screenplay/adaptation_map.md`.
3. For each major source sequence, record its dramatic function and screen treatment: preserve, compress, combine, externalize, reorder, or omit.
4. Convert internal thought into behavior, image, sound, dialogue, or withheld information.
5. Protect causal choices and relationship turns before protecting surface events.
6. Do not write the screenplay until the map covers the ending.

#### Done

Every major source function has an explicit screen decision and no omitted material is silently lost.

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

Adapted from badgids/Story-Film-Skills, file skills/adapt-screenplay/SKILL.md, at commit 5ec9daf3950a. Licence: Apache-2.0. Copyright badgids. See LICENSE.txt or the repo's licenses/ folder.
