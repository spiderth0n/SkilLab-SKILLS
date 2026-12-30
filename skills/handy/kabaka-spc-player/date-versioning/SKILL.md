---
name: date-versioning
description: Date-based version numbering scheme for continuous release without formal release cycles. Use when the user needs a date-based version numbering scheme for continuous release without formal release cycles.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/date-versioning
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Date Versioning

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/date-versioning) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a date-based version numbering scheme for continuous release without formal release cycles.
- Not for: requests outside discovered in kabaka/spc-player. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Date-Based Versioning

This project uses date-based version numbers. There are no formal releases — every green CI build on main is a release.

#### Format

```text
YYYY.MM.DD[.N]
```

- `YYYY.MM.DD` — the date of the build.
- `.N` — optional incrementing suffix for multiple releases on the same day (starting at `.1`).

#### Examples

- `2026.03.18` — first release on March 18, 2026.
- `2026.03.18.1` — second release on the same day.
- `2026.03.18.2` — third release on the same day.

#### Implementation

- Version is generated automatically during CI build, not set manually.
- The version is injected into the build as an environment variable or build constant.
- The PWA manifest and service worker use this version for cache identifiers.
- The version is displayed in the app's settings/about screen.

#### Rules

- Never set versions manually. The CI pipeline owns version generation.
- Version is based on UTC date to avoid timezone ambiguity.
- No semantic versioning (semver). No major/minor/patch. No pre-release tags.
- The version serves as both a build identifier and a visible version number for users.
- Changelog is auto-generated from conventional commit messages between versions.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Result: <the main deliverable, following the workflow above>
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

Adapted from kabaka/spc-player, file .github/skills/date-versioning/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
