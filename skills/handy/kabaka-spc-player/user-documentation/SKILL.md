---
name: user-documentation
description: End-user facing documentation — guides, tutorials, help text, and in-app documentation. Use when the user needs a end-user facing documentation — guides, tutorials, help text, and in-app documentation.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/user-documentation
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# User Documentation

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/user-documentation) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a end-user facing documentation — guides, tutorials, help text, and in-app documentation.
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

### User Documentation

Use this skill when writing documentation intended for end users of SPC Player.

#### Audience

End users are SNES music enthusiasts, retro gaming fans, and casual listeners. They may not have technical knowledge. Write for a general audience.

#### Tone and Style

- Friendly, concise, and direct.
- Use second person ("you") and active voice.
- Avoid jargon. If a technical term is necessary, define it on first use.
- Use short paragraphs and bullet points.
- Include screenshots or diagrams where they help.

#### Documentation Types

##### Quick Start Guide

- Get the user playing music in under 2 minutes.
- Step-by-step: open app → load file → press play.
- Include a sample SPC file or link to a well-known archive.

##### Feature Guides

One page per major feature:

- **Playback controls**: play, pause, stop, seek, loop, speed.
- **Channel mixer**: mute/solo individual voices.
- **Export**: save as WAV/FLAC/OGG/MP3.
- **Instrument explorer**: play instruments with keyboard/MIDI.
- **File management**: import, organize, create playlists.
- **Settings**: audio, display, keyboard shortcuts.

##### FAQ

- "What is an SPC file?"
- "Where can I find SPC files?"
- "Why is there no sound?" (autoplay policy)
- "Does it work offline?"
- "How do I install it as an app?"

##### Keyboard Shortcuts Reference

Provide a single-page reference of all keyboard shortcuts, organized by category.

#### In-App Help

- Use tooltips for icon-only buttons.
- Provide contextual help (e.g., "?" icon near complex features).
- First-run onboarding: brief walkthrough of key features.
- Don't overwhelm — progressive disclosure.

#### Hosting

- User docs are part of the app (accessible from help menu).
- Also available as markdown in the repo under `the upstream file user`.
- Keep docs in sync with the app. Update docs in the same PR as feature changes.

#### Writing Checklist

- [ ] Tested the steps yourself.
- [ ] Screenshots are up-to-date.
- [ ] No broken links.
- [ ] Accessible language (WCAG-friendly text).
- [ ] Mobile-friendly formatting.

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

Adapted from kabaka/spc-player, file .github/skills/user-documentation/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
