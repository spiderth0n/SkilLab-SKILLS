---
name: gd-status
description: Project compass that keeps docs/design/STATE.md as the one-page truth of where the game stands. Use at the start of a session ('let's continue', 'where are we', 'where were we'), at the end of a session or task, when switching tasks, or when docs look stale against git (any language). Not for the next pipeline step of a beginner (gd-pipeline) or for confusion (gd-unstuck). Use when switching tasks, or when docs look stale against git (any language).
license: MIT
metadata:
  version: 1.0.0
  tags: coding, minh190902-gd-skills, minh190902-gd-skills
  tier: coding
  category: minh190902-gd-skills
  origin: imported
  source_url: https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-status
  source_license: MIT
  source_author: mignh
---

# Gd Status

> Discovered in minh190902/gd-skills skill, imported from [minh190902/gd-skills](https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-status) (MIT, by mignh) and normalised for SkilLab.

## When to use

- Use when switching tasks, or when docs look stale against git (any language).
- Not for: requests outside discovered in minh190902/gd-skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### GD Status — project compass

The problem to avoid: after a few weeks you no longer know where you are, and the docs say one thing while the code does another. The fix is **a single page** that is always correct, `<design_dir>/STATE.md`, together with a decision log and a system map. Design dir: see the convention in `gd-core`; if it does not exist yet, set it up per `gd-core` section 1.

| File | Answers the question | Who updates it |
|---|---|---|
| `STATE.md` | Where are we, what's next, what's still undecided? (≤ 1 page) | This skill, at the end of each session |
| `ROADMAP.md` | Which pipeline stage, which gate items are left? | `gd-pipeline`; this skill ticks gate items as work finishes |
| `DECISIONS.md` | Why is the game the way it is? | `gd-design-review`, `gd-unstuck` when a decision is made |
| `SYSTEMS.md` | Which systems exist, and which system touches which variable? | `gd-design-review` after each change |
| The project's PROGRESS / CHANGELOG (if any) | What has been finished (history) | Archived when a milestone closes |

#### When not to use
- "What stage are we in and what is the next gate item" for a beginner → `gd-pipeline` Workflow A (this skill reports; the pipeline guides).
- The user is overwhelmed and needs untangling → `gd-unstuck`.

#### Start of session — "where are we?"
1. Read STATE.md, and from ROADMAP.md only the current stage's block and "Pending decisions" (no ROADMAP → offer `gd-pipeline` Workflow D). Open PROJECT.md only when a design question comes up. Run `docs_check.py` (gd-core) first: it reports STATE/ROADMAP/decision-index drift, provisional decisions and due revisit dates in a few lines.
2. Check for **drift**: run `git log --oneline --since=<STATE's last-updated date>` and `git status --short`. Are there commits or changes not recorded in STATE? Any changes outside the current focus?
3. Answer in ≤ 8 lines:
   - **Stage:** … · **Milestone:** … · **Focus:** …
   - **Last time:** …
   - **Next:** (the first item in "Next")
   - **Still undecided:** … (with provisional decisions to confirm and decisions due for a second look)
   - **Drift:** (if any; also work that belongs to a later stage → stage debt)
4. Check that "Next" serves the current stage's gate; if it does not, say so and suggest the next gate item (`gd-pipeline` Workflow A). Ask the user whether to take the next item or change direction. If changing direction, run the new idea through `gd-design-review` first.

#### End of session / task finished
1. Remove finished work from "In progress". Add one line to the "Session log": date · what was done · commit.
2. Update "Next" (≤ 5, by priority), "Open questions" and "Parking lot".
3. Tick finished gate items in ROADMAP.md (with evidence). If every gate item of the stage is ticked, propose a gate review (`gd-pipeline` Workflow B). Record any new decision in DECISIONS.md; choices the agent made alone go in as *Provisional* and are listed to the user in one batch (gd-core the upstream file decision-rights.md). If systems changed, run `system_map.py` and update SYSTEMS.md.
4. Keep STATE ≤ 1 page: the session log keeps only the 5 most recent lines; older lines move to the project's history file (named in PROJECT.md, e.g. `the upstream file HISTORY.md`).
5. Update the `Updated:` date at the top of the file.
6. Run the docs check and fix what it reports (regenerate the decision index with `--fix`):
   ```bash
   python -I <gd-core skill_dir>/the upstream file docs_check.py <game_root>          # add --strict in a pre-commit hook
   ```
   It checks STATE size and long lines, the in-progress and session-log counts, duplicate decision IDs, the generated decision index, and that STATE and ROADMAP agree on the stage. Headings in another language and limits are set under `"docs"` in `gd.config.json`.

#### Rules for staying lean
- **One milestone at a time**, with a testable "done" criterion.
- **At most 2 items in progress.** To start a 3rd, finish or defer one first.
- **Ideas that pop up mid-task are not done right away**: write them to the parking lot, and run them through `gd-design-review` if they need evaluation.
- When closing a milestone: review the parking lot and choose the next milestone together with the user.
- When old docs contradict STATE, STATE wins; note the drift so it can be cleaned up later.
- **One living doc per topic.** When notes on a topic pile up in several files, merge them into one current doc, delete the superseded files (git keeps them; cite the commit that has them), and repoint every link in the same commit. No archive folders, no `-v2` copies.
- Decisions the user still has to make live in ROADMAP.md "Pending decisions" as decision cards, not in chat history.

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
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

Adapted from minh190902/gd-skills, file skills/gd-status/SKILL.md, at commit 8bd7579eebf4. Licence: MIT. Copyright mignh. See LICENSE.txt or the repo's licenses/ folder.
