---
name: recall
description: Searches this repository's saved notes and lessons. Use when asked what we already know or decided, or before repeating past research.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, naman10parikh-agentdial, naman10parikh-agentdial
  tier: handy
  category: naman10parikh-agentdial
  origin: imported
  source_url: https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/.claude/skills/recall
  source_license: MIT
  source_author: Naman Parikh
---

# Recall

> Discovered in naman10parikh/agentdial skill, imported from [naman10parikh/agentdial](https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/.claude/skills/recall) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when asked what we already know or decided, or before repeating past research.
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

### Recall

1. If `the upstream file memory-search.sh` exists, run `bash the upstream file memory-search.sh "two or three key words" --limit 5`. Its header says which folders it searches; they differ between repositories.
2. Search the places it leaves out: `memory/`, `brain/`, `docs/`, `vault/`, `CONTEXT.md` and `archive/`, whichever exist.
3. No result? Try one broader word and one other name for the same thing.
4. Open the best files and read the passage. Do not answer from the search snippet.

Answer with what we know, the file and line, and its date. If two notes disagree, the maintainer's newest words win; say that they disagree. If nothing is found, say so.

#### When LEARNINGS.md is too long

Past about 500 lines, move entries older than 30 days to `memory/archive/learnings-YYYY-MM.md`. Keep every entry. Report the line counts before and after.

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

Adapted from naman10parikh/agentdial, file .claude/skills/recall/SKILL.md, at commit 12523ee85232. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
