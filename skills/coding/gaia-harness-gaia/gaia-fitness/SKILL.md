---
name: gaia-fitness
description: Lints this project's Claude integration (skills, commands, agents, rules, hooks, settings, CLAUDE.md files, wiki) and reports an F-to-A+ grade, then offers a fix for each project-owned file and publishes what the user accepts. Use when the user needs a lints this project's Claude integration (skills, commands, agents, rules, hooks, settings, CLAUDE.md files, wiki) and reports an F-to-A+ grade, then offers a fix for each project-owned file and publishes what the user accepts.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, gaia-harness-gaia, gaia-harness-gaia
  tier: coding
  category: gaia-harness-gaia
  origin: imported
  source_url: https://github.com/gaia-harness/gaia/tree/ab81d15d38a4df1cec28d12ed98a2e8324ff8928/.claude/skills/gaia-fitness
  source_license: MIT
  source_author: Steven Sacks
---

# Gaia Fitness

> Discovered in gaia-harness/gaia skill, imported from [gaia-harness/gaia](https://github.com/gaia-harness/gaia/tree/ab81d15d38a4df1cec28d12ed98a2e8324ff8928/.claude/skills/gaia-fitness) (MIT, by Steven Sacks) and normalised for SkilLab.

## When to use

- Use when the user needs a lints this project's Claude integration (skills, commands, agents, rules, hooks, settings, CLAUDE.md files, wiki) and reports an F-to-A+ grade, then offers a fix for each project-owned file and publishes what the user accepts.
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

#### Pre-flight

It starts in the main checkout and isolates its own work before its first write. Run this first; on a non-zero exit, show what it printed and stop:

```bash
. .gaia/the upstream file main-only-lib.sh
gaia_refuse_if_worktree "/gaia-fitness" || exit 1
```

Then:

```bash
. .gaia/the upstream file main-only-lib.sh
gaia_pull_gate "/gaia-fitness"
```

On a non-zero exit, read `.claude/the upstream file pull-gate.md` and follow it with `/gaia-fitness`, this run's original arguments and the exit code.

Read `.claude/the upstream file fitness.md` from the project root and follow it exactly.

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

Adapted from gaia-harness/gaia, file .claude/skills/gaia-fitness/SKILL.md, at commit ab81d15d38a4. Licence: MIT. Copyright Steven Sacks. See LICENSE.txt or the repo's licenses/ folder.
