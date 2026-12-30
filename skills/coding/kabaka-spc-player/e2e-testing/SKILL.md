---
name: e2e-testing
description: End-to-end test authoring with Playwright for complete user workflow verification. Use when the user needs a end-to-end test authoring with Playwright for complete user workflow verification.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/e2e-testing
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# E2E Testing

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/e2e-testing) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a end-to-end test authoring with Playwright for complete user workflow verification.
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

### End-to-End Testing

Use this skill when writing Playwright E2E tests that verify complete user workflows. Use Context7 to look up current Playwright API documentation.

#### Framework

Playwright. Tests run against the production build, not the dev server.

#### Location

- Place in `tests/e2e/`.
- Name files by user workflow: `playback.spec.ts`, `playlist-management.spec.ts`, `export.spec.ts`.

#### What to E2E Test

- Complete user workflows: open app → load SPC file → play → mute track → verify audio behavior.
- Playlist management: create, reorder, delete, shuffle.
- Export flow: select file → choose format → export → verify download.
- Settings: change theme → verify persistence across reload.
- PWA: install prompt, offline behavior, update notification.
- Deep linking: navigate to URL → verify correct view and state.
- Keyboard navigation: operate transport controls, navigate playlist.
- File handling: drag-and-drop SPC file, file picker.

#### Patterns

##### Page Objects

Encapsulate page interactions in page object classes:

```typescript
class PlayerPage {
  constructor(private page: Page) {}

  async loadSpcFile(path: string) {
    /* ... */
  }
  async clickPlay() {
    /* ... */
  }
  async muteTrack(index: number) {
    /* ... */
  }
  async getPlaybackPosition(): Promise<number> {
    /* ... */
  }
}
```

##### Test Data

- Use a small set of well-known SPC files as test fixtures.
- Include edge cases: very short files, files with no ID666, files with unusual drivers.
- Store test SPC files in `tests/fixtures/`.

##### Assertions

- Verify visible UI state, not internal implementation.
- Use `expect(locator).toBeVisible()`, `toHaveText()`, `toHaveAttribute()`.
- For audio: verify that audio context is running and output is non-silent (spectral check if needed).
- Take screenshots on failure for debugging.

##### Cross-Browser

- Run on Chromium by default.
- CI matrix includes WebKit (Safari) for cross-browser coverage.
- Mobile viewports tested via Playwright device emulation.

#### Rules

- E2E tests must not be flaky. Use proper waits, not arbitrary timeouts.
- Tests must be independent — no ordering dependencies.
- Clean up any state created during tests.
- E2E tests run last in CI, after unit and integration tests.
- Always run headless (the default). Never use `--headed` or `--ui` mode.
- The HTML reporter is configured with `open: 'never'`. Do not change this.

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

Adapted from kabaka/spc-player, file .github/skills/e2e-testing/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
