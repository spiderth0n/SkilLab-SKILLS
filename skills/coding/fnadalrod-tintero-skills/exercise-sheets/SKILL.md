---
name: exercise-sheets
description: Use when the user wants practice exercises, problems or case studies on a topic made from their notes, with the solutions kept apart. Triggers on 'practice exercises on this unit', 'problem sheet', 'practical cases for the exam', 'develop questions with a marking scheme', 'exercises the assistant can't see the answers of'. Creates graded exercises (easy to hard) with statements taken from the notes, solutions in a separate document and a marking scheme per exercise that exercise-review can use. Multiple-choice tests are practice-exams; to correct the student's answers use exercise-review.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: coding
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/exercise-sheets
  source_license: MIT
  source_author: Tintero
---

# Exercise Sheets

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/exercise-sheets) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user wants practice exercises, problems or case studies on a topic made from their notes, with the solutions kept apart.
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

### Exercise sheets

Example request: "Five open questions on unit 3 to practise, solutions kept apart."
`practice-exams` covers multiple-choice. This skill is for open answers: develop a topic, solve a problem, analyse a case. The notes are the only source; an exercise whose solution is not in them is not set.

#### 1. Plan

1. `get_writing_guidelines`; it wins over this skill.
2. Read the notes in scope in full (`list_docs`, `list_files`, `get_doc_content`). Ask once if the topic or the number of exercises is unclear (default 5 for a topic).
3. List what the topic can ask: definitions to apply, procedures to follow, causes to explain, cases to analyse. Spread the exercises over them.
4. Grade the difficulty: first the ones that apply one idea directly, then two ideas combined, last one that needs choosing which idea applies. Mark each as easy, medium or hard.

#### 2. The sheet

Create two documents with `create_doc`, in the same folder as the notes:

- **Sheet** (what the student sees): title, short instructions, exercises numbered with their difficulty and points. The statement is self-contained and uses the data of the notes, with invented neutral names for cases ("A town of 4,000 people...").
- **Solutions** (a separate document, named "Solutions: <sheet>"): per exercise, the model answer written from the notes, the page or note it comes from, and the marking scheme.

Never put solutions in the sheet, not even collapsed or at the end. Tell the student not to open the second document until they have tried.

#### 3. Marking scheme per exercise

Written so another reader can mark without guessing: total points, the points each element earns ("names the cause: 1; links it to the consequence: 1; cites the figure: 1"), accepted variants, and the usual mistakes with the points they cost. `exercise-review` reads this document, so keep the headings "Exercise N" identical in both documents.

Bad: "Explain the crisis well. 5 points."
Good: "Explain two causes of the crisis. 4 points: each cause named, 1; each linked to its effect with an example from the notes, 1."

#### Check before you answer

- Every exercise is solvable with the notes alone, and its solution cites where.
- Difficulty rises along the sheet and each exercise says its level.
- The sheet contains no solution, hint or marking scheme.
- Points add up to the stated total, and each exercise has the same number in both documents.
- No exercise repeats another with other words.

#### Report

In the chat: the names of both documents, the number of exercises by level, the total points, and the topics not covered. No solutions in the chat. Offer `exercise-review` for when the student has answered and `spaced-repetition` for the review plan.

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

Adapted from fnadalrod/tintero-skills, file skills/exercise-sheets/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
