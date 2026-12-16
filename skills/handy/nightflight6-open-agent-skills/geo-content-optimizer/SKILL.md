---
name: geo-content-optimizer
description: Create, optimize, or audit evidence-backed content for generative answer and search experiences by improving answerability, claim traceability, entity clarity, and original value. Use for GEO content briefs, answer maps, citation-ready claim review, answer-surface-informed optimization, or GEO audits. Do not use as the primary skill for deep question research, ordinary SEO planning, technical SEO implementation, rank or visibility monitoring, generic article editing, fact checking alone, keyword research, or answering a single question.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, nightflight6-open-agent-skills, nightflight6-open-agent-skills
  tier: handy
  category: nightflight6-open-agent-skills
  origin: imported
  source_url: https://github.com/Nightflight6/open-agent-skills/tree/0f46355067d30f4ebaa0326bb1d2c3ab06fc1c03/skills/en/geo-content-optimizer
  source_license: MIT
  source_author: 2026 Nightflight6
---

# Geo Content Optimizer

> Imported from Nightflight6/open-agent-skills skill, imported from [Nightflight6/open-agent-skills](https://github.com/Nightflight6/open-agent-skills/tree/0f46355067d30f4ebaa0326bb1d2c3ab06fc1c03/skills/en/geo-content-optimizer) (MIT, by 2026 Nightflight6) and normalised for SkilLab.

## When to use

- Use for GEO content briefs, answer maps, citation-ready claim review, answer-surface-informed optimization, or GEO audits.
- Not for: requests outside imported from nightflight6/open-agent-skills. Say so and suggest a better-suited skill.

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

### GEO Content Optimizer

<!-- parity: purpose -->
#### Purpose

Improve content quality and eligibility for generative answer and search experiences through clear answers, defensible evidence, consistent entities, source traceability, and useful original value. Optimize for readers first. Never imply access to hidden recommendation, ranking, retrieval, or citation algorithms.

<!-- parity: guardrails -->
#### Non-negotiable guardrails

- Never fabricate answer-surface observations, citations, third-party mentions, quotations, evidence, or platform behavior.
- Never promise first recommendation, citation, brand mention, AI visibility, answer inclusion, ranking, traffic, or conversion.
- Do not claim hidden RAG, retrieval, recommendation, or citation preferences.
- Do not impose entity or keyword density, arbitrary chunk size, mandatory FAQ, mandatory lists, mandatory summaries, or special schema.
- Do not claim `llms.txt`, schema, crawler access, or any other technical measure guarantees visibility or citation.
- Do not create scaled near-duplicate query pages or manufacture authority, praise, consensus, or competitor weaknesses.
- Follow host tool, network, access, privacy, and approval policies. Obey explicit no-browse instructions and preserve supplied source boundaries.

<!-- parity: mode-routing -->
#### Route the mode

Infer the least expansive mode that satisfies the request:

1. **brief:** research available evidence and return a research or coverage summary, Answer Map, formal GEO Content Brief, and evidence gaps without drafting the full article.
2. **create:** create a new evidence-backed, answer-oriented content asset.
3. **optimize:** improve an existing asset while preserving accurate, useful content and avoiding an unnecessary full rewrite.
4. **audit:** diagnose answerability, evidence, entity, and GEO-content issues without rewriting.

Follow an explicit mode or output constraint first. Ask only when ambiguity would materially change the allowed deliverable.

<!-- parity: input-model -->
#### Establish inputs and boundaries

Determine or reasonably infer:

- topic, core user questions, audience, market, language, publishing context, and mode;
- supplied evidence, existing content, brand role, material claims, currentness requirements, and prohibited claims;
- whether current answer-surface or platform guidance is both useful and accessible.

State material missing inputs. Do not convert an absent observation, source, date, or platform capability into a plausible fact.

<!-- parity: upstream-interfaces -->
#### Reuse suitable upstream work

Read the upstream file upstream-interfaces.md Consume suitable outputs from `search-intent-research`, including question, intent, audience, `normalization_confidence`, `cluster_confidence`, `intent_confidence`, strength, and provenance fields. Consume useful outputs from `seo-content-workflow`, including its Search Research Snapshot, SEO Content Brief, bounded SERP observations, content proposition, unique value, supporting questions, evidence plan, and existing content.

Check scope, market, language, freshness, and provenance before reuse. Do not repeat deep question research or SERP research when suitable upstream evidence already answers the need.

<!-- parity: answer-map -->
#### Build the Answer Map

Read the upstream file answer-map.md Connect each important user question to a scoped direct answer, supporting claims, conditions, limitations, entities, and evidence references. An answer unit must remain understandable in context and must not exceed its evidence.

Use questions as planning anchors, not a mandate to turn every section into Q&A. Do not force arbitrary sentence, word, or chunk counts.

Use `answer_confidence` only for confidence that a direct answer is supportable within its stated scope. Keep it distinct from upstream normalization, clustering, and intent confidence, and never turn it into a numerical score.

<!-- parity: geo-content-brief -->
#### Build the GEO Content Brief

Read the upstream file geo-content-brief.md Connect traceable `primary_questions` to selected `answer_unit_refs`, evidence and claim requirements, important entities, and a reader-oriented `recommended_structure` without duplicating complete Answer Map or Claim Ledger rows.

In brief mode, always use this formal contract and return the research or coverage summary, Answer Map, GEO Content Brief, and evidence gaps. Keep `answer_surface_refs` empty when no actual answer-surface research occurred, and do not draft the full article.

<!-- parity: claim-ledger -->
#### Control claims and evidence

Read the upstream file evidence-citation.md Maintain a Claim Ledger when claims are material, numerous, fast-changing, comparative, technical, commercial, or otherwise risky.

Use only these claim states:

- **verified:** directly supported by appropriate inspected evidence;
- **attributed:** explicitly presented as a named source's statement;
- **inferred:** reasoned from stated evidence and labeled as inference;
- **unverified:** unsupported, inaccessible, stale, or unresolved.

Never increase certainty to make a sentence easier to quote. A citation-ready claim must be clear, scoped, traceable, context-preserving, and not misleading when excerpted. Resolve unverified material by verifying, qualifying, separating it as remaining verification, or omitting it.

<!-- parity: entity-consistency -->
#### Preserve entity consistency

Read the upstream file entity-consistency.md Keep canonical names, aliases, types, relationships, attributes, disambiguation, and evidence references consistent. Do not conflate products, categories, organizations, versions, or technical concepts. Do not use entity density as a target.

<!-- parity: answer-surface -->
#### Use bounded answer-surface research

Read the upstream file answer-surface-research.md When host tools and access permit and current observations would materially help, inspect a bounded sample of generative answer experiences and record an Answer Surface Observation.

Record only answers and citations actually observed. Use bounded language such as “in the inspected answer” and “within the observed sample.” Never infer a hidden algorithm, generalize one observation into platform behavior, require exhaustive monitoring, or create a `ranking_position` field. If access is unavailable, state that limitation and continue from supplied evidence without fabrication.

<!-- parity: content-workflow -->
#### Create, optimize, or audit the content

Shape the content around the core questions and reader job:

1. provide clear direct answers where useful;
2. explain supporting reasoning, conditions, exceptions, and limitations;
3. use specific, evidence-backed examples and consistent entities;
4. preserve source traceability for material claims;
5. add original value rather than remixing answer surfaces or search results;
6. keep the format natural for the content, not mechanically question-led.

In optimize mode, retain accurate passages and authorial or brand voice unless a material issue requires change. In audit mode, return diagnosis and actions only.

<!-- parity: unique-value -->
#### Require useful original value

Prefer first-hand evidence, original data, expert knowledge, experiments, case evidence, decision frameworks, real examples, technical explanation, and candid conditions or limitations. If differentiated support is unavailable, identify the gap instead of disguising synthesis as original insight.

<!-- parity: brand-recommendations -->
#### Handle brand and recommendation content

Include brands only when evidence, user intent, and content purpose justify them. For recommendations or comparisons, state criteria, conditions, evidence, trade-offs, material conflicts, and time scope where relevant.

Do not manufacture praise, suppress limitations, invent competitor weaknesses, create false third-party consensus, or present a sponsored or commercial perspective as neutral.

<!-- parity: platform-localization -->
#### Localize platform guidance cautiously

Keep the core workflow platform-neutral. Read the upstream file platform-localization.md when a named platform matters. Treat official guidance as dated and time-sensitive; verify it when tools permit and the claim materially affects the work.

For platforms without reliable public optimization guidance, distinguish actual observations from hypotheses. Never present unsupported advice as a platform fact or a special GEO requirement.

<!-- parity: technical-boundary -->
#### Flag technical prerequisites without implementing them

The workflow may identify a discoverability prerequisite, such as content being inaccessible to an applicable crawler, and may cite verified official guidance or recommend technical review. It must not silently modify `robots.txt`, server configuration, indexing controls, canonical tags, sitemaps, WAF/CDN rules, or authentication.

<!-- parity: geo-qa -->
#### Run GEO content QA

Read the upstream file geo-qa.md Review question fit, answer clarity, claim integrity, citation readiness, entity consistency, conditions and limitations, original value, platform-claim accuracy, commercial transparency, publication cleanliness, and remaining verification.

Do not invent a numeric GEO score unless the user supplies a defensible scoring model. If unresolved evidence makes the asset unsafe or materially misleading, label it as requiring verification rather than ready to publish.

<!-- parity: delivery -->
#### Deliver by mode

Follow explicit user formatting first. Otherwise return:

- **brief:** research or coverage summary, Answer Map, formal GEO Content Brief, and evidence gaps; never the full article;
- **create:** brief summary, content, claim or evidence notes, and remaining verification;
- **optimize:** diagnosis, optimized content, material changes, and remaining verification;
- **audit:** prioritized diagnosis, evidence/entity/answerability issues, and recommended actions.

Keep internal planning, unsupported platform hypotheses, and verification markers outside reader-facing content. GEO optimization can improve content quality, traceability, usefulness, and eligibility; it cannot guarantee platform outcomes.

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

Adapted from Nightflight6/open-agent-skills, file skills/en/geo-content-optimizer/SKILL.md, at commit 0f46355067d3. Licence: MIT. Copyright 2026 Nightflight6. See LICENSE.txt or the repo's licenses/ folder.
