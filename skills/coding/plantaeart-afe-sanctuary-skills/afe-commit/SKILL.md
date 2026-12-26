---
name: afe-commit
description: 'Use when the user asks for a commit message, a commit, a branch or PR, or to ship a change, and only then; never on your own when work or a review is done. Reads all current changes (staged, unstaged, untracked), writes one line in `type: summary` style, then asks the user, for each git command, whether to run it or hand it over to copy.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-commit
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Commit

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-commit) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when the user asks for a commit message, a commit, a branch or PR, or to ship a change, and only then; never on your own when work or a review is done.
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

### One-line commit message

Finishing a task is not a request to commit. Hand over the work, let the user verify, and act only when they ask for a message, a commit, a branch/PR or a release in this conversation.

#### 1. Read the whole change

The message describes what the next commit will contain, so read all of it, not just the staged part.

```bash
git status --short      # left column staged, right unstaged, ?? untracked
git diff HEAD --stat    # size per tracked file
git diff HEAD           # content; skip lockfile hunks, read the manifest instead
git log --oneline -10   # the house style and scope words
```

- Read untracked (`??`) files in full: `git diff` omits them.
- Staged and unstaged sets differ? Say which set the message covers.
- Several repos or workspaces changed (monorepo siblings, submodules)? One line per repo, each from its own `git status`.
- Unrelated files in the tree (scratch files, another task's work)? Stage only this task's files and tell the user about the rest.

#### 2. Find the one idea

Group the changes by why they were made, not by file. Docs, tests, lockfiles, config and fixtures that follow from the main change are part of it: no clause of their own. Add a clause only for a truly separate change, main one first (`feat: a, b and c`).

#### 3. Write the line

`<type>: <summary>`, with a `(scope)` only if the repo's log already uses scopes for that area.

| Type | When |
| --- | --- |
| `feat` | new capability a user or contributor can use |
| `fix` | bug fix |
| `chore` | tooling, dependencies, CI, scripts, config |
| `docs` | docs only |
| `refactor` | same behavior, different code |
| `test` | tests only |
| `release` | version bump: `release: vX.Y.Z (<highlights>)` |

If `git log` shows another convention (different types, a `(vX.Y.Z)` suffix, longer subjects), follow the log.

- One line, no body, no trailing period; about 72 characters, longer only for separate clauses.
- Imperative, lowercase after the colon: `add`, `fix`, `run`; not `added` / `adds`.
- Name the concrete thing (the command, key, feature, tool), never `update files`, `improvements`, `misc`.
- Describe the diff, not the session: `fix(contrast): deepen danger button fill to clear 4.5:1`, not `fix contrast issues`.
- Say what changes and, when it fits, why or where. No file lists, no ticket refs, no emoji.

#### 4. Ask before every git command

Every question shows its inputs (message, branch, tag, the exact command). Use the question tool if you have one, else ask in plain text. Never run a git command on a guess.

1. **Version.** If the change should move the version and the level is unclear, ask `major` / `minor` / `patch` / `no bump` (recommended first); the bump itself is the `afe-version` skill, run before the commit.
2. **How to ship?** `Commit on <current branch>`, `Branch + PR`, or `I copy the message only` (stop).
3. **Commit.** Show the exact line, then ask `Run it for me` / `I copy it myself`:

   ```bash
   git add <files of this task> && git commit -m '<message>'
   ```

   Stage named files, not `git add -A`, unless the whole tree is this change. Single-quote the message (`$`, backticks and `"` survive; an inner `'` becomes `'\''`).
4. **Push.** Ask separately; show `git push -u origin <branch>`. Run one `git remote -v` / `git branch -vv` first if the target is unclear. Before showing it, check the project's full gate passed on this exact tree (skill `afe-verify`; the project's ship script may warn), and, if the project uses `afe-test-ledger`, that `ledger status` exits 0. If it did not, say so in the question: CI will run what you skipped.
5. **Branch + PR.** Ask for the branch name (suggest `<type>/<short-slug>`, or `release/vX.Y.Z`), then `git switch -c <branch>` before the commit. The PR is the `afe-release` skill.
6. **Tag.** Only when the version moved, and see `afe-release` for when (after the merge on a PR flow). Push the branch first, then the tag alone: `git push origin vX.Y.Z`.

"Run it for me" = run exactly the line shown, then `git log -1 --oneline`. Never edit a line after the user approved it.

`the upstream file ship.sh` (this skill) prints, and never runs, the line for each step so it is quoted right and the same every time: `info "<msg>"` (version move, branch, base), `commit "<msg>" [--<variant>] [files...]` (adds a `git tag vX.Y.Z` when the manifest version moved and the tag is free), `suggest-branch`, `branch <name> "<msg>"`, `pr <branch> "<title>" <body-file|->`, `push` (also the version tags at HEAD, and a warning for local tags the origin lacks), `tag-after-merge [--<variant>]`. It reads the version from `package.json`, `Cargo.toml`, `pyproject.toml`, `VERSION` or `project.godot`, and warns before a push or PR when the `afe-verify` gate has not passed on this exact tree. A project that differs says so in the `project:` section of `.the upstream file skills.config.yaml` (an environment variable `SHIP_VERSION_FILE`, `SHIP_TAG_PREFIX`, `SHIP_BASE` beats it); the key `tagVariants` turns a flag into a tag suffix, so a CI that also makes a release page for `v1.2.3+release` is one `--release`:

```yaml
project:
  versionFile: package.json   # default: the first manifest found
  tagPrefix: v                # default v
  base: main                  # default origin's HEAD, else main
  tagVariants: { release: "+release" }
```

An unknown key is refused. Use the project's own wrapper if it has one.

#### Never

- Commit, push, tag or open a PR unprompted.
- `--no-verify`, `--amend`, `reset --hard`, force-push or rebase on shared branches without being asked.
- Commit another repository (a sibling project) with a tool that commits "the session's changes": such a tool follows the directory the session started in, not one a script changed to. Run `git -C <dir> ...`, show that line, and check `git -C <dir> log -1` after.
- Stage secrets: check `.env`, tokens, key files and large binaries are not in `git status` before committing.
- Include another agent's or the user's unrelated edits silently.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/core/afe-commit/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
