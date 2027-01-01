---
name: worldbuilding-and-lore
description: Use when building a world bible and deciding how lore reaches the player — the iceberg principle (author the whole world, surface ~10%), environmental & item-description storytelling, an 'alien but coherent' identity that survives procedural generation, deep history as faction-proxy pantheons, and ludonarrative harmony (mechanics that are the story). Also use to diagnose lore that info-dumps, feels generic-fantasy, or has gaps that read as contradictions rather than mystery. Triggers on 'worldbuilding', 'world bible', 'lore', 'iceberg', 'environmental storytelling', 'item descriptions', 'show don't tell', 'alien but coherent', 'ludonarrative', 'lore dump', 'deep history', 'mythology'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/rondorkerin/gamestack/tree/0419358df31455e63820bdd89f3c5b446665f604/plugins/gamestack/skills/worldbuilding-and-lore
  source_license: MIT
  source_author: Arcos Labs
---

# Worldbuilding and lore

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.


> Storytelling and creative writing skill, imported from [rondorkerin/gamestack](https://github.com/rondorkerin/gamestack/tree/0419358df31455e63820bdd89f3c5b446665f604/plugins/gamestack/skills/worldbuilding-and-lore) (MIT, by Arcos Labs) and normalised for SkilLab.

## When to use

- Use when building a world bible and deciding how lore reaches the player — the iceberg principle (author the whole world, surface ~10%), environmental & item-description storytelling, an "alien but coherent" identity that survive.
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

### Worldbuilding & Lore Delivery

How to author a deep, internally consistent world and deliver it through space and objects instead of exposition — and how to do that under procedural / AI generation without the world contradicting itself or collapsing into generic fantasy. The spine: **build the whole iceberg as frozen, typed, queryable canon, then generate only the leaves that read from it.**

#### When to use this

- Authoring the world bible (cosmology, timeline, factions, geography, economy, magic laws)
- Deciding *how* lore reaches the player (item text, environment, aftermath vs. cutscene/dialogue)
- Defining the world's identity/register so generation doesn't drift toward Tolkien defaults
- Designing mythology and "deep history" that the player can actually feel
- Making each mechanic carry the theme (ludonarrative harmony) and answer a lore question
- Diagnosing info-dumps, "wiki voice", generic-fantasy regression, or unbounded ambiguity

#### Scope

This skill owns **the world bible and lore *delivery*.** Adjacent concerns live in siblings:
- The *space* lore is delivered through → `open-world-design`
- *How* to generate content + the sameness problem → `procedural-generation`, `procgen-review`
- Keeping generated lore text coherent in voice → `ai-authored-content-coherence`
- Quests that carry lore → `narrative-and-quest-design`
- Visual register / readability of the alien look → `art-direction-and-readability`
- Mechanics whose lore you're justifying (loot, economy, death) → `rpg-systems`, `permadeath-and-lethality`
- "Interesting decisions" / ludonarrative theory → `game-design-fundamentals`, `systemic-emergent-design`

#### How the pieces fit

- **`GUIDE.md`** — the *why*: five sub-domains (iceberg, environmental/item delivery, alien-but-coherent identity, deep history, ludonarrative harmony), each with exemplars, citations, a "test for" criterion, a named failure mode, and the procedural/AI-authoring implication.
- **`CHECKLIST.md`** — the *what to do*: Do/Don't + Test-for, grouped by sub-domain.

**Source & epistemic status.** Distilled from a deep-research synthesis (Hemingway's iceberg; Jenkins's four modes; Sanderson's & Jemisin's craft laws; Hocking's ludonarrative dissonance; FromSoftware/Morrowind/Elden Ring/RDR2 exemplars). The literary craft sources (1932–2018) predate LLM authors and assume a human who *holds* the iceberg in mind — so the **AI-authoring mitigations (frozen typed canon, generate-leaves-not-roots, validators-before-generators) are engineering hypotheses to test, not received best practice.** Source caveats are carried inline in `GUIDE.md §6`.

#### The one idea to anchor on

> **Omission is only safe over a backbone that exists.** Hemingway: a writer who omits things he *knows* makes the reader feel them; one who omits what he *doesn't* know "only makes hollow places." For an LLM that fails by exactly that route, the fix is to make the submerged 90% an explicit, typed, frozen canon graph — then generate surface artifacts that only *read from* it. Never invent a backbone fact at the moment you write an item description.

Start with `GUIDE.md`, then apply `CHECKLIST.md`.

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

Adapted from rondorkerin/gamestack, file plugins/gamestack/skills/worldbuilding-and-lore/SKILL.md, at commit 0419358df314. Licence: MIT. Copyright Arcos Labs. See LICENSE.txt or the repo's licenses/ folder.
