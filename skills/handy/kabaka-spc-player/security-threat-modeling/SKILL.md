---
name: security-threat-modeling
description: STRIDE-based threat modeling for client-side web applications processing untrusted binary files. Use when the user needs a sTRIDE-based threat modeling for client-side web applications processing untrusted binary files.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/security-threat-modeling
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Security Threat Modeling

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/security-threat-modeling) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a sTRIDE-based threat modeling for client-side web applications processing untrusted binary files.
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

### Security Threat Modeling

Use this skill when analyzing the attack surface, identifying threats, and designing mitigations.

#### Framework: STRIDE

| Threat                     | Relevant to SPC Player? | Primary Concern                                             |
| -------------------------- | ----------------------- | ----------------------------------------------------------- |
| **S**poofing               | Low                     | No authentication/identity system                           |
| **T**ampering              | Medium                  | IndexedDB data, service worker cache, SPC file modification |
| **R**epudiation            | Low                     | No audit trail needed for single-user app                   |
| **I**nformation Disclosure | Low                     | No sensitive data; SPC files are not private                |
| **D**enial of Service      | Medium                  | Malformed SPC causing infinite loop, memory exhaustion      |
| **E**levation of Privilege | Medium                  | XSS via metadata display, prototype pollution               |

#### Attack Surface

##### Untrusted Input: SPC Files

- Binary format with fixed structure but user-supplied content.
- ID666 tags contain arbitrary strings (title, artist, comments).
- Malformed files could trigger buffer overruns in WASM, infinite loops in CPU emulation, or excessive memory allocation.

##### Dependencies

- npm packages: supply chain risk. Audit regularly.
- WASM modules: compiled from trusted source, but verify build reproducibility.

##### Web Platform

- XSS via metadata injection into DOM.
- Service worker tampering (MITM during updates).
- IndexedDB data tampering (local attacker).

#### Mitigations

- Validate SPC file structure before processing. Check header magic bytes, size bounds, offset validity.
- Sanitize all string fields before rendering in the DOM. Use `textContent`, not `innerHTML`.
- Set Content Security Policy: no `unsafe-inline`, no `unsafe-eval`, no external scripts.
- Use Subresource Integrity for CDN assets.
- Limit CPU emulation cycles per frame to prevent infinite loops.
- Cap memory allocation in WASM to prevent exhaustion.
- Run `npm audit` in CI. Block on critical vulnerabilities.

#### When to Model

- When adding new input sources (file formats, MIDI input, URL parameters).
- When adding new dependencies.
- When changing the service worker update flow.
- During major architectural changes.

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

Adapted from kabaka/spc-player, file .github/skills/security-threat-modeling/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
