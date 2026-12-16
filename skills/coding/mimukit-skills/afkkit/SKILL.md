---
name: afkkit
description: 'Run a groomed `ready` GitHub issue, or a hotfix spec, through the whole build span unattended, covering worktree, implement, commit, QA plan, acceptance check, fix, and open PR, so the work reaches a reviewable PR with no human at the keyboard. Use when the user says ''run issue #N unattended'', ''work the ready issues while the assistant''m away'', or ''run this hotfix unattended''. It starts from a groomed issue or a written spec; planning and grooming stay attended.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, mimukit-skills, mimukit-skills
  tier: coding
  category: mimukit-skills
  origin: imported
  source_url: https://github.com/mimukit/skills/tree/70996fdd1f6648abacbbac339dd69d229ad37627/skills/afkkit
  source_license: MIT
  source_author: 2026 Mukitul Islam Mukit
---

# Afkkit

> Imported from mimukit/skills skill, imported from [mimukit/skills](https://github.com/mimukit/skills/tree/70996fdd1f6648abacbbac339dd69d229ad37627/skills/afkkit) (MIT, by 2026 Mukitul Islam Mukit) and normalised for SkilLab.

## When to use

- Use when the user says "run issue #N unattended", "work the ready issues while I'm away", or "run this hotfix unattended".
- Not for: requests outside imported from mimukit/skills. Say so and suggest a better-suited skill.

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

The full guidance is long, so it lives in [references/expert-guidance.md](references/expert-guidance.md). Read it before starting substantial work.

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

Adapted from mimukit/skills, file skills/afkkit/SKILL.md, at commit 70996fdd1f66. Licence: MIT. Copyright 2026 Mukitul Islam Mukit. See LICENSE.txt or the repo's licenses/ folder.
