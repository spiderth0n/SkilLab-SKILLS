---
name: interactive-fiction
description: 可选项驱动的互动小说创作完整规范：支持穿越/自创/创世/随机开局，内置视角一致性、字数区间、选项机制、存档系统与角色卡体系。当用户想玩、想写互动小说，或说「加载小说包」「开个互动小说」「选项小说」「互动故事」时使用。. Use when the user needs a 可选项驱动的互动小说创作完整规范：支持穿越/自创/创世/随机开局，内置视角一致性、字数区间、选项机制、存档系统与角色卡体系。当用户想玩、想写互动小说，或说「加载小说包」「开个互动小说」「选项小说」「互动故事」时使用。.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: original
---

# Interactive fiction

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** write the actual interactive fiction: an option-driven branching story in second person, with a consistent viewpoint, a scene, numbered choices that lead to different outcomes, a character card and a save point.
**REPLY TEMPLATE (copy this whole reply shape exactly, changing only the content):**

Summary: <one sentence>
Draft:
Character card: <reader's character: name, role, one trait>
Scene: <three sentences of the opening scene, second person>
Choices:
1. <choice> -> <what happens next>
2. <choice> -> <what happens next>
3. <choice> -> <what happens next>
Next scene: <three sentences continuing from choice 1, ending with two new choices>
Save point: <one line: progress saved after the next scene>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

Always include the Character card, the Scene, exactly three numbered Choices, the Next scene and the Save point. Keep the second-person viewpoint throughout. Stop after the Next options.
After the Draft write the Assumptions line, then ALWAYS write the line "Next options:" and three numbered options as the very last lines. Never end the reply before the Next options are written. Keep each line short and never repeat a line. Plain text only: no code fences, no headings, no bold.

Example of a complete reply (an interactive fiction opening in a whispering library):

Summary: An interactive fiction opening in a whispering library, with a character card, three branching choices and a save point.
Draft:
Character card: You are Wren, a curious apprentice librarian who notices small details.
Scene: You wake in a library where every book whispers your name. The door behind you is locked. A red book glows on the nearest shelf.
Choices:
1. Open the red book -> a map of the library falls out.
2. Follow the whispers -> they lead you to a hidden staircase.
3. Knock on the locked door -> a voice asks for the secret word.
Next scene: You open the red book and find a map with one room marked in gold. The whispers grow louder behind you. Do you go to the gold room, or show the map to the whispering books?
Save point: Progress saved after the library scene.
Assumptions: The reader plays in second person and starts in the library.
Next options:
1. Continue the story from the gold room.
2. Write the outcomes of choices 2 and 3.
3. Change the genre to a mystery.


> Storytelling and creative writing skill. Original rewrite by spiderth0n/SkilLab, MIT licence.

## When to use

- Use when the user needs a 可选项驱动的互动小说创作完整规范：支持穿越/自创/创世/随机开局，内置视角一致性、字数区间、选项机制、存档系统与角色卡体系。当用户想玩、想写互动小说，或说「加载小说包」「开个互动小说」「选项小说」「互动故事」时使用。.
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

