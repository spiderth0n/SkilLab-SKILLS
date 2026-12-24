---
name: explain-topic
description: Use when the user asks Tintero to explain a topic from their own notes because they do not understand it, at a level of their choice. Triggers on 'the assistant don't get this unit', 'explain it like the assistant am new to this', 'explain it simply', 'explain this chapter to me', 'teach me this part'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: handy
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/explain-topic
  source_license: MIT
  source_author: Tintero
---

# Explain Topic

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/explain-topic) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user asks Tintero to explain a topic from their own notes because they do not understand it, at a level of their choice.
- Not for: requests outside discovered in fnadalrod/tintero-skills. Say so and suggest a better-suited skill.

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

### Explain a topic from the notes

Example request: "Unit 2 makes no sense to me. Can you go over it in simpler words?"
An explanation is not a shorter copy of the notes. The student has read them and still does not get it, so repeating them in other words fails. The answer can go in the chat (a one-off explanation) or in a document if the user wants to keep it; the user decides, ask only if it is long.

#### 1. Prepare

1. `get_writing_guidelines`: the project guide wins over this skill.
2. Read the whole topic, then `find_passages` for related mentions in other notes. Only what the notes say is a fact.
3. Find the level: what the student already knows (ask once only if you cannot tell), and the register they want. Offer two levels in the same answer when unsure: "in one paragraph" first, then "step by step".

#### 2. How to explain

1. Start with the point in one or two sentences: what this topic is about and why it matters.
2. Tell it as a chain of causes, in order: this happened, so this followed, so this. Every link says why, not only what.
3. Define each term the first time it appears, with plain words, even if the notes use it without explaining.
4. One example or comparison that comes from the notes. If you add a small everyday analogy to help, mark it as an analogy ("think of it as...") so it is not read as a fact of the topic.
5. Close with what to remember: three points at most.
6. End with a check of understanding: two or three questions the student can answer in their own words, with the answers hidden behind a line break or offered after they reply. Ask for causes ("why does less light slow down photosynthesis?"), not for dates.

#### 3. Rules

- Nothing concrete that the notes do not say: no dates, names or figures from memory. General context is allowed if it is marked as context.
- Check the notes against themselves while you explain. If two dates or figures cannot both be true (a treaty "eleven years after" 1648 dated 1680), say so, state which one fits the rest of the notes, and tell the student to verify it. Do not explain over the contradiction and do not silently fix it.
- If the notes do not explain why something happened, say that the notes do not say; do not fill the gap.
- Do not change the notes. Corrections go in the chat.

Bad: "Topic 4 covers the Calvin cycle, which was described in 1950, after the light reactions."
Good: "Shares were bought on credit, prices fell in October 1929, the loans could not be repaid and the banks failed. The notes date the first failures in 1931 but also say two months after the crash, which is December 1929: check which is right."

#### 4. Afterwards

If the student wants to practise, offer `practice-exams`; if they want it to keep, `summaries`.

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

Adapted from fnadalrod/tintero-skills, file skills/explain-topic/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
