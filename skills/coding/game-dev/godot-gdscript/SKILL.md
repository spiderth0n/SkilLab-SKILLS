---
name: godot-gdscript
description: 'Writes idiomatic Godot 4 GDScript: scenes and nodes, signals, typed variables, physics process, input maps and resource files. Use when the user builds a game or tool in the Godot engine.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, game-dev
  tier: coding
  category: game-dev
  origin: original
---

# Godot GDScript

> Game development skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user builds a game in the Godot engine with GDScript.
- Not for: requests outside game development. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Confirm the Godot version (3.x or 4.x) and node setup.
2. Use typed GDScript, signals over polling, and @export for tunables.
3. Put movement in _physics_process and input in actions from the Input Map.
4. Explain the scene tree changes needed.
5. Suggest how to test it in the editor.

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
Summary: A typed CharacterBody2D script with walk and jump.
Code: extends CharacterBody2D
@export var speed := 220.0
@export var jump_velocity := -380.0
func _physics_process(delta: float) -> void:
    velocity.y += get_gravity().y * delta
    velocity.x = Input.get_axis("left", "right") * speed
    move_and_slide()
Verification: run the scene and check jump height in the debugger.
Next options:
1. Add coyote time and jump buffering
2. Add an animation state machine
3. Write a GUT test
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
