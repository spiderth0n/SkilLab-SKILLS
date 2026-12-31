---
name: gd-unstuck
description: Untangles a user who is confused, overwhelmed or stuck on game design or direction - sorts the brain dump into facts, decisions, settled items and worries, finds the one blocking decision, recommends, gives one small next step. Use when the user says they are confused, lost or overwhelmed or that it is all a mess (any language), asks many tangled questions at once, or contradicts earlier decisions. Not for one clear idea (gd-design-review) or a calm 'what next' (gd-pipeline).
license: MIT
metadata:
  version: 1.0.0
  tags: handy, minh190902-gd-skills, minh190902-gd-skills
  tier: handy
  category: minh190902-gd-skills
  origin: imported
  source_url: https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-unstuck
  source_license: MIT
  source_author: mignh
---

# Gd Unstuck

> Discovered in minh190902/gd-skills skill, imported from [minh190902/gd-skills](https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-unstuck) (MIT, by mignh) and normalised for SkilLab.

## When to use

- Use when the user says they are confused, lost or overwhelmed or that it is all a mess (any language), asks many tangled questions at once, or contradicts earlier decisions.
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

### GD Unstuck — untangling

When confused, the user does not need more information; they need to **hold fewer things in their head**. The end goal is one settled decision or one small next step, with everything else written down.

#### When not to use
- One clear idea to evaluate → `gd-design-review`.
- "What do I do next" without confusion → `gd-pipeline` Workflow A.

#### Process

1. **Don't lecture right away.** Treat the user's message as their brain dump. If the message is too short to understand, ask just one question: "What's bothering you most right now?"
2. **Reflect back:** split the message into a numbered list, one short line per item, using the user's own words. Ask again if any item was misunderstood.
3. **Classify** each item:

   | Type | Handling |
   |---|---|
   | ❓ **Fact to look up** | Look it up right away (code, `system_map.py`, docs) and answer with evidence |
   | ⚖ **Decision to make** | Group them, then find the decision blocking the others (step 4) |
   | ✅ **Already decided** | Find it in the DECISIONS.md index, open that one entry, quote and restate it, no need to rethink |
   | 🅿 **Worry about the future** | Put it in the parking lot in STATE.md |
   | 🚫 **Not a problem** | Briefly explain why |

4. **Find the blocking decision**: the one the other decisions depend on. Draw a short dependency chain if it helps (`A → B → C`). It usually sits at the earliest broken layer of the Game Map (Player → Structure → Cognition → Dynamics → Perception), or in the pillars in PROJECT.md.
5. **For that decision:** give 2–3 options, a short trade-off table (pillar served · systems affected · cost), and **one recommendation with reasons**. If there is genuinely not enough data to choose, propose the cheapest way to get it: a prototype of a few hours, a simulation run, or reading the code. When the choice is visual or there are several decisions waiting, present them as **decision cards** (gd-core the upstream file decision-cards.md) rather than a chat list.
6. **Smallest next step**: about 1–2 hours, with an observable result.
7. **Record:** the settled decision in DECISIONS.md, worries in the parking lot, the next step in the "Next" section of STATE.md (via `gd-status`). Tell the user explicitly that everything has been written down, so they no longer need to remember it.

#### When confused about how systems relate
Draw a simple ASCII diagram: the core loop from PROJECT.md, each system placed in its phase, and arrows for the state variables they share (from `system_map.py` or SYSTEMS.md). One correct picture replaces ten paragraphs of explanation.

#### How to talk
- Short, clear, step by step. Don't list 10 options.
- Use concrete examples from the user's own game (character names, levels, screens), not generic theory.
- End with: the settled decision (if any), the next step, and where things were recorded.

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

Adapted from minh190902/gd-skills, file skills/gd-unstuck/SKILL.md, at commit 8bd7579eebf4. Licence: MIT. Copyright mignh. See LICENSE.txt or the repo's licenses/ folder.
