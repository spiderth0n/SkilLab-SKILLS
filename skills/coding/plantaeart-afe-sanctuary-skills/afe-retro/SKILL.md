---
name: afe-retro
description: Use when, and only when, the user asks for a retro, a retrospective, 'what made this session slow' or to improve how we work. Measures the session from its transcript, finds what cost time and tokens, writes a git-ignored report, applies the fixes as skill, script or code changes, tracks each fix against a metric, and checks last time's fixes first. Never run it on your own.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-retro
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Retro

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-retro) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when the user needs a use when, and only when, the user asks for a retro, a retrospective, "what made this session slow" or to improve how we work.
- Not for: requests outside discovered in plantaeart/afe-sanctuary-skills. Say so and suggest a better-suited skill.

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

### Retro: make the next session cheaper than this one

Goal: less waiting, fewer tokens read, less rework. A retro is **measured** (numbers from the transcript, not memory), **classified** (each finding is one of three kinds below) and **closed** (every fix is applied or rejected, and a metric says later whether it worked).

Files live in `.retro/` (add it to `.gitignore`: a working folder of this checkout). The **improvements** are what you commit (skills, scripts, code, the agent rules file); the report only helps you make them and is deleted at the end. The ledger and the action list stay, so the trend survives.

#### Tools (this skill's `scripts/`)

```bash
node the upstream file ledger.ts add '<json row>' | trend [n] | verify | actions [all] | report <slug> | clean
node the upstream file ledger.ts act add "<title>" --metric <column> --want down|up
node the upstream file ledger.ts act set <A-NNN> applied|rejected|proposed
node the upstream file subst.ts [--dry] plan.json     # guarded multi-file substitution: writes nothing unless every pattern matches the expected count
```

`the upstream file metrics.py` measures a session when the agent's Python eval tool exposes the session history API as `archive` (oh-my-pi does): `%load` it, then `row = await retro_metrics(rework=<n>)`. With another agent, read the numbers from its own transcript or log and fill the same row by hand (columns below); the method does not change.

#### Several repositories

A fix goes where the file is owned: an installed skill is changed in its source repository, on one branch and one pull request for the whole retro, never in the installed copy; then the project updates its copy. The report names, for each fix, the repository and the pull request.

#### Steps

1. **Check last time first.** `verify` prints, for each applied action, whether its metric moved over the sessions since. Say it in one line each; a fix that did not move its metric is reopened (`act set A-NNN proposed`) or dropped with a reason. `actions` lists what is still open.
2. **Measure this session.** Get the report and the ledger row (`rework` = how many times you redid a design or decision, your own judgment, the one number a script cannot see). A second retro in one long session measures only its own part: `retro_metrics(since="<time of the last retro>")`.
3. **Zoom where the numbers point.** A gate run far longer than usual is usually a retry-timeout loop: check `env | grep ^CI=` and the runner config's retries before blaming the tests. An action that did not move its metric in two retros is not asked for a third time as prose: rebuild it as a script or check, or reject it with the reason. Read the transcript around the longest gaps and the biggest outputs. Do not guess: every finding names its evidence (a number or a call).
4. **Classify each finding**, because the fix differs:
   - **Guidance not followed**: a skill or the rules file already says it. Prose will not fix it: make it executable (a script, a check, a recipe) or move the rule to where it is read at the moment of the mistake.
   - **Gap**: nothing says it. Add one line to the skill read at that moment, not a new document.
   - **Code or tooling**: a script, a test factory, a probe, a recipe. Build it now when it is under about 100 lines; otherwise record it.
5. **Write the report**: `report <slug>` creates `.retro/reports/<date>-<slug>.md`; fill the table (class, evidence, fix, kind).
6. **Apply, then close the loop.** For each fix `act add "<title>" --metric <column> --want down|up`; once the change is made, `act set A-NNN applied` (it records this session). Add the row (`add '<json>'`), then `clean`. Run the project's verification for what you changed and hand over; commit only when the user asks.

#### What the numbers mean

| Column | Reads as | Usual cause and the lever |
| --- | --- | --- |
| `idle_pct` | share of wall time in gaps over 60 s | long runs and the model thinking: run less, in the background, delegate in parallel |
| `out_kchars` | tool output read (4 characters is about 1 token) | whole-file `cat`/`sed`: read a range, once per file |
| `bash_read_pct` | share of that output that came from cat/sed/head | same; aim under 20 |
| `dup_reads` | extra reads of a file already read | keep the facts in notes; read the section, not the file |
| `edit_scripts` | edits done by a heredoc script or `sed -i` | use the edit tool, or `subst.ts` (fails unless each pattern matches exactly) |
| `edit_errors` | edit calls that failed | stale text: re-read the lines first |
| `wait_noise` | waits that returned nothing new | one background watcher, then end the turn |
| `test_runs` | verification runs | the narrow check between edits, the full gate once at the end |
| `interjections` | user messages | requirements found late: ask the whole frontier once, before building |
| `rework` | designs or decisions redone | a fast repro harness first; ask for the user's invariants before coding |

The ledger columns are `session, date, title, wall_min, idle_pct, out_kchars, bash_read_pct, dup_reads, edit_scripts, edit_errors, waits, wait_noise, test_runs, subagents, interjections, rework, calls`. Lower is better for every one but `subagents` and `calls` (the session's size: `verify` compares totals per 100 calls, so a long session is not read as a worse one). `wall_min` and `idle_pct` leave out gaps that hold a user message.

#### Habits that usually pay (baseline to beat)

- **Reading**: one ranged read per section, never a whole file; do not re-read what you hold.
- **Editing**: the edit tool for code; `subst.ts` for one pattern across files. A scripted `replace` that matches nothing writes nothing and says nothing.
- **Waiting**: start the long run once in the background with a log, do other work, let the result arrive. Never chain waits; never rerun the full gate after a partial fix.
- **Types change, fixtures break**: build shared test data through one factory so a new field is added once.
- **Parallel work**: once the plan is accepted, hand each independent slice (different files) to a subagent in one batch and keep the slice that waits on slow runs.
- **Requirements**: ask the invariants early ("same answer every time?", "generic or this repo only?", "who else reads it?").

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/core/afe-retro/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
