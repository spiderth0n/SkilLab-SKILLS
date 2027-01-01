---
name: story-architect-skill
description: Engineer fiction-writing projects for Claude Code from idea through final manuscript. Use when initializing or adopting a short story, novella, novel, or serial project; designing characters, worlds, plots, timelines, scenes, prose, or revisions; reviewing chapters; checking continuity, clues, promises, and payoffs; or maintaining structured story files, project commands, context packs, and writing progress.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/narrastory/story-architect-skill/blob/55ac32b4c3250ec603ada967c1a49f03603ee249/SKILL.md
  source_license: MIT
  source_author: Story Architect Skill contributors
---

# Story architect skill

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** set up the actual fiction project: its premise, characters, structure, an opening, and the next writing steps.
**REPLY TEMPLATE (copy this whole reply shape exactly, changing only the content):**

Summary: <one sentence>
Draft:
Project: <story title and form>
Premise: <one sentence>
Characters: <one line>
Structure:
1. <act or part>: <beat>
2. <act or part>: <beat>
3. <act or part>: <beat>
Opening:
1. <story sentence>
2. <story sentence>
3. <story sentence>
Next writing steps: <one line>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

Write exactly these labelled parts, with 3 numbered structure lines and 3 numbered opening sentences.
After the Draft write the Assumptions line, then ALWAYS write the line "Next options:" and three numbered options as the very last lines. Never end the reply before the Next options are written. Keep each line short and never repeat a line. Plain text only: no code fences, no headings, no bold.

Example of a complete reply (a short story project about a cartographer's daughter):

Summary: A project plan and opening for a short story about a daughter who finishes her father's map.
Draft:
Project: The Cartographer's Daughter, a short story.
Premise: A daughter finishes the map her father left incomplete.
Characters: Lena the daughter, her late father Tomas, and an old sailor who knew the coast.
Structure:
1. Opening: Lena finds the unfinished map in her father's study.
2. Middle: The old sailor tells her what lies beyond the drawn coast.
3. Ending: Lena draws the last island and signs both their names.
Opening:
1. The study still smelled of ink and pipe smoke.
2. Lena unrolled the map and saw the coastline stop in the middle of the sea.
3. In the margin her father had written, "Finish this for me."
Next writing steps: Draft the middle scene with the sailor, then revise the ending.
Assumptions: The project is a new short story, starting from the idea stage.
Next options:
1. Develop Lena and the old sailor as characters.
2. Write the middle scene.
3. Turn the short story into a novella plan.


> Storytelling and creative writing skill, imported from [narrastory/story-architect-skill](https://github.com/narrastory/story-architect-skill/blob/55ac32b4c3250ec603ada967c1a49f03603ee249/SKILL.md) (MIT, by Story Architect Skill contributors) and normalised for SkilLab.

## When to use

- Use when initializing or adopting a short story, novella, novel, or serial project; designing characters, worlds, plots, timelines, scenes, prose, or revisions; reviewing chapters; checking continuity, clues, promises, and payoff.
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

### Story Architect

Build stories as maintainable creative systems while preserving the author's final authority.

#### Operating contract

1. Treat the author's latest explicit instruction as highest priority.
2. Preserve existing prose and project files unless the author requests changes.
3. Separate proposals from canon. Never turn brainstorming into established fact silently.
4. Read only the context required for the current stage; use the routing table below.
5. Ask only when a missing choice would materially change the result. Mark smaller assumptions as `Proposed`.
6. Keep creative decisions inspectable without exposing hidden chain-of-thought. In prompt templates, `<thinking>` means a concise decision summary, not private reasoning.
7. Verify file changes and run the relevant project checks before reporting completion.

#### Initialize or adopt a project

Resolve the requested destination before writing. If the directory contains files, preserve them and report collisions rather than overwriting.

Run:

```bash
python3 "${CLAUDE_SKILL_DIR}/the upstream file init_story_project.py" \
  --destination "<project-directory>" \
  --title "<story-title>" \
  --genre "<genre-or-comma-separated-genres>" \
  --length "<short|novella|novel|serial>" \
  --language "<language>" \
  --collaboration-mode "<author|muse|artisan|debater|creator|curator>"
```

Use `--dry-run` when the destination or scope is uncertain. Use `--adopt-existing` for an existing manuscript; the script creates the framework without moving or rewriting source files.

After initialization:

1. Read `<project>/CLAUDE.md`.
2. Fill `00_Project/story-brief.md` with confirmed information.
3. Record consequential choices in `00_Project/decisions.md`.
4. Run:

```bash
python3 "<project>/.story/tools/story_lint.py" --root "<project>"
python3 "<project>/.story/tools/story_status.py" --root "<project>"
```

#### Source-of-truth order

Resolve conflicts in this order:

1. Latest explicit author instruction
2. `00_Project/decisions.md`
3. `06_Continuity/canon.md`
4. Approved character and world files
5. Approved outlines, timeline, and thread ledger
6. Existing draft prose
7. Research notes and discarded ideas

Flag unresolved conflicts. Do not choose silently when the choice changes plot, character motivation, theme, POV, or ending.

#### Workflow router

| Task | Read first | Then use |
| --- | --- | --- |
| Establish project rules | `the upstream file project-schema.md` | `the upstream file collaboration-modes.md` |
| Develop premise or theme | project brief | `the upstream file story-foundations.md` |
| Create or revise characters | brief, decisions, outline, canon, relationship files | `the upstream file character-design.md` |
| Build a setting or system | brief, decisions, canon, relevant characters | `the upstream file worldbuilding.md`, then `the upstream file genre-guides.md` |
| Create an outline | brief, characters, world, decisions | `the upstream file plot-structures.md`, `the upstream file story-foundations.md` |
| Plan a scene | outline, timeline, threads, relevant character/world files | `the upstream file scene-and-prose.md` |
| Write prose | scene plan, style guide, relevant canon, prior/next scene context | `the upstream file scene-and-prose.md`, relevant genre section |
| Review or revise | target draft, style guide, scene purpose, canon | `the upstream file revision-and-continuity.md` |
| Check consistency | timeline, canon, threads, knowledge state, affected drafts | `the upstream file revision-and-continuity.md` |
| Engineer a prompt | requested command template | `the upstream file prompt-contract.md` |

Do not load every reference by default.

#### Project commands

Initialization installs these project commands under `.claude/commands/`:

- `/generate_character` — create or update a structured character card.
- `/build_world` — expand setting, systems, culture, institutions, and consequences.
- `/plot_outline` — select a fitting structure and create an act/sequence/scene outline.
- `/plan_scene` — create a scene contract before prose.
- `/write_scene` — write one bounded scene and update factual ledgers.
- `/review_chapter` — diagnose a chapter without editing it by default.
- `/revise_chapter` — apply an approved revision brief.
- `/check_continuity` — audit chronology, canon, knowledge, causality, and voice.
- `/manage_threads` — maintain setups, promises, clues, and payoffs.
- `/brainstorm_story` — generate deliberately varied options with tradeoffs.
- `/story_status` — summarize progress, counts, open tasks, and markers.
- `/finalize_story` — run release checks and create a clean final copy.
- `/import_manuscript` — adopt existing prose without relocating or overwriting it.

Use the command's XML contract exactly. Map `$ARGUMENTS` to its `{{variables}}`; resolve remaining variables from project files or ask one focused question.

#### Drafting protocol

Before writing prose:

1. Confirm the target scene and file.
2. Read the scene contract, style guide, POV character, location, active threads, timeline, knowledge state, and immediately adjacent prose.
3. Check what the viewpoint character knows at scene start.
4. Produce a compact `<thinking>` decision summary containing scene goal, opposition, turn, emotional movement, and continuity constraints.
5. Write the prose in `<draft>`.

While drafting:

- Make every scene alter value, knowledge, relationship, position, or commitment.
- Prefer concrete nouns and active verbs; use description selectively.
- Use sensory detail as evidence of viewpoint, not as a checklist.
- Keep dialogue driven by desire, resistance, and subtext.
- Control pace through narration-versus-dramatization, sentence rhythm, and scene compression.
- Preserve established voice, tense, POV, rules, and knowledge boundaries.

After drafting:

1. Update `03_Outlines/timeline.md` with what actually happened.
2. Update `03_Outlines/threads.md` for setups and payoffs actually present.
3. Add only confirmed facts to `06_Continuity/canon.md`.
4. Update `06_Continuity/knowledge-state.md` when character knowledge changes.
5. Update `00_Project/progress.md`.
6. Run the linter on the affected project.

#### Review protocol

When the author asks only for review, diagnose and report; do not rewrite.

Assess in this order:

1. Story purpose and scene function
2. Causality, stakes, and escalation
3. Character agency, motivation, and arc
4. POV, knowledge, timeline, and canon
5. Pacing and information flow
6. Dialogue, description, sentence craft, and repetition

Rank findings as blocking, major, moderate, or optional. Cite exact file sections or short excerpts. Distinguish objective contradiction from subjective preference.

#### Context and maintenance tools

Use:

```bash
python3 ".story/tools/build_context_pack.py" --root "." --task "<task>" --focus "<path>"
python3 ".story/tools/story_lint.py" --root "."
python3 ".story/tools/story_status.py" --root "."
```

Read `the upstream file project-schema.md` for file ownership, annotation syntax, adaptive genre files, and tool behavior.

#### Knowledge references

- `the upstream file story-foundations.md` — premise, story engine, theme, stakes, scene change, and length scaling.
- `the upstream file character-design.md` — character cards, arcs, relationships, voice, and knowledge boundaries.
- `the upstream file worldbuilding.md` — causal worldbuilding, systems, culture, institutions, and research.
- `the upstream file plot-structures.md` — structure selection, three-act, hero's journey, snowflake, sequence, and serial design.
- `the upstream file scene-and-prose.md` — scene contracts, narration, description, dialogue, camera, senses, time, and transitions.
- `the upstream file revision-and-continuity.md` — layered revision, continuity auditing, clue fairness, and finalization.
- `the upstream file genre-guides.md` — genre-specific promises and failure modes.
- `the upstream file collaboration-modes.md` — six human-AI collaboration modes.
- `the upstream file prompt-contract.md` — XML prompt and variable conventions.
- `the upstream file project-schema.md` — scaffold layout and canonical file responsibilities.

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

Adapted from narrastory/story-architect-skill, file SKILL.md, at commit 55ac32b4c325. Licence: MIT. Copyright Story Architect Skill contributors. See LICENSE.txt or the repo's licenses/ folder.
