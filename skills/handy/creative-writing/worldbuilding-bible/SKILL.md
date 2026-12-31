---
name: worldbuilding-bible
description: 'Covers game world creation: rules, history, geography, factions, culture, tone and the world bible. Use when a game or story needs a setting, lore, factions or regions designed.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/fcsouza/agent-skills/tree/776c147ce31553a5b973821885b804d335d2227f/skills/worldbuilding
  source_license: MIT
  source_author: Fabricio Cavalcante
---

# Worldbuilding Bible

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**LENGTH:** keep the Draft under 260 words and never repeat a sentence or a phrase, so the `Next options:` lines always fit in the reply.
**DO THE TASK:** write the actual story, outline, scene, poem, world sheet or revision the user asked for, not advice about how to write it and not a plan.


> Storytelling and creative writing skill, imported from [fcsouza/agent-skills](https://github.com/fcsouza/agent-skills/tree/776c147ce31553a5b973821885b804d335d2227f/skills/worldbuilding) (MIT, by Fabricio Cavalcante) and normalised for SkilLab.

## When to use

- Use when a game or story needs a setting, lore, factions or regions designed.
- Not for: requests outside storytelling and creative writing. Say so and suggest a better-suited skill.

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

### Worldbuilding

The output is `the upstream file world-lore.md`, the file `quest-narrative-coherence` checks quests, characters and locations against. Read it first if it exists. `the upstream file world-bible.md` is the working document you fill while you design; step 8 distils it into `the upstream file world-lore.md`.

#### Principles

1. Keep every fact consistent. Contradictions break believability. One timeline in one file is the source of truth.
2. Put lore where the player already looks: environments, item text, NPC lines, architecture. Players spend most of their time moving through the world, not watching cutscenes. Traces left behind (a ransacked camp, a half-finished letter) tell a story without stopping play.
3. Give every faction wants: a public goal, a hidden goal, resources, enemies, and a role in play.
4. Let geography cause culture: climate, terrain and resources decide trade, conflict and building.
5. Set the rules before the exceptions. Magic and technology need costs and limits, or power creep follows.
6. Make history cause the present. Each past event must explain a current border, conflict or alliance.
7. Pick a tone and hold it. Change tone on purpose, not by accident.
8. Make the world believable to the player rather than accurate to reality. Offer a world simpler than real life, with more power for the player than real life. Include one strange thing and explain it.

#### Procedure

1. **Foundation.** Fill the overview in `the upstream file world-bible.md`: name, genre, tone, themes, era. Write a one-sentence pitch of what makes this world differ from others in its genre.
2. **Core rules.** List what exists, hard rules that never break, soft rules with the conditions that break them, and the power ceiling.
3. **History, backward.** Start from the present state. For each feature (border, ruin, technology), write the event that caused it. Cut any event that explains nothing.
4. **Geography.** Map regions, climate, resources and routes. Fill `the upstream file location-template.md` for each place the player visits. Give each region a distinct look, a distinct play difference, and at least one landmark.
5. **Factions.** Fill `the upstream file faction-bible.md` per faction. Write at least three, with ally, enemy and neutral ties that force the player to choose.
6. **Culture.** For each major group write customs, belief, language and norms. Derive them from its geography, history and goals.
7. **Tone guide.** List what fits and what does not, plus reference media. Contributors use it to avoid drift.
8. **Write `the upstream file world-lore.md`.** If the file is missing, copy the `world-lore` template from `quest-narrative-coherence`. If it exists, keep what is there and fill the empty sections. Either way keep exactly its seven sections. Fill each from the world bible:
   - World Overview: the bible's World Overview and Tone Guide.
   - Factions: the bible's Factions and each filled faction file.
   - Locations: the bible's Geography and each filled location file.
   - Characters / Notable NPCs: the NPCs you have named so far, from faction and location files. Leave it empty if none.
   - History / Timeline: the bible's History, one table row per event.
   - Active Conflicts: the open wars, disputes and mysteries from History and Factions.
   - Rules and Constraints: the bible's Core Rules, Technology / Magic System and the Tone Guide's "is not" list.

   New quests, characters and locations then go through `quest-narrative-coherence`.

#### Pitfalls

- Stock genre races with no twist and no reason to exist in this world. Give each a role only this world creates.
- Lore the player never meets. If it affects neither play nor the environment, cut it.
- Two NPCs give different dates for the same event. Look up the timeline before writing any date.
- NPCs who exist only to deliver exposition. Give them a task, a want, or a place in a faction.
- Factions with a look but no goals or internal politics.
- Regions that feel the same. Change terrain, climate, resources and what the player can do there.
- Tone shifts with no purpose, such as grim drama broken by slapstick.

#### Files

- `the upstream file world-bible.md`: read when starting a world or adding a rule, era, culture or economy section.
- `the upstream file faction-bible.md`: read when designing or revising a faction.
- `the upstream file location-template.md`: read when designing a region or a single location.
- `the upstream file sources.md`: read when you need the support for a claim above, or before adding one.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Draft: <the main deliverable, following the workflow above>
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

Adapted from fcsouza/agent-skills, file skills/worldbuilding/SKILL.md, at commit 776c147ce315. Licence: MIT. Copyright Fabricio Cavalcante. See LICENSE.txt or the repo's licenses/ folder.
