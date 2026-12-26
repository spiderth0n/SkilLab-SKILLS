---
name: afe-godot-verify
description: Use when about to declare any change to a Godot game done, and after every fix loop. Runs the deterministic gate (import, scripts, art, lint, unit, scene, e2e, look - no LLM, no MCP) with one script, reports PASS or FAIL per step with the first failure, and takes the pictures of the game you must open before a hand-over.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-godot-verify
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Godot Verify

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/domain/afe-godot-verify) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when about to declare any change to a Godot game done, and after every fix loop.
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

### Verify

```sh
bash <this skill>/the upstream file verify.sh [game-folder] [--no-e2e] [--only step,step] [--grep CODE]
```

`game-folder` is the folder with `project.godot` (default: the current folder). If the project wraps this script in its own command (justfile, Makefile, package script), use that.

| Step      | What runs                                                                                    | Fails when                                              |
| --------- | -------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| `import`  | `godot --headless --import`: imports every asset, rebuilds `.godot/` (the build)             | Godot prints a script or engine error                   |
| `scripts` | `check_scripts.gd` loads and reloads every script outside `addons/`                          | a script has a parse or type error                      |
| `art`     | `--check` (skill `afe-godot-art`) on every sprite, tileset and 3D model spec in `the upstream file source`, then every `.glb` imports with a mesh | a spec changed without its output (`art.sh --outdated` makes it again), an output is missing, or a model has no mesh |
| `lint`    | `gdlint` and `gdformat --check` (gdtoolkit, through `uvx`) on every script outside `addons/` | a rule is broken, or a file is not formatted            |
| `unit`    | GUT on `test/unit`                                                                           | a test fails, or the folder runs nothing                |
| `scene`   | GUT on `test/scene`                                                                          | same                                                    |
| `e2e`     | GUT on `test/e2e`, then a smoke run of the main scene (thirty frames, headless)              | a test fails, or the game prints an error at start      |
| `look`    | `shot.sh --overview` (skill `afe-godot-testing`): the player's view and the overview of the main scene; prints their paths (`test-results/shots/`). SKIP, with the reason, without a display | the game raises a script error while drawing, or no picture is written |

#### Running it

- The gate stops at the first failure and prints its first lines and the path of the full log. Fix the cause, never the test (unless the test is wrong), run it again.
- **`look` passing means the pictures exist, not that they look right.** Open each one with your file tool, list what looks wrong against what was asked, fix it and run again (the checklist is in `afe-godot-testing`, "Looking at the game"). The hand-over names the pictures you opened.
- `--no-e2e` (no `e2e`, no `look`) is the loop between edits; the full gate is required before a hand-over.
- One test by its code is the TDD loop: `verify.sh . --only unit --grep T-GOD-UNIT-004` (use `--only unit,scene` when unsure which kind).
- A test folder that does not exist yet is "no tests yet". One that exists and runs nothing fails the gate: never create an empty `test/` folder.
- `--only import,art,lint` runs the given steps only; `--only look` takes the pictures alone. `GODOT=/path/to/godot` picks another binary.

#### What it does not cover

- Whether the pictures look right: you open them and judge. Other scenes and states than the start of the main scene: `shot.sh` and sessions with `screenshot` steps, each with its subject (`--to level-1`, `afe-godot-testing`). Say the look was not checked only when `look` was a SKIP.
- How the game feels and performs: the user plays it.
- Third-party code: `addons/` is neither swept nor linted.
- Exports and builds: those need export templates and are a release step (`afe-godot-version`).

#### Traps

- Godot exits 0 on script errors, and GUT exits 0 when it finds nothing to run: never trust a bare `godot` run; the gate reads the output.
- A step that hangs is killed after ten minutes and fails.
- gdformat and gdlint are fetched by `uvx` on the first run (about two seconds, then cached): a lint step that fails with a network error is not a code problem.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/domain/afe-godot-verify/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
