---
name: platform-audio
description: Platform-specific audio behaviors — autoplay policies, background audio, hardware quirks, and mobile constraints. Use when the user needs a platform-specific audio behaviors — autoplay policies, background audio, hardware quirks, and mobile constraints.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, kabaka-spc-player, kabaka-spc-player
  tier: architecture
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/platform-audio
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Platform Audio

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/platform-audio) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a platform-specific audio behaviors — autoplay policies, background audio, hardware quirks, and mobile constraints.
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

### Platform Audio

Use this skill when handling cross-platform audio issues, autoplay restrictions, or mobile audio constraints.

#### Autoplay Policies

All major browsers require a user gesture before audio can play.

- **Chrome/Edge**: AudioContext starts in `suspended` state. Must call `resume()` after click/tap/keydown.
- **Safari**: Stricter — AudioContext must be created inside a user gesture handler, or `resume()` must be called within one.
- **Firefox**: Similar to Chrome but with some exceptions for user-activated pages.

##### Pattern

```typescript
document.addEventListener(
  'click',
  async () => {
    if (audioContext.state === 'suspended') {
      await audioContext.resume();
    }
  },
  { once: true },
);
```

Always show a visible play/start button. Never try to auto-play audio on page load.

#### Mobile Constraints

##### iOS Safari

- AudioContext sample rate is often locked to the hardware rate (usually 48000).
- Background audio stops when the tab is backgrounded unless using a `<audio>` element hack.
- Web Audio may be interrupted by phone calls, Siri, or other audio sessions.
- AudioWorklet is supported in iOS 14.5+.

##### Android Chrome

- AudioContext generally works well.
- Background audio may stop when the tab is backgrounded (varies by OEM).
- Some devices have high audio latency (100-200ms).

#### Background Audio

- By default, browsers may suspend audio when the tab is not visible.
- Using Media Session API can help:

```typescript
navigator.mediaSession.metadata = new MediaMetadata({
  title: trackTitle,
  artist: gameTitle,
});
navigator.mediaSession.setActionHandler('play', () => {
  /* resume */
});
navigator.mediaSession.setActionHandler('pause', () => {
  /* pause */
});
```

- Media Session enables lock screen / notification controls on mobile.

#### Hardware Sample Rate

- Query the hardware rate: `new AudioContext().sampleRate`.
- If you request a different rate, the browser will resample (quality varies).
- For best quality, match the hardware rate or use 48000 Hz as a safe default.

#### Audio Focus / Interruptions

- Handle `AudioContext.onstatechange` to detect when the browser interrupts audio.
- On interruption: pause playback, update UI.
- On resume: offer to restart playback (don't auto-resume, especially on mobile).

#### Power Consumption

- Audio processing keeps the CPU active. On mobile, this drains battery.
- When paused, stop the AudioWorklet (return `false` from `process()`) or disconnect the node.
- Avoid keeping AnalyserNode running when visualization is not visible.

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

Adapted from kabaka/spc-player, file .github/skills/platform-audio/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
