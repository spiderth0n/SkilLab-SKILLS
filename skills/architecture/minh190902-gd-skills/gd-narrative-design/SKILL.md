---
name: gd-narrative-design
description: Narrative systems for branching games - choice and consequence tables, flag payoffs, character arcs, chapter and quest structure, agency checks - plus dialogue_audit.py for Godot Dialogue Manager files and story flags (unused flags, broken jumps, unreachable branches). Use when adding choices, planning story or arcs, designing quests or events, asking whether choices matter, or before and after editing .dialogue files. Not for the wording of lines or names (gd-originality).
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, minh190902-gd-skills, minh190902-gd-skills
  tier: architecture
  category: minh190902-gd-skills
  origin: imported
  source_url: https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-narrative-design
  source_license: MIT
  source_author: mignh
---

# Gd Narrative Design

> Discovered in minh190902/gd-skills skill, imported from [minh190902/gd-skills](https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-narrative-design) (MIT, by mignh) and normalised for SkilLab.

## When to use

- Use when adding choices, planning story or arcs, designing quests or events, asking whether choices matter, or before and after editing.
- Not for: requests outside discovered in minh190902/gd-skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### GD Narrative Design

Narrative design is *how* the story is delivered through systems: flags, consequences, gameplay, UI. Scriptwriting is *what* is told. This skill owns the former and quality-checks the latter. Read `PROJECT.md` for the pillars related to the story and the player fantasy.

#### When not to use
- Whether a new story system should exist (reputation, relationships) → `gd-design-review`, then `gd-feature-spec`.
- When chapters or story beats appear across the game → `gd-pacing-progression`.
- Numbers changed by choices (gold, morale) being too big or small → `gd-economy-balance`.

#### Tool: static audit (Dialogue Manager files, and story flags in any code)
`<skill_dir>` is the directory containing this skill.
```bash
python -I <skill_dir>/the upstream file dialogue_audit.py <game_root>                 # everything
python -I <skill_dir>/the upstream file dialogue_audit.py <game_root> --stage stage_3 # choice table for files whose name contains "stage_3"
python -I <skill_dir>/the upstream file dialogue_audit.py <game_root> --json          # for further processing
```
Run the script before reading dialogue files: it finds the lines worth opening. When working on one chapter, pass `--stage` so the choice table covers only its files; read the whole story only for a whole-game audit. The report includes:
- Flags that are set but never read: consequences that are never paid off, possibly a *choice illusion*.
- Flags that are read but never set: unreachable branches, or a typo in the name.
- Jumps to titles that do not exist.
- Titles with no path leading to them.
- Choices with no consequence at all.
- The choice and consequence table.

The flag set/check function names come from `gd.config.json` (`flag_set_fns`, `flag_read_fns`). Flags built with format strings must be checked by hand.

**Flags kept in code or data** (any engine: TypeScript, JSON, GDScript, ink or Yarn variables): set `flag_sources` (globs) plus `flag_set_patterns` and `flag_read_patterns` (regexes, one capture group = the flag name) in `gd.config.json`; the script docstring has an example. The flag checks then run with or without `.dialogue` files. Exit code 1 means broken jumps; `--strict` also fails on flag problems, for use in a pre-commit hook.

**Run the audit before and after every dialogue edit.** Do not report "done" while there are broken jumps or newly introduced flags that are read but never set.

#### Workflow A — Write or extend a chapter / stage

1. **Context:** read the previous chapter's content, the entry points the code calls into, and the audit results to know which earlier flags are *waiting for a payoff*.
2. **Beat sheet:** Setup → Tension → Twist → Resolution, tied to the phases of the core loop. Note the target emotion at the start, middle and end, plus **one low-emotion beat** as breathing room. Name the genre's default twist for this beat and check the twist kinds already used (`gd-originality`, `moves_log.py check`); prefer a twist the player sees in the game state to one they are told.
3. **Key choices.** Design them as a table *before writing dialogue*:

   | Moment | Option | Mechanical outcome (immediate) | Story outcome (immediate) | Later payoff (chapter, title) |
   |---|---|---|---|---|

   - Each option must differ in the *journey*, not just the wording. Each option needs at least one mechanical consequence, or a scheduled later payoff.
   - **Every new flag must have at least one planned read** (noted in the Payoff column). If not, drop the flag or turn it into an immediate consequence.
   - Conditional options (based on the player's history) reward what they have done. Use them generously, because they give past decisions weight.
   - Show the numeric change on the option label only when you want the player to choose by the numbers. For purely moral choices, consider hiding the numbers.
   - Avoid an "obviously right" option. A good dilemma is one where every choice costs something the player values.
   - **Pick the cheapest structure that carries the choice:** linear with flavor lines (cheapest), branch-and-merge (branches rejoin after a scene), flag-driven variation (one path, lines change with state), full separate routes (most expensive: reserve them for the few moments the player will remember).
   - Apply a choice's state change on the choice itself, not in a node the player can reach again; otherwise revisiting the node pays the cost or grants the reward twice.
4. **Pay off debts:** for each relevant old flag, write at least one reaction: a conditional line, a conditional option, a gameplay change, or an epilogue variant.
5. **Write dialogue** following the project's existing conventions, keeping each character's voice consistent with their arc.
6. **Audit and fix:** run the script, fix broken jumps and orphan flags, and paste the choice and consequence table into the chapter's design doc.
7. **System integration:** does a consequence need a hook outside dialogue? If a new system is needed, use `gd-design-review` then `gd-feature-spec`.

#### Workflow B — Audit "do the player's choices matter?"

1. Run the full audit. Group flags that are set but never read by chapter and by character/arc.
2. Classify each flag:
   - **(a) needs payoff:** a major choice the player will remember.
   - **(b) log/stats only:** document it clearly; it can be used for the epilogue.
   - **(c) junk:** delete.
3. For group (a), propose a concrete payoff: which chapter, which title, what form. Prefer cheap payoffs such as a conditional line, a conditional option, or an epilogue variant.
4. Check Thomas Grip's 4 layers for each chapter (table in the upstream file narrative-checklists.md).
5. Output: `<game_root>/the upstream file narrative<YYYY-MM-DD>-consequence-audit.md`, with a flag → type → proposed payoff → ticket table.

#### Workflow C — Character arc / quest

Use the Character Arc table and quest checklist in the upstream file narrative-checklists.md If a character can die or be absent, always write **alternate branches** for every important beat of that character.

#### Workflow D — Canon lint (once the world has many names and facts)

A story written over months drifts: renamed characters, retired lines that come back, facts that contradict an earlier chapter. Keep a cheap automatic check:
1. A **name registry** (one file): every character, place and faction with its canonical spelling and aliases.
2. A **retired list**: names and lines that were cut or renamed and must not reappear.
3. A small script or grep in pre-commit that fails on retired names and unknown capitalized names in the story files, with a **baseline file** of accepted old warnings so only new problems fail.
4. Facts that matter to choices (who knows what, who is alive) live in the design docs with the flag that tracks them, so `dialogue_audit.py` and the registry agree.

#### Required checks before delivery
- [ ] Audit is clean: no broken jumps, no new flags that are read but never set
- [ ] Every new flag has a documented payoff
- [ ] No ludonarrative dissonance: mechanics reward what the story values, or the mismatch is intentional
- [ ] The player's goal matches the character's goal; if the player knows something the character doesn't, that gap is intentional
- [ ] There are low-emotion beats; not every moment is a climax
- [ ] Every piece of lore has in-world context and is skippable
- [ ] Cases where a character is absent or dead are handled
- [ ] Text is localization-ready (no string concatenation in code)

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from minh190902/gd-skills, file skills/gd-narrative-design/SKILL.md, at commit 8bd7579eebf4. Licence: MIT. Copyright mignh. See LICENSE.txt or the repo's licenses/ folder.
