---
name: writestory
description: 'Constructs fiction across seven simultaneous narrative layers (Meaning, Character Change, Plot, Mystery, World, Relationships, Prose) powered by Will Storr''s Science of Storytelling, Pressfield''s structure framework (Concept/Hook/Clothesline/Theme-as-question/Villain/Gift), and Mark Forsyth''s Elements of Eloquence for rhetorical figures. Character arcs follow Storr''s sacred flaw → crisis → transformation model. Anti-cliche system bans generic AI patterns. Story Bible is PRD-based — maps all 7 layers from first scene to final beat. Scales from short story to multi-book series. Aesthetic is configurable per project (Adams, Tolkien, sparse sci-fi). Five workflows: Interview (extract story ideas), BuildBible (full layered plan), Explore (brainstorm/what-if), WriteChapter (prose with rhetorical devices), Revise (edit/polish/rewrite). USE WHEN: write story, fiction, novel, short story, book, chapter, story bible, character arc, plot outline, creative writing, worldbuilding.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/derekslinz/PAI_Silenced/tree/badf02f22c180f3ebf61f2f35e563228cb51b404/Packs/WriteStory/src
  source_license: MIT
  source_author: Daniel Miessler
---

# Writestory

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** write the actual fiction: describe the seven narrative layers (Meaning, Character Change, Plot, Mystery, World, Relationships, Prose) and then write the story itself.
**REPLY TEMPLATE (copy this whole reply shape exactly, changing only the content):**

Summary: <one sentence>
Draft:
1. Meaning: <one line>
2. Character change: <one line>
3. Plot: <one line>
4. Mystery: <one line>
5. World: <one line>
6. Relationships: <one line>
7. Prose: <one sentence of the story itself>
Story:
1. <story sentence>
2. <story sentence>
3. <story sentence>
4. <story sentence>
5. <story sentence>
6. <story sentence>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

Write exactly the 7 numbered layers, then exactly 6 numbered story sentences in story order.
After the Draft write the Assumptions line, then ALWAYS write the line "Next options:" and three numbered options as the very last lines. Never end the reply before the Next options are written. Keep each line short and never repeat a line. Plain text only: no code fences, no headings, no bold.

Example of a complete reply (a short story about a proud sailor in a storm):

Summary: A short story about a proud sailor who learns to trust her crew, built across seven narrative layers.
Draft:
1. Meaning: Courage is asking for help.
2. Character change: A proud sailor learns to trust her crew.
3. Plot: A storm drives the ship toward a reef.
4. Mystery: Who cut the anchor rope?
5. World: A trading coast of small islands and sudden squalls.
6. Relationships: The sailor and her estranged brother serve on the same ship.
7. Prose: The sea rose like a dark wall, and Mara finally called her brother's name.
Story:
1. Mara refused every offer of help as the storm closed in.
2. The anchor rope snapped, cut cleanly by an unknown hand.
3. The ship drifted toward the reef while the crew shouted over the wind.
4. Her brother took the wheel and steered them away from the rocks.
5. Mara held the torn sail and finally thanked him.
6. At dawn the crew was safe, and the mystery of the rope remained.
Assumptions: The story is a short adventure drama set at sea.
Next options:
1. Reveal who cut the anchor rope.
2. Expand the story into a longer chapter.
3. Rewrite the story from the brother's point of view.


> Storytelling and creative writing skill, imported from [derekslinz/PAI_Silenced](https://github.com/derekslinz/PAI_Silenced/tree/badf02f22c180f3ebf61f2f35e563228cb51b404/Packs/WriteStory/src) (MIT, by Daniel Miessler) and normalised for SkilLab.

## When to use

- Use when the user needs a constructs fiction across seven simultaneous narrative layers (Meaning, Character Change, Plot, Mystery, World, Relationships, Prose) powered by Will Storr's Science of Storytelling, Pressfield's structure framework (Concept/Hook/Clothesline/Theme-as-question/Villain/Gift), and Mark Forsyth's Elements of Eloquence for rhetorical figures.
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

2. **Output text notification**:
   ```
   Running the **WorkflowName** workflow in the **WriteStory** skill to ACTION...
   ```

**This is not optional. Execute this curl command immediately upon skill invocation.**

### WriteStory

**Voice:** `PAI/USER/WRITINGSTYLE.md` | **AI patterns:** `PAI/USER/AI_WRITING_PATTERNS.md`

Layered fiction writing system that constructs stories across seven simultaneous narrative dimensions, powered by Will Storr's *The Science of Storytelling* and Mark Forsyth's *The Elements of Eloquence*.

#### Customization

**Before executing, check for user customizations at:**
`~/.claude/PAI/USER/SKILLCUSTOMIZATIONS/WriteStory/`

If this directory exists, load and apply:
- `PREFERENCES.md` - User preferences, default genre, aesthetic, voice
- Additional files specific to the skill

#### Workflow Routing

Route to the appropriate workflow based on the request.

**When executing a workflow, output this notification directly:**

```
Running the **WorkflowName** workflow in the **WriteStory** skill to ACTION...
```

| Workflow | Trigger | File |
|----------|---------|------|
| **Interview** | "interview me", "extract my story ideas", "help me plan a story" | `Workflows/Interview.md` |
| **BuildBible** | "build story bible", "create story plan", "map the story" | `Workflows/BuildBible.md` |
| **Explore** | "explore ideas", "brainstorm", "creative exploration", "what if" | `Workflows/Explore.md` |
| **WriteChapter** | "write chapter", "write scene", "write prose", "draft" | `Workflows/WriteChapter.md` |
| **Revise** | "revise", "edit", "improve", "polish", "rewrite" | `Workflows/Revise.md` |

#### The Seven Story Layers

Every story in this system is constructed across seven simultaneous layers:

1. **Meaning** — Theme, philosophical argument, lesson
2. **Character Change** — Sacred flaw -> transformation arc (Storr)
3. **Plot** — Cause-and-effect chain of events
4. **Mystery** — Information management (reader knows vs. doesn't)
5. **World** — Setting, politics, physical environment, rules
6. **Relationships** — How key bonds evolve and pressure characters
7. **Prose** — Rhetorical figures, voice, aesthetic, style

#### Core References

| Reference | File | Purpose |
|-----------|------|---------|
| Layer Architecture | `StoryLayers.md` | Seven-layer system definition |
| Storr Framework | `StorrFramework.md` | Character change, sacred flaw, mystery |
| Pressfield Framework | `PressfieldFramework.md` | Concept, Hook, Clothesline, Theme-as-question, Villain, Gift |
| Phases and Events | `PhasesAndEvents.md` | Three-act structure, phases, mandatory events with positions |
| Rhetorical Figures | `RhetoricalFigures.md` | Comprehensive rhetorical figures catalogue |
| Anti-Cliche System | `AntiCliche.md` | Freshness enforcement, banned patterns |
| Story Structures | `StoryStructures.md` | Dramatica, Story Grid, Sanderson, Hero's Journey |
| Aesthetic Profiles | `AestheticProfiles.md` | Genre and style configuration |
| Critic Profiles | `Critics.md` | Multi-pass review system for prose refinement |

#### Quick Reference

- **Theoretical Foundation:** Storr (character science) + Pressfield (concept/structure) + Forsyth (rhetoric) + classical rhetoric
- **Story Bible:** PRD-based plan mapping all 7 layers start-to-finish
- **Scale:** Short story (100s of ISC) to multi-book series (10,000s of ISC)
- **Anti-Cliche:** Built-in freshness system bans generic AI patterns
- **Aesthetic:** Configurable per project (Adams, Tolkien, sparse sci-fi, etc.)

#### Examples

**Example 1: Starting from scratch**
```
User: "I have an idea for a fantasy novel about an elven princess raised by orcs"
→ Invokes Interview workflow
→ Extracts character concepts, world details, themes
→ Maps ideas across seven story layers
→ Produces structured input for BuildBible
```

**Example 2: Building the full story plan**
```
User: "Build the story bible for my novel"
→ Invokes BuildBible workflow
→ Creates Story Bible PRD with all layers mapped start-to-finish
→ Identifies milestones, character transformations, mystery reveals
→ Outputs comprehensive layered narrative plan
```

**Example 3: Writing actual prose**
```
User: "Write chapter 3 based on the story bible"
→ Invokes WriteChapter workflow
→ Reads Story Bible PRD for chapter milestones across all layers
→ Deploys rhetorical figures for memorable dialogue
→ Produces fresh, anti-cliche prose in configured aesthetic
```

#### Gotchas

- **Uses Will Storr's storytelling science** — not generic creative writing. The methodology matters.
- **Story bibles are the source of truth for series continuity.** Always read the bible before writing new content.
- **Rhetorical figures are specific literary devices** — use them precisely, not as decoration.
- **Character arcs follow Storr's model** (flawed belief → crisis → transformation). Don't simplify to "character grows."

#### Execution Log

After completing any workflow, append a single JSONL entry:

```bash
echo '{"ts":"'$(date -u +%Y-%m-%dT%H:%M:%SZ)'","skill":"WriteStory","workflow":"WORKFLOW_USED","input":"8_WORD_SUMMARY","status":"ok|error","duration_s":SECONDS}' >> ~/.claude/PAI/MEMORY/SKILLS/execution.jsonl
```

Replace `WORKFLOW_USED` with the workflow executed, `8_WORD_SUMMARY` with a brief input description, and `SECONDS` with approximate wall-clock time. Log `status: "error"` if the workflow failed.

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

Adapted from derekslinz/PAI_Silenced, file Packs/WriteStory/src/SKILL.md, at commit badf02f22c18. Licence: MIT. Copyright Daniel Miessler. See LICENSE.txt or the repo's licenses/ folder.
