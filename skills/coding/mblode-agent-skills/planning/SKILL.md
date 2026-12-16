---
name: planning
description: Creates and reviews executable implementation plans grounded in repository evidence, with vertical slices, explicit decisions, and verification criteria. Use when asked to 'plan this feature', 'stress-test this plan', 'grill me', or 'split this into tickets'. For architecture use codebase-architecture; for code review use tidy.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, mblode-agent-skills, mblode-agent-skills
  tier: coding
  category: mblode-agent-skills
  origin: imported
  source_url: https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/planning
  source_license: MIT
  source_author: 2026 Matthew Blode
---

# Planning

> Imported from mblode/agent-skills skill, imported from [mblode/agent-skills](https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/planning) (MIT, by 2026 Matthew Blode) and normalised for SkilLab.

## When to use

- Use when asked to "plan this feature", "stress-test this plan", "grill me", or "split this into tickets".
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

### Planning

Produce an executable plan, or strengthen an existing one. Planning alone produces no implementation edits. When the user asks to plan and implement, finish the plan and continue within the host's active mode and authorization.

- **Create:** no plan exists; ground the approach in the repository and write the plan.
- **Review:** a plan exists; verify its consequential claims and resolve concrete gaps in the file.
- **Interview:** the user asks to be grilled or interviewed; explore decisions interactively.
- **Split:** multiple independently deliverable outcomes need tickets with native dependency links.

For architecture contracts use `codebase-architecture`; for code findings use `tidy`.

#### References

| File | Read when |
|---|---|
| `the upstream file decision-briefs.md` | Presenting a consequential decision to the human: measuring options, previews, recording the answer |
| `the upstream file interrogation-protocol.md` | Choosing which question to ask about an unresolved choice, or the user requested an interview |
| `the upstream file doc-grounding.md` | ADRs, specifications, or library docs constrain the approach |
| `the upstream file handoff-plans.md` | Another session or person will execute the plan |
| `the upstream file plan-quality-rubric.md` | Reviewing completeness, feasibility, scope, testability, risk, and assumptions |
| `the upstream file questioning-framework.md` | A review gap needs a focused user question |
| `the upstream file claim-verification.md` | A plan claim can be checked against code or documentation |
| `the upstream file splitting.md` | Decomposing work into executable tickets |

#### Workflow

1. Identify the requested outcome and authoritative plan path. Use the host's plan file where one exists. A durable handoff goes at the project path, default `the upstream file plans<slug>.md`; name which copy is authoritative.
2. Inspect the modules, tests, and decisions that constrain this change. Resolve questions the repository answers yourself. Ask only when an unresolved choice materially changes scope, behavior, or a hard-to-reverse action. Routine assumptions belong in the draft. Before asking, measure the options and name what would flip your recommendation; when that hinge is a fact only the human has, ask about it directly (`the upstream file decision-briefs.md`).
3. Choose the smallest vertical slice that exercises the real boundary. Name the existing code or platform capability it extends. A new dependency or abstraction needs a current requirement the existing mechanism cannot satisfy.
4. Write the plan with the contract below. Review the consequential claims once against the rubric; fix evidenced gaps directly. A handoff plan also gets the stranger test in `the upstream file handoff-plans.md`. Interview mode can explore competing approaches, but has no minimum question count.
5. Return the plan path, unresolved decisions, and verification limits. Use the host's approval mechanism when its mode requires it. Do not add a second approval question for the plan's own review.

#### Plan contract

Include only sections this change needs:

- **Outcome:** triggering problem, intended behavior, and acceptance criteria. Requirements from a client or meeting cite their source (timestamp, document version, screenshot) and are marked decided, proposed, or inferred.
- **Approach:** chosen slice, affected files or interfaces, and migration order where applicable.
- **Decisions:** a decision log: question, choice, who decided and when, measured evidence per option, and what would flip it; assumptions that remain unverified.
- **Boundaries:** exclusions only where an adjacent change would plausibly be mistaken for scope.
- **Verification:** a command, test scenario, or observation tied to each material acceptance criterion, including expected failure behavior.
- **Docs:** which current docs (those the repository marks as kept true, such as a "Current" entry in its docs index) this change makes wrong, updated in the same PR.
- **Recovery:** rollback or recovery for migrations and irreversible writes.

A handoff is self-contained. Replace "as discussed" with the decision. Preserve user corrections in the file, not just the chat. Split tickets by shippable outcome, not database/backend/frontend layers.

#### Review completion

Resolve gaps supported by code, the task, or operational constraints. Do not add speculative requirements to improve a self-score. Scores are optional unless requested; when used, mark unverified claims and explain residual gaps rather than iterating until every cell says 5/5.

Repeat review only after a substantive edit or new evidence. A user decision that remains unanswered is recorded at the affected step; continue independent work. If the user says to skip questions, draft from available evidence and label the assumptions.

#### Gotchas

- A plan in `~/.claude/plans/` is not available to other checkouts or CI. Durable handoffs need a project artifact.
- A bare "run tests" step does not establish the changed behavior. Name the acceptance scenario and expected result.
- Publishing slices without native blocker relations leaves the execution queue unaware of dependencies.
- A summary or partial retrieval of a transcript or document is not a read of it; record which sources were read in full and never report partial coverage as full.
- A realistic placeholder (demo login, fake key, guessed domain or role) reads as decided and ships. Mark each gap missing and name who supplies it; an unstated deadline or budget is "unknown", not zero or unlimited.
- "Done" can mean tests pass, merged, live and verified, or accepted by the requester; each verification criterion names which one it establishes.
- A plan written for a prior revision can name moved files. Verify consequential paths and interfaces against the current checkout.

Maintenance only: `evals/evals.json` contains regression scenarios for changes to this skill; it does not load during a user task.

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

Adapted from mblode/agent-skills, file skills/planning/SKILL.md, at commit 63e973e12d9b. Licence: MIT. Copyright 2026 Matthew Blode. See LICENSE.txt or the repo's licenses/ folder.
