---
name: gaia-debt
description: Fixes open tech-debt issues on a fresh branch, through the audit and the merge, taking the issues the user numbers or the top of the backlog. Use when the user asks to fix, drain or work the tech-debt backlog or a tech-debt issue, not to list issues.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, gaia-harness-gaia, gaia-harness-gaia
  tier: handy
  category: gaia-harness-gaia
  origin: imported
  source_url: https://github.com/gaia-harness/gaia/tree/ab81d15d38a4df1cec28d12ed98a2e8324ff8928/.claude/skills/gaia-debt
  source_license: MIT
  source_author: Steven Sacks
---

# Gaia Debt

> Discovered in gaia-harness/gaia skill, imported from [gaia-harness/gaia](https://github.com/gaia-harness/gaia/tree/ab81d15d38a4df1cec28d12ed98a2e8324ff8928/.claude/skills/gaia-debt) (MIT, by Steven Sacks) and normalised for SkilLab.

## When to use

- Use when the user asks to fix, drain or work the tech-debt backlog or a tech-debt issue, not to list issues.
- Not for: requests outside discovered in gaia-harness/gaia. Say so and suggest a better-suited skill.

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

Run the GAIA **debt** workflow with these arguments: `$ARGUMENTS`

#### Pre-flight: Worktree check

This command claims a backlog issue, cuts its own isolated branch, and drives that branch's pull request to merge. It refuses to run from a linked worktree: `gaia_refuse_if_worktree` (`.gaia/the upstream file main-only-lib.sh`) detects one through the shared resolver and prints a refusal that names the main checkout. When it refuses, relay the refusal and stop.

Detection (run this first, before anything else):

```bash
. .gaia/the upstream file main-only-lib.sh
gaia_refuse_if_worktree "/gaia-debt" || exit 1
```

```bash
. .gaia/the upstream file main-only-lib.sh
gaia_pull_gate "/gaia-debt"
```

On a non-zero exit, read `.claude/the upstream file pull-gate.md` and follow it with `/gaia-debt`, this run's original arguments and the exit code, before anything below creates a branch, worktree or claim.

Read `.claude/the upstream file debt.md` from the project root and follow it exactly, treating the arguments above as its input: zero or more issue numbers (one fixes that issue, several name your own batch) and an optional trailing isolation mode. The reference's argument parser owns the grammar, and an unrecognized argument stops the run with the accepted form; no argument runs the top-of-backlog flow.

`debt.md` routes each run to at most a few of these sub-references, all under `.claude/the upstream file debt`. Read one only when a "Read ... now" line sends you there, and then read the whole file:

- `recommend.md`: the no-argument offer.
- `named.md`: validating named issue numbers and fixing one issue or a named set.
- `design-pass.md`: settling a `footprint:unknown` issue's approach before fixing it.
- `resume.md`: resuming a fix that stopped before its pull request opened.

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

Adapted from gaia-harness/gaia, file .claude/skills/gaia-debt/SKILL.md, at commit ab81d15d38a4. Licence: MIT. Copyright Steven Sacks. See LICENSE.txt or the repo's licenses/ folder.
