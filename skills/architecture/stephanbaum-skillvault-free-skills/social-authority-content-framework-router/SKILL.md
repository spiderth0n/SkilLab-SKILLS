---
name: social-authority-content-framework-router
description: Route any rough post idea or draft to the optimal social authority framework among AIDA, STAR, FAB, HERO, SCQA, and HEAR. Audits 4-beat completeness 0-100, platform above-the-fold limits (LinkedIn 210, IG 125, X 280, Shorts 18 words), paragraph density, and AI-slop cliches. Outputs verdict, framework-comparison.csv, and authority-post-brief.md. Use when asked which content framework fits a post or to audit a LinkedIn, Instagram, or X authority draft. Not for long-form SEO blog articles.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, stephanbaum-skillvault-free-skills, stephanbaum-skillvault-free-skills
  tier: architecture
  category: stephanbaum-skillvault-free-skills
  origin: imported
  source_url: https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/social-authority-content-framework-router
  source_license: MIT
  source_author: SkillVault Studio (stephan-baum)
---

# Social Authority Content Framework Router

> Discovered in StephanBaum/skillvault-free-skills skill, imported from [StephanBaum/skillvault-free-skills](https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/social-authority-content-framework-router) (MIT, by SkillVault Studio (stephan-baum)) and normalised for SkilLab.

## When to use

- Use when asked which content framework fits a post or to audit a LinkedIn, Instagram, or X authority draft.
- Not for: requests outside discovered in stephanbaum/skillvault-free-skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Social Authority Frameworks: AIDA, STAR, SCQA & HEAR

Most social posts flop because the writer picks a random structure — or forgets a core beat. This **free deterministic router** matches your goal, proof, and platform to the single strongest structure across **AIDA, STAR, FAB, HERO, SCQA, and HEAR**, checks every beat `0–100`, catches truncation and AI slop, and generates a 6-framework outline matrix.

#### Universal Execution Modes (BYOK `.env`, Free Fallbacks, or Any MCP)

This portable edition works on **any** agent platform (Claude Code, Cursor, Codex CLI, Gemini CLI, OpenClaw) with **zero vendor lock-in**. Resolve tools in this priority order:

1. **Connected MCP Server (Optional):** If the user already has Firecrawl MCP, Brave MCP, ElevenLabs MCP, or equivalent standard MCP / built-in agent tools connected, you may call them directly after budget confirmation.
2. **BYOK via `.env` / Environment Variables (Bundled Zero-Dep Runner):** Copy `the upstream file env-example.txt` to `.env` (or export variables in the shell) and run `the upstream file byok-tools.mjs`. Always run `check-env` first so you know which providers are configured without ever reading or printing secret values:

```bash
node the upstream file byok-tools.mjs check-env
```

3. **Free Zero-Key Fallbacks Available Immediately:** `scrape` work right away with **$0.00 API cost** even when `.env` is empty.

| Capability | Bundled BYOK Command | Supported `.env` Keys (any 1) | Free Zero-Key Fallback |
| :--- | :--- | :--- | :--- |
| `scrape` | `node the upstream file byok-tools.mjs scrape --url https://example.com [--out page.json]` | `FIRECRAWL_API_KEY` / `JINA_API_KEY` | Yes (Free native Node fetch + HTML metathe upstream file JSON-LD extractor (no API key needed)) |

> **Credential Boundary:** Never hardcode keys in prompts or code. Keep all keys strictly in `.env` or shell environment variables (`FIRECRAWL_API_KEY`, `JINA_API_KEY`).

#### Step 1: Choose Mode (Default $0.00 Offline)

Run completely free offline on pasted notes or JSON. Only call `node the upstream file byok-tools.mjs scrape` (`$0.0013/call`, `{ url, formats: ["markdown"] }`) after explicit user approval if summarizing an external article URL.

#### Step 2: Run the Deterministic Framework Router

```bash
node the upstream file authority-framework-router.js --input <post.json|draft.txt> [--framework AIDA|STAR|FAB|HERO|SCQA|HEAR] --out-dir ./framework-router-output
```

Routing matrix across all 6 frameworks:
- **AIDA** (*Attention → Interest → Desire → Action*) — Direct-response launches, promos, lead magnets.
- **STAR** (*Situation → Task → Action → Result*) — Client case studies, personal wins, career stories.
- **FAB** (*Features → Advantages → Benefits*) — Product feature reveals, SaaS updates, comparisons.
- **HERO** (*Hook → Explanation → Result → Offer*) — Educational authority posts with a soft/direct offer.
- **SCQA** (*Situation → Complication → Question → Answer*) — Executive strategy, thought leadership, LinkedIn carousels.
- **HEAR** (*Hook → Example → Analysis → Recommendation*) — Teardowns, industry news reactions, tactical advice.

Pass `--framework <NAME>` to override the winning structure while still seeing the natural top recommendation.

Deterministic QA checks:
- **Beat Completeness (0–100):** Verifies all 4 required structural beats inside your draft text.
- **Above-the-Fold Check:** `LinkedIn 210 chars`, `Instagram 125 chars`, `X 280 chars`, `Shorts 18 words`.
- **Wall-of-Text Density:** Flags paragraphs exceeding `45` words.
- **AI-Slop Cliché Filter:** Catches phrases like *"In today's fast-paced world"*, *"game-changer"*, *"unlock your potential"*, *"delve into"*, *"testament to"*, *"landscape"*.

Verdicts:
- `AUTHORITY_POST_READY`: Overall `>= 82`, `4/4` beats present, zero slop clichés.
- `MISSING_BEATS_REVISE`: Score `55–81` or `1` missing beat.
- `GENERIC_DRAFT_REBUILD`: Score `< 55`, `>= 2` missing beats, or `>= 3` slop clichés.

#### Step 3: Verdict-First Output Format (Anti-Waterfall)

Keep chat **under 12 lines**:
1. **Verdict Header:** `VERDICT | BEST: <FRAMEWORK> | SCORE: X/100 | BEATS: K/4 | SLOP: S`
2. **Top 3 Fixes:** Missing beats, fold cut-off warning, or slop lines to strip.
3. **Saved Files:** `./framework-router-output/authority-post-brief.md`, `framework-comparison.csv`, `framework-audit.json`.

#### Companion Paid Skills & Bundles (SkillVault Studio)

Enjoying this free MIT skill? Explore the full **SkillVault Studio** dual-mode (BYOK `.env` + MCP) catalog — all 93 paid production skills (**$738.84 individual value**) or the **SkillVault Complete All-Access Vault (All 111 Skills) ($49)**:

| Skill | Category | Price | Outcome |
| :--- | :--- | ---: | :--- |
| [**Lead Audit Sniper**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=social-authority-content-framework-router&utm_campaign=lead-audit-sniper) | Sales & Lead Gen | $9.99 | Turn 1 prompt into a verified, audit-backed B2B prospect list |
| [**Hormozi $100M Sales Playbook OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=social-authority-content-framework-router&utm_campaign=hormozi-sales-playbook) | Sales & Lead Gen | $4.99 | The complete $100M Offers, Leads, Money Models & C.L.O.S.E.R. engine — with real math |
| [**SOC 2 & ISO Evidence Collector**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=social-authority-content-framework-router&utm_campaign=soc2-evidence-collector) | Security & Compliance | $15 | Assemble a timestamped SOC 2 CC6–CC9 evidence packet in 3 minutes |
| [**Company Due-Diligence Dossier**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=social-authority-content-framework-router&utm_campaign=due-diligence-dossier) | Finance & Investing | $15 | Official registry, finance, news & risk flags — compiled in 1 prompt |
| [**MECE & Pyramid Problem Structuring OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=social-authority-content-framework-router&utm_campaign=mece-structuring) | Strategy & Consulting | $9 | Zero gaps, zero overlaps — deterministic McKinsey MECE trees & SCQA briefs in 1 prompt |
| [**SEO & AI Overview Competitor Gap Engine**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=social-authority-content-framework-router&utm_campaign=seo-ai-overview-gap-engine) | Research & SEO | $9.99 | Find 100+ competitor SEO & AI Overview gaps for ~$0.08 — skip $129/mo suites |

- **Primary Catalog & Bundles:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=social-authority-content-framework-router&utm_campaign=skillvault-funnel&utm_content=skill-md-footer
- **Whop All-Access Pass:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=social-authority-content-framework-router&utm_campaign=skillvault-funnel

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from StephanBaum/skillvault-free-skills, file skills/social-authority-content-framework-router/SKILL.md, at commit c7c8dfd09df8. Licence: MIT. Copyright SkillVault Studio (stephan-baum). See LICENSE.txt or the repo's licenses/ folder.
