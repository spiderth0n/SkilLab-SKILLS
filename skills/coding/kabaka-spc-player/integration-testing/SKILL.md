---
name: integration-testing
description: Integration test patterns for component interactions, service wiring, and audio pipeline verification. Use when the user needs a integration test patterns for component interactions, service wiring, and audio pipeline verification.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/integration-testing
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Integration Testing

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/integration-testing) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a integration test patterns for component interactions, service wiring, and audio pipeline verification.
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

### Integration Testing

Use this skill when writing tests that verify interactions between multiple modules or services.

#### Scope

Integration tests verify that modules work together correctly. They test the seams between components, not individual units.

#### What to Integration Test

- Audio pipeline: SPC parser → DSP emulator → audio output buffer.
- Storage layer: service → IndexedDB → retrieval and verification.
- State management: user action → state change → UI update (component integration).
- Worker communication: main thread → worker → response handling.
- Export pipeline: DSP output → encoder → file output verification.

#### Location

- Place in `tests/integration/`.
- Name files descriptively: `audio-pipeline.test.ts`, `storage-service.test.ts`.

#### Patterns

##### Test Isolation

- Each test gets a fresh state. No shared mutable state between tests.
- Use `beforeEach` for setup, `afterEach` for cleanup.
- Clean up IndexedDB databases after tests.

##### Real vs. Mock

- Use real implementations where practical. That's the point of integration testing.
- Mock only true external boundaries: network requests, hardware APIs.
- Use a real (in-memory or test) IndexedDB instance, not a mock.

##### Assertions

- Verify end-to-end data flow, not intermediate steps.
- For audio: compare output buffers against reference data.
- For storage: write, read back, and verify equality.
- For state: trigger action, verify resulting state and side effects.

#### Performance

- Integration tests can be slower than unit tests. That's expected.
- Set reasonable timeouts for async operations (audio rendering, IDB transactions).
- Don't run integration tests in watch mode by default.

#### CI

- Integration tests run after unit tests in the CI pipeline.
- Failures in integration tests should block deployment.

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

Adapted from kabaka/spc-player, file .github/skills/integration-testing/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
