---
name: music-player-ux
description: Audio player conventions, transport controls, playlist patterns, and music app interaction design. Use when the user needs a audio player conventions, transport controls, playlist patterns, and music app interaction design.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/music-player-ux
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Music Player UX

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/music-player-ux) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a audio player conventions, transport controls, playlist patterns, and music app interaction design.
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

### Music Player UX

Use this skill when designing or reviewing audio player interfaces, transport controls, playlist management, or any music-related interaction.

#### Transport Controls

Standard layout (left to right): previous, play/pause, next. Additional: stop, repeat, shuffle.

- Play/Pause is a single toggle button. Icon changes to reflect current state.
- Progress bar: click/tap to seek. Drag for scrubbing. Show elapsed and total time.
- Volume: slider with mute toggle. Remember last volume before mute.
- Speed control: discrete steps (0.5×, 0.75×, 1×, 1.25×, 1.5×, 2×) or free slider.

#### Playlist UX

- Drag to reorder. Clear affordance for drag handle.
- Swipe to remove (mobile) or hover-reveal delete button (desktop).
- Current track highlighted. Scroll to keep current track visible.
- Empty state: prompt to add files.
- Multi-select for batch operations (remove, export).
- Persistence: playlists survive app restart.

#### Track Display

- Currently playing: title, game name, artist, duration.
- Album art equivalent: game box art or a tasteful placeholder.
- Track number and total (e.g., "3 of 12").
- Elapsed time / total time.
- VU meters or waveform visualization (optional, skippable for accessibility).

#### SPC-Specific UX

- **Voice mute/solo**: 8 toggle buttons (one per DSP voice). Solo should unmute the selected voice and mute all others. Clear visual state.
- **Instrument viewer**: list instruments with BRR sample name/number, preview button, and export option.
- **Metadata viewer**: ID666 tags displayed clearly. Technical details (DSP registers, memory) available in advanced view.
- **Fade handling**: show when fade starts. Allow user to override fade duration. Show visual indicator during fade.

#### Keyboard Shortcuts

Follow established conventions:

- Space: play/pause
- Left/Right arrows: seek backward/forward
- Up/Down arrows: volume up/down
- M: mute/unmute
- 1–8: toggle voice mute (SPC-specific)
- N: next track, P: previous track

Make shortcuts discoverable via tooltip or help overlay (`?` to show).

#### Mobile Considerations

- Lock screen / notification controls (Media Session API).
- Background playback when app is minimized.
- Compact player in bottom bar when navigating to non-player views.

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

Adapted from kabaka/spc-player, file .github/skills/music-player-ux/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
