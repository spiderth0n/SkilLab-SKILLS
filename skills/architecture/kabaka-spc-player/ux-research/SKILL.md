---
name: ux-research
description: Usability heuristic evaluation, persona-driven analysis, and competitive benchmarking for design decisions. Use when the user needs a usability heuristic evaluation, persona-driven analysis, and competitive benchmarking for design decisions.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, kabaka-spc-player, kabaka-spc-player
  tier: architecture
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/ux-research
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# UX Research

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/ux-research) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a usability heuristic evaluation, persona-driven analysis, and competitive benchmarking for design decisions.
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

### UX Research

Use this skill when evaluating designs, identifying usability issues, or benchmarking against competitors.

#### Nielsen's 10 Usability Heuristics

Apply these when evaluating any design or interaction:

1. **Visibility of system status**: does the user always know what's happening? (Playback state, loading progress, export status.)
2. **Match between system and real world**: does the app use language/concepts the user understands? (Audio terminology familiar to the target audience.)
3. **User control and freedom**: can users undo mistakes? (Stop playback, cancel export, undo playlist changes.)
4. **Consistency and standards**: does the app follow platform conventions? (Standard transport controls, common keyboard shortcuts.)
5. **Error prevention**: does the design prevent mistakes? (Confirm before overwriting, validate input.)
6. **Recognition rather than recall**: are options visible? (Don't hide common features in menus.)
7. **Flexibility and efficiency**: are there shortcuts for experts? (Keyboard shortcuts, recent files, quick actions.)
8. **Aesthetic and minimalist design**: is there unnecessary information? (Remove clutter, show what matters.)
9. **Help users recognize, diagnose, recover from errors**: are error messages clear? (What went wrong, what to do about it.)
10. **Help and documentation**: is guidance available? (Tooltips, onboarding, help section.)

#### Persona-Driven Analysis

Evaluate designs from each persona's perspective:

- **SNES enthusiast**: wants accuracy, technical detail, memory viewer. Tolerates complexity.
- **Musician**: wants instrument extraction, MIDI, per-track control. Needs intuitive audio controls.
- **Casual fan**: wants to play music easily. Needs simple UI, no learning curve.
- **Retro audiophile**: wants bit-perfect output, lossless export, DAC configuration. Values fidelity information.

#### Competitive Benchmarking

Compare against established players:

- Audio players: foobar2000, Winamp, VLC, Apple Music, Spotify.
- SPC-specific: SNESAmp, spcplay, SPCTool.
- Retro audio: Game Music Emu, chip-player-js.

Note: what they do well, what they do poorly, and where SPC Player can differentiate.

#### Severity Rating

- **Critical**: prevents task completion. Must fix before release.
- **Major**: significant friction or confusion. Fix soon.
- **Minor**: cosmetic or slight inconvenience. Fix when convenient.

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

Adapted from kabaka/spc-player, file .github/skills/ux-research/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
