---
name: afe-release
description: Use when the user asks to ship a version, open a branch + commit + PR, tag a release or publish a package. The ordered procedure (verify, bump, branch, commit, PR, merge, tag after merge, publish, verify the registry) with an ask-before-run step for every push, tag and publish. Never releases on its own.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-release
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Release

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-release) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when the user asks to ship a version, open a branch + commit + PR, tag a release or publish a package.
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

### Release

A release makes three things agree: the version in the manifest, the git tag, and what the registry or release page serves. Do the steps in this order and ask before every command that leaves the machine (push, PR, tag, publish). Tagging and publishing are irreversible in practice; the user pulls those triggers or says "run it".

Run a release only when the user asks for one. Finishing a task is not that request.

#### 1. Pre-flight

```bash
git status --short            # clean except this release's changes
git branch --show-current     # a feature/release branch, not the base, for the PR flow
git fetch origin && git status -sb   # not behind the base
```

- The project's gate is green: `afe-verify`, and `afe-ci-check` if CI runs more than the local gate.
- CHANGELOG `## [Unreleased]` lists the changes (`afe-version`).
- Publishing? Check the target account and name now (`npm whoami`, `npm view <name> version`, `cargo login`, `twine`… whatever the ecosystem uses), and that the new version is not already published.

#### 2. Bump

Use `afe-version`: choose the level with the user, bump the manifest, release the changelog notes. The bump rides in the same commit as the feature, or in one `release: vX.Y.Z (<highlights>)` commit; never a separate "bump" PR for a change that is already merged.

#### 3. Branch, commit, PR

Commit through `afe-commit` (message, ask-before-run). Then:

```bash
git switch -c release/vX.Y.Z                 # or <type>/<slug>; before the commit
git push -u origin release/vX.Y.Z
gh pr create --base <base> --head release/vX.Y.Z --title '<commit message>' --body-file <file>
```

Use the project's forge CLI if it is not GitHub. Write the body to a temp file outside the repo and show title, body, base and draft-or-ready to the user before anything runs. Keep the body short:

```markdown
## What
One or two sentences: the feature or bug, and why.

## What was made
- 3 to 6 concrete bullets (what a user sees, not file lists)

**Version:** vX.Y.Z (tagged after the merge)
```

Anything a reviewer must know before merging (an expected red check, a follow-up PR) goes as a last bullet. Wait for CI (`gh pr checks --watch`); the human merges.

#### 4. Tag after the merge

Squash and rebase merges rewrite commits, so a tag made on the branch points at a commit that no longer exists on the base. Tag the merged commit:

```bash
git switch <base> && git pull --ff-only
git tag -a vX.Y.Z -m 'Release vX.Y.Z'    # annotated: releases are built from annotated tags
git push origin vX.Y.Z
```

- Direct commit on the base (no PR): commit, then tag that commit; push the branch first, then the tag alone, so CI that starts on the tag sees the commit.
- The tag must equal the manifest version. If the tag already exists, stop: that version is taken; bump again.
- Pushing the branch without its tag leaves the version untagged on origin; `git push --tags` also pushes every old local tag, so name the tag instead.

#### 5. Publish (only if this project publishes)

```bash
<package manager> publish --dry-run     # inspect the file list and version first
<package manager> publish               # ask the user to run it, or confirm "run it for me"
```

Read the last output line: it names the version that went out; anything else means it did not publish. Publishing reads the manifest, not the tag. Common failures: not logged in as the owning account, token expired, version already exists (bump again).

**A container image** is published from the tagged release commit with `bash the upstream file release-image.sh` (this skill): `<image>:<version>`, plus `:latest` when this is the newest release tag. It refuses before it builds unless the tree is clean, the version's tag is on `HEAD`, the newest tags are fetched and docker is logged in to the registry; `DRY_RUN=1` prints the two docker commands instead. The project says what to push in the `release:` section of `.the upstream file skills.config.yaml` (the manifest, tag prefix and tag variants come from the `project:` section `afe-commit` reads; an unknown key is refused). Ask the user to run it: it pushes.

```yaml
release:
  image: ghcr.io/owner/app          # registry/name, no tag. Required
  platforms: [linux/amd64, linux/arm64]   # default [linux/amd64]
  context: .                        # default .
  file: Dockerfile                  # default: the one in the context
  builder: release-app              # default release-<name of the image>
  latest: true                      # false: never tag :latest
```

#### 6. Verify

Ask the registry for the version and tarball (`npm view <name> version dist.tarball`, `cargo search`, the release page), install the published artifact into a clean place, and check it starts. Registries and galleries can lag minutes to hours; report "not visible yet" rather than "failed".

#### Rollback

A published version is not deleted: registries block or discourage it. Ship a fixed patch. Unpublish only within the registry's window and only if nobody can have installed it. An unpushed local tag can be deleted (`git tag -d vX.Y.Z`); a pushed one stays, so bump instead.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/core/afe-release/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
