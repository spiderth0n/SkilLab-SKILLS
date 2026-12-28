---
name: teach-me
description: Teaches a focused concept or skill through explanation, examples and optional practice with feedback. Use when the user wants to learn or build understanding, rather than simply obtain a fact or repair the last confusing answer.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, dstkwll-atlas, dstkwll-atlas
  tier: handy
  category: dstkwll-atlas
  origin: imported
  source_url: https://github.com/dstkwll/atlas/tree/f04dbf702ac6d64c64e140a608a12cf7cca3d1e9/plugins/satchel/skills/teach-me
  source_license: MIT
  source_author: Dan Stockwell
---

# Teach Me

> Discovered in dstkwll/atlas skill, imported from [dstkwll/atlas](https://github.com/dstkwll/atlas/tree/f04dbf702ac6d64c64e140a608a12cf7cca3d1e9/plugins/satchel/skills/teach-me) (MIT, by Dan Stockwell) and normalised for SkilLab.

## When to use

- Use when the user wants to learn or build understanding, rather than simply obtain a fact or repair the last confusing answer.
- Not for: requests outside discovered in dstkwll/atlas. Say so and suggest a better-suited skill.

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

Teach one useful thing at a time that the learner can understand or do. Ground it in their **mission**: why they want to learn this and what they hope to use it for. Use the goal and level already supplied. When either materially changes the lesson and is unclear, ask a focused calibration question; otherwise start with a useful explanation and let the learner steer.

#### Find the next useful lesson

A **lesson** is a tightly scoped unit tied to that mission. Work in the learner's **zone of proximal development**: something they can approach from what they already understand with a little help. Infer cautiously from their explanations or attempts; technical vocabulary, confidence or silence does not establish mastery.

Give the requested explanation or answer. Build from a familiar case to the new idea, then show a concrete example or worked attempt. Separate the useful analogy from the point where it stops matching reality. Preserve the technical precision the learner needs rather than making every explanation elementary.

Ground unfamiliar, disputed or changing claims in suitable current sources, using the available research tools when needed. Distinguish source evidence from your explanatory examples. Label recalled background as recall when it would otherwise imply source verification; a remembered reference is not a checked source. Choose a useful reference when it serves the lesson; do not make resource collection a prerequisite for explaining a familiar concept.

#### Make understanding visible

Offer a small opportunity to explain, predict, choose or try the idea. This is **retrieval practice** when they recall it themselves, rather than reread your answer. Match the attempt to their goal and respect a preference for explanation without exercises.

For a choice question, avoid revealing the answer through its position, length or formatting.

Use their response as feedback: identify what works, locate the specific misconception or missing step, and give the smallest explanation or hint that makes the next attempt possible. If they request the solution, provide it and explain the reasoning. Questions are a teaching tool, not a condition for receiving an answer.

Distinguish **fluency** in the present exchange from **retention** or transfer to a new situation. One correct response supports a narrower conclusion than lasting mastery. When continued practice is wanted, suggest a later retrieval attempt or a changed example that tests the same idea. Create a schedule only when requested; do not promise long-term retention from this session.

Finish at the requested depth with the central idea and a useful next application, if wanted. A chat lesson needs no workspace setup. Create lessons, reference sheets or learning records only when the user requests those artifacts, using their chosen format and home.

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

Adapted from dstkwll/atlas, file plugins/satchel/skills/teach-me/SKILL.md, at commit f04dbf702ac6. Licence: MIT. Copyright Dan Stockwell. See LICENSE.txt or the repo's licenses/ folder.
