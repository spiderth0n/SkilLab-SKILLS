---
name: peer-review
description: Code and design review checklists, feedback quality standards, and iterative review process. Use when the user needs a code and design review checklists, feedback quality standards, and iterative review process.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/peer-review
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Peer Review

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/peer-review) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a code and design review checklists, feedback quality standards, and iterative review process.
- Not for: requests outside discovered in kabaka/spc-player. Say so and suggest a better-suited skill.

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

### Peer Review

Use this skill when conducting code reviews, design reviews, or plan reviews.

#### Review Process

1. **Understand intent**: read the description/context before looking at code.
2. **Check correctness**: does the change do what it claims?
3. **Check completeness**: are tests, docs, and edge cases covered?
4. **Check quality**: is the code readable, maintainable, consistent?
5. **Check safety**: any security, performance, or accessibility concerns?
6. **Provide feedback**: specific, actionable, categorized.

#### Feedback Categories

- **Blocking**: must be fixed before approval. Correctness bugs, security issues, missing tests for new behavior.
- **Suggestion**: recommended improvement. Style preference, alternative approach, readability enhancement.
- **Praise**: call out particularly good work. Positive reinforcement matters.
- **Question**: seek clarification. Not a request for change.

#### Feedback Quality

- Be specific: point to the exact location and explain the concern.
- Suggest a fix: don't just say "this is wrong" — propose an alternative.
- Explain why: "this could cause X because Y" is better than "don't do this."
- Be kind: critique the code, not the author.
- Distinguish taste from substance: if it works and meets standards, approve it even if you'd write it differently.
- Write review output to `.ephemeral/` and return the file path. Do not return lengthy reports inline.

#### Checklist

- [ ] Change matches the stated intent / acceptance criteria
- [ ] Tests cover new behavior and edge cases
- [ ] No obvious logic errors or off-by-one mistakes
- [ ] Error handling is appropriate
- [ ] Code follows project style conventions
- [ ] No security concerns (input validation, XSS, etc.)
- [ ] No performance regressions
- [ ] Accessibility is not degraded
- [ ] Documentation is updated if behavior changed
- [ ] Commit messages follow conventional commits
- [ ] No stray debug code, console.log, or to-do without issue reference

#### Iterative Review

When reviewing plans or designs through multiple cycles:

- Require 3+ reviewers plus a mandatory researcher for relevant external research per round, running concurrently to surface consensus and divergence. Use more reviewers for complex changes.
- Each review round should provide fresh, independent feedback.
- Don't repeat feedback already addressed — check the latest version.
- Plans should be updated in-place, not made longer with each cycle.
- Converge toward approval: if major issues are resolved, approve with minor suggestions.
- Never use ephemeral review labels (e.g., UX-01, SEC-03) in code, commits, or permanent documentation.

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

Adapted from kabaka/spc-player, file .github/skills/peer-review/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
