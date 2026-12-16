---
name: workflow-score-to-target
description: Score work out of 10 against a clear rubric, then improve it round by round until every item reaches the target score the user named (for example 'get it to 8 out of 10', 'bring the full scope under 6 up to 6+'). Covers anchored rubrics, measurable criteria, independent or blind judging, before/after scorecards, and honest reporting of any request still short. Use whenever the user asks to score, rate, grade or judge something out of 10, names a target score, or asks 'what would make this a 9?'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/workflow/workflow-score-to-target
  source_license: MIT
  source_author: 2026 Meng To
---

# Workflow Score To Target

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/workflow/workflow-score-to-target) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user asks to score, rate, grade or judge something out of 10, names a target score, or asks "what would make this a 9?".
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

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

### Workflow: score to a target

The user sets quality bars as numbers:
- "score them out of 10. let's get them to 8 out of 10"
- "anything less than 6 out of 10, get them to 6+"
- "give it a score out of 10. get at least 8"
- "make it 8 or 9 out of 10"

The job isn't just the score; it's reaching the bar, proving it, and saying plainly where it falls short.

#### 1. Pin down the target and the items

- Restate the bar: the target (6, 8 or 9), and whether it applies to **every** item or the average. "Get them to 8" means every item reaches 8.
- List every item being scored: each skill, each weapon, each screen element, each object. Score them one by one, never as one blob.
- Name the benchmark the user judges against, such as the games or sites they compare to. A 7 means nothing without one.
- **A bar the user sets once is a standing rule for that kind of work.** Record it where future work will see it, such as project instructions, memory, or a test.

#### 2. Anchor the rubric before scoring

Write the scale down so scores mean the same every round. Default anchors:

| Score | Means |
|---|---|
| 10 | Best-in-class, something you'd study |
| 9 | Excellent: a trained eye finds almost nothing |
| 8 | Polished and intentional, only minor nits |
| 7 | Good, but a noticeable flaw |
| 6 | Acceptable: works and reads clearly, with visible rough edges |
| 5 | Mediocre: the idea is there, the execution distracts |
| 3–4 | Clearly broken or wrong in places |
| 1–2 | Barely works, or reads as something else |

Then break each item into 3–5 criteria, **0–2 points each**, so the total is out of 10 and every point has a reason. For example:

- **Animation:** weight and timing, body mechanics, final pose, props, context and variety.
- **A skill or spell:** its rules (a clear job of its own), the hover (shows where it lands and the numbers), the cast (its own pose, effect and sound), and what it leaves behind that you can see.
- **An object:** silhouette at play distance, material and detail, fitting its setting, readability.

Wherever a criterion can be measured, measure it. Examples:
- foot slide under 10% of travel speed;
- weapon clipping in millimetres;
- a 48% win rate over 40 seeds;
- a download of 28 MB.

Numbers stop the score drifting with mood.

#### 3. Score honestly from real evidence

- Score from renders, recordings or measurements of the actual thing, never from the code or from memory. Capture the state first; see the `workflow-progress-screenshots` skill.
- Score the baseline before changing anything. The before→after is the proof.
- **Judge independently when it matters.** Hand the captures to a fresh subagent that didn't do the work. Give it the rubric and benchmark, but not your hopes or the previous scores. Use two blind judges per item if you can, and take the lower score or reconcile the difference.
- Never round up to reach the bar. A 7.5 on an 8 bar is below the bar.

#### 4. Improve in rounds

1. Fix the lowest items first, and the criterion costing the most points in each.
2. Re-capture, and re-score only with the same rubric and judge setup.
3. Send a picture per round (the start and the result), with the score moving: for example, "Hollow Keeper 3 → 6 → 8".
4. Stop when every item meets the bar, or when an item plateaus because of something outside the task (a model limit, an art asset, a performance budget). Report that item as short, with the reason and what it would take.
5. Keep guardrails while climbing: don't trade away performance budgets, tests or other items' scores to raise one number. Note any trade-off you made.

#### 5. Lock it in

- Where the bar can be checked by a machine, add a test so it can't quietly regress. Examples: weapons out of bodies in seven poses, a skill has its own pose and card, win rate at least 90%.
- Save the scorecard in the project (for example `qa/<area>/README.md`), with the rubric, every item's before and after, the evidence, and the date. Future rounds start from it.

#### Report

Lead with the result: "All 49 now score 8 or better; 38 started below 8; the average rose from 6.7 to 8.1."

Then:

- **A table:** item, before → after, and the main fault fixed (or the reason it's still short). See `the upstream file scorecard.md`.
- **How it was scored:** the rubric, the benchmark, who judged (you, an independent subagent, or blind judges), and from what evidence.
- **Where it isn't perfect:** items at or just over the bar with known nits, and anything still below.
- **The pictures:** before and after per item, or per round.
- Say that scores are judgements. Say which criteria were measured, and label captures honestly.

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

Adapted from MengTo/Skills, file agent-skills/workflow/workflow-score-to-target/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
