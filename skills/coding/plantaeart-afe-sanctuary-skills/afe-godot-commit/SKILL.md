---
name: afe-godot-commit
description: Use when the user asks for a commit message, a commit, a release or to ship a Godot game change - only then, never on your own when work is done (hand over and let the user verify and ask). Reads all current changes, writes one conventional one-line message (type, colon, summary), gets the commit (+ version tag) and push commands from a script, and asks the user for each whether to run it or hand it over to copy.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-godot-commit
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Godot Commit

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-godot-commit) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when the user asks for a commit message, a commit, a release or to ship a Godot game change - only then, never on your own when work is done (hand over and let the user verify and ask).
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

### One-line commit message and shipping

Run from the folder of the change: the game (the folder with `project.godot`, its own git repository). `S` below is this skill's `the upstream file ship.sh`.

#### 1. Read the whole change

Read everything, not just the staged part: the message describes what the next commit will contain.

```bash
git status --short          # staged (left column) vs unstaged (right), ?? = untracked
git diff HEAD --stat        # size per tracked file
git diff HEAD               # content; skip binary assets and .tscn noise, read the scripts
git log --oneline -10       # house style
```

Read untracked files (`??`) in full: `git diff` does not show them. If the staged and unstaged sets differ, say which set the message covers.

#### 2. Find the one idea

Group changes by why they were made, not by file. Specs, tests, assets, docs and config that follow from the main change are part of it: no clause of their own. Add a clause only for a truly separate change, the main one first.

#### 3. Write the line

`<type>: <summary>`

| Type       | When                                                    |
| ---------- | ------------------------------------------------------- |
| `feat`     | new capability a player or the team can use             |
| `fix`      | bug fix                                                 |
| `chore`    | tooling, dependencies, build scripts                    |
| `docs`     | specs, the design brief, docs only                      |
| `refactor` | same behavior, different code                           |
| `test`     | tests only                                              |
| `release`  | version bump: `release: vX.Y.Z (<highlights>)`          |

- One line, no body, no trailing period; 72 characters or less unless several separate changes need a clause each (`feat: a, b and c`).
- Imperative, lowercase after the colon: `add`, `fix`, not `added`.
- Name the concrete thing (`wall jump`, `GUT gate`, `player sprite`), never `update files` or `improvements`.
- No file lists, no ticket refs, no emoji.

#### 4. Ship it: one question per step

Never type a git/gh command by hand: every command comes from `ship.sh` (it quotes safely and checks branch, tag and body). It prints, never runs. Ask each question through the harness's question tool and **show its inputs in the question text** (message, version and tag, branch, PR title and body, the exact printed command). No question tool: print the commands only. Never `git push` or run anything without an answer.

```bash
bash S info "<message>"      # message, version -> new version (tag vX.Y.Z) or "no bump, no tag", branch, base
```

The version is `config/version` in `project.godot` (skill `afe-godot-version`); when it differs from the committed one, the commit command ends with `&& git tag vX.Y.Z`.

**Q1. Version level.** Before `info`, unless the user already said it: if unclear, ask `major` / `minor` / `patch` / `no bump`, recommended first; then run the bump of `afe-godot-version` and use its `release: vX.Y.Z (<highlights>)` message.

**Q2. How to ship?** Show the `info` output. Options, recommended first: `Branch + PR`, `Commit on <current branch>`, `I copy the message only` (stop).

**Commit on the current branch** (`bash S commit "<message>"`): show the printed line (ends with `&& git tag vX.Y.Z` when the version moved). Ask: run it or copy it? Then ask: push it? Show `bash S push` (`git push -u origin <branch>`, plus the tag when one points at HEAD). Its stderr warns about older local tags origin lacks: show it, never push them unasked.

**Branch + PR**, in this order (the branch exists before the commit, or the commit lands on the base branch):

1. **Branch name.** Suggest `bash S suggest-branch "<message>"` (`release/vX.Y.Z` when the version moved, else `<type>/<short-slug>`); the user may type another (the script refuses an invalid or existing name). Then `bash S branch <name> "<message>"` prints `git switch -c … && git add -A && git commit -m …` (no tag yet). Run it or copy it?
2. **PR details.** Write title (= the commit message) and body; show both in full with the base branch. Body, three parts:

   ```markdown
   ## What

   One or two sentences: the feature, bug or change, and why.

   ## What was made

   - 3 to 6 concrete bullets (what the player or the team gets)

   **Version:** vX.Y.Z (tagged after the merge)   <- only when the version moved
   ```

   Write the body to a temp file, then `bash S pr <branch> "<title>" <body-file> [--draft]` prints `git push -u origin … && gh pr create …`. Push and open the PR: run it or copy it? (the only step that pushes).
3. **After the merge, when the version moved:** `bash S tag-after-merge` prints `git switch <base> && git pull --ff-only && git tag vX.Y.Z && git push origin vX.Y.Z` (squash merges drop the branch commit, so the tag goes on the merged one). Run it or copy it? The script refuses when a tag of this version already exists.

"Run it for me" = run exactly the printed line, then show `git log -1 --oneline` (and `gh pr view --json url -q .url` after a PR). Never edit a printed line.

When the work spans several game repositories, `afe-godot-commit-target` picks the repository first.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/domain/afe-godot-commit/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
