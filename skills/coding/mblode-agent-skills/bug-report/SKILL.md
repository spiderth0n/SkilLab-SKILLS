---
name: bug-report
description: Turns a Larch Tasks user complaint into a reproducible bug ticket. Use when asked to 'file a bug', 'write this up as a ticket', or 'can you reproduce this'.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, mblode-agent-skills, mblode-agent-skills
  tier: coding
  category: mblode-agent-skills
  origin: imported
  source_url: https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/stops-for-review/base/skills/bug-report
  source_license: MIT
  source_author: 2026 Matthew Blode
---

# Bug Report

> Imported from mblode/agent-skills skill, imported from [mblode/agent-skills](https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/stops-for-review/base/skills/bug-report) (MIT, by 2026 Matthew Blode) and normalised for SkilLab.

## When to use

- Use when asked to "file a bug", "write this up as a ticket", or "can you reproduce this".
- Not for: requests outside imported from mblode/agent-skills. Say so and suggest a better-suited skill.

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

### Bug Report

#### Steps

1. Restate the complaint as expected behaviour and actual behaviour, one sentence each.
2. Reproduce it locally. Recurring-task bugs usually need the clock moved: set `LARCH_NOW` to an ISO timestamp before starting the server.
3. Reduce the steps to the fewest that still show it.
4. Write the ticket: title as the actual behaviour, numbered steps, expected, actual, and the commit you reproduced on.

#### Gotchas

- "My task disappeared" is almost always a filter, not data loss. Check the saved view's filters before anything else.
- Do not attach a database dump to a ticket. Attach the task ids.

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

Adapted from mblode/agent-skills, file skills/agent-skills-creator/evals/fixtures/stops-for-review/base/skills/bug-report/SKILL.md, at commit 63e973e12d9b. Licence: MIT. Copyright 2026 Matthew Blode. See LICENSE.txt or the repo's licenses/ folder.
