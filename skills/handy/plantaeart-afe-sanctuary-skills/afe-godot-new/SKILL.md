---
name: afe-godot-new
description: Use when the user wants to create a new Godot 4 game, start a game from an idea, or scaffold a Godot project. Settles the idea (grill), writes the design brief, scaffolds the project with GUT and specs/, then writes the first specs and stops for the user's acceptance.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: handy
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-godot-new
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Godot New

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-godot-new) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when the user wants to create a new Godot 4 game, start a game from an idea, or scaffold a Godot project.
- Not for: requests outside discovered in plantaeart/afe-sanctuary-skills. Say so and suggest a better-suited skill.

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

### New game: from the idea to the first specs

A new game gets its `specs/` on day one (skill `afe-godot-spec`). This skill is the first stretch: idea, design brief, project, first specs, first playable. Every gate is a stop.

#### 1. Grill the idea

Ask through the harness's question tool, the whole frontier per round, recommended option first:

- Genre and a one-sentence pitch.
- The core loop: what the player does every thirty seconds.
- The first playable: the smallest version that is fun to test (one mechanic and one level, or three levels and one enemy).
- Controls (keyboard by default; name the Godot input actions).
- Art direction: pixel size, palette, references. The scaffold's default is pixel art at 640x360 with the nearest filter and a 2x window.
- Renderer: Compatibility (OpenGL; recommended for 2D pixel art, web export and low-end devices), Forward+ (desktop 3D, most features) or Mobile. Changeable later but scenes may need adjusting.
- Audio: music and effects, or none for the first playable.

Facts are yours to find (what the art tools and GUT can do); decisions are the user's.

#### 2. Write the design brief

`the upstream file brief.md` in the game: pitch, three pillars, core loop, scope and non-goals of the first playable, controls, art direction, audio direction. It holds what no test can prove; the specs quote it and never replace it.

#### 3. Scaffold the project

Pick the game's folder (its name is the slug: lowercase letters, digits, dashes; ask the user where games live if unclear), and get a GUT release archive (github.com/bitwes/Gut, a v9 tag's "Source code (zip)"; fetch it yourself only if the user allows network use):

```sh
sh <this skill>/the upstream file new.sh <folder> --renderer compat|forward|mobile --gut /path/to/gut.zip
```

Pass the renderer you grilled: the default is Compatibility. Without `--gut` the project is scaffolded without the plugin and the script says to install it. A folder that exists and is not empty is refused.

It writes:

| In the game                       | Is                                                                                                  |
| --------------------------------- | --------------------------------------------------------------------------------------------------- |
| `project.godot`                   | the installed Godot's version, the chosen renderer, 640x360 viewport in a 1280x720 window, nearest texture filter, GUT enabled |
| `scenes/main.tscn`, `src/main.gd` | an empty main scene, so the game runs and the gate has something to run                              |
| `addons/gut`                      | the test framework (with `--gut`)                                                                   |
| `specs/`                          | the template, `INDEX.md`, `TESTS.md` (generated)                                                    |
| `AGENTS.md`, `CHANGELOG.md`       | the rules of the game, an empty Unreleased list                                                     |
| `.gitignore`, `.git`              | `.godot/` ignored; a repository on `main`, no commit                                                |

The last lines it prints are the absolute path of the game's `project.godot` and the next steps. **Give the user that path and stop until they have imported the game**: Godot's Project Manager, Import, pick the `project.godot`, Import & Edit.

#### 4. First specs, then STOP

1. A `GAME` spec (the spec tool's `new GAME "<title>"`) holds what is testable in the brief: win and lose conditions, the controls as input actions, the resolution and scaling.
2. One `MECH` spec per mechanic of the first playable, plus `LVL`, `UI`, `ART` specs only for what the first playable needs.
3. Plan the test codes (`next-test <KIND>`), fill the drafts.
4. **Show the specs through the question tool and stop** until the user accepts them. No test, no code before.

#### 5. Build the first playable

Per spec, in dependency order: `status <code> approved`, tests red (`afe-godot-testing`), code green, `status <code> implemented`, `index`, the verify gate (`afe-godot-verify`). Sprites, animations and sound come from `afe-godot-art`. Hand-over at each spec. No commit unless the user asks (`afe-godot-commit`).

#### Never

- Scaffold before the idea is grilled and the brief is written: the specs need it.
- Create `test/` folders by hand: the first test of a kind creates its folder, and an empty folder fails the gate.
- Commit the first version for the user.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/domain/afe-godot-new/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
