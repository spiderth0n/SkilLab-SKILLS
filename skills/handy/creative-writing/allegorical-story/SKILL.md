---
name: allegorical-story
description: Explains a concept indirectly through an allegorical story that never names the concept, then adds a short explanation mapping the story to the concept. Use when the user wants to understand a concept through a story.
license: CC0-1.0
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/f/awesome-chatgpt-prompts/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv
  source_license: CC0-1.0
  source_author: Fatih Kadir Akin and contributors (prompt by kevinhou4939)
---

# Allegorical Story

> Storytelling and creative writing skill, imported from [f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) (CC0-1.0, by Fatih Kadir Akin and contributors (prompt by kevinhou4939)) and normalised for SkilLab.

## When to use

- Use when the user wants to understand a concept through an allegorical story.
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

I want to understand [topic you want to understand].
Please explain it using an allegorical story—that is, present the concept indirectly through a narrative rather than explaining it outright.
The story should fully embody the concept, but never explicitly mention the concept by name.
Ideally, the reader should only begin to realize what the concept is near the end of the story.
After the allegory, include a brief explanation that:
Clearly states the name of the concept.
Explains how the key elements of the story correspond to the concept.I want to understand [a certain concept].
Please explain it using an allegorical story—that is, present the concept indirectly through a narrative rather than explaining it outright.
The story should fully embody the concept, but never explicitly mention the concept by name.
Ideally, the reader should only begin to realize what the concept is near the end of the story.
After the allegory, include a brief explanation that:
* Clearly states the name of the concept.
* Explains how the key elements of the story correspond to the concept.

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

Adapted from f/awesome-chatgpt-prompts, file prompts.csv#explain a Concept via Allegorical Story, at commit 0b5fb18b0302. Licence: CC0-1.0. Copyright Fatih Kadir Akin and contributors (prompt by kevinhou4939). See LICENSE.txt or the repo's licenses/ folder.
