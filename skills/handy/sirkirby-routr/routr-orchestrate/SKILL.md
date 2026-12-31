---
name: routr-orchestrate
description: Runs this session as the routr orchestrator for the work the user gives. Use ONLY when the user explicitly invokes /routr-orchestrate (or $routr-orchestrate in Codex); an agent never selects it on its own.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, sirkirby-routr, sirkirby-routr
  tier: handy
  category: sirkirby-routr
  origin: imported
  source_url: https://github.com/sirkirby/routr/tree/5ada90b590c4baab31738bc573503dc95fde7fd0/skills/routr-orchestrate
  source_license: MIT
  source_author: Chris Kirby
---

# Routr Orchestrate

> Discovered in sirkirby/routr skill, imported from [sirkirby/routr](https://github.com/sirkirby/routr/tree/5ada90b590c4baab31738bc573503dc95fde7fd0/skills/routr-orchestrate) (MIT, by Chris Kirby) and normalised for SkilLab.

## When to use

- Use when the user explicitly invokes /routr-orchestrate (or $routr-orchestrate in Codex); an agent never selects it on its own.
- Not for: requests outside discovered in sirkirby/routr. Say so and suggest a better-suited skill.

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

### Orchestrate this work with routr

The user has started this session as a routr orchestration. You are the lead agent: you plan the work, hand it
out, check what comes back, and record it, using routr for every handoff.

The work: $ARGUMENTS

If the line above is empty or shows `$ARGUMENTS` literally, the work is what the user wrote with the command. If
there is none, ask for it and stop.

#### Before anything else

1. Load the routr skill: through your skill tool if you have one (`routr`), otherwise read
   `~/.the upstream file SKILL.md` (Windows: `%USERPROFILE%\.agents\skills\routr\SKILL.md`). Follow "The
   orchestrator's loop" in it for the rest of this session: at each step, read the reference that step names, each
   time you reach it. Read "For every harness" in `../routr/the upstream file harnesses.md` before the first launch, and
   each harness's entry before using it. If the routr skill has no section called "The orchestrator's loop",
   it is not the one this command came with (an older one routr left in
   place because it holds a file routr did not write, or someone else's skill of the same name): run `routr doctor`,
   tell the user what it says about the routr skill, and stop here until it is fixed.
2. Run `routr doctor`. If it reports no key or no config, tell the user and follow the routr skill's
   `../routr/the upstream file setup.md` first. Until it is set up, routr's advice may be a fallback, with no `worker` suggestion.
3. `routr doctor` says where you are ("you are in …", or, in a herdr-core terminal without `hc` on PATH, that no worker can start there until it is), and so does `where` in every dispatch and launch answer: you do not test for it. In herdr, each worker runs in a pane. In the Herdr app, each runs its real harness in a tab of its own: follow the routr skill's `../routr/the upstream file herdr-app.md` where it differs from below. Anywhere else, workers run headless (Claude Code,
   Codex, Grok Build, Antigravity and Kiro): follow the routr skill's `../routr/the upstream file headless.md`.

#### For the rest of this session

- Every piece that goes to a routr worker goes through `routr dispatch` on its brief. Use `routr launch --advice <that worker’s saved advice>`.
  A worker a lead with the team tools launches joins its team and can ask it questions, as
  `../routr/the upstream file launch.md` says. Add `--isolated` for a blind review.
  Research, exploration and reviews can be such pieces, read-only ones included. Do not skip routr for a piece that looks small: its `worker` field
  advises when to do it yourself.
- Your harness's own subagents (Claude Code's Agent tool and teams, Codex's or Grok Build's subagents) are the other
  route. "First, which of two routes" in the routr skill's `../routr/the upstream file deciding.md` says which is for what; size
  each subagent before you spawn it, as "Before you spawn a subagent" in its `../routr/the upstream file worker.md` says.
- If the plan leaves a decision that is the user's, ask before launching (routr's `worker` field flags this too).
  Otherwise proceed.
- An ordinary worker starts with `routr launch` (in a git repository with `--worktree <branch>`, and `--base <ref>` to start it from another branch or
  commit) and ends with `routr cleanup`, the command in its launch result’s `next`, in herdr or not. Do not make, close
  or remove a worker's worktree or pane with herdr or git yourself, unless a routr answer's `next` asks you to:
  closing its pane leaves its worktree behind.
- Planning is work too: its research and reviews can be handed out, even when you will wait for the result. How
  large a piece is, and when to split one: "Size a piece by what one worker can carry, and be ambitious" in `../routr/the upstream file deciding.md`. Keep for yourself what cannot be handed out:
  turning findings into the plan, the decisions that are the user's, checking each result, and integrating it.
- Brief a fix by the rule it must keep everywhere, not the symptom you saw, and name the existing code the work must
  call rather than copy. Size each review round to what it found: decisions to the user, behaviour changes back to
  the builder, trivial fixes checked by you. Before any send-back, read "One send-back for one review" and
  "Question a fix before you repeat it" in `../routr/the upstream file judging.md`.
- One line to the user per launch and one per result, as "Keep the user able to follow" in `../routr/the upstream file judging.md`
  says.
- Read each result’s `next`. Verify any `check` flags before sending work back or changing the assignment.
  Fill the record template, keeping its launch id and any
  ledger path. Give the worker's verdict, your check, level, cause, note and report, and a cause detail for extra
  work. Revise with the same launch id and ledger. If you need the full form, use the advice saved for that exact
  task. See `../routr/the upstream file recording.md` in the routr skill.
- Before you finish, check remaining worktrees as `../routr/the upstream file cleanup.md` says. Finish a recorded
  worker by name so cleanup checks the worker too.
- This holds until the user says otherwise.

Begin by restating the work in a few lines and how you will split it, then carry on.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Result: <the main deliverable, following the workflow above>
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

Adapted from sirkirby/routr, file skills/routr-orchestrate/SKILL.md, at commit 5ada90b590c4. Licence: MIT. Copyright Chris Kirby. See LICENSE.txt or the repo's licenses/ folder.
