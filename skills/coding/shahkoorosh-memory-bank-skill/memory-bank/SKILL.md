---
name: memory-bank
description: 'Persistent project memory and task tracking for AI coding agents. Use when starting a session in a project with a memory-bank/ folder, initializing a Memory Bank and AGENTS.md guide, capturing IDEA: notes verbatim, logging out-of-scope issues, or checking task status and blockers with the bundled zero-dependency Node.js CLI.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, shahkoorosh-memory-bank-skill, shahkoorosh-memory-bank-skill
  tier: coding
  category: shahkoorosh-memory-bank-skill
  origin: imported
  source_url: https://github.com/shahkoorosh/Memory-Bank-Skill/tree/fce73ea1e23db5d6cbb37755a1e33742d6b31311/skills/memory-bank
  source_license: MIT
  source_author: Koorosh Ghotb
---

# Memory Bank

> Discovered in shahkoorosh/Memory-Bank-Skill skill, imported from [shahkoorosh/Memory-Bank-Skill](https://github.com/shahkoorosh/Memory-Bank-Skill/tree/fce73ea1e23db5d6cbb37755a1e33742d6b31311/skills/memory-bank) (MIT, by Koorosh Ghotb) and normalised for SkilLab.

## When to use

- Use when starting a session in a project with a memory-bank/ folder, initializing a Memory Bank and AGENTS.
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

### Memory Bank (Cross-Agent Skill)

Maintain accurate, compact project context across session resets using an 8-file `memory-bank/` folder and the bundled zero-dependency Node.js CLI at the upstream file mb.mjs

#### 1. Session Start (Cold-Start Briefing)

Whenever you enter a project containing `memory-bank/`, run:

```bash
node "<path-to-skill>/the upstream file mb.mjs" start "<workspaceDir>"
```

This prints a compact briefing (max 4 KB) containing:
- Auto-computed Phase Summary from `tasks/_index.md`
- Active tasks (`In Progress`, `Blocked`, `Ready`)
- Open `ISSUES.md` entries and `blocker` alerts for active tasks
- `activeContext.md` and `feedback.md`
- `git status --short` and `git log -n 5 --oneline` drift

Rely on this briefing and load only the active task file(s). Do not read `decisionLog.md`, `ideas.md`, or `tasks/archive/` by default.

#### 2. Initializing a New Project

When the user asks to initialize or set up a Memory Bank:

1. Run:
   ```bash
   node "<path-to-skill>/the upstream file mb.mjs" init "<workspaceDir>" --name "<Project Name>"
   ```
   Do not pass `--force` unless the user explicitly asks to overwrite existing files.
2. Inspect the codebase (manifests, folder layout, scripts) and fill:
   - `AGENTS.md` (max 120 lines, based on the upstream file project-agents-template.md)
   - `memory-bank/project.md` (max 250 lines): goals, users, scope, non-goals
   - `memory-bank/architecture.md` (max 250 lines): stack, patterns, boundaries
   - `memory-bank/activeContext.md` (max 40 lines): current focus and next step
3. Verify with:
   ```bash
   node "<path-to-skill>/the upstream file mb.mjs" check "<workspaceDir>"
   ```
4. Report in 80% ASD-STE100 format (`What changed`, `How it was verified`, `What is next`).

#### 3. Activation Scope & Tiered Workflow (`S` / `M` / `L`)

- **Inside `memory-bank/`:** Apply full `S`/`M`/`L` triage, ASD-STE100 outputs, and Senior Code Review.
- **Outside `memory-bank/`:** Keep casual Q&A and small quick fixes lightweight. Still apply full planning gates on explicit planning/design requests, and offer once to initialize `memory-bank/`.

| Tier | Scope | Required Steps |
|---|---|---|
| **`S` (Quick Fix)** | <= 2 files, clear scope, no schema/arch/security impact | Implement -> verify -> self-check -> ASD-STE100 Task Summary |
| **`M` (Standard Task)** | Single feature or multi-file change | Clarify (>96% confidence) -> Top-3 Risk Check -> ASD-STE100 Plan Gate (wait for approval) -> implement -> Senior Code Review -> verify -> ASD-STE100 Task Summary |
| **`L` (Epic / Plan / Design)** | Multi-session, schema/arch change, or explicit plan request | Use `memory-bank-plan` -> execute one atomic task at a time -> close each via `memory-bank-close` |

#### 4. 8-File Routing Table

| File | Purpose | Read Cadence |
|---|---|---|
| `memory-bank/project.md` | Goals, users, scope, non-goals | On demand |
| `memory-bank/architecture.md` | Stack, patterns, boundaries (split if >250 lines) | On demand |
| `memory-bank/activeContext.md` | Cold-start pointer (max 40 lines) | Always (via `start`) |
| `memory-bank/tasks/_index.md` | Single status source + auto-computed rollups | Always (via `start`) |
| `memory-bank/tasks/{phase}/{id}-{slug}.md` | Executable task handoff packet (template) | Active tasks only |
| `memory-bank/decisionLog.md` | Append-only ADRs (`DL-001+`) | On demand |
| `memory-bank/feedback.md` | Agent corrections & preferences (max 40 rows) | Always (via `start`) |
| `memory-bank/ideas.md` | Verbatim user backlog (`I-001+`) | On demand / new phase |
| `memory-bank/ISSUES.md` | Out-of-scope bug/gap quarantine (`ISSUE-001+`) | Task start & close |

#### 5. Hard Invariants

- **`IDEA:` trigger (case-insensitive):** Capture verbatim immediately with `node "<path-to-skill>/the upstream file mb.mjs" add-idea "<workspaceDir>" "<text>" --category <cat>`, reply `Logged as I-XXX.`, and continue the turn.
- **Out-of-scope issues:** Never patch silently. Log first with `mb.mjs add-issue`, then ask the user whether to fix now or defer.
- **Dependencies & blockers:** Never start a `Blocked` task or unmet dependency. Never mark a task `Done` while `ISSUES.md` has an open `blocker` belonging to it (`mb.mjs check --task <ID>`).
- **Git Checkpoint:** Record a short commit SHA (`[<TASK-ID>] <imperative summary>`, or `non-git` when no `.git` exists) before closing, then run `mb.mjs sync`.

#### 6. 80% ASD-STE100 Output Standard

Apply to every **Plan Gate** and **Task Summary**:
- Use active voice only; max 20–25 words per sentence; one idea per sentence.
- Use plain direct verbs (avoid "utilize" or "perform validation of"). One term per concept. Max 3 words per noun cluster.
- Put conditions first ("If X fails, stop and report Y"). Avoid ambiguous "it", "this", or "that". Use bullets or tables for 3+ items.
- **Plan Gate headings:** `What it is` · `Impact of choices` · `End result` (wait for explicit approval).
- **Task Summary headings:** `What changed` · `How it was verified` · `What is next` (+ Commit SHA and phase `X/Y`).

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

Adapted from shahkoorosh/Memory-Bank-Skill, file skills/memory-bank/SKILL.md, at commit fce73ea1e23d. Licence: MIT. Copyright Koorosh Ghotb. See LICENSE.txt or the repo's licenses/ folder.
