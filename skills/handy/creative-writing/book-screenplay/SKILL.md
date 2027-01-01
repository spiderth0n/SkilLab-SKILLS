---
name: book-screenplay
description: Screenplay craft reference covering format, three-act and sequence structure, scene construction, dialogue subtext, A/B/C story weaving and series bibles. Use when the user writes or revises a screenplay or series bible.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: original
---

# Book Screenplay

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** write the actual screenplay scene in proper screenplay format, with sluglines, present-tense action, character cues and camera grammar that carries meaning, not advice about screenwriting.
**REPLY TEMPLATE (copy this whole reply shape exactly, changing only the content):**

Summary: <one sentence>
Draft:
INT. <LOCATION> - <TIME>
<one action line with a camera direction>
<CHARACTER>
<dialogue line>
<CHARACTER>
<dialogue line>
<CHARACTER>
<dialogue line>
<CHARACTER>
<dialogue line>
CLOSE ON <detail>: <one present-tense action line>
EXT. <LOCATION> - <TIME>
<one closing action line with a camera direction>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

Write one short scene of about 12 to 16 lines in screenplay format: sluglines in capitals, action lines in present tense, character names in capitals above their dialogue, and camera directions such as CLOSE ON or WIDE SHOT. Stop after the closing action line.
After the Draft write the Assumptions line, then ALWAYS write the line "Next options:" and three numbered options as the very last lines. Never end the reply before the Next options are written. Keep each line short and never repeat a line. Plain text only: no code fences, no headings, no bold.

Example of a complete reply (a short screenplay scene for a drama series about a nurse after a night shift):

Summary: A short drama series screenplay scene: a nurse finishes a night shift and finds her car will not start in the rain.
Draft:
EXT. HOSPITAL PARKING LOT - DAWN
WIDE SHOT: rain falls on empty spaces. MAYA, 34, a nurse in scrubs, walks to her old car and turns the key.
MAYA
Come on. Not today.
(the engine clicks and dies)
MAYA
Perfect. Twelve hours on my feet, and now this.
OWEN, 40, a night guard, walks over with an umbrella.
OWEN
Need a hand? I have jumper cables in the booth.
MAYA
You would do that? Thank you.
CLOSE ON the dashboard: the engine coughs, then starts.
EXT. PARKING LOT EXIT - DAWN
Maya waves to Owen through the rain as she drives away.
Assumptions: The scene is a quiet drama with a small act of kindness.
Next options:
1. Extend the scene into the next episode.
2. Develop Maya and Owen as series characters.
3. Add a B story for the next scene.


> Storytelling and creative writing skill. Original rewrite by spiderth0n/SkilLab, MIT licence.

## When to use

- Use when the user writes or revises a screenplay, scene or series bible.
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

### Screenplay

A screenplay is a document for collaborators, read by people who read hundreds. It must be fast, visual, and impossible to put down on page 10. Novelistic interiority does not exist here; everything the audience learns, they see or hear.

#### Structure

- **Three acts by page**: feature 90-120 pages; Act 1 to ~25, Act 2 to ~85, Act 3 to end. One page ≈ one minute.
- **Eight sequences** (two per act in 1 and 3, four in 2), each 12-15 pages with its own mini-arc: status quo → disruption → strategy → complication → crisis → decision → new status quo. Sequences prevent the second-act sag.
- **Beat placement**: inciting incident by page 10-12; first-act turn ~25; midpoint ~55 (a reversal, not an event); low point ~75; third-act turn ~85.
- **TV**: cold open, act breaks at commercial points (4-5 acts for network, 3 for streaming), A/B/C stories per episode, season arc bible with per-episode outlines. Pilot must establish the engine (what generates episodes forever).
- **Web series**: 8-15 pages per episode, hook in the first 30 seconds, cliffhanger every episode.
- **Short**: 5-30 pages, one turn, no subplot.

#### Scene

- **Slug line**: `INT./EXT. LOCATION - DAY/NIGHT`. Location names consistent across the script (bible).
- **Every scene**: someone wants something, something is in the way, the scene ends with the situation changed. Outcome: yes-but, no-and, no-but.
- **Enter late, leave early.** Cut the arrival, the greeting, the goodbye.
- **Action lines**: present tense, only what can be seen or heard, 3-4 lines max per paragraph, white space is pacing. No "we see." No camera directions unless writer-director.
- **Character introduction**: NAME in caps at first appearance, age, one telling detail. Not a paragraph of backstory.

#### Dialogue

- Subtext over statement. Characters talk around the thing.
- Distinct voice per character: rhythm, vocabulary, what they never say. Cover the names; the reader should still know who is speaking.
- Monologues ≤ 5 lines unless the script earns a set piece.
- Parentheticals rarely; the actor decides.
- V.O. and O.S. sparingly and consistently.
- Korean: 존댓말/반말 relationships fixed per pair in the bible; a shift is a story event. 지문 in 현재형.

#### A/B/C stories

A-story (main plot, ~70%), B-story (relationship or theme, ~25%), C-story (runner, ~5%). B carries the theme; A carries the plot; they collide at the midpoint and the climax. Alternate A and B every 2-3 scenes; do not run five A scenes in a row.

#### Format

Industry-standard layout (Courier 12, 1.5" left margin, dialogue block width). Drafts are markdown with a strict convention so `book-publish` can export to Fountain and PDF:

```
INT. KITCHEN - NIGHT

Action line.

CHARACTER
(parenthetical)
Dialogue.
```

Transitions only between sequences. No bold, no italics except in the title page.

#### Screenplay-specific tells

- Action lines that describe emotion ("she feels devastated").
- Characters stating their motivation or the theme.
- Every scene starting with the character entering and ending with them leaving.
- Uniform scene length.
- Dialogue that answers the previous line directly.
- On-the-nose exposition disguised as argument ("As you know, we've been married ten years").
- Montages to skip the hard scene.
- The final scene that mirrors the first scene with one word changed.

#### Bible

Per character: verbal signature, want/need, 존댓말 map. Per location: what it looks like once, then consistent. Props and costume that carry meaning are tracked. Time of day and day count across the script.

#### Validation (architect scoring for screenplay)

Beat placement within tolerance; each sequence has a mini-arc; A/B collide at midpoint and climax; every scene has a change; page count in range for the format; no scene without a slug; character introductions correct; dialogue distinguishable by voice.

#### Visuals

Scripts carry no interior images. Pitch and series-bible packages do: cover/key art, character reference sheets, location boards, a tone board of 6-9 images, and a season-arc diagram (figure-engineer). All through `/book-visuals`; the art bible for a pitch deck is the show's visual identity.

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

