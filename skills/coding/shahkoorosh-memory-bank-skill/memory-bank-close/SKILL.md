---
name: memory-bank-close
description: Verify, review, checkpoint, and close completed tasks inside a Memory Bank project. Use when finishing implementation work, conducting a prioritized Senior Engineering Code Review, enforcing open-blocker checks, creating Git Checkpoint commits, syncing tasks/_index.md rollups, logging feedback, or archiving a completed phase.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, shahkoorosh-memory-bank-skill, shahkoorosh-memory-bank-skill
  tier: coding
  category: shahkoorosh-memory-bank-skill
  origin: imported
  source_url: https://github.com/shahkoorosh/Memory-Bank-Skill/tree/fce73ea1e23db5d6cbb37755a1e33742d6b31311/skills/memory-bank-close
  source_license: MIT
  source_author: Koorosh Ghotb
---

# Memory Bank Close

> Discovered in shahkoorosh/Memory-Bank-Skill skill, imported from [shahkoorosh/Memory-Bank-Skill](https://github.com/shahkoorosh/Memory-Bank-Skill/tree/fce73ea1e23db5d6cbb37755a1e33742d6b31311/skills/memory-bank-close) (MIT, by Koorosh Ghotb) and normalised for SkilLab.

## When to use

- Use when finishing implementation work, conducting a prioritized Senior Engineering Code Review, enforcing open-blocker checks, creating Git Checkpoint commits, syncing tasks/_index.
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

### Memory Bank Close & Review (`memory-bank-close`)

Verify every task strictly, enforce blocker and checkpoint gates, sync rollups, and report outcomes clearly in 80% ASD-STE100 format.

#### Steps

1. **Senior Engineering Code Review:**
   - Inspect actual modified files and `git diff` (never rely on a summary alone).
   - Identify bugs, inconsistent logic, missing edge cases, security risks, and inefficiencies.
   - Prioritize findings strictly from **most critical to least critical**.
   - Fix all critical and major findings before closing the task.

2. **Run Verification:**
   - Execute the exact `Verification` command from the task packet (or the project test/build command).
   - Confirm output matches expected results.

3. **Run Blocker & Dependency Gate:**
   ```bash
   node "../memory-bank/the upstream file mb.mjs" check "<workspaceDir>" --task <TASK-ID>
   ```
   - Never mark a task `Done` while `ISSUES.md` has an open `blocker` belonging to `<TASK-ID>`.
   - Resolve or ask the user to reassign any open blocker first.

4. **Create Git Checkpoint:**
   - If `.git` exists, commit only the scoped files for this task:
     ```bash
     git commit -m "[<TASK-ID>] <imperative summary>"
     ```
   - Record the short commit SHA (7–40 hex chars) in `- **Git Checkpoint:**` inside the task file.
   - If no `.git` exists, set `- **Git Checkpoint:** non-git`.

5. **Update Memory Bank State:**
   - In the task file: set `- **Status:** Done`, check completed `Acceptance Criteria`, update `Files Touched`, and append a dated `Session Log` entry.
   - Update `memory-bank/activeContext.md` (max 40 lines) for a cold start.
   - Log nontrivial architectural choices or deviations in `memory-bank/decisionLog.md` (`DL-NNN`).
   - Extract durable corrections or preferences into `memory-bank/feedback.md` (consolidate to `memory-bank/tasks/archive/feedback-archive.md` if >40 rows).
   - Sync and validate:
     ```bash
     node "../memory-bank/the upstream file mb.mjs" sync "<workspaceDir>"
     node "../memory-bank/the upstream file mb.mjs" check "<workspaceDir>"
     ```

6. **Archive Completed Phase (when all tasks in the phase are `Done` or `Cancelled`):**
   ```bash
   node "../memory-bank/the upstream file mb.mjs" archive "<workspaceDir>" <PHASE>
   ```

7. **Emit 80% ASD-STE100 Task Summary:**
   Use active voice, max 20–25 words/sentence, direct verbs, conditions first, and these exact headings:
   - **What changed**
   - **How it was verified** (include Senior Code Review outcome and Commit SHA)
   - **What is next** (include phase `X/Y` count)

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

Adapted from shahkoorosh/Memory-Bank-Skill, file skills/memory-bank-close/SKILL.md, at commit fce73ea1e23d. Licence: MIT. Copyright Koorosh Ghotb. See LICENSE.txt or the repo's licenses/ folder.
