---
name: summaries
description: Use when the user asks Tintero for a summary of a topic, a chapter or a technical document, a one-page review sheet, or a version at a given level (short summary, study summary, executive summary). Triggers on 'summarise this unit', 'make me a review sheet', 'the full scope on one page', 'an executive summary of this spec', 'what is in this chapter, short'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: handy
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/summaries
  source_license: MIT
  source_author: Tintero
---

# Summaries

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/summaries) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user asks Tintero for a summary of a topic, a chapter or a technical document, a one-page review sheet, or a version at a given level (short summary, study summary, executive summary).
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

### Summaries and review sheets

Example request: "A short summary of unit 2 to review on the bus."
The tool descriptions say where to save and that nothing outside the notes goes in. This skill is about what makes the summary good to use.

#### 1. Before writing

1. `get_writing_guidelines`: the project guide wins over this skill.
2. Read the whole source (`find_document`, `get_doc_content` or `get_file_content`). `summarize_document` costs the user time and quota and compresses without your judgement: use it only for a very long document you could not read.
3. Pick the level. If the user did not say, choose from the purpose and tell them which you chose:
   - Short summary: 3 to 6 lines, the thesis and the one result that matters. A fifth of the source at most.
   - Study summary: a third of the source or less. Every fact the user can be asked about, with its why.
   - Executive summary: what was decided or found, why it matters, what is needed from the reader. No method, no background they already know.
   - One-page review sheet: the study summary cut to what fits one page (about 350 words), as a list of facts and causes.

#### 2. What makes it good

- **Faithful.** Every figure, date, name and term is written exactly as in the source. Check each number against the text before saving. If two figures in the source contradict each other, keep both and flag it in the chat; do not choose.
- **Nothing added.** No general knowledge, no "this will be in the exam" unless the notes say so, no conclusion the source does not draw. A generalisation ("always", "the first") only if the source makes it.
- **Structured by ideas, not by the order of the text.** Group by cause, consequence, actors, definitions, or by question the reader will ask. Do not summarise paragraph by paragraph.
- **Keep the thread.** For topics with a process, each step says why it leads to the next ("the light reactions make the ATP the Calvin cycle spends"), not only a list of facts.
- **Drop the anecdotal.** Keep what has a date, a name, a cause or a consequence. Cut scene-setting and examples that only illustrate.
- **Dense phrases, short sections.** A heading per idea, one to three lines under it, key terms in bold.

Bad: a paragraph that retells the chapter in the same order, with "around the middle of the century" where the source says "1929".
Good: "Causes: shares bought on credit and farm overproduction. Trigger: the crash of October 1929. Result: bank failures and 25% unemployment by 1933."

#### 3. Technical documents

Lead with what the reader can do or must decide. Keep exact names of commands, parameters, versions and limits in code format. Put warnings and breaking changes first, not in order of appearance.

#### 4. Save and report

Create a new document with `create_doc`, named for what it is ("Topic 2 summary"), next to its source, and link the source at the top with `[text](tintero://doc/<id>)`. Never edit the source. In the chat: where it is, the level you chose, anything you flagged as contradictory or unclear. Do not paste the summary back.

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

Adapted from fnadalrod/tintero-skills, file skills/summaries/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
