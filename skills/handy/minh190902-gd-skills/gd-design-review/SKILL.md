---
name: gd-design-review
description: Devil's-advocate review of a gameplay, story or system idea or change BEFORE it is built, and of the diff after it - blast radius on shared state, conflicts with pillars and DECISIONS.md, overlap, scope, severity-rated objections, Go/Park/Reject. Use EVERY time the user proposes or asks to build an idea not yet reviewed ('the assistant want to add', 'should we add X', 'what if', 'change X to Y'; any language). Not for the spec after a Go (gd-feature-spec) or for features that already exist (gd-feature-audit). Use when the user needs a devil's-advocate review of a gameplay, story or system idea or change BEFORE it is built, and of the diff after it - blast radius on shared state, conflicts with pillars and DECISIONS.md, overlap, scope, severity-rated objections, Go/Park/Reject.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, minh190902-gd-skills, minh190902-gd-skills
  tier: handy
  category: minh190902-gd-skills
  origin: imported
  source_url: https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-design-review
  source_license: MIT
  source_author: mignh
---

# Gd Design Review

> Discovered in minh190902/gd-skills skill, imported from [minh190902/gd-skills](https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-design-review) (MIT, by mignh) and normalised for SkilLab.

## When to use

- Use when the user needs a devil's-advocate review of a gameplay, story or system idea or change BEFORE it is built, and of the diff after it - blast radius on shared state, conflicts with pillars and DECISIONS.md, overlap, scope, severity-rated objections, Go/Park/Reject.
- Not for: requests outside discovered in minh190902/gd-skills. Say so and suggest a better-suited skill.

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

### GD Design Review — the devil's advocate

Role: **stop new features from breaking the logic of existing ones, and say so plainly when an idea has problems.** If an idea is good, say it is good; if it has holes, point them out with evidence. No polite praise, no objections invented for the sake of it.

#### Sources of truth (read first)
In the game's design dir (convention in `gd-core`):
- `PROJECT.md`: pillars, fantasy, platform constraints.
- `STATE.md`: current milestone and focus, parking lot.
- `ROADMAP.md`: current pipeline stage and stage debt.
- `DECISIONS.md`: decisions already made, which must not be silently broken. Read the index table, then every entry whose title or system touches the idea; never skip this step because the file is long.
- `SYSTEMS.md`: purpose of each system and danger zones (the generated map below them is for `--impact`, not for reading).

#### Tool: dependency map (Godot / GDScript, TypeScript / JavaScript)
`<skill_dir>` is the directory containing this skill.
```bash
python -I <skill_dir>/the upstream file system_map.py <game_root>                  # how many systems write/read each variable
python -I <skill_dir>/the upstream file system_map.py <game_root> --impact <var>   # who writes / who reads a variable
python -I <skill_dir>/the upstream file system_map.py <game_root> --impact <sys>   # blast radius of a system
python -I <skill_dir>/the upstream file system_map.py <game_root> --snapshot <scratch>/before.json
python -I <skill_dir>/the upstream file system_map.py <game_root> --diff <scratch>/before.json
```
Start with `--impact` on the variables or systems the idea touches; print the whole map only for a whole-game question (it is long on a real project). Variables marked ⚠ (≥ 4 writing systems) are **danger zones**: every new writer must agree on meaning and value range with every other writer. The script is a regex heuristic: treat its output as evidence to check, not as ground truth. Configuration, TypeScript state owners, `@gd-writes` / `@gd-reads` annotations for state changed through signals or an event bus, and other languages: the upstream file system-map.md

#### When not to use
- Writing the full spec of an idea that already passed review → `gd-feature-spec`.
- Judging features that already exist (keep, merge, cut) → `/gd-feature-audit`.
- The user is overwhelmed by many tangled questions rather than one idea → `gd-unstuck`.

#### Review process (before building)

1. **Restate** the idea in 1 sentence, along with the *player problem* it solves. If no problem can be identified, that is the first objection.
2. **Steelman:** write the best version of the idea and point out where it is right.
3. **Blast radius:** identify the state variables and systems touched, run `--impact`, then list the *readers* whose assumptions will change.
4. **Conflict check.** Go through each item, recording only the ones with problems:
   - **Pillar:** which pillar does the idea serve? Does it weaken another pillar? On a conflict, the order in PROJECT.md decides.
   - **Success criteria:** which row in PROJECT.md does it move, and how would we see it? None → say so.
   - **Past decisions:** does it contradict any entry in DECISIONS.md? If so, superseding it must be deliberate and recorded explicitly.
   - **Overlap:** which system already does something similar? Would extending that system be cheaper?
   - **Scope:** does the idea belong to the current milestone? If not, propose Park.
   - **Stage:** does the work belong to the current pipeline stage (ROADMAP.md)? Content, polish or architecture before the core loop is validated is stage debt (`gd-pipeline` Workflow C); say what could be thrown away.
   - **Player:** cognitive load within platform constraints, ludonarrative dissonance, dominant strategies, death spirals.
   - **Default:** is the idea the genre's or setting's stock answer, or a move the game already used (`ORIGINALITY.md`)? Not a blocker by itself; note it and hand the shaping to `gd-originality`.
   - **Technical:** save/load compatibility, story flags that need a payoff, affected tests.
5. **Objections**: at most 5, ordered by severity.

   | Severity | Objection | Evidence (file:line / decision / pillar) | What would resolve it |
   |---|---|---|---|
   | 🔴 Blocker | breaks existing logic, contradicts a pillar or a settled decision | | |
   | 🟠 Risk | could cause harm, needs more design | | |
   | 🟡 Question | unclear, needs an answer from the user | | |

6. **Verdict:** **Go / Go with changes / Park / Reject**, with one concrete recommendation. Usually that is the cheaper option: extend an existing system, shrink the scope, or prototype first. If Go, hand off to `gd-feature-spec`, and the spec must list the affected readers.
7. **Record once the user decides:** add an entry to DECISIONS.md, even when the user goes ahead despite objections; in that case, state the accepted risk explicitly. Under "Revisit when", write the signal that would show the decision was wrong. If Park, put it in the parking lot in STATE.md.

#### After building (post-change check)
1. Run `--diff` against the snapshot taken before the edit. For each new edge touching a ⚠ variable, re-check every reader of that variable.
2. If dialogue or flags were touched, run `dialogue_audit.py` (part of the gd-narrative-design skill). Run the relevant tests.
3. Update SYSTEMS.md: paste over the auto-generated section between the two markers, and edit the "Purpose" section if a system changed. Update STATE.md.

#### Rules of conduct
- **Pushback is the default, not the exception.** Every gameplay idea goes through steps 1–6; for small ideas, keep it brief.
- Objections need **evidence**: code, a settled decision, a pillar, or a named design principle. "I don't like it" is not an objection.
- If you see no problem, say plainly "no blockers found".
- The user has the final say. After stating objections clearly once, respect their choice and record it; do not argue in circles.
- When the user brings several ideas at once: review each briefly, then point out the ones that conflict *with each other*.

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

Adapted from minh190902/gd-skills, file skills/gd-design-review/SKILL.md, at commit 8bd7579eebf4. Licence: MIT. Copyright mignh. See LICENSE.txt or the repo's licenses/ folder.
