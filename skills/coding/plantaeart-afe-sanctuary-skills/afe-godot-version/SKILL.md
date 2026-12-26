---
name: afe-godot-version
description: Use when releasing a Godot game or when asked to bump its version (major, minor, patch/fix). `config/version` in the game's project.godot is the single source of the version; a script releases the CHANGELOG's Unreleased notes under the new version. Also - every player-visible change adds a CHANGELOG line.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-godot-version
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Godot Version

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-godot-version) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when releasing a Godot game or when asked to bump its version (major, minor, patch/fix).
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

### Versioning

A game follows [semver](https://semver.org). Its version lives in **`config/version` of `project.godot`** (section `[application]`) only. Everything else reads it from there: `ProjectSettings.get_setting("application/config/version")`, export file names, the git tag.

#### While working

Every change a player can notice adds one line under `## [Unreleased]` in `CHANGELOG.md` (grouped under `### Added`, `### Changed`, `### Fixed`, `### Removed`). Internal refactors and test-only changes do not.

#### Which level

| Level           | When (for a game)                                                                                         |
| --------------- | --------------------------------------------------------------------------------------------------------- |
| `major`         | Players must start over or relearn: an old save file cannot be read, the controls or the rules change    |
| `minor`         | New content or capability, compatible saves: a level, a mechanic, a platform target                       |
| `patch` / `fix` | Bug fixes, balance tweaks, asset fixes                                                                    |

While the version is `0.x`, breaking changes bump `minor` (the semver 0.x rule); `1.0.0` is the first public release.

#### Release

1. The verify gate passes (`afe-godot-verify`).
2. `CHANGELOG.md` `## [Unreleased]` lists the changes.
3. Run `bash <this skill>/the upstream file bump.sh <major|minor|patch|fix> [game-folder]` (default: the current folder; use the project's own wrapper if it has one). It refuses when Unreleased is empty or missing; bumps `project.godot`; renames the Unreleased notes to `## [x.y.z] - YYYY-MM-DD` with a fresh empty `## [Unreleased]` above; prints `PASS old -> new`. A project without a version line starts from `0.0.0` and gets it after `config/name`.
4. Hand over. Commit, branch, PR and tag only through the `afe-godot-commit` skill (one question per step). On a PR the tag is made after the merge, on a direct commit it comes with it. Nothing runs without the user's answer.

Run the release flow (the bump included) only when the user asks for a release or a commit: finishing a task is not that request.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/domain/afe-godot-version/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
