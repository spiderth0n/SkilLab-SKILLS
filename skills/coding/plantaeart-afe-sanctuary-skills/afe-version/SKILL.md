---
name: afe-version
description: Use when the user asks to bump the version (major, minor, patch/fix), prepare a release, or when a user-visible change needs a changelog line. Semver level rules, one single source of truth for the version, an Unreleased changelog moved under the new version; the bump edits files only and never commits or tags.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-version
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Version

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-version) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when the user asks to bump the version (major, minor, patch/fix), prepare a release, or when a user-visible change needs a changelog line.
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

Follow [semver](https://semver.org): `MAJOR.MINOR.PATCH`. The version lives in **one file** (the manifest: `package.json`, `Cargo.toml`, `pyproject.toml`, `project.godot`, a `VERSION` file…). Everything else reads it from there: the about screen, client info, artifact names, the tag. Find where this project keeps it (README, AGENTS.md, the existing bump script or recipe) and never copy it into a second place by hand.

Bump through the project's own tool (`npm version … --no-git-tag-version`, `cargo set-version`, a `just version` recipe, a script) rather than hand-editing, so lockfiles and derived files stay in step. `bash the upstream file bump.sh <major|minor|patch|fix> [--file <manifest>]` (this skill) does the rest of the bump the same way every time: it works out the new version, releases the changelog and either calls the project's tool or, when there is none, edits the version line of `package.json`, `Cargo.toml`, `pyproject.toml`, `VERSION` or `project.godot` itself. It refuses a pre-release version, an empty Unreleased or a used version before touching anything, and names a lockfile that may need a refresh.

The project says which tool to call in the `version:` section of `.the upstream file skills.config.yaml` (the manifest and the changelog path can be set too; an unknown key is refused):

```yaml
project:
  versionFile: package.json                              # default: the first manifest found
version:
  changelog: CHANGELOG.md                                # default CHANGELOG.md
  tool: [bun, pm, version, "{level}", --no-git-tag-version]   # {level} and {version} are replaced
```

The changelog is checked before the tool runs, the tool must not commit or tag, and the manifest must hold the expected version afterwards or the bump fails.

#### While working

Every change a user, integrator or player can notice adds one line under `## [Unreleased]` in `CHANGELOG.md` ([Keep a Changelog](https://keepachangelog.com) groups: `### Added`, `### Changed`, `### Fixed`, `### Removed`). Internal refactors and test-only changes get no line. No changelog yet? Create one with an empty `## [Unreleased]` heading.

#### Which level

| Level | When |
| --- | --- |
| `major` | Someone must change something to keep working: a config key, public API, CLI flag, env var, file format or save format removed, renamed or made stricter. |
| `minor` | New capability, backwards compatible: a new option, export, flag, feature. |
| `patch` / `fix` | Bug fixes, wording, styling, performance, dependency bumps with no visible change. |

- While the version is `0.x`, breaking changes bump `minor` (the semver 0.x rule); say so in the changelog entry. `1.0.0` is the first stable public release.
- When unsure between two levels, take the higher one and tell the user why.
- Unclear what the change deserves? Ask `major` / `minor` / `patch` / `no bump`, recommended first. Do not infer from file paths alone.

#### Bump

1. The project's verify gate passes (`afe-verify`).
2. `## [Unreleased]` lists the changes.
3. Bump the manifest with the project's tool and read the new version back.
4. Release the changelog notes: `bash the upstream file changelog-release.sh <new-version> [CHANGELOG.md]` (this skill's script). It refuses when the heading is missing or empty or when the version already has a section; it renames Unreleased to `## [X.Y.Z] - YYYY-MM-DD` and adds a fresh empty `## [Unreleased]` above. `the upstream file changelog-release.test.sh` is its self-check.
5. Print `old -> new` and stop. Review the diff (`git diff`: the manifest, lockfile, `CHANGELOG.md`).

Commit and tag are separate steps (`afe-commit`, `afe-release`): the bump never commits, tags or pushes. A release commit reads `release: vX.Y.Z (<highlights>)`.

#### Gotchas

- Run the bump only when the user asks for a release, a bump or a commit; finishing a task is not that request.
- Tag `vX.Y.Z` must equal the manifest version: a registry reads the manifest, not the tag.
- A version already tagged or published is never reused; bump again.
- Pre-release or build metadata (`1.2.0-rc.1`, `+build`) are valid for the script; ordinary releases use plain `X.Y.Z`.
- Monorepos: bump the one package that changed, unless the repo versions everything together.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/core/afe-version/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
