---
name: linting
description: ESLint and Prettier configuration, rule selection rationale, and auto-fix conventions. Use when the user needs a eSLint and Prettier configuration, rule selection rationale, and auto-fix conventions.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/linting
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Linting

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/linting) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a eSLint and Prettier configuration, rule selection rationale, and auto-fix conventions.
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

### Linting

Use this skill when configuring lint rules, fixing lint issues, or reviewing lint configuration changes.

#### Tools

- **ESLint**: code quality and correctness rules.
- **Prettier**: formatting (indentation, quotes, semicolons, line width).
- **typescript-eslint**: TypeScript-specific rules.

#### Configuration Principles

- Prettier handles all formatting. ESLint handles logic and correctness.
- No overlap: use `eslint-config-prettier` to disable ESLint rules that conflict with Prettier.
- Prefer rules that are auto-fixable.
- Every enabled rule must have a reason. No "enable everything" configs.

#### Key Rules

- `no-console`: warn (allow in development, catch in review).
- `no-unused-vars`: error (with `_` prefix exemption for intentionally unused).
- `@typescript-eslint/no-explicit-any`: error.
- `@typescript-eslint/strict-boolean-expressions`: warn.
- `import/order`: auto-fix to enforce import grouping.
- `no-restricted-imports`: prevent circular dependency patterns.

#### Fixing

- `npm run lint -- --fix` for auto-fixable issues.
- Manual fixes must not change behavior — style only.
- If a rule produces false positives on valid code, disable per-line with a comment:
  ```typescript
  // eslint-disable-next-line @typescript-eslint/no-non-null-assertion -- validated above
  const value = map.get(key)!;
  ```

#### CI Integration

- Lint runs first in CI pipeline (fast fail on style issues).
- Lint failures block merge.
- Pre-commit hook runs lint on staged files.

#### Adding Rules

- Propose new rules with rationale and example of what they catch.
- Test the rule against the existing codebase for false positives before enabling.
- Start as `warn` for new rules; escalate to `error` after the codebase is clean.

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

Adapted from kabaka/spc-player, file .github/skills/linting/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
