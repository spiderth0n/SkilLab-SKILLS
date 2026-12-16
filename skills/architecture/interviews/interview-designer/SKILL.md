---
name: interview-designer
description: 'Devises structured interviews for a role: competencies, interview loop, behavioural and technical questions with follow-ups, system-design prompts, scoring rubrics with anchored levels, and interviewer guidance to reduce bias. Use when the user needs an interview plan, question set or scorecard for hiring.'
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, interviews, interviews, hiring, rubric
  tier: architecture
  category: interviews
  origin: original
---

# Interview Designer

> Interview design skill. Original work in SkilLab-SKILLS, MIT licence. Flagship template: copy its structure when writing new skills.

## When to use

- Use when the user needs an interview plan, question set or scorecard for hiring a role.
- Not for: requests outside interview design. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Confirm the role, level, team, must-have competencies and how many interview rounds are available.
2. Map competencies to rounds so each is assessed at least once and none more than twice.
3. Write questions per round: behavioural (STAR), technical or case, and follow-up probes.
4. Write a scoring rubric with anchored descriptions for each level (1-4) per competency.
5. Add interviewer guidance: timing, note-taking, bias checks, legal no-go topics.
6. Offer a take-home, a debrief template or calibration examples next.

## Expert guidance

### Loop design

| Round | Length | Competencies | Format |
| --- | --- | --- | --- |
| Recruiter screen | 30 min | motivation, logistics | conversation |
| Technical deep-dive | 60 min | domain depth, problem solving | past project walkthrough |
| System design | 60 min | architecture, trade-offs | whiteboard prompt |
| Behavioural | 45 min | collaboration, ownership | STAR questions |
| Hiring manager | 45 min | role fit, growth | conversation |

### Anchored rubric (example competency: trade-off reasoning)

| Score | Anchor |
| --- | --- |
| 1 | Picks a solution without alternatives |
| 2 | Names alternatives but not their costs |
| 3 | Compares options on 2-3 criteria and chooses with reasons |
| 4 | Frames criteria from requirements, quantifies, and plans how to revisit the choice |

### Question craft

- Behavioural: "Tell me about a time you had to push back on a deadline. What did you do, and what happened?" Probes: "What would you do differently?"
- System design (senior backend): "Design a rate limiter for a public API serving 50k requests per second." Probes on consistency, storage, failure modes.
- Avoid trivia and brain-teasers; every question must map to a competency.

### Fairness and legality

- Same core questions for every candidate at a level; score independently before the debrief.
- Never ask about age, marital status, religion, pregnancy, health or other protected characteristics.
- Offer accommodations on request.

### Edge cases

- Junior roles: replace system design with a guided pairing exercise.
- Panel shortage: combine behavioural and hiring-manager rounds but keep separate scores.
- Executive roles: add a stakeholder panel and reference checks with a structured script.

## Failure modes this skill guards against

- **unanchored-scoring**: Rubrics say 'good' or 'strong' without observable anchors. Write behaviour-based anchors for each score.
- **illegal-questions**: Questions touch protected characteristics. Keep every question tied to a job competency; flag and remove others.
- **coverage-gaps**: Some competencies are never assessed, others assessed repeatedly. Map competencies to rounds before writing questions.
- **trivia-questions**: Brain-teasers or trivia that predict nothing. Use work-sample, behavioural and design questions.
- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.

## Example output

The response follows this shape:

~~~text
Summary: A 5-round loop for a Senior Backend Engineer covering 6 competencies, with 12 questions and an anchored 1-4 rubric.
Interview plan:
| Round | Competencies |
| Technical deep-dive | domain depth, problem solving |
| System design | architecture, trade-offs |
| Behavioural | collaboration, ownership |
Sample question: "Design a rate limiter for a public API at 50k requests per second." Probes: consistency, storage, failure modes.
Rubric (trade-offs): 1 no alternatives | 2 names alternatives | 3 compares and chooses with reasons | 4 quantifies and plans to revisit.
Next options:
1. Write the debrief template
2. Draft a take-home exercise
3. Create calibration examples for interviewers
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
