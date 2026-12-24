---
name: technical-writing
description: Use when the user asks Tintero to write or improve product documentation, a user manual, API docs, a how-to guide, a reference page, a decision record, a glossary or release notes, including in a project made from the Technical Documentation template. Triggers on 'document this feature', 'write a guide for', 'write the reference for', 'record this decision', 'release notes for version', 'set up the docs'. To check a document for unsupported claims or figures that disagree, use argument-check.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: coding
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/experimental/technical-writing
  source_license: MIT
  source_author: Tintero
---

# Technical Writing

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/experimental/technical-writing) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user asks Tintero to write or improve product documentation, a user manual, API docs, a how-to guide, a reference page, a decision record, a glossary or release notes, including in a project made from the Technical D.
- Not for: requests outside discovered in fnadalrod/tintero-skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Technical writing

Example request: "Write the guide for exporting a project, and add the options to the reference."

The reader of documentation is looking for something, not reading for pleasure. Each page type answers one question, and mixing them is the usual failure.

#### 1. Before writing

1. `get_writing_guidelines`; it wins over this skill.
2. `list_docs` and `list_folders` to see the structure (the Technical Documentation template has Getting Started, Guides, Reference, Decisions, Glossary, Release Notes and To Document). Put the page in its folder; reuse an existing page before creating one.
3. Get the facts from the source the user gave (code, notes, a spec). Do not document behaviour you did not read. If you cannot verify a detail (a default, a limit), write "to verify" in the page and say so in the chat.

#### 2. Page types

- **Getting started.** The shortest route to a first result: what it is in two sentences, what you need, numbered steps, what you should see at the end. No options, no alternatives.
- **Guide per task.** Title is the task in the reader's words ("Export a project to PDF", not "Export module"). Prerequisites, numbered steps with one action each, expected result, what to do if it fails. Link to the reference for every option instead of listing them.
- **Reference.** Complete and dry, same shape for every item: name, what it does in one line, type or values, default, example. Alphabetical or by area. No narrative, no "how to".
- **Decision record.** One decision per document, numbered ("Decision 0007: ..."): Context (what forced the choice), Options considered (each with its cost), Decision (one sentence), Consequences (good and bad, what it makes harder). Status and date at the top. Never edit an old decision; write a new one that replaces it and link both.
- **Glossary.** Term, one-sentence definition, a link to where it matters. Terms the docs use that a newcomer would not know; alphabetical.
- **Release notes.** Per version: date, then Added, Changed, Fixed, Removed, each item one line in terms of what the user can now do. Breaking changes first, with what to do about them.

#### 3. Style

- Active voice, present tense, second person. One idea per sentence, short paragraphs.
- Exact names of commands, buttons, files and parameters, in code format or bold as they appear in the product. Same term for the same thing throughout.
- Code and commands in blocks the reader can copy; show the expected output.
- No marketing language, no "simply" or "just".

#### 4. Links between pages

Use internal links `[text](tintero://doc/<id>)`, with ids from `list_docs`. Every guide links to the reference entries it uses; every reference entry that has a task links back to its guide; a new term links to the glossary the first time. When you create a page, add its link from the page that should lead to it (the folder's index, "See also"), appending with `append_doc_content`; do not rewrite the page.

#### 5. Report

Which pages you created or extended, where they are, and every detail you marked to verify.

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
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

Adapted from fnadalrod/tintero-skills, file experimental/technical-writing/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
