---
name: gd-feature-spec
description: Writes the buildable spec of a feature that passed gd-design-review - Intention, Functionality, Parameters, state table, edge cases, affected readers, validation plan - into docs/specs. Use when the review verdict is Go, when the user asks for a spec or design doc of a feature, or when coding a reviewed feature that has no spec yet. Not for an idea nobody has challenged yet (gd-design-review first).
license: MIT
metadata:
  version: 1.0.0
  tags: coding, minh190902-gd-skills, minh190902-gd-skills
  tier: coding
  category: minh190902-gd-skills
  origin: imported
  source_url: https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-feature-spec
  source_license: MIT
  source_author: mignh
---

# Gd Feature Spec

> Discovered in minh190902/gd-skills skill, imported from [minh190902/gd-skills](https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-feature-spec) (MIT, by mignh) and normalised for SkilLab.

## When to use

- Use when the review verdict is Go, when the user asks for a spec or design doc of a feature, or when coding a reviewed feature that has no spec yet.
- Not for: requests outside discovered in minh190902/gd-skills. Say so and suggest a better-suited skill.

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

### GD Feature Spec

Goal: a spec that **devs can implement without asking back, designers can challenge, and QA can test edge cases from**. Don't write a novel: about 1 page is enough for a prototype; write it out in full once the system has stabilized.

#### When not to use
- The idea has not been challenged yet → `gd-design-review` first (a spec makes a weak idea look finished).
- The open question is "is this fun at all" → `gd-prototype` with a one-page minimal spec, then the full spec after a keep.

#### Process

##### 0. Gather context (required)
- Read `PROJECT.md`, the Purpose and Danger zones of `SYSTEMS.md` (convention in `gd-core`), and the `DECISIONS.md` entries the index points to for this feature.
- Has the idea been through `gd-design-review`? If not, run the review first.
- Grep the related code and data: is there already a system doing something similar? **If an existing system already covers about 70% of the need, propose extending it instead of adding a new one.**
- Read the related GDD/PRD (location listed in PROJECT.md).

##### 1. Intention (why it exists)
- **Player problem** the feature solves (which need/gap in the Game Map)? Why *now*?
- **Pillar** it serves (at least 1; if none, stop and flag it as scope creep).
- **Desired experience** in 1 sentence, and the **behavior** you want to encourage.
- **Fantasy check:** does the feature strengthen or weaken the player fantasy in PROJECT.md?

##### 2. Functionality (how it works)
- **Interaction loop** in the form `Action → Feedback → Gain/Spend/Unlock`, connected to the meta loop.
- **Feature block** for each action: *Goal · Conditions · Player input · System response · Edge cases*.
- **State table:** `Input → Required state → Result`. With 3 or more states, use an FSM and note entry/exit and a cue for each transition. Avoid overlapping booleans.
- **Action logic** in order: check conditions → apply result → update state → emit event/signal → chain to the next step or a cooldown.
- **Feedback** at 3 levels (small / standard / big), with intensity proportional to the consequence, and where it is shown on screen.
- **Failure conditions**, and how failure teaches the player something instead of punishing them for no reason.
- **Rule transparency:** what the player can see, and what is deliberately hidden.

##### 3. Parameters (numbers)
Parameter table with: starting value, unit, valid range, and **where it lives in code/data** (Resource, config). Do not hard-code numbers in logic. For parameters that scale by tier, use the ×1.2/tier rule as a starting point (see `gd-economy-balance`).

##### 4. Dependencies & risks
- A **System · Change type · Risk level** table: new signals/events, save/load, dialogue, UI.
- Run `system_map.py --impact` (part of gd-design-review) for each state variable touched, and **write the list of affected readers into the spec**.
- **Save/Load:** any state that needs to persist must be serialized, with a migration for old saves.
- **Narrative hooks:** flags or bridge functions so dialogue can react to the feature.
- **Intent vs actual impact:** how could players optimize away the design intent?
- **Changing an existing rule:** put the new rule behind a switch and keep a parity baseline (a frozen earlier build or recorded runs on fixed seeds) so old and new can be compared; see `gd-prototype` Workflow D.

##### 5. Validation
- **KPIs / signals:** measurable, relevant, time-bound. If there is no telemetry yet, use playtest observation and unit tests for the logic.
- **Hypothesis · How to test · Threshold · Fallback.**
- **Iteration plan:** v0.1 (rough prototype, proves the feel) → v0.3 → v0.6 → v1.0.
- **Test cases to write**, at least one test per edge case.

##### 6. Write the file and hand off
- Save to `<game_root>/the upstream file specs<feature-kebab>.md` following the upstream file feature-spec.md Changelog at the top of the file, tagged `WIP`/`Final`, with an "Open questions" section.
- Finish with an **implementation task list** following the project's coding standards (listed in PROJECT.md), then ask the user whether to start.

#### Quality checklist
- [ ] Solves a defined problem, tied to a pillar
- [ ] Intention, Functionality and Parameters kept separate
- [ ] Every input has an output and feedback; edge cases handled (spam, insufficient resources, object deleted mid-action, save/load mid-action)
- [ ] Does not duplicate an existing system, or explains why
- [ ] Readers of shared state are listed and checked
- [ ] Parameters live in the upstream file config and have valid ranges
- [ ] Impact on UX (cognitive load on the platform), economy and balance assessed
- [ ] Has a validation plan and an iteration plan
- [ ] Devs can implement without asking; QA can write tests

**Tip:** use the spec itself as the prompt for generating code. If the generated code needs a lot of fixing, the spec is missing something.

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

Adapted from minh190902/gd-skills, file skills/gd-feature-spec/SKILL.md, at commit 8bd7579eebf4. Licence: MIT. Copyright mignh. See LICENSE.txt or the repo's licenses/ folder.
