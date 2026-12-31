---
name: gd-feature-audit
description: Audits features that already exist - purpose, core-loop fit, overlap matrix, scalability - and gives Keep, Deepen, Merge, Rework or Cut with ticketable actions. Use when the user asks whether an existing feature is worth keeping, says there are too many systems or wants to simplify, or before a refactor or milestone planning.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, minh190902-gd-skills, minh190902-gd-skills
  tier: coding
  category: minh190902-gd-skills
  origin: imported
  source_url: https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-feature-audit
  source_license: MIT
  source_author: mignh
---

# Gd Feature Audit

> Discovered in minh190902/gd-skills skill, imported from [minh190902/gd-skills](https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-feature-audit) (MIT, by mignh) and normalised for SkilLab.

## When to use

- Use when the user asks whether an existing feature is worth keeping, says there are too many systems or wants to simplify, or before a refactor or milestone planning.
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

### GD Feature Audit

*"If removing it changes nothing, it's noise."* Goal: decide **Keep / Deepen / Merge / Rework / Cut** for each feature, based on evidence in the code and design docs, not on gut feeling.

#### When not to use
- A *new* idea or change that is not built yet → `gd-design-review`.
- A single screen that confuses players → `gd-ux-audit`.

#### Process

##### 1. Define the scope and gather evidence
- Auditing one feature, or a cluster (e.g. every system that touches a character's "mood")?
- Read `PROJECT.md` and the Purpose table of `SYSTEMS.md`. Run `system_map.py --impact <system>` (part of gd-design-review) for each system in scope to see which variables it writes/reads; the whole map only when auditing the whole game.
- For each feature, find: logic files, the upstream file Resources, signals, where it appears in the UI, dialogue hooks, whether it is saved, whether it has tests. Record full paths.
- Read the description in the GDD/PRD to learn the *intent*, then compare it with the *reality* in the code.

##### 2. 7-step analysis for each feature

| Step | Question |
|---|---|
| **Purpose** | What player problem does it solve? Which pillar does it serve? |
| **Core fit** | Which phase of the core loop does it attach to? Does it change the player's decisions? |
| **Mental model** | What does the player *think* it does? Does that match reality? Can they even see it? |
| **Feedback** | How does using it feel? Where does feedback appear? Any friction? |
| **Failure modes** | What happens when it breaks, is abused, ignored, or misunderstood? |
| **Scalability** | Is it still useful in the late game, or only meaningful early on? |
| **System hooks** | Which systems depend on it? What breaks if it is removed? |

##### 3. Red flags
- Isolated systems, not connected to any other system.
- **Overlapping functions**: several mechanics limiting the same thing.
- **Conflicting motivations**: the story encourages one behavior while the mechanics reward the opposite (ludonarrative dissonance).
- Players use it a lot at first, then abandon it.
- Big impact, but players don't notice it.
- Tooltips are carrying the weight of a weak design.

##### 4. Lifecycle
Introduction (is it taught meaningfully?) → Growth (does it deepen, have variations?) → Integration (does it connect to other systems?) → End of role (is it useless in the late game?). *Good features scale, transform, or retire gracefully.*

##### 5. Overlap matrix (when auditing 2 or more systems)
Rows are systems, columns are **affected variables or behaviors** (from `system_map.py`). Mark cells where 2 or more systems act on the same thing. For each overlapping column:
- Can the player tell which cause is responsible? If not, consider **Merge** (combine into one system with multiple input sources) or **Rework** (separate the roles clearly).
- Count the number of status indicators a single screen must display, then assess cognitive load within the platform constraints.

##### 6. Verdicts and actions
Each feature gets a **Keep / Deepen / Merge / Rework / Cut** verdict, with a 1–2 sentence reason and evidence (file:line). Every verdict other than Keep must come with **an action that can be written as a ticket**: what to do, in which file, how success is measured, save-compatibility risk. Prioritize using an impact × effort matrix.

#### Output
Save to `<game_root>/the upstream file audits<YYYY-MM-DD>-<scope>.md` following the upstream file feature-audit.md When presenting, put the verdict table first and the details after. **Never delete code on your own**: the audit only recommends. Once the user approves, record it in DECISIONS.md, then use `gd-feature-spec` for the rework.

#### Per-feature checklist
- [ ] Serves a clear player goal
- [ ] Integrated with the core loop
- [ ] Scales, grows, and rewards mastery
- [ ] The player *feels* it, not just *sees* it
- [ ] Removing it breaks something (if not, it's noise)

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

Adapted from minh190902/gd-skills, file skills/gd-feature-audit/SKILL.md, at commit 8bd7579eebf4. Licence: MIT. Copyright mignh. See LICENSE.txt or the repo's licenses/ folder.
