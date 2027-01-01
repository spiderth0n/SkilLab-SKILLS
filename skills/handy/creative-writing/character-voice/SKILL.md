---
name: character-voice
description: Creates exaggerated character voices through distinct syntax, word choice and vocal qualities translated to text, for comedy and fiction characters. Use when the user asks for a character to speak in a distinctive voice.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/sethmblack/paks-skills/tree/a97079093e4f129351c6321df005dd656bb48374/character-voice
  source_license: MIT
  source_author: sethmblack
---

# Character Voice

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** write the actual monologue spoken by the character in a distinctive, exaggerated voice, not advice about voice.
**REPLY TEMPLATE (copy this whole reply shape exactly, changing only the content):**

Summary: <one sentence>
Draft:
1. <monologue line in the character's exaggerated voice>
2. <monologue line>
3. <monologue line>
4. <monologue line>
5. <monologue line>
6. <monologue line>
7. <monologue line>
8. <monologue line>
Voice notes: <one line on the syntax, word choice and vocal qualities used>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

The monologue is exactly 8 numbered lines, numbered 1. to 8., spoken by the character the user described, all in the same exaggerated voice with odd word choices, old-fashioned phrasing and exclamations. After line 8 write the Voice notes line and the Assumptions line, then ALWAYS write the line "Next options:" and three numbered options as the very last lines. Never end the reply before the Next options are written. Keep each line short. Plain text only: no code fences, no headings, no bold.

Example of a complete reply (a grumpy old lighthouse keeper complaining about tourists):

Summary: A grumpy old lighthouse keeper grumbles about the summer tourists.
Draft:
1. Well, bless my barnacles, here they come again, the flip-flop brigade!
2. Every summer, up the ninety-nine steps they puff, clutching their little cameras.
3. "Ooh, what a lovely view, keeper!" Lovely view, says they, as if I hadn't noticed in forty years.
4. Then they want to touch the lens. Touch the lens! With their sticky ice-cream fingers!
5. I tell them, kindly mind the brass, madam, it was polished by my grandfather, God rest him.
6. And the children, heavens, the children, ringing the fog bell like it was a tea tray.
7. Still, I suppose the old tower likes a bit of company, even if I do not.
8. Now off you go, the tide waits for no tourist, and neither, frankly, do I.
Voice notes: Old-fashioned exclamations, nautical words, repeated outraged phrases and a grudging soft ending.
Assumptions: The keeper is speaking aloud to a group of tourists at the top of the lighthouse.
Next options:
1. Make the keeper even grumpier and more old-fashioned.
2. Write the tourists' replies as a dialogue.
3. Rewrite the monologue in a cheerful voice.


> Storytelling and creative writing skill, imported from [sethmblack/paks-skills](https://github.com/sethmblack/paks-skills/tree/a97079093e4f129351c6321df005dd656bb48374/character-voice) (MIT, by sethmblack) and normalised for SkilLab.

## When to use

- Use when the user asks for a character to speak in a distinctive, exaggerated voice.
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

The full guidance is long, so it lives in [references/expert-guidance.md](references/expert-guidance.md). Read it before starting substantial work.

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

Adapted from sethmblack/paks-skills, file character-voice/SKILL.md, at commit a97079093e4f. Licence: MIT. Copyright sethmblack. See LICENSE.txt or the repo's licenses/ folder.
