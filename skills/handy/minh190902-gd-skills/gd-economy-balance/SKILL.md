---
name: gd-economy-balance
description: Economy and balance - sources and sinks, currency flow, cost and tier curves, stat scaling, dominant strategies - with economy_sim.py (Monte Carlo per stage, x1.2 curve check). Use when changing gameplay numbers in data, designing a currency, cost or reward, or asking whether something is too easy, too hard or too strong. Not for when each system unlocks (gd-pacing-progression).
license: MIT
metadata:
  version: 1.0.0
  tags: handy, minh190902-gd-skills, minh190902-gd-skills
  tier: handy
  category: minh190902-gd-skills
  origin: imported
  source_url: https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-economy-balance
  source_license: MIT
  source_author: mignh
---

# Gd Economy Balance

> Discovered in minh190902/gd-skills skill, imported from [minh190902/gd-skills](https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-economy-balance) (MIT, by mignh) and normalised for SkilLab.

## When to use

- Use when changing gameplay numbers in data, designing a currency, cost or reward, or asking whether something is too easy, too hard or too strong.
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

### GD Economy & Balance

Balance is *"making every choice worth considering"*: a dynamic equilibrium that depends on perception and changes over time. The goal is not to make everything equal. Read `PROJECT.md` for the design intent, e.g. a "harsh" or "generous" economy, because that is the yardstick for judging the numbers.

#### When not to use
- When content and systems appear over time (unlock order, difficulty *shape* across chapters) → `gd-pacing-progression`.
- Whether players notice or understand the numbers → `gd-ux-audit` or `/gd-playtest`.
- Whether the game is fun at all → `gd-prototype`; balance cannot fix a flat loop.

#### Tools
`<skill_dir>` is the directory containing this skill.
```bash
python -I <skill_dir>/the upstream file economy_sim.py sim <model.json> --runs 2000   # Monte Carlo: sources → pool → sinks, per stage
python -I <skill_dir>/the upstream file economy_sim.py curve 150 200 250 300 350       # compare growth between tiers against the ×1.2 rule
python -I <skill_dir>/the upstream file economy_sim.py curve 10 20 45 --band 1.5 3     # another band (e.g. rare purchases)
python -I <skill_dir>/the upstream file economy_sim.py growth --base 10 --rate 1.15 --levels 50   # exponential cost curve: doubling, explosion
```
Every command takes `--json` (for scripts) and `--strict` (exit 1 when a flag is raised); bad input exits 2.
Model format: see the script's docstring and the upstream file sample_model.json That example is for illustration only; **always use numbers taken from the real code**. Save the project's model under `<game_root>/the upstream file balance` so it can be rerun later.

#### Workflow

##### 1. Define the balance question
Write it as one sentence, e.g. "In the mid-game, does the player have to drop one expense every stage?" or "Is a rare unit always better than 2 common units?". Pick the **balance type**: mathematical, perceived, strategic, or experiential.

##### 2. Take real numbers from code, don't guess
Find every source, sink and formula in the upstream file Resources and code. Record them as a **Source · Pool · Sink · Scarcity type** table, each number with its file:line. `system_map.py --impact <currency>` (part of gd-design-review) lists every system that changes a given currency.

##### 3. Model it
- **Economy:** write a JSON model and run `sim`. Read 3 metrics:
  - `deficit%`: the rate of being unable to pay mandatory costs.
  - `optional%`: the rate of being able to afford optional sinks.
  - The amount of currency carried into the next stage (p50).

  Starting point for a "harsh but fair" economy: deficit 5–20% on hard stages, optional 30–70%, and carry-over that does not grow steadily across every stage. This is a starting point for playtesting, not the truth.
- **Curves:** run `curve` for each tier sequence (rewards, prices, HP, power). The rule of thumb is roughly ×1.2 growth per tier. Jumps larger than ×1.3 should only be intentional (new chapter, boss encounter).
- **Power and choice:** write formulas and a tier table with columns cost · power · efficiency (power/cost). See the upstream file balance-math.md for diminishing returns, soft caps, sources/sinks, feedback loops.
- **Genre levers:** the usual knobs and failure signs for tower defense, RPG stats, roguelike loot, card games, survival/crafting and idle/prestige loops are in the upstream file genre-levers.md
- **Bots on the real rules** (once the game has playable code): a JSON model drifts from the code; a bot harness does not. Run scripted strategies (an optimizer, a newcomer who makes common mistakes, a random player) through the real game logic on many fixed seeds, write one result table per run to a file, and compare before/after tables for every change. Bots find dominant strategies, death spirals and pacing numbers; they cannot tell you whether it is fun (`/gd-playtest`).

##### 4. Check for dominant strategies
- **Compare two competing options:** for each option, note power, limits and playstyle. Is any option practically mandatory? Is any option useless?
- List **positive feedback** loops (rich get richer) and **negative feedback** loops (catch-up mechanics). Flag any loop that could spiral out of control or be exploited.
- Prefer soft counters over hard blocks.

##### 5. Propose changes
Build a table: Parameter · Old value · New value · File · Reason · Sim result before/after. **Change only one parameter group at a time** so the impact is measurable. Rerun the sim to prove the change hits the goal. Write to `<game_root>/the upstream file balance<YYYY-MM-DD>-<topic>.md`. Major changes go through `gd-design-review` and are recorded in DECISIONS.md.

##### 6. Validate
Spreadsheet numbers are only hypotheses. Playtesting is needed to confirm them (`/gd-playtest`, Balance goal category). If a formula changes, add or update tests.

#### Checklist
- [ ] Every core option is worth choosing in *some context*
- [ ] No option is mandatory
- [ ] Can be countered with skill or planning
- [ ] Rewards are proportional to effort
- [ ] Still fair when the player fails (there is a way out of a losing spiral)
- [ ] Every source has a matching sink; carry-over does not inflate
- [ ] Numbers come from code with file:line, and the sim was rerun after changes
- [ ] Monetization does not break pillars: no pay-to-win, odds are disclosed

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

Adapted from minh190902/gd-skills, file skills/gd-economy-balance/SKILL.md, at commit 8bd7579eebf4. Licence: MIT. Copyright mignh. See LICENSE.txt or the repo's licenses/ folder.
