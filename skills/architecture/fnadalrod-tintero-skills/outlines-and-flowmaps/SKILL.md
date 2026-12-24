---
name: outlines-and-flowmaps
description: Use when the user asks Tintero for an outline, a concept map, a mind map or a diagram of causes and consequences from their notes, or asks for something 'at a glance'. Triggers on 'outline this unit', 'a concept map of this', 'show me how this fits together', 'diagram the causes', 'outline this document'.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: architecture
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/experimental/outlines-and-flowmaps
  source_license: MIT
  source_author: Tintero
---

# Outlines And Flowmaps

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/experimental/outlines-and-flowmaps) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user asks Tintero for an outline, a concept map, a mind map or a diagram of causes and consequences from their notes, or asks for something "at a glance".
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

### Outlines and flow maps

Example request: "A concept map of unit 5, so I can see how the parts connect."
The tool already says how many nodes read well. This skill decides the shape of the content and when a map is the wrong choice.

#### 1. Flow map or written outline

- Flow map (`create_flow_map_with_nodes`): when relations carry the meaning (causes, consequences, influence, stages that feed each other), or the user says map, diagram or "at a glance".
- Written outline (`create_doc`, nested list): when the content is mostly a hierarchy of definitions or parts, when it needs more than about 25 nodes, or when the user will edit or print it.
- If unsure, make the map and add the outline as a second document only if the user asks. Do not make both by default.

`get_writing_guidelines` first; it wins over this skill. Read the whole source before drawing.

#### 2. Build the hierarchy

1. Find one central idea, a short phrase that names the topic, not the title of the chapter.
2. Choose 3 to 6 branches by concept (causes, consequences, actors, definitions, stages), not by section of the text. If your branches match the headings of the source one to one, regroup.
3. Under each branch, children that are cases or parts of it. Three levels at most. If a child does not answer "is this an example or part of the parent?", move it.
4. Each node is one idea in a few words, 8 at most. Longer detail goes in the optional `text` of the node, not in the label.
5. Every fact comes from the notes. A date or a figure belongs in the node it supports ("Crash, 1929").

#### 3. Node or connection

- A node is a thing: an event, an actor, a concept, a process.
- A connection is the relation between two things, and carries a label with a verb: "causes", "forces", "leads to", "replaces", "is part of", "opposes". Never leave the label empty on a causal arrow, and never use "then" for everything.
- Connect only when there is a real relation. Hierarchy alone (parent to child) can use "includes" or be left unlabelled; cross links between branches are the valuable ones, add them when the notes support them.
- Each arrow reads as a sentence: node, label, node. If it does not, the label is wrong.

Bad: a node "Photosynthesis uses light, water and CO2 to make glucose and oxygen in the chloroplast" and arrows with no label.
Good: "Light" drives "Water splitting", "Water splitting" releases "Oxygen", "ATP" fuels "Calvin cycle", "Calvin cycle" produces "Glucose".

#### 4. Report

Link the source document through `linkedDocument` when the map comes from one. In the chat: the name of the map, its central idea and how many branches it has. Say honestly if you cut something because of the node cap.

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

Adapted from fnadalrod/tintero-skills, file experimental/outlines-and-flowmaps/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
