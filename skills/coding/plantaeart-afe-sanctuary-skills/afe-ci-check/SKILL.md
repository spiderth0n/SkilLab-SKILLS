---
name: afe-ci-check
description: Use when you must confirm the whole pipeline is green before pushing or handing work over, when CI fails but the local run was green, or when adding a CI step. One command mirrors CI locally, CI and developers run the same scripts, and checks are strict when CI is set. Ships a validator for SKILL.md files.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-ci-check
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe CI Check

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-ci-check) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when you must confirm the whole pipeline is green before pushing or handing work over, when CI fails but the local run was green, or when adding a CI step.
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

### CI check

A green test run is not a green pipeline: tests may not typecheck, neither may validate configs, skills or packaging. The fix is one command that runs what CI runs, and CI calling that same command.

#### 1. Find what CI runs

Read the CI definition (`.github/workflows/*.yml`, `.gitlab-ci.yml`, `Jenkinsfile`, `azure-pipelines.yml`) and list its jobs and steps. Then find the project's local equivalent: a `ci`/`check` script in `package.json`, a `just ci` / `make ci` recipe, or the commands from AGENTS.md / README. Do not guess commands.

| CI job | Steps | Local equivalent |
| --- | --- | --- |
| e.g. `test` | install, lint, typecheck, test | the project's `ci` command, or each step in the same order |
| e.g. `lint-docs` | install tools, run the script | the script itself |

No local `ci` command exists? Create one (a script or recipe that runs the steps in CI's order) and make the workflow call it: `run: <that command>`.

#### 2. One source of truth

CI and local runs execute the **same script**, never two copies of the rules. The workflow only installs tools, sets versions and calls the script. If you change what is checked, change the script, not the workflow. Rules then cannot drift between CI and a contributor's machine.

#### 3. Strict in CI, lenient locally

Scripts that need optional tools follow one pattern: when `CI` is set (most CI systems export it), a missing tool is a hard failure; locally it is reported and skipped, so nobody is blocked. This stops CI passing on a validator that never ran.

```bash
need() { # tool, install hint
  command -v "$1" >/dev/null 2>&1 && return 0
  if [ -n "${CI:-}" ]; then echo "ERROR: $1 required in CI ($2)" >&2; status=1
  else echo "$1 missing, skipping ($2)"; fi
  return 1
}
```

Reproduce CI's strictness locally with `CI=true <command>`.

#### 4. Before saying "done"

Run the project's full CI command, not just the unit tests. If CI is red and local is green, compare the environment first:

- Tool versions (language runtime, package manager, linter): CI pins them, your machine may not.
- Fresh install: CI uses a lockfile-only install (`--frozen-lockfile`, `npm ci`); a stale local `node_modules` hides a missing dependency.
- Env vars and working directory: CI sets `CI`, has no `.env`, no cache, no network to private services.
- OS and file case-sensitivity, line endings, executable bits.
- Warnings promoted to errors in CI (`-D warnings`, `--max-warnings 0`): run the linter the same way.
- Order: a step that only works because an earlier local step already built something.

Also check what CI does not cover and say so (package contents before a publish, release artifacts, a toolchain patch version).

#### 5. Validating skills

`the upstream file validate-skills.sh [dir]` is a ready-made CI/local check for agent skills: `skills-ref validate` on each skill folder, `skill-check` pinned through `npx` (override with `SKILL_CHECK_VERSION`; without its vendor security scan, which needs an outside service), and every script in a skill's `scripts/` must have a shebang and be executable. Strict when `CI` is set. Default directory: `.the upstream file skills`, else `skills`.

The frontmatter contract those validators enforce, and the failure CI hits most often:

- `name` and `description` are required; `name` equals the folder name (lowercase, hyphens, 64 chars at most).
- Only `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools` are allowed. A top-level `version` is rejected; put it under `metadata`.
- `description` says what the skill does and when to use it, in one line of 1024 characters or fewer.
- The file starts with `---`, and ends with exactly one newline.

| Message | Fix |
| --- | --- |
| `must start with YAML frontmatter` | add the `---` block |
| `Missing required field: name` | add it, equal to the directory |
| `Unexpected fields in frontmatter` | remove stray keys (`version`, `utility`…) |
| `description.use_when_phrase` | lead the description with when to use the skill |
| `file.trailing_newline_single` | end the file with exactly one newline |

A warning from a third-party skill you do not own is not yours to rewrite: note it, do not silence the checker. Fix skills you own.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/core/afe-ci-check/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
