---
name: gd-pacing-progression
description: Pacing and progression - tension maps, complexity curve (when each mechanic arrives), difficulty curve, emotion arc, tutorial and first 15 minutes, unlock schedule, session length. Use when planning a chapter or a batch of levels, deciding when to unlock a system, designing the tutorial, or when the mid-game drags, too much arrives at once or players quit early. Not for the numbers themselves (gd-economy-balance).
license: MIT
metadata:
  version: 1.0.0
  tags: handy, minh190902-gd-skills, minh190902-gd-skills
  tier: handy
  category: minh190902-gd-skills
  origin: imported
  source_url: https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-pacing-progression
  source_license: MIT
  source_author: mignh
---

# Gd Pacing Progression

> Discovered in minh190902/gd-skills skill, imported from [minh190902/gd-skills](https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-pacing-progression) (MIT, by mignh) and normalised for SkilLab.

## When to use

- Use when planning a chapter or a batch of levels, deciding when to unlock a system, designing the tutorial, or when the mid-game drags, too much arrives at once or players quit early.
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

### GD Pacing & Progression

The four regulators of the Dynamics layer: **Progression** (intentional change over time), **Complexity curve** (difficulty to learn plus difficulty to play), **Pacing** (rhythm of tension and release), and **Balance** (see `gd-economy-balance`). Complexity is not difficulty. Read `PROJECT.md` for session length and platform constraints.

#### When not to use
- Difficulty expressed in numbers (enemy stats, prices, resource curves) → `gd-economy-balance`.
- Layout or clarity of a tutorial screen → `gd-ux-audit`.
- Whether a new mechanic should exist at all → `gd-design-review`.

#### Workflow A — Pacing map of a chapter / stage sequence

1. **Inventory each stage** (from level config/data and narrative content): number of waves or challenges, new enemies, new characters, mechanics or systems *appearing for the first time*, major choices, estimated duration.
2. **Build a pacing table** using the upstream file pacing-map.md: each row is a stage or a 10–15 minute slice. Columns: new mechanic · tension (L/M/H) · complexity (L/M/H) · target emotion · breathing room/reward · surprise. Energy color code: 🔴 high · 🔵 calm · 🟡 reward.
3. **Check pacing patterns:**
   - Contrast exists: never sustained maximum tension.
   - Each new mechanic follows Learn → Try → Rest.
   - Setup before payoff: a threat or mystery is planted before it is resolved.
   - A lull before a big clash.
   - Rewards interleaved between pressure sections.
   - Each stage has at least one quiet moment.
   - **Sawtooth, not a ramp:** intensity rises overall but dips for rests; each peak sits above the previous peak and each rest a little above the previous rest. More than two high beats in a row is a warning; the biggest beat is preceded by a rest.
   Writing the beats as data (`{beat, type: teach|challenge|rest|climax, intensity 0..1}` per stage or slice) lets these rules be checked mechanically and keeps the map in sync with the content files.
4. **Diagnose problems:** flat pacing → boredom; constant tension → exhaustion; too dense → paralysis; weak mid-game → players quit.
5. **Propose** reordering, moving unlock timing, or adding breathing room, with concrete changes to the upstream file content

#### Workflow B — Complexity curve (system unlock schedule)

1. Split the game into **3 acts**. For each act, note which new mechanics or systems appear and how they interact with existing ones.
2. 7 rules for introducing mechanics:
   - One mechanic at a time.
   - Build on what the player has already mastered.
   - Introduce it while the player still has capacity to spare.
   - Spread evenly across acts.
   - Teach in context.
   - Schedule breathing room.
   - Trim overlap in the late game.
3. Teach each mechanic in four beats: **Introduce** (safe, isolated) → **Develop** (combined with known mechanics) → **Twist** (a variation that breaks the expectation) → **Test** (it matters). A new mechanic meets the player before, never during, a test that can kill or cost progress.
4. Mark rest points and peak points (where many systems overlap, bosses).
5. Optional: a **false peak**, i.e. add a new layer right when the player thinks they have seen everything.
6. **Reachability check** for unlocks, keys and tech trees: list each gate with what it *needs* and what it *grants*, then repeatedly unlock every gate whose needs are met. Anything never unlocked is a soft-lock or dead content; anything unlocked long before it is used is wasted pacing.
7. The output is a `System · Current unlock · Proposed unlock · How it's taught · Reason` table, then check whether the existing tutorial matches this schedule. Take the system list from SYSTEMS.md.

#### Workflow C — FTUE / first 15 minutes

Standard rhythm: **Hook** (visuals, theme or story) → **teach one core action** → a simple challenge using that action → **immediate reward** → reveal the core loop → hint at what the player could become.

Checklist:
- [ ] Does the player know what to do in the first 10 seconds?
- [ ] Does the main action appear right away?
- [ ] Is the full core loop visible within the first 5–10 minutes?
- [ ] Is there a reward before asking the player to commit?
- [ ] Can the player feel the tone and fantasy described in PROJECT.md?
- [ ] Does the tutorial teach through action, isolate each concept before mixing, allow skipping, and fit the tone?
- [ ] *"If the player forgets they are in a tutorial, you did it right."*

How to check: describe the first 15 minutes in 3-minute slices, rate each low/medium/high, and mark breathing room, surprises, mechanic transitions, and at least one quiet moment.

#### Progression
- Types: stats, spatial, story, mechanical, cosmetic, systemic. Structures: linear, branching, modular, cyclical, dynamic.
- **Good progression gives the player more choices.** Bad progression is the same playstyle with bigger numbers. Each level-up should open a new *choice*, not just add stats.
- Checklist: is growth clear? are there milestones to look forward to? does it change core play? is the pacing balanced? are there multiple layers? does it support the theme?
- Milestone map: plot milestones per stage, then look for stretches longer than 2 stages with no milestone.

#### Sessions
Each stage should fit one typical play session (noted in PROJECT.md) and have a natural stopping point, with a save at that point. Consider splitting any stage that exceeds about 1.5× the session length.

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

Adapted from minh190902/gd-skills, file skills/gd-pacing-progression/SKILL.md, at commit 8bd7579eebf4. Licence: MIT. Copyright mignh. See LICENSE.txt or the repo's licenses/ folder.
