---
name: medium-story
description: Full Medium article pipeline using native Hermes tools. Research → write → 4 parallel output agents → git commit/push. Markdown is the deliverable; HTML is opt-in. Includes pre-flight infrastructure verification, revisor-methodology fact-checking, an anti-AI-slop writing pass (banned vocabulary, structural variety, accuracy rules), a mandatory AI-generated illustration reusing the recurring series character, and a mandatory step linking your own repositories. Use when the user needs a full Medium article pipeline using native Hermes tools.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/ciberjohn/Hermes-Skills/tree/c1d3e25928216ec1f86cae873a1f88b7ca409288/medium-story
  source_license: MIT
  source_author: João Silva
---

# Medium story

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** write the actual article as a story-driven piece in Markdown, not a description of a pipeline.
**REPLY TEMPLATE (copy this shape exactly, changing only the content):** write exactly these parts, in this order, and nothing else:

Summary: <one sentence>
Draft:
Title: <article title>
1. <opening hook sentence>
2. <sentence>
3. <sentence>
4. <sentence>
5. <sentence>
6. <closing sentence>
Takeaway: <one line>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

Write exactly 6 numbered sentences, numbered 1. to 6., forming one coherent article. Keep each line short. Plain text only: no code fences, no headings, no bold.

Example Draft:
Title: The Lighthouse That Learned to Listen
1. For eighty years the lighthouse on Gull Point blinked the same warning into the fog.
2. Last winter its keeper began writing down the stories of every sailor who passed.
3. Soon ships slowed not from fear of the rocks but to share news from distant ports.
4. The keeper turned those stories into a logbook that the village now reads aloud.
5. The light still warns of danger, but it also welcomes every returning boat.
6. Sometimes the safest harbour is the one that listens.
Takeaway: Listening can turn a warning into a welcome.


> Storytelling and creative writing skill, imported from [ciberjohn/Hermes-Skills](https://github.com/ciberjohn/Hermes-Skills/tree/c1d3e25928216ec1f86cae873a1f88b7ca409288/medium-story) (MIT, by João Silva) and normalised for SkilLab.

## When to use

- Use when the user needs a full Medium article pipeline using native Hermes tools.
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

The full guidance is long, so it lives in [references/expert-guidance.md](references/expert-guidance.md). Read it before starting substantial work.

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

Adapted from ciberjohn/Hermes-Skills, file medium-story/SKILL.md, at commit c1d3e2592821. Licence: MIT. Copyright João Silva. See LICENSE.txt or the repo's licenses/ folder.
