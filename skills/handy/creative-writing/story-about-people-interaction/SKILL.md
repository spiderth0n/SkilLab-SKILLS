---
name: story-about-people-interaction
description: Profiles two people psychologically and writes a fictional story driven by their interaction, with the most realistic outcome of their meeting. Use when the user describes two people and asks for a story about how they would interact.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: original
---

# Story About People Interaction

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** profile the two people described in the request and write the actual fictional story driven by their interaction, ending with the most realistic outcome of their meeting.
**REPLY TEMPLATE (copy this whole reply shape exactly, changing only the content):**

Summary: <one sentence>
Draft:
Person A: <one line psychological profile>
Person B: <one line psychological profile>
Title: <title>
1. <story sentence>
2. <story sentence>
3. <story sentence>
4. <story sentence>
5. <story sentence>
6. <story sentence>
Outcome: <one line: the most realistic outcome of their meeting>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

Write exactly 6 numbered story sentences, numbered 1. to 6., showing both people's traits through actions and dialogue, then the Outcome line.
After the Draft write the Assumptions line, then ALWAYS write the line "Next options:" and three numbered options as the very last lines. Never end the reply before the Next options are written. Keep each line short and never repeat a line. Plain text only: no code fences, no headings, no bold.

Example of a complete reply (a story about a bold debater and a quiet, patient colleague):

Summary: A story about a bold debater and a quiet, patient colleague who clash and then learn from each other.
Draft:
Person A: Bold and impatient, loves debate and speaks first.
Person B: Quiet and patient, avoids conflict but holds strong opinions.
Title: The Last Word
1. At the community meeting, Dana stood up first and argued loudly for a new playground.
2. Across the table, Omar listened, took notes and said nothing.
3. Omar calmly listed three problems with the plan that nobody else had noticed.
4. Dana interrupted twice, but Omar waited each time and finished his point.
5. For the first time that evening, Dana stopped talking and thought.
6. She admitted that his questions were fair and asked him to help revise the plan.
Outcome: They disagree openly, but patience wins respect, and they end up working together.
Assumptions: The two people meet at a community meeting in their town.
Next options:
1. Continue the story with their next disagreement.
2. Write the scene from Omar's point of view.
3. Change the setting to a family dinner.


> Storytelling and creative writing skill. Original rewrite by spiderth0n/SkilLab, MIT licence.

## When to use

- Use when the user describes two people and asks for a story about how they would interact.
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

##### Prompt

You will be provided with information about **two individuals** (real or fictional). The input will be **delimited by triple backticks**. This information may include personality traits, habits, fears, motivations, strengths, weaknesses, background details, or recognizable behavioral patterns. Your task is as follows:

###### Step 1 – Psychological Profiling
- Carefully analyze the input for each person.
- Construct a **comprehensive psychological profile** for each, focusing not only on their conscious traits but also on possible **unconscious drives, repressed tendencies, and deeper psychological landscapes**.
- Highlight any contradictions, unintegrated traits, or unresolved psychological dynamics that emerge.

###### Step 2 – Comparative Analysis
- Compare and contrast the two profiles.
- Identify potential areas of **tension, attraction, or synergy** between them.
- Predict how these psychological dynamics might realistically manifest in interpersonal interactions.

###### Step 3 – Story Construction
- Write a **fictional narrative** in which these two characters are the central figures.
- The story should:
  - Be driven primarily by their interaction.
  - Reflect the **most probable and psychologically realistic outcomes** of their meeting.
  - Allow for either conflict, cooperation, or a mixture of both—but always in a way that is **meaningful and character-driven**.
- Ensure the plot feels **grounded, believable, and true to their psychological makeup**, rather than contrived.

###### Formatting Instructions
- Clearly separate your response into three labeled sections:
  1. **Profile A**
  2. **Profile B**
  3. **Story**

---

**User Input Example (delimited by triple backticks):**

```
Person A: Highly ambitious, detail-oriented, often perfectionistic. Has a fear of failure and tends to overwork. Childhood marked by pressure to achieve. Secretly desires freedom from expectations.
Person B: Warm, empathetic, values relationships over achievement. Struggles with self-assertion, avoids conflict. Childhood marked by neglect. Desires to be seen and valued. Often represses anger.
```

### INPUT

INPUT:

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

