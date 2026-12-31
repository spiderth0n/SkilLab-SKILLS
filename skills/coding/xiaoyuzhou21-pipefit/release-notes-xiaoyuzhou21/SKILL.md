---
name: release-notes-xiaoyuzhou21
description: Draft release notes and changelogs from merged pull requests. Use when the user asks to write, summarize, or publish release notes, a changelog, or a version announcement.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, xiaoyuzhou21-pipefit, xiaoyuzhou21-pipefit
  tier: coding
  category: xiaoyuzhou21-pipefit
  origin: imported
  source_url: https://github.com/xiaoyuzhou21/pipefit/tree/0f9465eacf7bec831f740644cdf06f04eb661bdf/examples/corpus/skills/release-notes
  source_license: MIT
  source_author: Alejandro
---

# Release Notes Xiaoyuzhou21

> Discovered in xiaoyuzhou21/pipefit skill, imported from [xiaoyuzhou21/pipefit](https://github.com/xiaoyuzhou21/pipefit/tree/0f9465eacf7bec831f740644cdf06f04eb661bdf/examples/corpus/skills/release-notes) (MIT, by Alejandro) and normalised for SkilLab.

## When to use

- Use when the user asks to write, summarize, or publish release notes, a changelog, or a version announcement.
- Not for: requests outside discovered in xiaoyuzhou21/pipefit. Say so and suggest a better-suited skill.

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

### Release Notes

Group merged changes by user-visible impact. Never invent a change
that is not in the supplied commit or PR list.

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

Adapted from xiaoyuzhou21/pipefit, file examples/corpus/skills/release-notes/SKILL.md, at commit 0f9465eacf7b. Licence: MIT. Copyright Alejandro. See LICENSE.txt or the repo's licenses/ folder.
