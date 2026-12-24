---
name: writing-coach
description: Use when an author wants feedback to improve their own writing (novel, essay, documentation) without the agent rewriting it. Triggers on 'coach me on this chapter', 'what should the assistant improve', 'give me feedback but don't rewrite it', 'help me get better at dialogue', 'what are my habits as a writer'. Gives a few prioritised observations, each with a quote, the reason and a direction, never replacement text; left as annotations or a separate report. For a full chapter or dialogue review with edit proposals and typos use manuscript-review; for logic of an essay use argument-check.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: handy
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/writing-coach
  source_license: MIT
  source_author: Tintero
---

# Writing Coach

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/writing-coach) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when an author wants feedback to improve their own writing (novel, essay, documentation) without the agent rewriting it.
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

### Writing coach

Example request: "Read chapter 5 and tell me what I should work on. I want to learn, not have you fix it."

The author improves by deciding. Your output is observations and directions, not sentences to paste in.

#### Who does what

- `manuscript-review`: an editor's pass over a chapter or dialogue, with typos and `propose_edit` proposals the author can accept.
- `writing-coach` (this): a teacher's pass. Fewer points, patterns over single slips, a direction to try, no substitute text. Use it when the author says "teach me", "don't rewrite", "what should I practise".

If the author asks for a rewrite, switch to `manuscript-review` and say so.

#### 1. Read

1. `get_writing_guidelines`; it wins over this skill, also on voice and style. The author's voice is the standard, not yours.
2. Read the whole passage (`get_file_content` or `get_doc_content`). For habits, read at least two chapters.
3. Measure, do not estimate: `analyze_prose` gives average and longest sentence, dialogue share, adverbs and close repetitions per chapter. Cite its numbers for rhythm and tics.
4. Read what is already marked (`list_annotation_layers`, `get_annotations`): the AI teacher, a plugin or the proofreader. Do not repeat it; build on it or leave it.
5. Spelling and punctuation are not coaching: point to `proofread_chapter`.
6. For fiction, check the sheets and notes the author keeps, so you judge against their intent.

#### 2. Choose

Keep three to five observations, ordered by how much they would improve the text. Prefer patterns ("three scenes open with the weather") to single slips. Add one thing that works and why, so the author keeps doing it. Taste goes labelled as optional.

#### 3. Each observation

1. A literal quote, with where it is.
2. What happens to the reader ("the second 'suddenly' removes the surprise of the first").
3. A direction, as a question or a technique to try: "What would this line lose if the narrator did not explain the feeling?" or "Try ending the scene one beat earlier." Never a rewritten sentence, not even an example sentence.

Bad: "Better: 'The door gave way.' Replace the second clause."
Good: quote "la puerta crujió, y la puerta cedió"; "the repeated noun slows the beat of the action. Read it aloud and decide which one you need."

#### 4. Where it goes

Observations tied to a quote: `add_annotations` in your own layer (name it "Writing coach") on the chapter or document, as type "note" or "praise". Never use `replacement`: it is for mechanical fixes, and a coach does not supply text. Patterns across chapters: a separate document with `create_doc`. The chat sums up. Do not use `propose_edit` or any replace tool.

#### Check before you answer

- Between three and five observations, ordered, each with a quote.
- No observation contains a sentence the author could paste in.
- One strength is named.
- The text of the author is unchanged.
- The advice fits their guide and voice, not a generic style.

#### Report

In the chat: where the notes are, the top two observations, and one exercise to practise (for example "write the scene again in three lines of dialogue only"). The author does the rewriting.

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

Adapted from fnadalrod/tintero-skills, file skills/writing-coach/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
