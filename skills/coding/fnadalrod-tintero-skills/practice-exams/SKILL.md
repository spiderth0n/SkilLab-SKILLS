---
name: practice-exams
description: Use when the user asks Tintero for a practice test, quiz or multiple-choice exam from their notes (one topic, or a mock exam of the whole syllabus), or wants a test they took to be corrected and explained. Triggers on 'a full practice exam', 'test me on these notes', 'quiz me', 'correct my answers', 'why was the assistant wrong'. To schedule and track reviews from test results, use spaced-repetition.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: coding
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/practice-exams
  source_license: MIT
  source_author: Tintero
---

# Practice Exams

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/practice-exams) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user asks Tintero for a practice test, quiz or multiple-choice exam from their notes (one topic, or a mock exam of the whole syllabus), or wants a test they took to be corrected and explained.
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

### Practice exams

Example request: "Give me a 20-question quiz over units 1 to 6, as hard as the final."
`create_practice_test` states its format rules and its quality rules. This skill is the work before and after: choosing what to ask, building each question, and checking the result.

#### 1. Plan

1. `get_writing_guidelines`; it wins over this skill.
2. Read the notes in scope in full. A question you cannot point to in the notes is not asked.
3. Count what the user asked for (default 10 for a topic, 30 for a syllabus) and make the test that size. If the guide asks for five options, make the four-option test and say so.
4. For a syllabus, list the topics with their weight (the length and density of the notes) and assign questions before writing any: for 30 questions over 6 topics, 4 to 6 each, more where the topic is denser. Mix the order of topics, like a real exam.
5. Reserve at least a quarter of a mock exam for questions that need two topics at once ("which stage of cell respiration uses the oxygen that photosynthesis releases, and in which organelle does each happen?"). Each of those must be answerable from the notes of both.

#### 2. Build each question

- Ask for what an exam asks. First list the key data of the topic (every date, figure, name and place the notes give weight to) and make sure most of them are asked, either as the question or inside it; then make at least a third ask for a cause, a consequence, a comparison or an order. A causal question still names its data ("the 1929 crash, which wiped out a third of share values, led to..."). Skip anecdotes.
- One answer is right according to the notes; no question where two options are defensible.
- **Distractors are mistakes a student would really make**, taken from the same notes: the date of a neighbouring event, the cause confused with the consequence, the actor of another topic, a true statement that answers a different question. Never an absurd option, a joke, "all of the above" or "none".
- **The four options have the same length and form.** Write the right option, then make the others the same length and with the same amount of detail. If the right one needs a qualification, give each distractor one.
- **Explanation:** one sentence why the answer is right, one sentence why the most tempting distractor is wrong, citing the fact from the notes. `quote` is literal.
- Do not repeat a fact in two questions with other words. Coverage over the topic, not three paragraphs.

Bad: "When was the crash? A) 1929 B) In New York, after years of buying shares on credit, prices collapsed C) Blue D) 1990".
Good: "What did the crash of 1929 lead to? A) A wave of bank failures, as depositors ran to withdraw their savings B) A rise in exports, as prices fell abroad C) Higher wages, as factories competed for workers D) A new stock exchange, built by the investors"; the explanation says why B is the tempting one.

#### 3. Check before reporting

Read your own questions once and count: longest option equal to the right one in how many (should be well under half), questions of cause or comparison (a third or more), questions per topic, cross-topic questions. Fix with `update_practice_test` if you saved too early; it replaces the whole test, so use it only on your own test.

#### 4. Correcting a test the student took

The app grades the test inside the document, but the agent cannot read the student's answers from it. Ask the student for their answers (or the questions they got wrong), read the test with `get_doc_content`, and compare with the key. Then create a document with `create_doc`: for each wrong answer, the question, what they chose, why it is wrong, why the right one is right, and the page of the notes to reread; at the top, the score and the topics that failed most. Do not use `update_practice_test` for this: it replaces the questions and clears the saved attempt. If they want to retake, make a new test focused on the failed topics with fresh distractors.

#### 5. Report

In the chat: the name of the test, the number of questions per topic, and any difference from what was asked.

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

Adapted from fnadalrod/tintero-skills, file skills/practice-exams/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
