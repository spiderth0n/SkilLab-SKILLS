---
name: memory-bank-plan
description: Structured planning, risk assessment, and task decomposition workflow for AI coding agents. Use when asked to plan or design a feature, architect a change, start a new Epic or phase, or break complex work into executable Memory Bank task packets with 96%+ confidence checks, ranked Risk Matrix, and 80% ASD-STE100 approval gates.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, shahkoorosh-memory-bank-skill, shahkoorosh-memory-bank-skill
  tier: coding
  category: shahkoorosh-memory-bank-skill
  origin: imported
  source_url: https://github.com/shahkoorosh/Memory-Bank-Skill/tree/fce73ea1e23db5d6cbb37755a1e33742d6b31311/skills/memory-bank-plan
  source_license: MIT
  source_author: Koorosh Ghotb
---

# Memory Bank Plan

> Discovered in shahkoorosh/Memory-Bank-Skill skill, imported from [shahkoorosh/Memory-Bank-Skill](https://github.com/shahkoorosh/Memory-Bank-Skill/tree/fce73ea1e23db5d6cbb37755a1e33742d6b31311/skills/memory-bank-plan) (MIT, by Koorosh Ghotb) and normalised for SkilLab.

## When to use

- Use when asked to plan or design a feature, architect a change, start a new Epic or phase, or break complex work into executable Memory Bank task packets with 96%+ confidence checks, ranked Risk Matrix, and 80% ASD-STE100 approva.
- Not for: requests outside discovered in shahkoorosh/memory-bank-skill. Say so and suggest a better-suited skill.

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

### Memory Bank Planning (`memory-bank-plan`)

Convert any complex feature, Epic, or design request into verified, atomic task handoff packets before editing code.

#### Steps

1. **Load project context:**
   - If `memory-bank/` exists, run `node "../memory-bank/the upstream file mb.mjs" start "<workspaceDir>"` (or inspect `tasks/_index.md`, `activeContext.md`, and `feedback.md`).
   - For a new phase or Epic, check `memory-bank/ideas.md` for `Captured`, `Under Consideration`, or `Someday` items that belong in scope.
   - If no `memory-bank/` exists yet on a multi-task project, offer once to initialize it with the `memory-bank` skill.

2. **Stage 1 — Reach >96% Confidence:**
   - Do NOT draft the plan until you understand requirements, scope, constraints, edge cases, and non-goals with >96% confidence.
   - Ask concise, uncertainty-driven questions grounded in the actual codebase. Do not ask filler questions.

3. **Stage 2 — Draft Plan & Ranked Risk Matrix:**
   - Outline the technical approach and explicit non-goals.
   - Identify product and implementation risks.
   - Rank every risk strictly from **most risky to least risky**, each with:
     - Risk description and impact
     - Concrete mitigation and risk-reduction strategy

4. **Stage 3 — 80% ASD-STE100 Pre-Implementation Gate:**
   - Present these three exact headings using active voice, max 20–25 words/sentence, direct verbs, conditions first, and bullets/tables for 3+ items:
     - **What it is**
     - **Impact of choices**
     - **End result**
   - **STOP and wait for explicit user approval.** Do not edit code or create task files before approval.

5. **Stage 4 — Decompose & Materialize Task Packets (after approval):**
   - Assign permanent IDs: `E{n}.F{n}.T{n}` (Epic -> Feature -> Task). Never reuse or renumber IDs.
   - Create one file per task at `memory-bank/tasks/{phase}/{id}-{slug}.md` using ../memory-bank/the upstream file task-packet-template.md
   - Every task packet must include:
     - `Goal`, `Out of Scope`, `Files to Read First`, `Acceptance Criteria`, and executable `Verification` (`Command` + `Expected`).
   - Update `memory-bank/activeContext.md` (max 40 lines), then sync and validate:
     ```bash
     node "../memory-bank/the upstream file mb.mjs" sync "<workspaceDir>"
     node "../memory-bank/the upstream file mb.mjs" check "<workspaceDir>"
     ```

6. **Stage 5 — Atomic Task Execution Loop:**
   - Execute **one atomic task at a time** (if your host agent supports subagents or delegated workers, assign one task packet per worker).
   - After each task completes, run `memory-bank-close` to verify diffs, run Senior Code Review, checkpoint, and sync before moving to the next `Ready` task.
   - Pause only when a user decision, unmet dependency, blocker, or out-of-scope `ISSUES.md` call is needed — or when all planned tasks are `Done`.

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

Adapted from shahkoorosh/Memory-Bank-Skill, file skills/memory-bank-plan/SKILL.md, at commit fce73ea1e23d. Licence: MIT. Copyright Koorosh Ghotb. See LICENSE.txt or the repo's licenses/ folder.
