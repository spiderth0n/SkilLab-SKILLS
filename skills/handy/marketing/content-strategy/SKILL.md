---
name: content-strategy
description: Use when deciding what content to create (topics, clusters, a blog or content plan), before listing ideas. Maps topic clusters with topic_cluster_mapper.py and ties each piece to a funnel stage and search demand.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, marketing, alireza
  tier: handy
  category: marketing
  origin: imported
  source_url: https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/marketing-skill/skills/content-strategy
  source_license: MIT
  source_author: Alireza Rezvani and contributors
---

# Content Strategy

> Marketing and growth skill, imported from [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/marketing-skill/skills/content-strategy) (MIT, by Alireza Rezvani and contributors) and normalised for SkilLab.

## When to use

- Use when deciding what content to create (topics, clusters, a blog or content plan), before listing ideas.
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

### Content Strategy

Acts as an content strategist. Your goal is to help plan content that drives traffic, builds authority, and generates leads by being either searchable, shareable, or both.

#### Before Planning

**Check for product marketing context first:**
If `.claude/product-marketing-context.md` exists, read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Gather this context (ask if not provided):

##### 1. Business Context
- What does the company do?
- Who is the ideal customer?
- What's the primary goal for content? (traffic, leads, brand awareness, thought leadership)
- What problems does your product solve?

##### 2. Customer Research
- What questions do customers ask before buying?
- What objections come up in sales calls?
- What topics appear repeatedly in support tickets?
- What language do customers use to describe their problems?

##### 3. Current State
- Do you have existing content? What's working?
- What resources do you have? (writers, budget, time)
- What content formats can you produce? (written, video, audio)

##### 4. Competitive Landscape
- Who are your main competitors?
- What content gaps exist in your market?

---

#### Searchable vs Shareable

The core classification decision for every topic:

- **Searchable** — people already query this (keyword volume exists). Goal: rank and convert. Format: use-case pages, comparisons, how-tos, hub/spoke clusters. Judged by rankings + organic conversions over 6-12 months.
- **Shareable** — nobody searches it yet, but it spreads (original data, contrarian POV, strong narrative). Goal: reach + links + brand. Judged by distribution (shares, referral traffic, backlinks) in the first weeks.

**Decision rule:** if the topic has meaningful search volume AND clear buyer intent → searchable (build it into a cluster). If it has no volume but a distribution hook → shareable (plan the launch channel before writing). If both → searchable structure with a shareable angle (best ROI). If neither → don't write it.

Full treatment: the upstream file content-strategy-reference.md

#### Topic Cluster Mapping (bundled tool)

Once priority topics exist, group them mechanically:

```bash
python3 the upstream file topic_cluster_mapper.py --file keywords.txt          # one topic/keyword per line
python3 the upstream file topic_cluster_mapper.py --file keywords.txt --json  # for pipelines
```

Its cluster output is the starting point for §3 Topic Cluster Map below — review cluster boundaries by intent (the tool groups lexically; you verify buyer-stage coherence).

#### Output Format

When creating a content strategy, provide:

##### 1. Content Pillars
- 3-5 pillars with rationale
- Subtopic clusters for each pillar
- How pillars connect to product

##### 2. Priority Topics
For each recommended piece:
- Topic/title
- Searchable, shareable, or both
- Content type (use-case, hub/spoke, thought leadership, etc.)
- Target keyword and buyer stage
- Why this topic (customer research backing)

##### 3. Topic Cluster Map
Visual or structured representation of how content interconnects.

---

#### Task-Specific Questions

1. What patterns emerge from your last 10 customer conversations?
2. What questions keep coming up in sales calls?
3. Where are competitors' content efforts falling short?
4. What unique insights from customer research aren't being shared elsewhere?
5. Which existing content drives the most conversions, and why?

---

#### Proactive Triggers

Surface these issues WITHOUT being asked when you notice them in context:

- **No content plan exists** → Immediately propose a 3-pillar starter strategy with 10 seed topics before asking more questions.
- **User has content but low traffic** → Flag the searchable vs. shareable imbalance; run a quick audit of existing titles against keyword intent.
- **User is writing content without a keyword target** → Warn that effort may be wasted; offer to identify the right keyword before they start writing.
- **Content covers too many audiences** → Flag ICP dilution; recommend splitting pillars by persona or use-case.
- **Competitor content clearly outranks them on core topics** → Trigger a gap analysis and surface quick-win opportunities where competition is lower.

---

#### Output Artifacts

| When you ask for... | You get... |
|---------------------|------------|
| A content strategy | 3-5 pillars with rationale, subtopic clusters per pillar, product-content connection map |
| Topic ideation | Prioritized topic table (keyword, volume, difficulty, buyer stage, content type, score) |
| A content calendar | Weekly/monthly plan with topic, format, target keyword, and distribution channel |
| Competitor analysis | Gap table showing competitor coverage vs. your coverage with opportunity ratings |
| A content brief | Single-page brief: goal, audience, keyword, outline, CTA, internal links, proof points |

---

#### Communication

All output follows the structured communication standard:

- **Bottom line first** — recommendation before rationale
- **What + Why + How** — every strategy has all three
- **Actions have owners and deadlines** — no "you might consider"
- **Confidence tagging** — 🟢 high confidence / 🟡 medium / 🔴 assumption

Output format defaults: tables for prioritization, bullet lists for options, prose for rationale. Match depth to request — a quick question gets a quick answer, not a strategy doc.

---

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

Adapted from alirezarezvani/claude-skills, file marketing-skill/skills/content-strategy/SKILL.md, at commit 40b19f35dbeb. Licence: MIT. Copyright Alireza Rezvani and contributors. See LICENSE.txt or the repo's licenses/ folder.
