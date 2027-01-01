---
name: business-storytelling
description: Builds business and brand stories with setup, tension and resolution, tailored for executives, customers, boards and teams, including data stories, product and strategy narratives. Use when the user says tell the story, narrative for executives, data story or pitch story.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/rade-nugroho/Agentic-Enteprises-Skill/tree/526df1c1377ee392ce2448c370d597c42da75402/storytelling
  source_license: MIT
  source_author: daemon
---

# Business Storytelling

> Storytelling and creative writing skill, imported from [rade-nugroho/Agentic-Enteprises-Skill](https://github.com/rade-nugroho/Agentic-Enteprises-Skill/tree/526df1c1377ee392ce2448c370d597c42da75402/storytelling) (MIT, by daemon) and normalised for SkilLab.

## When to use

- Use when the user says tell the story, narrative for executives, data story, board presentation narrative or pitch story.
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

### Storytelling

#### When to Use

- Shape a **story spine** (setup → tension → resolution) for a decision, launch, or change
- Tailor the same facts into **executive**, **board**, **customer**, or **team** narratives
- Build a **data story** with honest framing, context, and uncertainty
- Draft **product** or **strategy** narratives that connect problem, choice, and proof
- Turn incidents or postmortems into **blameless, actionable** stories
- Explain **actuarial or insurance risk** to non-technical stakeholders without diluting rigor
- Outline **slide or visual narrative** flow (section purpose, not final design)
- Distill **key messages** (3–5 MECE bullets) aligned to one audience and one ask

#### When NOT to Use

- Reframe jargon or produce dual-audience briefs **without** building narrative arc → `cross-department-translation`
- Org-wide messaging hierarchy, launch/crisis **wording** packs, or comms cadence → `communication-lead`
- Issue trees, business cases, or steerCo **analysis** as the primary deliverable → `business-consultant`
- API docs, runbooks, tutorials, or information architecture → `tech-writer-researcher`
- Long-form creative fiction, screenplays, or character-driven prose
- Brand voice, campaign creative, or marketing copy **without** strategic narrative framing → route to marketing or brand skills if present; pair with `communication-lead` for approved external lines
- Legal contract language, regulatory filings, or compliance attestation narratives → `commercial-counsel`, `compliance-engineer`, `actuarial-consulting` as appropriate

#### Core Workflows

##### 1. Clarify audience, ask, and proof

Before drafting, lock:

| Field | Question |
|---|---|
| **Audience** | Who must understand, believe, or act? |
| **Ask** | One decision or behavior change |
| **Stakes** | What happens if they misunderstand? |
| **Proof** | Metrics, examples, quotes (verified only) |
| **Constraints** | Legal, competitive, or timing guardrails |

If the task is only vocabulary translation, route to `cross-department-translation`.

**See `the upstream file storytelling_scope_and_principles.md`.**

##### 2. Build the story spine

Use a single through-line:

1. **Setup** — context the audience already accepts
2. **Tension** — gap, risk, or opportunity (named clearly)
3. **Turn** — insight, decision, or intervention
4. **Resolution** — outcome, next step, or open question (honest)

Derive **3–5 key messages** from the spine; each message needs one proof point.

**See `the upstream file narrative_structure_and_arcs.md`.**

##### 3. Tune register and channel

Match depth, jargon, and tone to audience and medium (live talk, memo, deck, status page).

**See `the upstream file audience_and_register.md`.**

##### 4. Tell the data story

Lead with the **so what**; show trend and comparison; state uncertainty; avoid chartjunk narratives.

**See `the upstream file data_and_metrics_storytelling.md`.**

##### 5. Executive, board, and strategy stories

Pyramid the recommendation; separate **decision** from **appendix**; pre-empt predictable objections.

**See `the upstream file executive_board_and_strategy_stories.md`.**

##### 6. Incident, change, and actuarial narratives

Blameless incident arcs; change stories with empathy and timeline; risk stories with ranges and drivers—not false precision.

**See `the upstream file incident_change_and_actuarial_narratives.md`.**

#### Output standards

- One **primary ask** per story; secondary asks subordinate
- Plain language; define acronyms once per artifact
- No fabricated quotes, metrics, or causation
- Label estimates, scenarios, and confidence explicitly
- For slides: **section intent** + headline + 1–2 supporting bullets (not full visual design)
- Version and timestamp incident or crisis story drafts

#### When to load references

- **Scope, ethics, boundaries** → `the upstream file storytelling_scope_and_principles.md`
- **Arcs, spine, key messages** → `the upstream file narrative_structure_and_arcs.md`
- **Audience and register** → `the upstream file audience_and_register.md`
- **Metrics and charts as narrative** → `the upstream file data_and_metrics_storytelling.md`
- **Exec, board, strategy, pitch** → `the upstream file executive_board_and_strategy_stories.md`
- **Incident, change, actuarial risk** → `the upstream file incident_change_and_actuarial_narratives.md`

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

Adapted from rade-nugroho/Agentic-Enteprises-Skill, file storytelling/SKILL.md, at commit 526df1c1377e. Licence: MIT. Copyright daemon. See LICENSE.txt or the repo's licenses/ folder.
