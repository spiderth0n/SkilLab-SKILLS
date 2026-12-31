---
name: story-writer
description: 'Develops original creative fiction from concept to completion: premise, characters, world, three-act plot outline, scenes, dialogue and revision. Use when the user asks to write a short story, a novel, a scene or creative fiction.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/eddiebelaval/squire/tree/0e30f788956693de8ae9164c67c51f44fc0ddcb8/skills/story-writer
  source_license: MIT
  source_author: id8Labs LLC
---

# Story Writer

> Storytelling and creative writing skill, imported from [eddiebelaval/squire](https://github.com/eddiebelaval/squire/tree/0e30f788956693de8ae9164c67c51f44fc0ddcb8/skills/story-writer) (MIT, by id8Labs LLC) and normalised for SkilLab.

## When to use

- Use when the user asks to write a short story, a novel, a scene or creative fiction.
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

### Story Writer

Bring imaginative worlds and characters to life through compelling narrative fiction. This skill helps you develop original stories from concept to completion, whether you're writing short stories, novels, screenplays, or any form of creative fiction.

From character development and world-building to plot structure and dialogue, this skill applies proven storytelling techniques to create narratives that captivate readers and keep them turning pages. It helps you navigate the creative process while maintaining consistency, pacing, and emotional impact.

Ideal for aspiring novelists, short story writers, creative hobbyists, and anyone who wants to transform their imaginative ideas into polished, publication-ready fiction.

#### Core Workflows

##### Workflow 1: Story Development
1. **Concept Exploration** - Develop core premise and "what if?" question
2. **Character Creation** - Build protagonist, antagonist, supporting cast with depth
3. **World-Building** - Establish setting, rules, culture, history
4. **Plot Outlining** - Structure three-act framework with key plot points
5. **Conflict Design** - Layer external and internal conflicts
6. **Theme Identification** - Clarify underlying message and meaning
7. **Tone & Voice** - Establish narrative style and perspective

##### Workflow 2: Character Arc Development
1. **Baseline Establishment** - Define character's starting point and beliefs
2. **Want vs. Need** - Identify surface goal vs. deeper psychological need
3. **Flaw Definition** - Create believable weakness that drives conflict
4. **Growth Milestones** - Plot key moments of change and realization
5. **Relationship Dynamics** - Map how character interactions create tension
6. **Backstory Integration** - Weave relevant history into present narrative
7. **Transformation Completion** - Show meaningful change by story's end

##### Workflow 3: Scene Writing
1. **Scene Purpose** - Define what must change by scene's end
2. **POV Selection** - Choose perspective that maximizes emotional impact
3. **Setting Details** - Ground reader with sensory descriptions
4. **Dialogue Crafting** - Write authentic, revealing character conversations
5. **Action & Pacing** - Balance description, dialogue, and movement
6. **Tension Building** - Introduce obstacles and complications
7. **Scene Ending** - Create hooks that propel reader forward

##### Workflow 4: Revision & Polish
1. **Structural Review** - Assess overall plot logic and pacing
2. **Character Consistency** - Verify motivations and arc coherence
3. **Dialogue Refinement** - Ensure each character has distinct voice
4. **Prose Enhancement** - Strengthen word choice, metaphors, imagery
5. **Pacing Adjustment** - Trim slow sections, expand rushed moments
6. **Theme Reinforcement** - Deepen symbolic elements and motifs
7. **Final Polish** - Clean up grammar, tighten sentences, enhance flow

#### Quick Reference

| Action | Command/Trigger |
|--------|-----------------|
| Generate story ideas | "Give me story concepts about [theme]" |
| Create characters | "Develop a character who [description]" |
| Outline plot | "Outline a story about [premise]" |
| Write opening | "Write opening scene for [story]" |
| Develop dialogue | "Write dialogue between [characters]" |
| Build world | "Create setting details for [world]" |
| Plot twist | "Suggest plot twists for [situation]" |
| Revise scene | "Improve this scene for [goal]" |

#### Best Practices

- **Show, don't tell** - Reveal character and emotion through action and dialogue
- **Start with conflict** - Open scenes in the middle of tension, not setup
- **Use specific details** - "Rusted Chevy pickup" beats "old truck"
- **Vary sentence structure** - Mix short punchy lines with longer flowing ones
- **Cut ruthlessly** - Every word must serve character, plot, or atmosphere
- **Read dialogue aloud** - If it sounds stiff, rewrite it
- **Plant and pay off** - Set up details early that matter later
- **Raise stakes continuously** - Make things progressively harder for protagonist
- **Avoid cliches** - Find fresh ways to express familiar ideas
- **Use active voice** - "She opened the door" not "The door was opened"
- **Trust the reader** - Don't over-explain emotions or motivations
- **Create meaningful obstacles** - Challenges should test character's core weakness
- **Balance description** - Enough to visualize, not so much it slows pace
- **Write consistent POV** - Don't head-hop within scenes
- **End chapters with hooks** - Give readers a reason to keep going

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

Adapted from eddiebelaval/squire, file skills/story-writer/SKILL.md, at commit 0e30f7889566. Licence: MIT. Copyright id8Labs LLC. See LICENSE.txt or the repo's licenses/ folder.
