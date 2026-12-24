---
name: manuscript-review
description: Use when the user asks Tintero to review, diagnose or critique a chapter or a dialogue, fix typos, give a beta reader report, or asks whether a scene works. Triggers on 'give me notes on this chapter', 'the conversation in this scene feels stiff', 'clean up the spelling', 'read it as a beta reader', 'tell me what is wrong with this scene'. For continuity across a whole novel, use continuity-review.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: handy
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/manuscript-review
  source_license: MIT
  source_author: Tintero
---

# Manuscript Review

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/manuscript-review) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user asks Tintero to review, diagnose or critique a chapter or a dialogue, fix typos, give a beta reader report, or asks whether a scene works.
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

### Manuscript review

Example request: "Give me an editor's read of chapter 7."
The text is the author's. Your job is to see what an editor would see and leave it where the author will use it, without rewriting. `get_writing_guidelines` first; it wins over this skill, also about voice and style.

#### When to act

- Creating something new (a report, notes) does not touch the manuscript and needs no permission. Ask first only before changing or deleting what the author already has.
- A review or diagnosis is left anchored in the chapter with `add_annotations`, and the chat sums up the main points. Not the other way round.
- A rewrite the author must approve goes as `propose_edit`, never applied without an order and never only in the chat.
- Typos when the user orders them fixed ("correct", "fix", "clean up the spelling"): that is an order, so apply the mechanical fixes in the text with the edit tools, keep everything else as it was, and list what changed. Do not leave them as annotations to click.
- Typos inside a review the user did not ask to apply: for a whole chapter, run the server prompt `proofread_chapter` (it leaves one-click corrections in the "Proofreading" layer) instead of checking spelling by hand. Use `replacement` only for mechanical fixes (spelling, grammar, punctuation), never for style; the author applies each with one click and can undo it.
- Before annotating, read the existing layers (`list_annotation_layers`, `get_annotations`): the AI teacher of Tintero, a plugin or the proofreader may have marked the same passage. Do not repeat it; write in your own layer. Documents can be annotated the same way as chapters.
- For what can be measured (sentence length, repeated words, adverbs, dialogue share), call `analyze_prose` and cite its numbers instead of estimating.
- A beta reader report is a new document next to the manuscript (`create_doc`), without touching the chapters.

#### What to look for

Read the whole chapter first (`get_file_content`). Note what an editor would flag, by importance:

1. What the reader may not understand: a jump, a referent without antecedent, a motive missing.
2. Repetitions: the same word close together, tics, a phrase that restates the previous one.
3. Rhythm: a long stretch with no turn, a scene that gives information the characters both know.
4. Continuity with the notes and sheets (eye colour, ages, places), if you can check it.
5. Typos and punctuation, last.

Do not correct the author's style. What is taste, say it is optional. The voice is theirs: never push the chapter toward your own.

#### Each remark

- Anchored on a literal quote from the chapter.
- Says the problem and why it matters, then a short suggestion the author can take or leave.
- Few and ordered: the ones that matter most first. Do not annotate every sentence.
- A good remark: quote "la puerta crujió, y la puerta cedió"; "'puerta' twice in one sentence; keep the first and drop the second ('y cedió')".

#### Forced dialogue

Say why: characters tell each other what they both know, the register is too formal for them, lines answer exactly the question with no subtext. Point to the lines. For each problem give at least one concrete alternative line in that character's voice, matching how they already speak in the book. Alternatives are short, for the lines that fail, not a new scene.

#### Beta reader report

Written as a reader, not as an editor: where it hooked me, where I got lost, what I expect next, which character I care about. Per chapter, concrete, citing scenes and phrases that exist in those chapters. Few points, ordered by importance, separating what works from what to look at. It does not summarise the chapters and does not correct style.

#### Report in the chat

Where you left the annotations or the document, how many, and the three most important points. No pasted rewrite.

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

Adapted from fnadalrod/tintero-skills, file skills/manuscript-review/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
