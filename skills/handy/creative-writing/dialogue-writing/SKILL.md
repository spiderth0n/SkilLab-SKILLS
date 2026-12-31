---
name: dialogue-writing
description: Writes and audits fiction dialogue that keeps distinct character voices, respects what each character knows, uses subtext and gives every exchange a conversational function. Use for a conversation, interrogation, negotiation or spoken conflict in a story.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/20Youssef10/NovelForge/tree/ddfb46055ce5d1577220a5904511400ed862869e/skills/dialogue
  source_license: MIT
  source_author: ShinZero
---

# Dialogue Writing

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**SCENE LENGTH:** the Draft is exactly 10 numbered dialogue lines, numbered 1. to 10., alternating speakers. After line 10, stop the dialogue and write the Assumptions line and the Next options. Never write a line 11 and never repeat a line.

Example Draft:
1. Detective: You were the last person to see her.
2. Suspect: Lots of people saw her that night.
3. Detective: But only your car was parked outside.
4. Suspect: I lent my car to a friend.
5. Detective: Which friend?
6. Suspect: Someone you wouldn't know.
7. Detective: Try me.
8. Suspect: I'd rather talk about the weather.
9. Detective: The weather didn't leave footprints by the door.
10. Suspect: Then maybe you should ask the rain.


> Storytelling and creative writing skill, imported from [20Youssef10/NovelForge](https://github.com/20Youssef10/NovelForge/tree/ddfb46055ce5d1577220a5904511400ed862869e/skills/dialogue) (MIT, by ShinZero) and normalised for SkilLab.

## When to use

- Use when the user asks to write or review dialogue for a conversation, interrogation, negotiation or spoken conflict in a story.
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

### Dialogue v2.1

Every important character has a distinct voice profile. If two characters could be swapped without the reader noticing, the dialogue has failed regardless of how clever the lines are.

#### Voice

Each voice profile should specify vocabulary, sentence rhythm, formality, humour, emotional leakage, social register, favourite constructions, silence patterns, and how the voice changes with audience. Draw these from `style/CHARACTER_VOICE.md` rather than inventing per scene.

Distinguish characters by more than tic. Vary sentence length, directness, formality, and what each chooses not to say. A character who is defined only by a verbal habit is a caricature.

#### Knowledge limits

A character may only assert what they know, suspect, have been told, or have inferred. This is the most common dialogue failure: characters conveniently know things they have not learned. Route statements through the knowledge ledger.

Distinguish knowing from believing, and from hoping. Unreliable speakers should be marked as such in the profile.

#### Function

Every exchange should have a conversational function: goal, resistance, revelation, negotiation, concealment, relationship movement, or escalation. A line that serves none of these is dialogue that exists to convey exposition to the reader.

Conversations should also change something — the balance of power, what is known, what is felt, or what is agreed.

#### Subtext

Use subtext where it earns its place. Characters rarely state their actual concern directly, especially under pressure. Where a character is compelled to be direct, make the directness itself notable.

Exposition inside dialogue should be resisted, deflected, or traded for something — never simply delivered because the reader needs it.

#### Craft

Vary line length and let silence carry weight. Do not write every line as a clean question-and-answer exchange; interruptions, evasion, repetition, and non-answers are often more truthful. Avoid characters acknowledging each other's dialogue with a "yes" or "I see" that no person would use.

Attribution should clarify who speaks without thrumming. Too many tags flatten rhythm; too few leave the reader lost in multi-person scenes.

#### Audit

Flag: converging voices, knowledge violations, exposition as dialogue, unearned directness, characters agreeing too readily, and forced lines that exist to move plot. Coordinate with `narrative-voice` for POV consistency and `character-simulation` for whether the character would say this at all.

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

Adapted from 20Youssef10/NovelForge, file skills/dialogue/SKILL.md, at commit ddfb46055ce5. Licence: MIT. Copyright ShinZero. See LICENSE.txt or the repo's licenses/ folder.
