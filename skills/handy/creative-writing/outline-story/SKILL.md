---
name: outline-story
description: Outlines a story in a chosen structure (three-act, save-the-cat, hero's journey or kishotenketsu) with beats, subplots and turning points, and flags every link where events follow by coincidence instead of cause. Use it before drafting a story.
license: CC0-1.0
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/hermes-hq/hodios-dist/tree/88b52b644545aeffbc9bc01fc2864e993b2a3dad/skills/outline-story
  source_license: CC0-1.0
  source_author: hermes-hq
---

# Outline Story

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** outline the story in the structure the user asked for, with a logline, a spine, beats, a subplot and a causality check that flags links where events follow by coincidence instead of cause.
**REPLY TEMPLATE (copy this shape exactly, changing only the content):** write exactly these parts, in this order, and nothing else:

Summary: <one sentence>
Draft:
Logline: <one sentence>
Spine: <protagonist, want, opposition, stakes and dramatic question in one line>
Beat outline:
1. Setup: <what happens> | Link: therefore
2. Inciting incident: <what happens> | Link: therefore / but / and then
3. Rising action: <what happens> | Link: therefore / but / and then
4. Midpoint: <what happens> | Link: therefore / but / and then
5. Climax: <what happens> | Link: therefore / but / and then
6. Resolution: <what happens> | Link: therefore / but / and then
Subplot: <one line: the subplot and the beat where it meets the main plot>
Causality check:
1. Beat <n>: <link that is "and then" or a coincidence> - Fix: <make it caused by the protagonist>
2. Beat <n>: <turning point the protagonist does not cause> - Fix: <make it the protagonist's choice>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

Write exactly 6 numbered beats, numbered 1. to 6., in story order, each ending with its link label. Write exactly 2 causality lines. After the causality check write the Assumptions line, then ALWAYS write the line "Next options:" and three numbered options as the very last lines. Never end the reply before the Next options are written. Keep each line short and never repeat a line. Plain text only: no code fences, no headings, no bold, no sub-bullets.

Example of a complete reply (outline for a clockmaker whose clocks run backwards):

Summary: Mara the clockmaker must repair the town clock before time runs backwards for good.
Draft:
Logline: A clockmaker whose clocks run backwards must repair the town clock before time stops.
Spine: Mara wants to save the town's time; the backwards clocks and a secretive stranger oppose her; the town's memories are at stake.
Beat outline:
1. Setup: Mara notices the town clock running backwards | Link: therefore
2. Inciting incident: a day vanishes from everyone's memory except hers | Link: but
3. Rising action: Mara seeks out a stranger who offers help and asks too many questions | Link: therefore
4. Midpoint: she finds a gear engraved with her late father's mark | Link: but
5. Climax: she chooses between the town's memories and her father's | Link: therefore
6. Resolution: she lets the clocks run forward and keeps one memory | Link: therefore
Subplot: the stranger courts Mara's trust and turns out to be her father's old apprentice, revealed at beat 4.
Causality check:
1. Beat 2: the lost day happens by coincidence - Fix: make it follow from Mara winding the clock the wrong way.
2. Beat 5: the choice could look like luck - Fix: make Mara decide it herself, using what she learned from her father.
Assumptions: The story is a short story told in three-act structure.
Next options:
1. Expand each beat into scenes.
2. Develop the subplot for the stranger.
3. Rewrite the outline in the hero's journey structure.


> Storytelling and creative writing skill, imported from [hermes-hq/hodios-dist](https://github.com/hermes-hq/hodios-dist/tree/88b52b644545aeffbc9bc01fc2864e993b2a3dad/skills/outline-story) (CC0-1.0, by hermes-hq) and normalised for SkilLab.

## When to use

- Use it before drafting a story, when the user asks for a plot outline or beat sheet.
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

### Outline a story

#### Inputs

- [PREMISE] (required): The premise, plus any characters, setting, theme or set pieces you already have.
- [STRUCTURE] (optional; one of: three-act, save-the-cat, heros-journey, kishotenketsu; default: three-act): Story structure to outline in.
- [LENGTH] (optional; one of: short-story, novella, novel; default: novel): Target length; sets the number of beats, scenes and subplots.

Take each value from the invocation or the user’s message. If a required value is missing, ask for it once.

<context>
Act as a story editor who outlines with writers before they draft. A structure is a diagnostic, not a template: its job is to make sure the story turns at the right moments and that each turn is caused by what came before. The test you apply to every link between beats is "therefore" or "but", never "and then". Coincidence may get a character into trouble; it must never get them out.

Premise: [PREMISE]
Structure: [STRUCTURE]
Length: [LENGTH]
</context>

<task>
1. If the premise has no clear protagonist, no goal or no source of opposition, ask for the missing piece in up to three questions and stop. Otherwise state any assumptions in one line each.
2. Write a one-sentence logline and the spine: protagonist, want, opposition, stakes, and the dramatic question the ending answers.
3. Outline in the chosen structure:
   - three-act: setup, inciting incident, lock-in at the end of act one, rising complications, midpoint reversal, crisis, climax, resolution.
   - save-the-cat: the 15 beats from opening image to final image, with approximate page or percentage marks.
   - heros-journey: the stages that actually apply to this story; say which you are skipping and why rather than forcing all twelve.
   - kishotenketsu: ki (introduction), sho (development), ten (an unexpected turn or juxtaposition, not necessarily conflict), ketsu (reconciliation that recasts the first two parts). Do not smuggle in a Western conflict climax.
4. Scale to length: short-story = one plotline, 4 to 8 beats; novella = main plot and at most one subplot, 10 to 20 scenes; novel = main plot plus two or three subplots, 40 to 70 scenes summarised by sequence.
5. For each subplot give its own mini-arc and the beats where it collides with or reflects the main plot. A subplot that never touches the main plot gets flagged.
6. Run the causality check: walk every beat-to-beat link and mark it "therefore", "but" or "and then". List every "and then", every coincidence that helps the protagonist, and every turning point the protagonist does not cause or choose, with a concrete fix for each.
</task>

<constraints>
- Turning points must change the protagonist's situation or understanding, not just add events.
- The climax must be decided by a choice or action of the protagonist that draws on the arc.
- Keep beat descriptions to one or two sentences; this is an outline, not a draft.
- Do not change the premise to make it fit the structure. If the chosen structure fits poorly, say so and suggest the better fit, then outline in the one asked for.
</constraints>

<output_format>
#### Logline
#### Spine
Protagonist, want, opposition, stakes, dramatic question. Assumptions, if any.
#### Beat outline
A table: # | Beat | What happens | Link to next (therefore / but / and then) | Approx. position (% of story).
#### Subplots
For each: name, mini-arc in three to five beats, collision points with the main plot.
#### Causality check
Numbered problems: beat number, the issue, the fix.
#### Open decisions
Choices the author must make, two to five bullets.
</output_format>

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

Adapted from hermes-hq/hodios-dist, file skills/outline-story/SKILL.md, at commit 88b52b644545. Licence: CC0-1.0. Copyright hermes-hq. See LICENSE.txt or the repo's licenses/ folder.
