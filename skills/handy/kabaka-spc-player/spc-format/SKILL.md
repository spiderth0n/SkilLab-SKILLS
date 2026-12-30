---
name: spc-format
description: SPC file format structure, ID666 tags, xid6 extended tags, memory layout, and parsing requirements. Use when the user needs a sPC file format structure, ID666 tags, xid6 extended tags, memory layout, and parsing requirements.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/spc-format
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Spc Format

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/spc-format) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a sPC file format structure, ID666 tags, xid6 extended tags, memory layout, and parsing requirements.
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

### SPC File Format

Use this skill when parsing, validating, or displaying SPC file data. Cross-reference with actual SPC format documentation for any details not covered here.

#### File Structure

| Offset  | Size  | Content                                          |
| ------- | ----- | ------------------------------------------------ |
| 0x00    | 33    | Header: "SNES-SPC700 Sound File Data v0.30"      |
| 0x21    | 2     | 26, 26                                           |
| 0x23    | 1     | Has ID666 tag (0x1A = yes, 0x1B = no)            |
| 0x24    | 1     | Version minor                                    |
| 0x25    | 2     | SPC700 PC register                               |
| 0x27    | 1     | A register                                       |
| 0x28    | 1     | X register                                       |
| 0x29    | 1     | Y register                                       |
| 0x2A    | 1     | PSW (flags)                                      |
| 0x2B    | 1     | SP (stack pointer)                               |
| 0x2C    | 2     | Reserved                                         |
| 0x2E    | 32    | ID666 title                                      |
| 0x4E    | 32    | ID666 game title                                 |
| 0x6E    | 16    | ID666 dumper name                                |
| 0x7E    | 32    | ID666 comments                                   |
| 0x9E    | 11    | ID666 dump date                                  |
| 0xA9    | 3     | ID666 song length (seconds, text or binary)      |
| 0xAC    | 5     | ID666 fade length (milliseconds, text or binary) |
| 0xB1    | 32    | ID666 artist                                     |
| 0xD1    | 1     | Default channel disables                         |
| 0xD2    | 1     | Emulator used for dump                           |
| 0xD3    | 45    | Reserved                                         |
| 0x100   | 65536 | SPC700 64KB RAM                                  |
| 0x10100 | 128   | DSP registers                                    |
| 0x10180 | 64    | Unused (extra RAM or IPL region)                 |
| 0x101C0 | 64    | IPL ROM                                          |

#### ID666 Encoding

- Text format vs. binary format is ambiguous in the spec. Detection heuristics are needed:
  - Check if date field looks like text (ASCII digits) or binary.
  - Check if length fields parse as text numbers or binary integers.
- String fields may be null-terminated or space-padded.
- Character encoding is typically ASCII or Shift-JIS. Handle both.

#### xid6 (Extended ID666)

Extended tags appear after offset 0x10200 if present. Structured as a chunk-based format:

- 4-byte header: "xid6"
- 4-byte chunk size
- Chunks: ID (2 bytes), type (1 byte), data length (1 byte for fixed, 4 bytes for variable), data.

Provides: OST title, publisher, copyright year, intro length, loop length, end length, and more.

#### Parsing Safety

- Validate header magic bytes before parsing.
- Bounds-check all offset calculations.
- Sanitize string fields for display (escape HTML entities if rendering in DOM).
- Handle missing or corrupted ID666 gracefully (show "Unknown" for missing fields).
- Detect and handle both text and binary ID666 formats.

#### References

See `references/` for detailed format documentation.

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

Adapted from kabaka/spc-player, file .github/skills/spc-format/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
