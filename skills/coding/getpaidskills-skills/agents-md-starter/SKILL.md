---
name: agents-md-starter
description: Creates or upgrades a repository's AGENTS.md (read by Codex, Cursor, and other agents) and a CLAUDE.md that imports it, so Claude Code, Codex, Cursor and Gemini CLI share one set of project rules. Scans the repo to detect languages, package manager, real build/test/lint commands, framework, directory layout and existing rule files (.cursorrules, .cursor/rules, CLAUDE.md, copilot-instructions), then writes a concise, verified rules file. Use when the user asks to set up AGENTS.md or CLAUDE.md, 'project rules', 'make Claude Code and Codex follow the same conventions', onboard A skill to a repo, or migrate .cursorrules.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, getpaidskills-skills, getpaidskills-skills
  tier: coding
  category: getpaidskills-skills
  origin: imported
  source_url: https://github.com/getpaidskills/skills/tree/55b8840c90535f90405923bb2cce5d648158ddb0/skills/agents-md-starter
  source_license: MIT
  source_author: 2026 GetPaid Skills
---

# Agents Md Starter

> Imported from getpaidskills/skills skill, imported from [getpaidskills/skills](https://github.com/getpaidskills/skills/tree/55b8840c90535f90405923bb2cce5d648158ddb0/skills/agents-md-starter) (MIT, by 2026 GetPaid Skills) and normalised for SkilLab.

## When to use

- Use when the user asks to set up AGENTS.
- Not for: requests outside imported from getpaidskills/skills. Say so and suggest a better-suited skill.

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

### agents-md-starter

Output: `AGENTS.md` at the repo root as the single source of truth, plus `CLAUDE.md` containing
`@AGENTS.md` (Claude Code reads CLAUDE.md and supports `@path` imports). Every command in the file
must have been **run successfully** or be clearly marked as unverified.

#### Step 1 — Scan

```bash
python3 the upstream file scan_repo.py /path/to/repo            # human summary
python3 the upstream file scan_repo.py /path/to/repo --json     # facts as JSON
python3 the upstream file scan_repo.py /path/to/repo --draft > AGENTS.draft.md   # filled template
```
It detects: languages by file count, package manager from lockfiles, scripts in `package.json`,
`Makefile` targets, `pyproject.toml` tools (pytest, ruff, mypy, uv/poetry), Go/Rust/Java build files,
frameworks (Next.js, Astro, Vite, Django, FastAPI, Rails…), monorepo workspaces, CI workflows, env
example files, and existing agent rule files. It never executes repo code.

#### Step 2 — Read before writing

- Read every existing rule file it found (`CLAUDE.md`, `.cursorrules`, `.cursor/rules/*.mdc`,
  `.github/copilot-instructions.md`, `GEMINI.md`, `CONTRIBUTING.md`). Keep their real rules;
  merge, de-duplicate, drop the generic ones ("write clean code").
- Read the CI workflow: the commands CI runs are the most reliable definition of "tests pass".
- Skim 2–3 representative source files to capture actual conventions (naming, error handling,
  import style) — do not invent conventions the code does not follow.

#### Step 3 — Verify commands

Run install/build/test/lint commands from the draft (in a safe way: no deploy, no migrations against
real databases, no publishing). For each: keep it if it works; fix it if the right variant is obvious;
otherwise mark `(unverified)` and tell the user. Note how long the test suite takes if slow.

#### Step 4 — Write AGENTS.md

Start from `the upstream file AGENTS.template.md`. Rules for good content:
- **Short.** Aim for under ~150 lines. Agents read this on every task; every line costs context.
- **Specific and checkable**: "Run `pnpm test --filter web` before committing" beats "test your code".
- Put the commands first. Then layout, conventions, gotchas, and "do not" rules.
- Record the non-obvious: generated files not to edit, env vars needed for tests, the one slow
  test to skip locally, where secrets must never go.
- Monorepos: root AGENTS.md for shared rules + nested `packages/x/AGENTS.md` for package-specific
  commands (agents that support it read the nearest file).

#### Step 5 — Wire up the other tools

- **Claude Code**: create `CLAUDE.md` from `the upstream file CLAUDE.template.md` (it contains `@AGENTS.md`).
  If a CLAUDE.md already exists, move its rules into AGENTS.md and leave Claude-only notes below the import.
- **Codex**: reads `AGENTS.md` natively — nothing else needed.
- **Cursor**: reads `AGENTS.md` at the root; migrate `.cursorrules` content into AGENTS.md and,
  after the user agrees, delete `.cursorrules` (deprecated). Keep `.cursor/rules/*.mdc` only for
  glob-scoped rules.
- **Gemini CLI**: reads `GEMINI.md` by default; set `"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}`
  in `.gemini/settings.json` or create a one-line GEMINI.md pointing to AGENTS.md. Check the
  installed version's docs if this key has moved.
- Symlinks (`ln -s AGENTS.md CLAUDE.md`) also work but break on Windows checkouts without
  `core.symlinks`; the import approach is safer.

See `the upstream file tool-support.md` for the file each tool reads.

#### Step 6 — Report

List: files created/changed, commands verified (with result), commands marked unverified, rules
dropped as duplicates or generic, and anything you need the user to decide (e.g. delete `.cursorrules`?).
Do not commit unless the user asked.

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

Adapted from getpaidskills/skills, file skills/agents-md-starter/SKILL.md, at commit 55b8840c9053. Licence: MIT. Copyright 2026 GetPaid Skills. See LICENSE.txt or the repo's licenses/ folder.
