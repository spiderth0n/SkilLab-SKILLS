---
name: afe-godot-commit-target
description: Use when, together with afe-godot-commit, the user asks for a commit, a release or to ship a change and several Godot game repositories sit side by side (a workspace folder of games) or the user names a game or gives its path. Lists the repositories with branch and changed files, asks which one the commit is for, then runs afe-godot-commit's script inside it so every printed command works from any folder. Never commits on its own.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-godot-commit-target
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Godot Commit Target

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-godot-commit-target) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when the user needs a use when, together with afe-godot-commit, the user asks for a commit, a release or to ship a change and several Godot game repositories sit side by side (a workspace folder of games) or the user names a game or gives its path.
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

### Which repository does the commit go to

Each game is its own git repository. `afe-godot-commit` works in the folder you run it from; this skill picks that folder and makes the printed commands carry it. Read `afe-godot-commit` for the message, the version and the decision tree: nothing in it changes, only the script call. `T` below is this skill's `the upstream file target.sh`; the folder that holds the games is `$GAMES_DIR` (default: the current folder).

#### 1. List the repositories

```bash
bash T list [dir]
```

One line per git repository directly under the folder: `<name> | <path> | <branch> | <N> changed | <version>`. A game elsewhere is not listed: the user gives its full path.

#### 2. Ask which one

Through the harness's question tool, with the list in the question text. Recommended first: the only repository with changes, or the one the user named. A repository with `0 changed` has nothing to commit: say so. Skip the question only when the user already named the repository.

#### 3. Read that repository's change

`git -C <path> status --short`, `git -C <path> diff HEAD --stat`, `git -C <path> diff HEAD`, `git -C <path> log --oneline -10`, and the untracked files in full. Then write the message as `afe-godot-commit` says (its steps 2 and 3).

#### 4. Ship it with `afe-godot-commit`'s tree, in every call

Replace `bash S <subcommand> …` by `bash T ship <slug|path> <subcommand> …`, with the same arguments:

```bash
bash T ship <slug> info "<message>"
bash T ship <slug> commit "<message>"   # cd '<repo>' && git add -A && git commit -m …
```

`commit`, `branch`, `pr`, `push` and `tag-after-merge` print the line with `cd '<repo>' &&` in front, so "Run it for me" and "I copy it" both work from any folder. Ask the same questions as `afe-godot-commit` (run it or copy it, push it), showing the printed line. Never run or push without an answer.

#### Never

- Commit, tag or push on your own: this skill only runs when the user asks.
- Pick a repository when several have changes without asking.
- Type a git command by hand: every command comes from the script.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/domain/afe-godot-commit-target/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
