---
name: sprint
description: Plan a focused development sprint. Breaks large goals into 2-hour chunks with dependencies and parallelization opportunities. Use when the user needs a plan a focused development sprint.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, naman10parikh-agentdial, naman10parikh-agentdial
  tier: handy
  category: naman10parikh-agentdial
  origin: imported
  source_url: https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/archive/2026-12-25-lean-harness/claude/skills/sprint
  source_license: MIT
  source_author: Naman Parikh
---

# Sprint

> Discovered in naman10parikh/agentdial skill, imported from [naman10parikh/agentdial](https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/archive/2026-12-25-lean-harness/claude/skills/sprint) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when the user needs a plan a focused development sprint.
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

#### Process

1. **Clarify the goal** — restate it in one sentence. If ambiguous, ask.
2. **Decompose** — break into subtasks, each completable in ≤2 hours.
3. **Map dependencies** — what blocks what? Draw the DAG.
4. **Prioritize** by:
   - Unblocks the most downstream work
   - Highest user-facing value
   - Lowest technical risk
5. **Identify parallelism** — which tasks can subagents handle simultaneously?
6. **Estimate** — realistic time per task (include testing).
7. **Output** — numbered checklist with `[ ]` checkboxes.

#### Output Format

```markdown
## Sprint: {goal}

**Estimated total:** {hours}h | **Parallelizable:** {count} tasks

### Critical Path (sequential)

- [ ] Task 1 — {description} (~{time}) [blocks: 2, 3]
- [ ] Task 2 — {description} (~{time}) [blocks: 4]

### Parallel Work (can run alongside critical path)

- [ ] Task A — {description} (~{time}) [independent]
- [ ] Task B — {description} (~{time}) [independent]

### Integration & Polish

- [ ] Task X — {description} (~{time}) [depends: all above]
```

#### Rules

- Never exceed 12 tasks per sprint (cognitive overload)
- Every task must have a testable definition of done
- Include "visual test with browser" as a task when UI is involved
- Include "update CONTEXT.md" as the final task always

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

Adapted from naman10parikh/agentdial, file archive/2026-12-25-lean-harness/claude/skills/sprint/SKILL.md, at commit 12523ee85232. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
