---
name: relink
description: Use when the author wants the notes, documents or chapters of a Tintero project linked to each other so they can jump between related topics, or wants every unlinked mention of one document or entity turned into an internal link. Changes only links, never the visible text. Triggers on 'link my notes together', 'connect related topics', 'link every mention of X', 'make my notes navigable'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: handy
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/experimental/relink
  source_license: MIT
  source_author: Tintero
---

# Relink

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/experimental/relink) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the author wants the notes, documents or chapters of a Tintero project linked to each other so they can jump between related topics, or wants every unlinked mention of one document or entity turned into an internal link.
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

### Relink

Example request: "My research notes are islands. Add links where one note mentions what another covers."
Turn plain mentions into internal links, so the base can be walked. The visible text stays exactly as it was: only the link mark is added.

#### 1. Targets and mentions

1. `list_docs` and `list_files`: ids, titles and the `links` each note already has. In a study or research project the notes may be chapters.
2. Decide the targets. For one named document or entity, that one. For "link my notes", every note in scope.
3. For each target, the names a reader would use for it: its title without numbering ("Unit 2. Photosynthesis" → "photosynthesis"), the main subject it covers, a character's or place's name. Read the start of each target if the title is not enough.
4. Find the mentions with `search_prose` with `in: "all"` for each name; it gives the note and the `blockIndex`. `find_passages` with `in: "all"` finds mentions in other words, but only an exact phrase can become a link.

#### 2. Choose which to link

- At most one link per target per note, on the first mention. At most about ten new links per note.
- For "link my notes", spread the links: go through every target and link it from each note that mentions it, instead of piling links onto one popular target. A base where only one note is reachable has not been linked.
- Skip a note's mentions of itself, mentions inside headings, and notes that already link to that target.
- Link only where the mention means the target (the process of unit 2, not any passing use of the word "light"). When in doubt, skip.

#### 3. Write the links

For each note, read the blocks with the mentions, then replace each block with the same text where the mention becomes `[mention](tintero://doc/<id>)`, all in one `edit_blocks` call per note. Copy the text character for character: same words, punctuation and emphasis. If a block changed since you read it, read it again; do not force it.

Do not add "See also" lines or any new text unless the author asked for it.

#### 4. Report

Per note: which words now link to which note. Then the targets that no note mentions, in case the author wants to link them by hand. Keep it to a short list.

#### What to leave to the author

Links where the mention was ambiguous (list them), and any rewording to make a mention linkable.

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

Adapted from fnadalrod/tintero-skills, file experimental/relink/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
