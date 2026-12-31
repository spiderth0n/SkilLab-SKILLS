---
name: gd-playtest
description: Plans playtests and turns feedback into decisions - test goals, metrics, tester types, observation script, triage, insight-to-action tickets. Use when preparing a build for testers, writing questions for them, or processing playtest notes, recordings or 'people said X'.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, minh190902-gd-skills, minh190902-gd-skills
  tier: coding
  category: minh190902-gd-skills
  origin: imported
  source_url: https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-playtest
  source_license: MIT
  source_author: mignh
---

# Gd Playtest

> Discovered in minh190902/gd-skills skill, imported from [minh190902/gd-skills](https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-playtest) (MIT, by mignh) and normalised for SkilLab.

## When to use

- Use when preparing a build for testers, writing questions for them, or processing playtest notes, recordings or "people said X".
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

### GD Playtest & Iteration

*The biggest trap: collecting feedback you can't act on.* Goal: from a complete build → documented decisions within 72 hours.

#### When not to use
- Self-testing a prototype to answer one design question → `gd-prototype`.
- A screen problem you can already see without testers → `gd-ux-audit`.
- Reviews or feedback about a *released* game for marketing → `/gd-go-to-market`.

#### Workflow A — Plan a playtest

1. **Goal ≤ 2 sentences**, pick 1–2 categories:

   | Category | Question | Measured signal |
   |---|---|---|
   | Feel & Flow | Does the core action feel good? Is the loop readable? | Time to mastery, input error rate |
   | Balance | Are challenges fair? Do resources create tension? | Stages/waves lost, end-of-stage resources, character deaths |
   | Clarity | Do players understand what happens and why? | Tutorial skip rate, number of questions/hesitations |
   | Emotion | Do they feel the highs and lows? | Self-report per beat |
   | Retention hook | Do they want another session? | Return-intent score 1–5 |

   For a go/no-go test (stage 3, Validate), write the criteria with thresholds (e.g. "4 of 6 strangers finish the first cycle without help") and **date them before the first tester plays**. Do not edit them afterwards; add a note instead. Criteria written after seeing results bend to fit them.
2. **Test type** (small & frequent first): team internal → blind internal (hasn't seen the game) → friends/family → focus group → closed alpha → public demo.
3. **Pick testers** (3–5 people, mixed types): *blind* (onboarding) · *careful explorer* (over-explains) · *optimizer* (exploits) · *chaos agent* (system limits). Strangers from the target audience for Validate; friends and family only for "does it run".

   Non-human testers are cheap and fast, but each answers a different question:

   | Tester | Can judge | Cannot judge |
   |---|---|---|
   | Bots on the real rules (several strategies, many seeds) | balance, exploits, death spirals, pacing numbers | fun, clarity, feel |
   | AI agent playing a text or screenshot build | clarity problems: unclear goals, missing information, where it got stuck | fun, taste, feel, real player motivation |
   | AI judge scoring art or UI | obvious defects (broken shapes, unreadable text, wrong size) | style and taste — agreement with the owner's or players' preferences is often poor; use blind scoring by people for those |
4. **Prepare capture** — check before testing: screen recording, think-aloud, event logs (if possible: add temporary logs for key events: stage start/end, resources, character deaths, dialogue choices), a 5-question survey tied to the goal. Record the **build/commit and the random seed** of every session. With remote testers and no telemetry server, a **copyable run report** shown at the end of the game (a short code the tester pastes back, decoded by a script) carries the numbers without any backend.
5. **Observation script** for the facilitator: *never explain during the test*; don't fix mid-session; note silences, sighs, long pauses.
6. Output: `<game_root>/the upstream file playtest<YYYY-MM-DD>-plan.md` using the upstream file playtest.md (Plan section). Record the build/commit hash and changelog.

#### Workflow B — Process results

1. **Record surprises** first, then separate **symptoms** (got lost) from **causes** (missing guidance).
2. **Read behavioral signals:**

   | Behavior | Usually means |
   |---|---|
   | Long pause | Friction or overload |
   | Repeating an action | Unclear feedback / broken affordance |
   | Missing the obvious | Poor visual hierarchy |
   | No reaction | Flat pacing |
   | Laughing at the wrong moment | Contradiction or emergent play |
   | Backtracking | Unclear goal |
   | Skipping | Boredom or distrust |
   | Sudden silence | Tension peak (good) or lost interest |

   *"The player is never wrong. If they misunderstand the system, the system communicated it wrong."* But don't overreact to one person — look for patterns across sessions.
3. **Think in systems:** which action triggers it, how the system responds, which layer of the Game Map is broken.
4. **Group & triage:** by pillar and severity → **Critical / Important / Nice-to-have** (parking lot). Fixes estimated at >1 day → prototype spike first.
5. **Decision log:** Problem · Proposed change · Owner · Deadline · Pillar served · How to validate in the next test.
6. Turn each decision into a ticket (add to the project backlog if the user agrees; important decisions → DECISIONS.md) and call the appropriate skill: UX → `gd-ux-audit`, numbers → `gd-economy-balance`, story → `gd-narrative-design`, features → `gd-feature-spec`/`/gd-feature-audit`.

#### Taste and style choices
Choosing between art styles, UI looks or names is a taste judgment. Collect it with **blind scoring by people** (the owner, then a few target players): show the options side by side on one page without labels or the author's preference, score each 1–10, and keep the page so the result can be read back. Use AI scoring only to drop broken candidates before the people see them.

#### Insight → Action (applies to EVERY analysis)
Pattern ("skips dialogue after 10s") → ask why → check context (onboarding or endgame) → hypothesis → next step (try a shortened version) → track impact.

An analysis is only actionable if it answers at least one of: *what to change, what to keep, what to test, what to cut/postpone, what is likely to break/delight*. Final test: **can it be written as a sprint ticket?** If not → it's still commentary.

Data warning: a few people on Discord, gut feeling, streamer opinions, an 8-person test = *signal*, not *data*. Correlation ≠ causation.

#### Suggested cadence
Monday build + test · Wednesday decide · Friday implement.

#### Checklist
- [ ] Goal ≤ 2 sentences
- [ ] Build number + changelog shared
- [ ] Capture checked beforehand
- [ ] Triaged within 48 hours
- [ ] Every action tied to a pillar
- [ ] Next test scheduled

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

Adapted from minh190902/gd-skills, file skills/gd-playtest/SKILL.md, at commit 8bd7579eebf4. Licence: MIT. Copyright mignh. See LICENSE.txt or the repo's licenses/ folder.
