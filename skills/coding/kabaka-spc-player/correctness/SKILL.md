---
name: correctness
description: Logical correctness verification, edge case analysis, invariant checking, and bug prevention. Use when the user needs a logical correctness verification, edge case analysis, invariant checking, and bug prevention.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/correctness
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Correctness

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/correctness) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a logical correctness verification, edge case analysis, invariant checking, and bug prevention.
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

### Correctness

Use this skill when verifying that code behaves correctly, especially for DSP emulation, binary parsing, and audio processing.

#### Verification Approaches

##### Invariant Checking

- Identify invariants: conditions that must always hold.
- Assert invariants at boundaries (function entry/exit, state transitions).
- Examples: buffer length matches expected size, sample values are in valid range, array indices are in bounds.

##### Edge Case Analysis

For any function, systematically check:

- Empty input (zero-length arrays, null, undefined).
- Boundary values (0, 1, max, min, off-by-one).
- Invalid input (malformed data, out-of-range values).
- Overflow/underflow (integer overflow in sample calculations, buffer overrun).
- Concurrency (AudioWorklet runs on a separate thread — shared state races).

##### Reference Comparison

For DSP emulation:

- Compare output against known-good reference implementations (bsnes/higan, blargg's SPC_DSP).
- Use bit-exact comparison for integer operations.
- Use epsilon comparison for floating-point operations.
- Document any intentional deviations from reference behavior.

##### State Machine Verification

For stateful components (envelope generators, playback state, service worker lifecycle):

- Enumerate all valid states and transitions.
- Verify that invalid transitions are rejected or handled gracefully.
- Test that state is consistent after every transition.

#### Binary Parsing Safety

SPC files are untrusted input. Verify:

- All offset calculations are bounds-checked.
- No reads past the end of the buffer.
- String fields are validated and sanitized before display.
- Malformed files produce clear errors, not crashes or undefined behavior.

#### When to Use

- Reviewing or writing parsing code.
- Reviewing or writing DSP emulation.
- Reviewing any code that handles untrusted input.
- Verifying a bug fix actually addresses the root cause.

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

Adapted from kabaka/spc-player, file .github/skills/correctness/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
