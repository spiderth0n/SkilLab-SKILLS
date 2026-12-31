---
name: gd-game-analysis
description: Deconstructs a reference game, store page, video, review set or open-source repo into actionable lessons - core loop, systems, economy, UX and FTUE, narrative, monetization, market fit, side-by-side comparison. Use when the user shares a game to study, asks what we can learn from it, or researches competitors.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, minh190902-gd-skills, minh190902-gd-skills
  tier: coding
  category: minh190902-gd-skills
  origin: imported
  source_url: https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-game-analysis
  source_license: MIT
  source_author: mignh
---

# Gd Game Analysis

> Discovered in minh190902/gd-skills skill, imported from [minh190902/gd-skills](https://github.com/minh190902/gd-skills/tree/8bd7579eebf4773cdf7adb751827686de9a5776f/skills/gd-game-analysis) (MIT, by mignh) and normalised for SkilLab.

## When to use

- Use when the user shares a game to study, asks what we can learn from it, or researches competitors.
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

### GD Game Analysis

The purpose is not to summarize someone else's game, but to **extract decisions for our own game**. Every analysis ends with recommendations that can become tickets, tied to the pillars of the target project.

#### When not to use
- Market numbers for positioning and pricing only (no design lessons) → `/gd-go-to-market` §A.
- Laying out one of our screens from genre conventions: this skill supplies the references, `gd-ux-audit` makes the call.

#### Process

##### 1. Define the question & target project
Which of our games is the analysis for? What is the specific question ("how do they handle long-term consequences?", "how do they keep the economy tight?")? Read `PROJECT.md` in the target game's design dir (convention in `gd-core`).

##### 2. Gather sources — choose the right lens
| Lens | Gives insight into | How |
|---|---|---|
| Play / watch gameplay | Behavior | Note repeated actions, stopping points, hesitation, emotions, immersion breaks |
| Reviews (Steam, store, Reddit) | Emotion | Tag: pacing, feedback, economy, tone, expectations. Negative reviews are often the most valuable |
| MDA | Cause and effect | Mechanics → Dynamics → Aesthetics (8 kinds of fun: Challenge, Fantasy, Narrative, Discovery, Expression, Fellowship, Submission, Sensation) |
| AERM | Business sustainability | Acquisition, Engagement, Retention, Monetization |
| Diagrams | Systems | Mind map, decision/state flowchart, resource flow diagram |
| Source code (open-source repo) | Implementation | Read the main loop, data model, how consequences are stored & read |

Use WebSearch/WebFetch for store pages, wikis and reviews; use the Explore agent for large repos.

##### 3. 7 questions for analyzing any game
1. What does the player do most of the time? (core loop — draw it as Action → Feedback → Progress)
2. Which systems reinforce or break the loop?
3. Where and how does the game teach?
4. When does tension rise/fall, and why?
5. Which feedback is memorable, satisfying, or confusing?
6. How do theme, mechanics and pacing connect?
7. Would you keep playing, and what pulls you back?

##### 4. Feature breakdown (for features worth learning from)
Purpose · Core fit · Mental model · Feedback · Failure modes · Scalability · System hooks. *Understand why it works, in what context, for whom* — don't copy features without their context.

##### 5. Comparison (when there are ≥2 games)
Compare **systems and outcomes, not feature lists**, across 7 dimensions: Core loop · Cognitive load · Progression · Onboarding · Emotional hook · Monetization · Presentation. Ask: what constraints do they share? How do they solve the same problem differently? What is absent, and why? Intent vs impact?

Red flags of lazy comparison: copying because a competitor has it; undefined "polished"; copying a hit while dropping its context; comparing across genres/budgets without nuance; comparing visuals only.

##### 6. Turn it into action for the target project
For each lesson:
| Lesson | Evidence (source) | Applies to (our system/file) | Proposed change | Pillar | Effort | Risk |
Classify: **Apply now / Experiment (prototype) / Note (not a fit right now, and why)**. At most ~5–7 prioritized recommendations — few but solid.

##### 7. Output
Save to `<game_root>/the upstream file analysis<game-kebab>.md` (or repo-level `the upstream file analysis` if the analysis is shared across several games) following the upstream file deconstruction.md Put the "Key takeaways" section and the action table **at the top** of the file. When the reference shares our genre, add its signature moves to the Defaults of our `ORIGINALITY.md` (`gd-originality` Workflow B), so later ideas are checked against them.

#### Checklist
- [ ] Clear analysis question & target project
- [ ] Analyzes systems, does not just list features
- [ ] Knows *why* it works, and for whom
- [ ] Covers emotion and UX, not just mechanics
- [ ] Every recommendation has evidence, is tied to our files/systems, and can become a ticket
- [ ] States explicitly what is deliberately *not* applied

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

Adapted from minh190902/gd-skills, file skills/gd-game-analysis/SKILL.md, at commit 8bd7579eebf4. Licence: MIT. Copyright mignh. See LICENSE.txt or the repo's licenses/ folder.
