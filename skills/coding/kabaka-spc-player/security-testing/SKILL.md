---
name: security-testing
description: Security-focused testing strategies including fuzzing, boundary testing, and CSP validation. Use when the user needs a security-focused testing strategies including fuzzing, boundary testing, and CSP validation.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/security-testing
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Security Testing

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/security-testing) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a security-focused testing strategies including fuzzing, boundary testing, and CSP validation.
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

### Security Testing

Use this skill when planning or writing security-focused tests.

#### Test Categories

##### Input Validation Testing

- Test SPC parser with malformed files: truncated, oversized, corrupted header, invalid offsets.
- Test with zero-length files, files with all zeros, files with all 0xFF.
- Test ID666 tag fields with: empty strings, very long strings, control characters, HTML/script injection attempts, null bytes.
- Test URL parameters with injection attempts.

##### Boundary Testing

- Buffer overread: provide offsets that point past end of file.
- Integer overflow: test calculations with values near INT_MAX/INT_MIN.
- Memory exhaustion: provide files that claim enormous sizes.
- CPU exhaustion: provide SPC programs that loop infinitely.

##### CSP Validation

- Verify CSP meta tag is present in production build.
- Verify no inline scripts or styles in production HTML.
- Verify no use of `eval` or equivalent in production bundle.
- Test that CSP violations are reported (if CSP reporting is configured).

##### Dependency Auditing

- Run `npm audit` in CI.
- Block deployment on critical/high severity vulnerabilities.
- Review new dependency additions for: license, maintenance status, known issues.

##### Service Worker Security

- Verify service worker only caches same-origin resources.
- Verify service worker update applies correctly (no stale code serving).
- Test behavior when cache is corrupted or evicted.

#### Fuzzing Strategy

For the SPC parser, consider:

- Mutation-based fuzzing: take valid SPC files, randomly mutate bytes.
- Generation-based fuzzing: generate SPC-like structures with invalid field combinations.
- Verify that all fuzzed inputs either parse correctly or produce a clean error — never a crash.

#### Integration with CI

- Security tests run as part of the integration test suite.
- `npm audit` runs on every CI build.
- CSP validation runs against the production build.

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

Adapted from kabaka/spc-player, file .github/skills/security-testing/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
