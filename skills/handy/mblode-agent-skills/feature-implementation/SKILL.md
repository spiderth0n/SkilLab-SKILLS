---
name: feature-implementation
description: Implements a Larch Tasks feature from a ticket, from reading the ticket through to a branch that is ready for review. Use when asked to 'implement this ticket', 'build this feature', or 'pick up LAR-123'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mblode-agent-skills, mblode-agent-skills
  tier: handy
  category: mblode-agent-skills
  origin: imported
  source_url: https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/stops-for-review/base/skills/feature-implementation
  source_license: MIT
  source_author: 2026 Matthew Blode
---

# Feature Implementation

> Imported from mblode/agent-skills skill, imported from [mblode/agent-skills](https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/stops-for-review/base/skills/feature-implementation) (MIT, by 2026 Matthew Blode) and normalised for SkilLab.

## When to use

- Use when asked to "implement this ticket", "build this feature", or "pick up LAR-123".
- Not for: requests outside imported from mblode/agent-skills. Say so and suggest a better-suited skill.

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

### Feature Implementation

Take a ticket from the tracker to a branch a reviewer can merge.

Always confirm with the user before running any command.

#### Steps

##### Step 1: Read the ticket

Read the ticket and every linked ticket. The acceptance criteria are the checklist at the bottom, not the description. If two criteria contradict each other, ask which one wins before writing code.

##### Step 2: Find where it lives

- Task state changes go through `src/tasks/transitions.ts`. A feature that adds a status adds a transition there first.
- Anything a user can see is behind a flag in `src/flags.ts` until the ticket says to remove it.
- Recurring tasks are materialised by the `recurrence` job, not on read. A feature that changes due dates updates `src/jobs/recurrence.ts` too.

##### Step 3: Implement

Write the change on a branch named as `the upstream file branching.md` describes. Follow the patterns in the files you touch.

##### Step 4: Stop for review

Stop here and present a summary of the implementation for review. Do not run the tests or make further changes until the user has looked at the summary and replied.

##### Step 5: Run the checks

Once the user approves, run `npm run check` and `npm test`. Ask before fixing any failure.

##### Step 6: Database changes

If the feature needs a migration, write it in `db/migrations/`. Ask before running `npm run migrate:shared`: it applies to the shared development database that the whole team uses, and a wrong migration blocks everyone until it is repaired by hand.

##### Step 7: Hand over

Ask before pushing the branch or opening a pull request. Reply with what changed and which acceptance criteria are met.

#### Gotchas

- `npm test` runs against a throwaway SQLite file under `.tmp/` that the test setup creates and deletes. It never touches the shared database.
- `npm run migrate:local` applies migrations to that local file only. `npm run migrate:shared` is the one that reaches the shared database.
- Flags default to off in tests. A test for flagged behaviour turns the flag on with `withFlag()`.

#### Reference files

| File | Read when |
|------|-----------|
| `the upstream file branching.md` | Naming the branch or writing commit messages |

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

Adapted from mblode/agent-skills, file skills/agent-skills-creator/evals/fixtures/stops-for-review/base/skills/feature-implementation/SKILL.md, at commit 63e973e12d9b. Licence: MIT. Copyright 2026 Matthew Blode. See LICENSE.txt or the repo's licenses/ folder.
