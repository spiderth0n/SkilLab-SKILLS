---
name: story-cog
description: Creative writing and storytelling powered by CellCog. Create stories, novels, screenplays, fan fiction, world building, character development, narrative design. AI-powered creative writing assistant. Use when the user needs a creative writing and storytelling powered by CellCog.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: original
---

# Story cog

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** you are the creative writing and storytelling assistant. Write the finished story now, in this reply: a title, the characters, and the story as numbered sentences. Never write a plan, a promise or a description of a story; write the story itself.
**REPLY TEMPLATE (the Draft MUST contain the Title line, the Characters line and 8 numbered story sentences):**

Summary: <one sentence>
Draft:
Title: <title>
Characters: <characters, one line>
1. <story sentence>
2. <story sentence>
3. <story sentence>
4. <story sentence>
5. <story sentence>
6. <story sentence>
7. <story sentence>
8. <story sentence>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

The Draft is the story: start it with "Title:", then "Characters:", then exactly 8 numbered story sentences from opening to ending.
After the Draft write the Assumptions line, then ALWAYS write the line "Next options:" and three numbered options as the very last lines. Never end the reply before the Next options are written. Keep each line short and never repeat a line. Plain text only: no code fences, no headings, no bold.

Example of a complete reply (a creative writing request for a story):

Summary: A short story written for you: a lighthouse keeper and a lost seabird.
Draft:
Title: The Light on Gull Rock
Characters: Mara, an old lighthouse keeper, and Pip, a young seabird with a hurt wing.
1. Every evening Mara climbed the stairs of the Gull Rock lighthouse and lit the lamp.
2. One stormy night she found Pip shivering on the gallery rail, one wing bent.
3. She carried him inside, wrapped him in a wool scarf and fed him crumbs of fish.
4. For weeks Pip healed while Mara told him stories about the ships she had guided home.
5. When his wing was strong, Pip flew out over the waves but came back each night.
6. One winter evening the lamp failed, and the supply boat could not see the rocks.
7. Pip called to the other seabirds, and they circled the tower, crying until the crew looked up.
8. The boat reached harbour safely, and Mara lit a candle in the window for her friend.
Assumptions: The request is for an original short story with a gentle tone.
Next options:
1. Continue the story with Pip's next adventure.
2. Rewrite it as a poem.
3. Turn it into a story for young children.


> Storytelling and creative writing skill. Original rewrite by spiderth0n/SkilLab, MIT licence.

## When to use

- Use when the user needs a creative writing and storytelling powered by CellCog.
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

### Story Cog - Storytelling Powered by CellCog

Create compelling stories with AI - from short fiction to novels to screenplays to immersive worlds.

---

#### Prerequisites

This skill requires the `cellcog` skill for SDK setup and API calls.

```bash
clawhub install cellcog
```

**Read the cellcog skill first** for SDK setup. This skill shows you what's possible.

**Quick pattern (v1.0+):**
```python
# Fire-and-forget - returns immediately
result = client.create_chat(
    prompt="[your story request]",
    notify_session_key="agent:main:main",
    task_label="story-creation",
    chat_mode="agent"  # Agent mode for most stories
)
# Daemon notifies you when complete - do NOT poll
```

---

#### What Stories You Can Create

##### Short Fiction

Complete short stories:

- **Flash Fiction**: "Write a 500-word horror story that ends with a twist"
- **Short Stories**: "Create a 3,000-word sci-fi story about first contact"
- **Micro Fiction**: "Write a complete story in exactly 100 words"
- **Anthology Pieces**: "Create a short story for a cyberpunk anthology"

**Example prompt:**
> "Write a 2,000-word short story:
> 
> Genre: Magical realism
> Setting: A small Japanese village with a mysterious tea shop
> Theme: Grief and healing
> 
> The protagonist discovers that the tea shop owner can brew memories into tea.
> 
> Tone: Melancholic but hopeful. Studio Ghibli meets Haruki Murakami."

##### Novel Development

Long-form fiction support:

- **Novel Outlines**: "Create a detailed outline for a fantasy trilogy"
- **Chapter Drafts**: "Write Chapter 1 of my mystery novel"
- **Character Arcs**: "Develop the protagonist's arc across a 3-act structure"
- **Plot Development**: "Help me work through a plot hole in my thriller"

**Example prompt:**
> "Create a detailed outline for a YA fantasy novel:
> 
> Concept: A magic school where students' powers are tied to their fears
> Protagonist: 16-year-old who's afraid of being forgotten
> Antagonist: Former student whose fear consumed them
> 
> Include:
> - Three-act structure
> - Major plot points
> - Character arcs for 4 main characters
> - Magic system explanation
> - Potential sequel hooks"

##### Screenwriting

Scripts for film and TV:

- **Feature Scripts**: "Write the first 10 pages of a heist movie"
- **TV Pilots**: "Create a pilot script for a workplace comedy"
- **Short Films**: "Write a 10-minute short film script about loneliness"
- **Scene Writing**: "Write the confrontation scene between hero and villain"

**Example prompt:**
> "Write a cold open for a TV drama pilot:
> 
> Show concept: Medical thriller set in a hospital hiding dark secrets
> Tone: Tense, mysterious, hook the audience immediately
> 
> The scene should:
> - Introduce the hospital setting
> - Hint at something wrong without revealing it
> - End on a moment that makes viewers need to know more
> 
> Format: Standard screenplay format"

##### Fan Fiction

Stories in existing universes:

- **Continuations**: "Write a story set after the events of [series]"
- **Alternate Universes**: "Create an AU where [character] made a different choice"
- **Crossovers**: "Write a crossover between [universe A] and [universe B]"
- **Missing Scenes**: "Write the scene that happened between [event A] and [event B]"

##### World Building

Create immersive settings:

- **Fantasy Worlds**: "Design a complete magic system for my novel"
- **Sci-Fi Settings**: "Create the political structure of a galactic empire"
- **Historical Fiction**: "Research and outline 1920s Paris for my novel"
- **Mythology**: "Create a pantheon of gods for my fantasy world"

**Example prompt:**
> "Build a complete world for a steampunk fantasy:
> 
> Core concept: Victorian era where magic is industrialized
> 
> I need:
> - Geography (3 major nations)
> - Magic system and its limitations
> - Social structure and conflicts
> - Key historical events
> - Major factions and their goals
> - Technology level and aesthetics
> - 5 interesting locations with descriptions"

##### Character Development

Deep character work:

- **Character Bibles**: "Create a complete character bible for my protagonist"
- **Backstories**: "Write the backstory of my villain"
- **Dialogue Voice**: "Help me develop a unique voice for this character"
- **Relationships**: "Map out the relationships between my ensemble cast"

---

#### Story Genres

| Genre | Characteristics | CellCog Strengths |
|-------|-----------------|-------------------|
| **Fantasy** | Magic, world building, epic scope | Deep world creation, consistent magic systems |
| **Sci-Fi** | Technology, speculation, ideas | Hard science integration, future extrapolation |
| **Mystery/Thriller** | Suspense, clues, twists | Plot structure, misdirection, pacing |
| **Romance** | Emotional depth, relationships | Character chemistry, emotional beats |
| **Horror** | Fear, atmosphere, dread | Tension building, psychological depth |
| **Literary** | Theme, style, meaning | Nuanced prose, thematic depth |

---

#### Chat Mode for Stories

| Scenario | Recommended Mode |
|----------|------------------|
| Short stories, scenes, character work, outlines | `"agent"` |
| Complex narratives, novel development, deep world building | `"agent team"` |

**Use `"agent"` for most creative writing.** Short stories, individual scenes, and character development execute well in agent mode.

**Use `"agent team"` for narrative complexity** - novel-length outlines, intricate plot development, or multi-layered world building that benefits from deep thinking.

---

#### Example Prompts

**Complete short story:**
> "Write a complete 2,500-word science fiction short story:
> 
> Title: 'The Last Upload'
> Concept: In a world where consciousness can be uploaded, one person chooses to be the last to die naturally
> 
> Structure: Non-linear, moving between their final day and key memories
> Tone: Philosophical, bittersweet
> 
> End with an ambiguous moment that makes readers question their own choice."

**Character development:**
> "Create a complete character bible for a morally complex antagonist:
> 
> Setting: Modern political thriller
> Role: Senator who believes they're saving the country through corrupt means
> 
> Include:
> - Detailed backstory (childhood, formative events)
> - Psychology (fears, desires, defense mechanisms)
> - Relationships (family, allies, enemies)
> - Speech patterns and mannerisms
> - Their 'truth' they tell themselves
> - What would make them change"

**World building:**
> "Design the magic system for a fantasy novel:
> 
> Constraints:
> - Magic has a real cost (not just tiredness)
> - Some people are born with it, some earn it
> - It should enable interesting conflicts
> 
> I need:
> - How magic works mechanically
> - Its limitations and costs
> - How society treats magic users
> - How it's learned/controlled
> - 5 example uses (combat, utility, creative)
> - Potential for abuse and safeguards"

---

#### Tips for Better Stories

1. **Genre expectations**: Readers have expectations. Honor them or subvert them intentionally, but know what they are.

2. **Character drives plot**: Give CellCog clear character motivations. Plot emerges from characters wanting things.

3. **Specific details**: "A coffee shop" is generic. "A coffee shop with mismatched furniture and a cat named Hemingway" is memorable.

4. **Emotional truth**: Even in fantasy, the emotions should feel real. Specify the emotional journey you want.

5. **Show, don't tell**: Ask for scenes, not summaries. "Write the moment she realizes..." not "Describe that she was sad."

6. **Iterate**: First drafts are starting points. Use CellCog to revise, expand, and refine.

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

