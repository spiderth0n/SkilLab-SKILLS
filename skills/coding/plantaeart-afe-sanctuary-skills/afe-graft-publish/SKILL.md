---
name: afe-graft-publish
description: Use when the user wants to make a Graft repo public, add CI to a Graft, protect its main branch, or check it for secrets and private data before sharing. Scans the tree and history for sensitive data, checks readiness (licence, logo, pinned CI), writes a CI workflow and community files from the project's own commands, and prints the gh commands for the private-to-public switch, repo settings and branch ruleset (and the way back to private).
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-graft-publish
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Graft Publish

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-graft-publish) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when the user wants to make a Graft repo public, add CI to a Graft, protect its main branch, or check it for secrets and private data before sharing.
- Not for: requests outside discovered in plantaeart/afe-sanctuary-skills. Say so and suggest a better-suited skill.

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

### Publish a Graft repo

A Graft that goes public exposes its whole history. Work in this order, stop at the first problem, and **never run a `gh` command before the user said yes to that exact command**. The scripts never touch the network: they scan, write files inside the project, and print commands.

`S` = this skill's `scripts/` folder. All scripts take the project folder as last argument (default `.`).

#### 1. Sensitive data: stop if it blocks

`bash $S/scan-sensitive.sh [--strict]`

- Reads tracked files and the full git history: secret-shaped text, files that usually hold secrets (`.env`, keys, databases, credentials), files deleted since but still in history, local paths, large or client-looking files, public author addresses. It prints `file:line` and never the secret. gitleaks runs too when installed.
- **BLOCK** (exit 1): do not go public. A secret in history needs the secret rotated first, then the history rewritten; tell the user, never rewrite history or force-push yourself. Removing the file in a new commit is not enough.
- **WARN**: show them, let the user decide. `--strict` makes warnings fail too.
- A clean scan is pattern-based and can miss secrets without a known shape. Say so.

#### 2. Readiness

`bash $S/check-ready.sh`

Licence, README, `the upstream file logo.svg` (a plain SVG up to 64 KB, the picture the AFE Browse list shows; without one, offer the `afe-logo-creator` skill), `afe check` when `afe.yaml` exists, workflows pinned to commit SHAs, community files, a shebang and the executable bit on skill scripts. Fix every `MISS`; show every `WARN`.

#### 3. CI and community files

`bash $S/ci-init.sh --dry-run`, show the list, then `bash $S/ci-init.sh`.

- Writes only what is missing, never overwrites. It reads the project: justfile recipes `lint`, `typecheck`, `test` (else `check`) inside a Nix shell when there is a `flake.nix`, else the `package.json` scripts, else ruff and pytest. Exit 3: nothing runnable found, tell the user and ask which commands CI should run.
- Adds a `lint-skills` job when `.the upstream file skills` exists (it needs the `afe-ci-check` skill).
- Every action is pinned to a commit with its release in a comment. Refresh the pins by hand.
- Run the same commands locally before the PR; read the generated workflow once.
- Then the change goes in by pull request (the `afe-commit` skill; `afe-release` for tags). Wait for the checks on the PR and on `main` to be green: the ruleset in step 4 can only name checks GitHub has seen.

#### 4. Go public

Only on the user's explicit go, and only after steps 1 to 3 are clean.

`bash $S/publish-plan.sh` prints the numbered commands: visibility, repo settings (squash and rebase only, branches deleted on merge, no wiki), topics `afe-graft` and `afe`, a read-only Actions token, security features (secret scanning, push protection, alerts, private reports), the `Main protection` ruleset (no deletion, no force-push, pull request with resolved threads, required checks = the job names of the workflows, branch up to date), and a check that a direct push is rejected.

- Show each block and ask run or copy, one block at a time. State the consequence of block 1 first: it cannot be undone in effect.
- The ruleset needs the repo to be public (or a paid plan). GitHub may answer "Repository has been locked" for a few seconds after the switch: retry.
- Verify at the end: `gh api repos/<owner>/<repo>/rulesets` lists the rule, and a direct push to `main` is refused.
- Topics `afe-graft` and `afe` are what the AFE Browse tab searches; a Graft without them never appears there.

#### Back to private

`bash $S/publish-plan.sh --back-to-private`. Warn first: forks, clones and caches stay public, and stars and watchers are lost. Same rule: ask before running.

#### Rules

- Never print, copy or quote a secret; if the scan finds one, name the file and line only.
- Never push to `main`, rewrite history, or change repo settings without a yes to that command.
- A check that fails stays visible: never weaken a scan or a workflow to get green.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/domain/afe-graft-publish/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
