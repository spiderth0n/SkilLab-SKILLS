---
name: gaia-codify
description: Reviews recurring code-audit findings and, with approval, turns each into a guard. Publishes a path-scoped rule or an enforcement edit as a pull request, and outlines a deterministic check or a skill for the user to finish. Use when the user needs a reviews recurring code-audit findings and, with approval, turns each into a guard.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, gaia-harness-gaia, gaia-harness-gaia
  tier: coding
  category: gaia-harness-gaia
  origin: imported
  source_url: https://github.com/gaia-harness/gaia/tree/ab81d15d38a4df1cec28d12ed98a2e8324ff8928/.claude/skills/gaia-codify
  source_license: MIT
  source_author: Steven Sacks
---

# Gaia Codify

> Discovered in gaia-harness/gaia skill, imported from [gaia-harness/gaia](https://github.com/gaia-harness/gaia/tree/ab81d15d38a4df1cec28d12ed98a2e8324ff8928/.claude/skills/gaia-codify) (MIT, by Steven Sacks) and normalised for SkilLab.

## When to use

- Use when the user needs a reviews recurring code-audit findings and, with approval, turns each into a guard.
- Not for: requests outside discovered in gaia-harness/gaia. Say so and suggest a better-suited skill.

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

Run the GAIA **codify** workflow.

#### Pre-flight: Worktree check

This command works from a repo-wide finding tally and publishes the rules, enforcement edits and declines it writes through a pull request of its own. It starts from the main checkout and isolates its own work right before its first write, through `.claude/the upstream file isolation.md`, so it never writes onto the branch the checkout holds. A linked worktree holds someone else's work, so it refuses to run in one (`gaia_refuse_if_worktree`, `.gaia/the upstream file main-only-lib.sh`).

Detection (run this first, before anything else):

```bash
. .gaia/the upstream file main-only-lib.sh
gaia_refuse_if_worktree "/gaia-codify" || exit 1
```

```bash
. .gaia/the upstream file main-only-lib.sh
gaia_pull_gate "/gaia-codify"
```

On a non-zero exit, read `.claude/the upstream file pull-gate.md` and follow it with `/gaia-codify`, this run's original arguments and the exit code, before anything below creates a branch, worktree or claim.

Read `.claude/the upstream file codify.md` from the project root and follow it exactly.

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

Adapted from gaia-harness/gaia, file .claude/skills/gaia-codify/SKILL.md, at commit ab81d15d38a4. Licence: MIT. Copyright Steven Sacks. See LICENSE.txt or the repo's licenses/ folder.
