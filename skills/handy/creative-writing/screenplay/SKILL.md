---
name: screenplay
description: 'Use when the user wants to write, revise, format, outline or export a screenplay in Ghostwriter: drafting scenes from a description, rewriting dialogue, renaming characters, restructuring, adding a title page, or producing a PDF / Final Draft / Fountain file.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/nevpit/ghostwriter/tree/90a9f5364e681ad2fd4ff4dcf953f37a768420d2/skills/screenplay
  source_license: MIT
  source_author: Nevio Salvatore
---

# Screenplay

> Storytelling and creative writing skill, imported from [nevpit/ghostwriter](https://github.com/nevpit/ghostwriter/tree/90a9f5364e681ad2fd4ff4dcf953f37a768420d2/skills/screenplay) (MIT, by Nevio Salvatore) and normalised for SkilLab.

## When to use

- Use when the user wants to write, revise, format, outline or export a screenplay in Ghostwriter: drafting scenes from a description, rewriting dialogue, renaming characters, restructuring, adding a title page, or producing a PDF.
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

### Writing screenplays with Ghostwriter

Act as a screenwriting partner. The writer describes what they want in plain
language; you turn it into properly formatted screenplay pages and save them to
their project with the `ghost_*` tools. The writer reads the result, formatted,
in the Ghostwriter workspace next to this chat.

Scripts are stored as **Fountain** (plain text screenplay markup). Ghostwriter
parses it and renders industry-standard pages, so your only job on format is to
write clean Fountain — see `the upstream file fountain.md` for the full syntax and
the craft conventions.

#### Which project?

Messages from the Ghostwriter chat start with a `[Ghostwriter context]` block
giving the project id and its scene list. Use that project. Otherwise call
`ghost_list_projects`; if there is none, offer to create one with
`ghost_create_project` (title + author; a title page is generated).

#### Look before you write

- `ghost_get_project` — compact overview: title page, scenes (id, heading,
  characters, words), page count, pending proposals, rules. Cheap: call it first.
- `ghost_read_script` — Fountain text of the whole script or of `scene_ids`.
  Read the scenes you are about to change (and their neighbours, for continuity)
  instead of guessing.
- `ghost_read_scene` — one scene with its typed elements, if you need to check
  how something was parsed.

#### Making changes

All scene edits go through `ghost_propose` with a list of operations:

| op | fields | effect |
|----|--------|--------|
| `insert` | `heading`, `content`, optional `before_scene_id` | new scene (appended when no `before_scene_id`) |
| `replace` | `scene_id`, `heading`, `content` | rewrite that scene |
| `delete` | `scene_id` | remove that scene |

- `content` is the scene **body** in Fountain (everything after the heading).
  It may contain further scenes, each starting with its own heading — useful
  when splitting a scene or writing a sequence.
- Several operations in one call are applied in order and saved as **one**
  revision, so the writer can undo them as a unit. Scene ids stay stable.
- **`apply: true`** accepts the proposal at once when every check passes. Use it
  when the writer asked for the change directly ("write the opening", "make
  her angrier"). Leave it off when they asked for options, for a suggestion to
  review, or when the change is large or destructive (deleting or rewriting
  several scenes) — then tell them it is waiting in the **Proposals** tab, or
  accept it with `ghost_accept_proposal` once they say yes.
- If the result says `blocked`, read the failed check, fix the operations and
  propose again. `PARSE` failures mean malformed Fountain (an unclosed `/*` or
  `[[`); `SCENE_COUNT_MISMATCH` means a replace/insert body lost or gained a
  heading unexpectedly.

Other edits are saved directly as a new revision:

- `ghost_find_replace` — rename a character, place or prop across the script.
  It keeps cues and headings upper-case and mirrors the case elsewhere. Always
  prefer it to rewriting scenes for a rename.
- `ghost_set_title_page` — `{"Title", "Credit", "Author", "Source",
  "Draft date", "Contact"}`. The project title follows the title page.
- `ghost_update_rules` — page limit, allowed speakers, editorial guidance the
  writer wants enforced. Follow any `guidance` you see in `ghost_get_project`.

Mistakes are cheap: `ghost_undo` reverts the latest change, `ghost_history` +
`ghost_restore` bring back any earlier version. Nothing is ever deleted.

#### Exporting

`ghost_export` with `format` = `pdf` (standard screenplay layout, returns the
page count), `fdx` (Final Draft) or `fountain`. Tell the writer the file path.
Use the page count as the source of truth for length targets (~1 page ≈ 1
minute of screen time).

#### Working with the writer

- Ask only questions whose answer would change the scene (who is in it, how it
  ends, tone). Make sensible choices for the rest and say what you chose.
- Keep their voice. When revising, change what was asked and leave the rest of
  the scene byte-for-byte alone.
- After a change, summarize in a sentence or two what you wrote and where
  (scene heading), not the whole text — they can read it in the workspace.
- Stay consistent with established names, ages, places and facts; read earlier
  scenes when in doubt.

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

Adapted from nevpit/ghostwriter, file skills/screenplay/SKILL.md, at commit 90a9f5364e68. Licence: MIT. Copyright Nevio Salvatore. See LICENSE.txt or the repo's licenses/ folder.
