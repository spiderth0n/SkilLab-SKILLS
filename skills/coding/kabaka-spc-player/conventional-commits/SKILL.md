---
name: conventional-commits
description: Commit message format using Conventional Commits specification — mandatory for all commits. Use when the user needs a commit message format using Conventional Commits specification — mandatory for all commits.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/conventional-commits
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Conventional Commits

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/conventional-commits) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a commit message format using Conventional Commits specification — mandatory for all commits.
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

### Conventional Commits

All commits in this project must use Conventional Commits format. This is mandatory and enforced by pre-commit hooks.

#### Format

```text
type(scope): description

[optional body]

[optional footer(s)]
```

#### Types

| Type       | When to Use                                             |
| ---------- | ------------------------------------------------------- |
| `feat`     | New feature or capability                               |
| `fix`      | Bug fix                                                 |
| `docs`     | Documentation-only change                               |
| `style`    | Formatting, whitespace (no logic change)                |
| `refactor` | Code change that neither fixes a bug nor adds a feature |
| `perf`     | Performance improvement                                 |
| `test`     | Adding or updating tests                                |
| `build`    | Build system or dependency changes                      |
| `ci`       | CI/CD pipeline changes                                  |
| `chore`    | Maintenance tasks (tooling, config)                     |

#### Scopes

Use the affected module or feature as scope:

- `player`, `playlist`, `inspector`, `instrument`, `export`, `settings`
- `core`, `audio`, `storage`, `midi`, `wasm`
- `ui`, `a11y`, `pwa`, `ci`, `deps`

#### Rules

- Description is imperative mood, lowercase, no period: "add track muting" not "Added track muting."
- Body explains _what_ and _why_, not _how_.
- Breaking changes: add `!` after type/scope and include `BREAKING CHANGE:` footer.
- Reference issues in footer: `Fixes #123` or `Refs #456`.
- One logical change per commit. Don't bundle unrelated changes.
- The commit message must make sense without looking at the diff.
- Review the final message for garbled or repeated text before committing.

#### Examples

```text
feat(player): add per-track mute/solo controls

Wire mute/solo toggle buttons to DSP voice enable flags.
Each voice can be independently muted without affecting others.

Refs #42
```

```text
fix(core): correct BRR loop point calculation for odd-length samples

The loop offset was calculated in bytes but compared against a
sample count, causing a 2x error on files with odd sample lengths.

Fixes #87
```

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

Adapted from kabaka/spc-player, file .github/skills/conventional-commits/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
