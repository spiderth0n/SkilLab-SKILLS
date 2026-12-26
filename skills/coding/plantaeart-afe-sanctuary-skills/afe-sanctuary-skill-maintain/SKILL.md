---
name: afe-sanctuary-skill-maintain
description: Use when the user created or improved a skill, or a script that ships with a skill, and wants to share it with the afe-sanctuary-skills repo, or asks to fix or update a sanctuary skill. Makes it generic, places it in the right folder, runs the repo's own checks, shows the diff, and opens a pull request so the sanctuary stays the single source of truth.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-sanctuary-skill-maintain
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Sanctuary Skill Maintain

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-sanctuary-skill-maintain) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when the user created or improved a skill, or a script that ships with a skill, and wants to share it with the afe-sanctuary-skills repo, or asks to fix or update a sanctuary skill.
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

### Contribute a skill to the sanctuary

The sanctuary repo (`plantaeart/afe-sanctuary-skills`) is the one source of truth for our reusable skills. A skill born in a project goes back there by pull request, so every other project gets the improvement and nobody keeps a drifting copy.

You prepare the change and open the PR. **Nothing is pushed and no PR is opened until the user has seen the diff and said yes.** Never push to `main`, never force-push.

#### Before you start

- `git` and the GitHub CLI are needed (`gh auth status` must be logged in). If not, say what is missing and stop.
- Read the target repo's **`CONTRIBUTING.md` and `README.dev.md`** once you have a clone: they hold the current rules and win over this skill when they differ.
- Everything in that repo is **public**. Tell the user once, before copying anything from a private project.

#### Steps

1. **Identify the change.** Which skill folder (and its `scripts/`, `references/`, `templates/`)? New, or an update of an existing sanctuary skill? One skill per PR; several unrelated skills are several PRs.
2. **Is it ours to share?**
   - A skill from someone else (installed with `npx skills add owner/repo`, listed in a `skills-lock.json`) is **not copied**. Propose a line in the sanctuary's `third-party.tsv` instead (name, `owner/repo`, class).
   - A skill tied to one project (its names, paths, data, internal tools) is not shared as is. Make it generic (step 4) or tell the user it stays in their project.
3. **Get a working clone**, outside the user's project:
   - write access: `gh repo clone plantaeart/afe-sanctuary-skills <dir>`;
   - otherwise: `gh repo fork plantaeart/afe-sanctuary-skills --clone <dir>`.
   Update from upstream `main`, then `git switch -c feat/<skill-name>` (or `fix/<skill-name>` for a fix).
4. **Make it generic and place it.**
   - Folder and frontmatter `name` are `afe-<short-name>` (lowercase, digits, hyphens), in `skills/<type>/`: `core/` (any language), `domain/` (a field), or `lang/<language>/`, `framework/<name>/`, `tool/<name>/`.
   - `description` says what it does **and when to use it** (start with "Use when").
   - Remove project names, absolute paths, user names, emails, tokens, internal URLs. Where a command depends on the project, say "use the project's own command" (look in its README, `AGENTS.md`, build file).
   - Keep it short (aim under 150 lines) and concrete; move bulk into `references/`.
   - Scripts only when they are deterministic and read-only or confined to the project: `#!/usr/bin/env bash`, `set -euo pipefail`, shellcheck-clean, **no network, no download-and-run one-liners, no `eval`, no `sudo`, no recursive delete on a variable path**, no binaries or symlinks, each file under 200 KB. The repo's checks reject these.
   - **Update of an existing skill:** diff against the sanctuary version, change only what is needed, keep other people's content, and explain every script change.
5. **Run the repo's checks** in the clone: `just ci` (or `bash the upstream file ci.sh`). Fix until green. Then `just readme` (or `bash the upstream file gen-readme.sh`) so the README skill list includes the change. Report any check that was skipped because a tool is missing (CI runs them all).
6. **Show the user** the file list, the diff stats and the PR text (below). Wait for a yes.
7. **Commit, push, open the PR.**
   - One-line message, `type: summary` (`feat: add afe-x`, `fix: afe-y script handles empty input`).
   - `git push -u origin <branch>` (the fork, or the repo for a maintainer).
   - `gh pr create --repo plantaeart/afe-sanctuary-skills --base main --title "<message>" --body "<body>"`; from a fork add `--head <login>:<branch>`.
   - Give the user the PR URL **alone on its own line**. Say that `main` only takes pull requests with all CI jobs green, and that a maintainer merges.
8. **Follow up.** Read the CI result; fix a failure with a new commit on the same branch (no force-push). Answer review comments the same way. Never merge the PR yourself.
9. **After it is merged, offer** to replace the project's local copy with the sanctuary one (`npx skills add plantaeart/afe-sanctuary-skills --skill <name>`) and to delete the old folder. Do it only if the user agrees. From then on, changes to that skill go through this flow, not through edits of the installed copy.

#### PR body

```
## What
<new skill, or what changed in which skill, in two lines>

## Why
<the job it does, or the problem the change fixes; where it was used>

## Checked
- [ ] just ci green (list anything skipped)
- [ ] just readme run
- [ ] no project names, paths, emails or tokens
- [ ] scripts: no network, shellcheck-clean (or no scripts)
```

#### Rules

- Never copy a secret, a token, a private path or client data. If you find one in the source, stop and tell the user.
- Never edit the user's project while contributing; the work happens in the clone.
- Never skip or weaken a check to get green; if a check is wrong, say so in the PR and let a maintainer decide.
- If the user asks you to push straight to `main`, refuse: the repo only accepts pull requests.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/core/afe-sanctuary-skill-maintain/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
