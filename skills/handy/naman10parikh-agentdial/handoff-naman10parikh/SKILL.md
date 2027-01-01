---
name: handoff-naman10parikh
description: Saves the session to .claude/handoff.md so the next one can carry on. Use when ending with work left, switching task, low on context, or after the chat was shortened.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, naman10parikh-agentdial, naman10parikh-agentdial
  tier: handy
  category: naman10parikh-agentdial
  origin: imported
  source_url: https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/.claude/skills/handoff
  source_license: MIT
  source_author: Naman Parikh
---

# Handoff Naman10parikh

> Discovered in naman10parikh/agentdial skill, imported from [naman10parikh/agentdial](https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/.claude/skills/handoff) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when ending with work left, switching task, low on context, or after the chat was shortened.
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

### Handoff

Write `.claude/handoff.md`, at most one page. If the old one still holds open work, carry that over first, then replace the text. A new session must be able to start from this file alone.

1. **Goal.** What was asked for, in the asker's words where they matter.
2. **State.** Each item: done with its proof, in progress, or blocked and on whom.
3. **Broken now.** The exact error, the likely cause and the command that shows it.
4. **Decisions.** What was chosen and why, and any correction that was given.
5. **Files changed.** Full paths, one line each. Say what is not committed.
6. **Next step.** The exact command or edit to start with, then the two after it.

If agents are still running, add what each one is doing and where its output goes.

Before writing, run the build and tests and record the true result, even if it is red. Update `CONTEXT.md` if the repository has one. Report anything that waits on the maintainer, and do not leave it only here.

Never put a secret, or the text of one, in this file.

#### After the chat was shortened

Read `.claude/handoff.md`, check it against `git status` and `git log --oneline -5`, and carry on. If `~/.claude/CLAUDE.md` sets a limit on how often a chat may be shortened, follow it.

If a fresh session is needed and this repository has a script that starts one, check that it opens this repository, then use it. If not, give one line to paste. Never just say "please start a new chat."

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

Adapted from naman10parikh/agentdial, file .claude/skills/handoff/SKILL.md, at commit 12523ee85232. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
