---
name: llm-council-critique
description: A blunt check of finished work against what was asked, from six views. Use when the user repeats a request, says the result misses the point, or asks for the council.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, naman10parikh-agentdial, naman10parikh-agentdial
  tier: handy
  category: naman10parikh-agentdial
  origin: imported
  source_url: https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/.claude/skills/llm-council-critique
  source_license: MIT
  source_author: Naman Parikh
---

# LLM Council Critique

> Discovered in naman10parikh/agentdial skill, imported from [naman10parikh/agentdial](https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/.claude/skills/llm-council-critique) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when the user repeats a request, says the result misses the point, or asks for the council.
- Not for: requests outside discovered in naman10parikh/agentdial. Say so and suggest a better-suited skill.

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

### Council critique

First count. List every separate thing that was asked for, in the asker's words. Mark each one done with proof, partly done, or missed. Words like "every" and "all" are literal: 30 of 117 is a miss.

Then look from six views. Give each one its strongest finding with the file or line. If a view finds nothing, write "nothing found". Do not make up a fault.

1. **Architect.** Does it work as a system, or is it only words?
2. **Harness engineer.** Do we use it ourselves? Which test proves the claim?
3. **Explorer.** Is anything here new, or only old material joined together?
4. **Auditor.** What do the counts say?
5. **Skeptic.** Is this the same attempt as last time in better words?
6. **The asker.** Which of their literal words were skipped or softened?

Then:

- Fix what was asked for and missed. Do not only list it.
- If this is a second or third attempt, change the approach, not the wording.
- Keep ideas nobody asked for in a short separate list.
- Say what is still not done, and why. A partial result with the real reason beats an optimistic pass.

Skip this for small fixes and for work that has been closed ("ship it", "good enough", "stop here").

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

Adapted from naman10parikh/agentdial, file .claude/skills/llm-council-critique/SKILL.md, at commit 12523ee85232. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
