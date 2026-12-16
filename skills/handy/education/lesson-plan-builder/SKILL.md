---
name: lesson-plan-builder
description: Builds a lesson plan with learning objectives, prior knowledge, timed activities, differentiation, assessment and homework for a given age group and duration. Use when a teacher or trainer wants a lesson or workshop planned.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, education
  tier: handy
  category: education
  origin: original
---

# Lesson Plan Builder

> Education and tutoring skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when a teacher or trainer wants a lesson or workshop planned.
- Not for: requests outside education and tutoring. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Confirm subject, level, duration, class size and available materials.
2. Write measurable objectives (students will be able to...).
3. Plan timed activities: hook, teach, practise, check, close.
4. Add differentiation for support and stretch, and an exit ticket.
5. Offer worksheets or slides as next steps.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: A 45-minute Grade 7 lesson on ratios using recipes, ending with a 3-question exit ticket.
Lesson: Objective: students can simplify ratios and scale a recipe. 0-5 hook: scale a lemonade recipe. 5-20 teach. 20-35 pair practice. 35-40 check. 40-45 exit ticket.
Support: ratio bars. Stretch: three-part ratios.
Next options:
1. Make the worksheet
2. Build the quiz with quiz-builder
3. Plan the follow-up lesson
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
