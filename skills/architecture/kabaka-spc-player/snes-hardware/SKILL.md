---
name: snes-hardware
description: SNES system architecture, memory map, timing, and hardware behavior relevant to audio emulation. Use when the user needs a sNES system architecture, memory map, timing, and hardware behavior relevant to audio emulation.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, kabaka-spc-player, kabaka-spc-player
  tier: architecture
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/snes-hardware
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Snes Hardware

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/snes-hardware) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a sNES system architecture, memory map, timing, and hardware behavior relevant to audio emulation.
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

### SNES Hardware

Use this skill when dealing with SNES system-level concerns that affect audio emulation accuracy.

#### System Overview

- **Main CPU**: Ricoh 5A22 (65C816-based), ~3.58 MHz (NTSC) / ~3.55 MHz (PAL).
- **Audio CPU**: Sony SPC700, ~1.024 MHz.
- **Audio DSP**: Sony S-DSP, sample rate 32 kHz.
- **Audio RAM**: 64 KB shared between SPC700 and DSP.
- **Communication**: 4 bidirectional I/O ports between main CPU and SPC700.

#### SPC700 CPU

- 8-bit CPU with 16-bit address space (64 KB).
- Instruction set similar to 6502 but with differences (different mnemonics, different addressing modes).
- Three 8-bit timers (T0, T1 at ~8 kHz; T2 at ~64 kHz).
- Stack in RAM page 1 (0x0100–0x01FF).
- IPL ROM mapped at 0xFFC0–0xFFFF (can be switched out via control register).

#### Audio Memory Map

| Range         | Content                                     |
| ------------- | ------------------------------------------- |
| 0x0000–0x00EF | Zero page (direct page)                     |
| 0x00F0–0x00FF | Hardware registers (ports, timers, control) |
| 0x0100–0x01FF | Stack                                       |
| 0x0200–0xFFBF | General-purpose RAM                         |
| 0xFFC0–0xFFFF | IPL ROM or RAM (switchable)                 |

#### Key Registers

| Address       | Name     | Description                               |
| ------------- | -------- | ----------------------------------------- |
| 0x00F0        | TEST     | Test register (write-only, undocumented)  |
| 0x00F1        | CONTROL  | Timer enable, IPL ROM enable, port clear  |
| 0x00F2        | DSPADDR  | DSP register address                      |
| 0x00F3        | DSPDATA  | DSP register data                         |
| 0x00F4–0x00F7 | CPUIO0–3 | I/O ports (communication with main CPU)   |
| 0x00FA–0x00FC | TnDIV    | Timer divisors                            |
| 0x00FD–0x00FF | TnOUT    | Timer outputs (read-only, clears on read) |

#### Timing

- SPC700 clock: 1,024,000 Hz.
- DSP sample rate: 32,000 Hz (every 32 SPC700 cycles).
- Timer 0 and 1: 8,000 Hz base, divided by TnDIV+1.
- Timer 2: 64,000 Hz base, divided by T2DIV+1.

#### Relevance to SPC Playback

For SPC file playback, we only need to emulate:

- SPC700 CPU (to execute the sound driver code in RAM).
- S-DSP (to generate audio output).
- The three timers (sound drivers use these for tempo).
- I/O ports can be ignored (no main CPU communication during standalone playback).

#### References

See `references/` for detailed hardware documentation.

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

Adapted from kabaka/spc-player, file .github/skills/snes-hardware/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
