---
name: model-retro-consoles
description: Model a display of vintage consoles, wired controllers and a beige CRT computer in Three.js. Use for close inspection of molded plastic, readable hardware labels and believable shelf contact.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/model-retro-consoles
  source_license: MIT
  source_author: 2026 Meng To
---

# Model Retro Consoles

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/model-retro-consoles) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for close inspection of molded plastic, readable hardware labels and believable shelf contact.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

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

### Model retro consoles

!The two shelves in Room 07

The controller tells you which console is which before you can read a label. Block the silhouettes from the visitor's eye level, then step forward to judge the details.

#### Fit the hardware

- Work in local millimeters under one group scaled by 0.001 in a meter scene. Leave space behind each housing for plugs and a bend in the cord. Start with a rail, shelf boards and a back panel.
- Give the front loader a dark lower pan, a hinged flap with a finger lip, a vertical vent stripe and two inset sockets. For the top loader, step the upper shell in from the base, raise the cartridge slot and flank it with two paddle switches.
- Hang a rectangular pad and a rounded pad separately. Make each D-pad a single cross with a concave center. Recess the buttons into a darker well. Route each cord through a strain relief, under its own weight and back to a visible anchor.
- Stand the CRT on a swivel foot. Loft rounded rectangles from the outer bezel through a sloping return to a dark gasket. Bow the glass slightly. Paint the desktop on an emissive screen behind it, with reflections on the glass. Give the tower a drive tray, eject button, ventilation slots and recessed status display.

#### Age the surfaces at different rates

Project one 220 mm swatch across each housing in local coordinates. Pack grain, pale scratches and trapped dirt in separate channels. Keep the shell ivory on exposed faces, neutral below the lip and darker at the split. Brighten and smooth thumb contact areas. Use the finish and cord helpers to reproduce the roughness response and cable sag. Pass normalized mask values.

Use a single 1024 px atlas for legends, drive marks and keys. Leave padding for mipmaps. Place letters on the surface that carries them. Check the nameplate from slightly above and below to catch gaps and clipping. Keep the display and the power LED independent of the label material.

#### Check from the doorway and at arm's length

Turn off labels and verify that the two consoles still read differently. Look along the shelf for floating feet, light leaks and wires passing through the boards. Put narrow contact shadows under the feet and a soft one behind the cases. Instance repeated keys, pins and vent slats. Check the shelf in cool window light and warm lamplight.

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

Adapted from MengTo/Skills, file agent-skills/3d/model-retro-consoles/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
