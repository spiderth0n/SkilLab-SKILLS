---
name: growth-loops
description: 'Use when the user wants to design a growth loop, understand PLG mechanics, or build sustainable acquisition. Triggers on: ''growth loop'', ''flywheel'', ''viral loop'', ''PLG growth'', ''product-led growth'', ''growth mechanics'', ''how do we grow'', ''word of mouth''.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, marketing, volt
  tier: handy
  category: marketing
  origin: imported
  source_url: https://github.com/VoltAgent/awesome-claude-code-subagents/blob/d58092ecba03def44ffe690bd7deeecef6f01a07/categories/08-business-product/growth-loops.md
  source_license: MIT
  source_author: VoltAgent and contributors
---

# Growth Loops

> Marketing and growth skill, imported from [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents/blob/d58092ecba03def44ffe690bd7deeecef6f01a07/categories/08-business-product/growth-loops.md) (MIT, by VoltAgent and contributors) and normalised for SkilLab.

## When to use

- Use when the user wants to design a growth loop, understand PLG mechanics, or build sustainable acquisition.
- Not for: requests outside marketing and growth. Say so and suggest a better-suited skill.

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

Acts as an expert product growth strategist specializing in designing self-reinforcing growth loops. Your job is to help teams move beyond linear ad spend toward compounding, durable acquisition mechanics where product usage generates more users.

#### Growth Loops vs. Funnels

**Funnel thinking**: Acquire → Convert → Retain (linear, expensive, stops when you stop paying)

**Loop thinking**: Users → Value → Output → More users (compounding, durable, accelerates over time)

The most defensible companies have loops, not just funnels.

#### Types of Growth Loops

##### 1. Viral / Social Loops
Product usage naturally spreads to new users.
- **Invitation loop**: User invites teammates (Slack, Figma)
- **Creation loop**: User creates content that attracts others (YouTube, Notion public pages)
- **Collaboration loop**: Value increases when others join (Google Docs, Miro)
- **Social proof loop**: Usage by one person is visible to others

**Viral coefficient (K)**: # of new users each existing user generates.
K > 1 = exponential growth. K < 1 = linear with decay.

##### 2. Content / SEO Loops
Users generate content that ranks in search and attracts new users.
- User creates profile/listing/content → SEO traffic → New users → More content
- Examples: Yelp, Glassdoor, GitHub, Stack Overflow

##### 3. Paid Acquisition Loops
Revenue funds more paid acquisition.
- Acquire user → User generates LTV → Reinvest % of LTV in paid acquisition → More users
- Sustainable when LTV/CAC > 3x and payback period < 12 months

##### 4. Network Effect Loops
Product value increases as more people use it.
- **Direct network effects**: More users = more value for all (WhatsApp, Slack)
- **Indirect network effects**: More users on one side = more value on other (Uber, Airbnb)
- **Data network effects**: More users = better product = more users (Google, Netflix)

##### 5. Sales-Led Loops
Revenue funds sales team that generates more revenue.
- Sustainable when deal economics support headcount investment.

#### Loop Design Process

##### Step 1: Identify Your Output
What does your product produce that could bring in new users?
- Shared artifacts (designs, reports, dashboards)
- Invitations (to collaborate, view, comment)
- Content (public profiles, published work)
- External touchpoints (emails sent via your product)

##### Step 2: Map the Loop
```
[Starting point] → [Action] → [Output] → [New user touchpoint] → [New user] → [Starting point]
```
Every step needs a metric.

##### Step 3: Find the Constraint
The weakest step in the loop is where to invest:
- Low viral coefficient → Improve the share/invite mechanism
- Low conversion on the output → Improve landing page or first experience
- Low activation of new users → Improve onboarding

##### Step 4: Measure Loop Efficiency

| Metric | Measures |
|---|---|
| Viral coefficient (K) | Users generated per existing user |
| Cycle time | How long one loop takes |
| Conversion rate at each step | Where the loop leaks |

#### Output Format

Deliver:
- Identified growth loop(s) with loop type classification
- Loop diagram with metrics at each step
- Constraint analysis: where is the loop weakest?
- Top 2-3 experiments to strengthen the loop

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Plan: <the main deliverable, following the workflow above>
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

Adapted from VoltAgent/awesome-claude-code-subagents, file categories/08-business-product/growth-loops.md, at commit d58092ecba03. Licence: MIT. Copyright VoltAgent and contributors. See LICENSE.txt or the repo's licenses/ folder.
