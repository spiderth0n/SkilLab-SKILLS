---
name: cross-platform
description: Platform detection, graceful degradation, and cross-platform compatibility strategies. Use when the user needs a platform detection, graceful degradation, and cross-platform compatibility strategies.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, kabaka-spc-player, kabaka-spc-player
  tier: architecture
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/cross-platform
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Cross Platform

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/cross-platform) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a platform detection, graceful degradation, and cross-platform compatibility strategies.
- Not for: requests outside discovered in kabaka/spc-player. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Cross-Platform

Use this skill when handling platform differences, feature detection, or ensuring the app works across devices.

#### Target Platforms

| Platform | Browser                 | Priority  |
| -------- | ----------------------- | --------- |
| Windows  | Chrome, Edge, Firefox   | Primary   |
| macOS    | Chrome, Safari, Firefox | Primary   |
| iOS      | Safari, Chrome          | Secondary |
| Android  | Chrome, Firefox         | Secondary |
| Linux    | Chrome, Firefox         | Secondary |

#### Feature Detection Pattern

Always use feature detection, never user-agent sniffing:

```typescript
// Good: feature detection
if ('AudioWorklet' in AudioContext.prototype) {
  // Use AudioWorklet
} else {
  // Fall back to ScriptProcessorNode (deprecated but wider support)
}

// Good: check API availability
const hasWebMIDI = 'requestMIDIAccess' in navigator;
const hasFileSystem = 'showOpenFilePicker' in window;
const hasSharedArrayBuffer = typeof SharedArrayBuffer !== 'undefined';

// Bad: user-agent sniffing
if (navigator.userAgent.includes('Safari')) {
  /* don't do this */
}
```

#### Progressive Enhancement Tiers

##### Tier 1: Core (must work everywhere)

- Load and play SPC files.
- Basic playback controls (play, pause, stop, seek).
- File picker (standard `<input type="file">`).

##### Tier 2: Enhanced (modern browsers)

- AudioWorklet for low-latency, glitch-free playback.
- SharedArrayBuffer for efficient WASM memory sharing.
- File System Access API for better file picking.
- Web MIDI for instrument interaction.

##### Tier 3: Platform-specific

- PWA install (Chrome, Edge, supported mobile).
- File handling API (Chrome, Edge).
- Share Target API (Chrome, Edge on Android).
- Media Session API (mobile lock screen controls).

#### Graceful Degradation Rules

- Never crash if a feature is unavailable. Degrade gracefully.
- Hide UI for unavailable features rather than showing disabled controls.
- Log missing features at debug level for diagnostics.
- Test with features disabled to verify degradation paths.

#### Touch vs. Mouse

- Support both pointer events and touch events.
- Use `pointer` events where possible (unified model).
- Ensure all interactive elements have adequate touch targets (44x44px minimum).
- Virtual keyboard on mobile: handle viewport resize, don't let it obscure controls.

#### COOP/COEP Headers

SharedArrayBuffer requires cross-origin isolation:

```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

- Set these in the server config or `_headers` file.
- Resources from other origins need `crossorigin` attribute or CORP headers.
- Test that the app still works without these headers (Tier 1 fallback).

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from kabaka/spc-player, file .github/skills/cross-platform/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
