---
name: timelines-grids-maps
description: Use when the user asks Tintero for a timeline or chronology of their story, a plot grid chapter by chapter, or a structure map of parts, chapters and turning points. Triggers on 'when does each event happen in my story', 'a grid of the subplots', 'a diagram of the book's parts', 'put the events in order', 'which subplot moves in which chapter'.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: architecture
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/timelines-grids-maps
  source_license: MIT
  source_author: Tintero
---

# Timelines Grids Maps

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/timelines-grids-maps) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user asks Tintero for a timeline or chronology of their story, a plot grid chapter by chapter, or a structure map of parts, chapters and turning points.
- Not for: requests outside discovered in fnadalrod/tintero-skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Timelines, plot grids and structure maps

Example request: "Chart which subplots run through which chapters."
`get_writing_guidelines` first; it wins over this skill. These are created in the project, and the chat says what it has and where it is. Creating something new needs no permission.

#### Always

- Read the whole book first (`get_manuscript_outline` with synopses, then the chapters you need). The long chapters and the last ones count too: a grid that stops at the first scene of a long chapter is wrong.
- Everything in it happens in the text, in the chapter where you place it. A fact one chapter off is an error.
- If a timeline, grid or map already exists, complete it without deleting what it had. If it does not fit what you need, create another and say why.
- If dates are ambiguous, choose a system (absolute dates, seasons, relative days), build it and tell the user. Do not stop to ask before creating.

#### Timeline

There is no single tool. Each event is a worldbuilding element of type `event` (`create_worldbuilding`, after `list_worldbuilding` to reuse existing ones). Then `create_timeline`, or `create_timeline_from_calendar` if the story has a calendar, `add_timeline_lane` per lane, and `add_timeline_block` with `kind: "event"` and `eventId` (or `kind: "document"` and `fileId` for a chapter) at increasing `startCol`. `add_timeline_segment` marks the parts. Check with `list_timelines`.

- Order by story time, not by order of appearance: a death told late in the book goes at the start.
- One lane per plot line or character, so parallel things are seen in parallel. An event goes in the lane it belongs to, not in "general".
- Cover the whole story from first to last event: the major turns of each part, no trivial events at the same level, nothing invented. Each event names its chapter.
- Spacing follows story time: days of a voyage are close, months between parts are far. Use the dates of the text when it has them.

#### Plot grid

`create_plot_grid`, rows, columns and `set_plot_grid_cell`.

- Columns are plots that run through the book (the commission of the letter, a debt, an inheritance), named so that the name says what it is about. Not genres ("action", "romance") and not one column per character without a plot. Three to five.
- Rows are chapters, all of them.
- A cell says what changes in that plot in that chapter ("Leo accepts the loan"), not what the chapter is ("Marta is at the market"). An empty cell means the plot does not move there; do not fill it to look complete.

#### Structure map

`create_flow_map_with_nodes` (short node labels, one idea per node, every arrow labelled).

- One node per part, with its chapters inside, and the turning points that separate the parts as named nodes.
- Arrows only where there is a cause or a turn, including causes that cross many chapters and plots (a debt in chapter 21 leading to a twisted letter in chapter 23). A chain of arrows from each chapter to the next is wrong.
- Show how each part prepares the next, with a verb on the arrow.

#### Report

Name what you created, its lanes, columns or parts, and any choice you made (date system, how you split plots).

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from fnadalrod/tintero-skills, file skills/timelines-grids-maps/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
