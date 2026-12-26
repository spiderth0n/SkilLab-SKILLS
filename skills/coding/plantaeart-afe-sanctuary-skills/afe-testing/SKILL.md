---
name: afe-testing
description: Use when writing, changing or fixing tests, or building a feature or bug fix test-first. Red-green workflow in vertical slices, where each kind of test lives, tests through public seams, mocks only at system boundaries (ports), deterministic async and isolated disk state, scripted fakes for external processes, e2e pitfalls.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-testing
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Testing

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-testing) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when writing, changing or fixing tests, or building a feature or bug fix test-first.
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

### Testing

#### Workflow (required)

1. **Pick the seam.** The public interface where you can see behavior without reaching inside (a function's return, an HTTP route, a CLI output, a rendered page). Name it before writing the test; if the user must approve where effort goes, confirm the seams first.
2. **Red.** Write one failing test. Run it and see it fail *for the reason you expect*, not a syntax or import error.
3. **Green.** Write the minimum code that passes. No speculative features.
4. **Repeat** one slice at a time (one seam, one test, one implementation per cycle). Do not write all tests first, then all code: bulk tests check the *imagined* shape of things.
5. Run the wider suite, then the verify gate (`afe-verify`). Refactor afterwards, not inside the loop. With spec test codes, `afe-test-ledger` says which tests still need a run.

A bug fix starts with a test that reproduces it, **and you confirm it goes red without the fix** (revert the source change, watch it fail, restore). A test that never went red proves nothing.

Never write the implementation first and back-fill a test. If the project uses spec or test codes (a code in the test title that traces it to a requirement), copy the code from the spec; never invent or reuse one.

#### What a good test is

Behavior a user or caller can see, through the public interface. It reads like a specification (`"refuses a 13th item"`, not `"testAdd"`), survives refactors, has one behavior per test.

| Anti-pattern | Tell | Instead |
| --- | --- | --- |
| Implementation-coupled | mocks your own collaborators, tests private methods, asserts call counts or order, verifies through the database instead of the interface | assert the observable result; break the test only when behavior changes |
| Tautological | expected value recomputed the way the code does it (`expect(add(a,b)).toBe(a+b)`) | an independent literal, a worked example, the spec |
| Wiring / wording tests | asserts config copies, labels, constants against themselves | skip them |
| Bare no-throw / `length > 0` | passes for any implementation | assert the value |

Negative assertions pin bug fixes (`expect(out).not.toContain("secret")`). Prefer `toContain` for assembled strings, exact equality for a whole-value contract.

#### Where tests live

Follow the project's layout; if there is none, use this split and say so:

| Kind | Proves | Cost |
| --- | --- | --- |
| unit | a function or module alone, no network, no host | milliseconds |
| integration | several modules, real storage in a temp dir, a subprocess | seconds |
| component | one UI component rendered with props | seconds |
| e2e | the built app as a user drives it | slowest, fewest |

Put each test next to its kind's convention (`*.test.*` beside the code, or `tests/unit`, `tests/e2e`). One file per unit under test. Pure logic with a branch or a loop gets a unit test; a port or adapter gets one with a stub; user flows go to e2e.

#### Mocks: only at system boundaries

Mock what you do not control: external APIs, the clock, randomness, the network, sometimes the file system or the database (prefer a real throwaway one). Never mock your own classes or internal collaborators.

- Make boundaries injectable: pass the dependency in (a port, an interface, a function parameter) instead of constructing it inside. A hand-written class implementing the port beats a mocking library: small, typed, readable.
- Prefer SDK-style ports (`getUser`, `createOrder`) over one generic `fetch(endpoint, opts)`: each stub returns one shape, with no conditionals in test setup.
- A port that must report failure returns a value (`{ ok: false }`); a throw is a bug in the port.
- Count calls and queue answers in a UI/port stub only to assert *how many times a user was asked*, not to mirror implementation.

#### Deterministic and isolated

- **Await the signal, never a timer.** `sleep(10)` makes a test slow and flaky. Wait for the real event, a deferred promise (`Promise.withResolvers`, a channel, a future), or poll an assertion with a timeout as a deadlock guard.
- **Never touch the real home or the real data**: temp dirs per test (`mkdtemp`), an explicit `HOME`/data-dir override for any subprocess, cleanup in `afterEach`, a global sweep for crashed runs. Pass `home` or the data dir as a parameter instead of reading it ambiently.
- **Fix the clock and randomness**; no test depends on the day, the machine, locale or the order of other tests.
- **Own your data.** A test makes the records it needs with unique names; shared servers keep what earlier tests made. One failed test can leave data that breaks later ones: read the first failure.
- **Never depend on one fixed port.** Another project or a second run may hold it: let the test server take the next free port, or give the project its own. Check that the test server does not inherit a strict-port setting from the dev server, and that a port flag really takes effect. Never stop a process you did not start to free a port.
- Use the project's enums and constants, not raw strings, unless the test is deliberately off-type (persisted old data): then cast and comment why.
- Typecheck and lint are part of the test: most runners do not typecheck, so a signature mismatch passes at runtime and breaks the build.

#### Scripted fakes for external processes

For an agent, a server, a CLI or a docker/kubectl-like tool you do not want to run for real, write a small fixture that behaves like it from keywords or flags in the input, started as a real subprocess. Keep its keyword table next to it and in sync. Pitfall: **any input containing a keyword triggers it** (`"before crash"` crashes), so choose neutral words in unrelated tests. Capture the real shapes once (a recorded probe) and have the fake send exactly those.

#### Browser / e2e pitfalls

- Strict locators: a text or role name matches as a substring (`'Send'` also matches `"Sends a greeting"`). Scope to a region or use an exact match.
- Wait for state (`expect(...).toBeVisible()`), not time (`waitForTimeout`).
- Never start an `evaluate` that waits for an event without awaiting a setup step first: the action can fire before the listener exists. Store the result on `window`, act, then poll it.
- A disabled control (Send during a running turn) does nothing: wait for the previous state first.
- An id that reaches the URL a moment later: wait for the URL before reloading or reading it.
- Hidden background work (titles, summaries) takes much longer on a loaded machine: give that wait its own timeout.
- Rerun only failed tests while fixing; the full suite once at the end.

#### Do not

- Delete a test to make a suite green. If it encodes wrong behavior, fix the behavior and say so; change an assertion only when the requirement changed.
- Use real timers to make async pass, or write outside a temp dir.
- Add tests for wiring, echoes, source text, incidental defaults, tautologies or bare not-throw.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/core/afe-testing/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
