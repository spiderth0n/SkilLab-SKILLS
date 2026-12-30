---
name: git-workflow
description: Git branching strategy, merge practices, and version control conventions for SPC Player. Use when the user needs a git branching strategy, merge practices, and version control conventions for SPC Player.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/git-workflow
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Git Workflow

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/git-workflow) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a git branching strategy, merge practices, and version control conventions for SPC Player.
- Not for: requests outside discovered in kabaka/spc-player. Say so and suggest a better-suited skill.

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

### Git Workflow

Use this skill when making commits, creating branches, or managing the Git history.

#### Branching Model

Simple trunk-based development:

- **`main`**: always deployable. Protected branch.
- **Feature branches**: `feat/description`, `fix/description`, `chore/description`.
- No long-lived branches. Merge quickly.
- No `develop` or `staging` branches — keep it simple.

#### Branch Naming

```
feat/add-channel-mixer
fix/audio-crackle-on-pause
chore/update-dependencies
the upstream file add-export-guide
refactor/extract-dsp-module
test/add-brr-decode-tests
```

- Prefix matches the conventional commit type.
- Use kebab-case.
- Keep it short but descriptive.

#### Commit Conventions

Follow Conventional Commits (see `conventional-commits` skill):

```
feat: add channel mute/solo controls
fix: resolve audio crackle when pausing
docs: add BRR encoding reference
chore: update vitest to 3.x
```

- One logical change per commit.
- Write commits as imperative present tense ("add", not "added").
- Reference issues when relevant: `fix: resolve crackle (#42)`.

#### Merge Strategy

- **Squash merge** for feature branches: keeps main history clean.
- Write a clear squash commit message summarizing the change.
- Delete the branch after merging.

#### Pull Request Conventions

- Title follows conventional commit format.
- Description includes: what changed, why, and how to test.
- Link to relevant issues or ADRs.
- All CI checks must pass before merge.
- At least one review (from code-reviewer agent or human).

#### Tags and Releases

- Tag format: `YYYY.MM.DD` (date-based versioning).
- If multiple releases in a day: `YYYY.MM.DD.N` (N = sequence).
- Create a GitHub Release with auto-generated notes.
- Tags are created on `main` only.

#### Forbidden Actions

- Never force-push to `main`.
- Never commit directly to `main` (use PRs).
- Never commit secrets, credentials, or `.env` files.
- Never commit `.ephemeral/` contents.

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

Adapted from kabaka/spc-player, file .github/skills/git-workflow/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
