---
name: afe-godot-testing
description: Use when writing or fixing tests of a Godot 4 game, and after any change a player can see - it holds the commands that take pictures of the game (the player's view and an overview of the whole scene) for you to open and check. Also scripted play sessions (keys, mouse, state checks), the test-first workflow with GUT (where each kind of test lives, how a test takes its spec's test code, the headless commands), and the Godot traps (exit code 0 on errors, empty runs, no picture in headless mode).
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-godot-testing
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Godot Testing

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-godot-testing) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when writing or fixing tests of a Godot 4 game, and after any change a player can see - it holds the commands that take pictures of the game (the player's view and an overview of the whole scene) for you to open and check.
- Not for: requests outside discovered in plantaeart/afe-sanctuary-skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Testing

#### Workflow (required)

Write the failing test from the spec first, run it and see it fail for the expected reason, implement, re-run green, then run the whole gate (skill `afe-godot-verify`). A bug fix starts with the test that reproduces it.

**Test codes**: a test that proves a spec's Acceptance item starts its name with the spec's test code, in lowercase with underscores: `func test_t_god_unit_004_jump_sets_velocity() -> void:`. The code comes from the spec tool (`show <code>`, `next-test <KIND>`: skill `afe-godot-spec`): never invent one, never reuse one. A project without specs names tests by behavior (`test_jump_sets_velocity`).

**Which tests to run**: one test by its code with `verify.sh . --only unit --grep T-GOD-UNIT-004` (skill `afe-godot-verify`). The whole suite takes seconds: run all of it before a hand-over.

#### Where tests live

| Kind    | Folder                 | Proves                                                       |
| ------- | ---------------------- | ------------------------------------------------------------ |
| `UNIT`  | `test/unit/test_*.gd`  | a script or resource alone: logic, resources, pure functions |
| `SCENE` | `test/scene/test_*.gd` | a scene instantiated and its nodes driven                    |
| `E2E`   | `test/e2e/test_*.gd`   | the game as the player gets it (then the gate's smoke run)   |

- The first test of a kind creates its folder: an empty folder fails the gate.
- One file per script or scene under test: `test/unit/test_counter.gd` tests `src/counter.gd`.
- A pending test starts with `pending("reason")`: it proves nothing, and an `implemented` spec cannot name it.

#### Writing a test

```gdscript
extends GutTest

func test_t_god_unit_004_add_increases_the_total() -> void:
	var counter := Counter.new()
	counter.add(5)
	assert_eq(counter.total, 5, "five points make a total of five")

func test_t_god_scene_001_player_enters_the_tree() -> void:
	var player: Node = load("res://scenes/player.tscn").instantiate()
	add_child_autofree(player)
	await wait_frames(2)
	assert_true(player.is_inside_tree(), "the player is in the tree one frame later")
```

- `add_child_autofree(node)` puts a node in the tree and frees it after the test. Use it (or `autofree`) for every node you create: an orphan leaks into the next test.
- `await wait_frames(n)` lets `_ready` and `_process` run; a test may await.
- Test what a player or a caller can see: a value, a signal (`watch_signals`, `assert_signal_emitted_with_parameters`), a node's state. No tests for wiring or wording.
- Isolate what a test must not depend on (a timer, a save file, another system) with a double: `double("res://src/enemy.gd")`, a `partial_double`, or `stub()`.

#### Commands (what the gate runs)

```sh
godot --headless --path . --import                         # after a fresh clone or a new asset: GUT needs the imported classes
godot --headless --path . -s addons/gut/gut_cmdln.gd -gdir=res://test/unit -gexit
godot --headless --path . -s addons/gut/gut_cmdln.gd -gdir=res://test/unit -gunit_test_name=t_god_unit_004 -gexit
```

#### Playing the game: scripted sessions

When a test of one node is not enough (does the jump arrive, does the score rise after a pickup), play the game: `bash S/play.sh <game> <script.json>` (`S` is this skill's `scripts/`; use the project's own wrapper, such as `just play`, when it has one). It loads the main scene (or the script's `scene`) headless, sends input events, waits and checks node state, printing `PASS` or `FAIL` per check and exiting 1 on a failure or on a script error of the game. Steps: `wait` (seconds), `frames`, `press` / `release` / `hold` (+ `for`) on an input action, `key` (a key name such as `SPACE`), `mouse` (`[dx, dy]`, a relative move), `click` (`left`, `right` or `middle`, + `at: [x, y]`), `expect` (`"Player:position:x"` = node path below the scene root, then the property path, with `eq ne gt ge lt le`), `print`, `screenshot`, and `overview` as the last step. A step that is not one of these, or is malformed, fails the session (exit 1) before it starts.

```json
{ "scene": "res://scenes/main.tscn", "steps": [
  { "expect": "Player:score", "eq": 0 },
  { "key": "SPACE" }, { "frames": 2 },
  { "hold": "right", "for": 0.3 },
  { "expect": "Player:position:x", "gt": 10 },
  { "mouse": [300, 0] }, { "click": "left", "at": [960, 540] },
  { "screenshot": "after-move", "to": "level-1" }
] }
```

**Mouse steps are in window pixels, as a real mouse.** Godot divides them by the window's stretch before the game sees them: with a 640 wide viewport in a 1920 window, `[150, 0]` arrives as `relative.x` 50. To turn a view by N game pixels, send N times that factor; compare the result with `gt` and `lt`, not `eq`.

Check state, never timing. `screenshot` steps need `--window` (`play.sh <game> <script.json> --window`); without it they are skipped, and say so. The PNGs go to `test-results/<subject>/`: a step's `to`, else the session's `--to <subject>`, else `playtest`. A session is a test of the game as the player gets it: if it proves a spec, make it a GUT e2e test with the spec's code instead of keeping only the script.

#### Looking at the game (required after a visual change)

After any change a player can see (a scene, a sprite, a model, a light, a shader, the UI), before you say it is done:

1. **Take the pictures**: `bash S/shot.sh <game> [scene] --overview --to <subject> --wait 1` (no scene: the main one; or the project's own wrapper, such as `just shot`). It prints `SHOT <file>` for the player's view, then for the overview: the whole scene from above at an angle (2D: zoomed out to fit), without the HUD. For a state that needs input (an open menu, the end of a level), use a session with `screenshot` steps and `--window`.
2. **Open each PNG with your file tool.** A picture you did not open proves nothing.
3. **List what looks wrong** against what was asked: the starting view (does the player face what matters?), sky or background, lighting (black faces), scale, empty areas, text cut off or oversized, overlaps.
4. **Fix it, take the pictures again, look again**, until the list is empty.
5. **In the hand-over, name the pictures you opened** and what you saw.

**Sort your pictures: the user looks at them too**, one folder of `test-results/` per subject (some apps show them that way, newest first). Give each picture a subject with `--to` (or `to` on a step) that says what it is about (`level-1`, `main-menu`, `jump-fix`: letters, digits, `-` and `_`), and a clear file name (`03-on-the-bridge`, not `a` or `test2`). Use the same subject and name when you take the same picture again: it replaces the old one. Without a subject a shot goes to `shots/`, where the gate's `look` step puts its own, and a session's pictures to `playtest/`. Your own scripts write there too, never at the root of `test-results/`.

It draws in a virtual display (`xvfb-run`) when the machine has one, so nothing opens on the user's desktop; else in a window. **You may say the look was not checked only when the tool exits 3** (no display): never because "the game window cannot be seen". A `NOTE` about the renderer means lights and effects can differ from the real game. The game's files are not changed; the pictures are in `test-results/`, which Godot and git leave alone.

A picture proves the look, never the behavior: checks and tests prove that. The user still judges the feel and the performance.

#### Traps

- **Godot exits 0 on script errors**, and GUT exits 0 when it finds nothing to run (`Nothing was run`). The gate reads the output; a bare command does not tell you.
- **A fresh clone has no `.godot/`**: without `--import` first, GUT's own classes are unknown.
- **Input in headless mode**: the operating system sends no key or mouse event without a window, but a test can send its own: `Input.parse_input_event(event)`, `Input.action_press("right")` (then `action_release`) or GUT's `InputSender` reach `_input`, `_unhandled_input` and `Input.is_action_pressed` like a real press. Assert on state (a position, a score), never on timing; await frames with `await wait_frames(n)`.
- **No picture in headless mode**: a screenshot there proves nothing. For a look: `shot.sh` (above).
- **A script error pauses a windowed game** at the debugger prompt: close it by hand; the gate's headless runs always end.

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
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

Adapted from plantaeart/afe-sanctuary-skills, file skills/domain/afe-godot-testing/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
