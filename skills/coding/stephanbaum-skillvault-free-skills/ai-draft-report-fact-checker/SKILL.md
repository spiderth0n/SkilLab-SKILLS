---
name: ai-draft-report-fact-checker
description: Audit AI-written business reports, investor pitch decks, newsletters, and whitepapers for hallucinated statistics, numeric drift, stale years, broken or placeholder links, and misquoted sources. Classifies atomic claims, computes a 0-100 Trust Score and publish verdict (SAFE_TO_PUBLISH, REVISE_BEFORE_SENDING, DO_NOT_PUBLISH), and writes claims-ledger.csv, fact-check-report.md, and fact-audit.json. Use when the user asks to fact-check a draft, verify AI-generated stats, audit a pitch deck, or catch fake links before publishing. Not for peer-reviewed BibTeX formatting or legal opinions.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, stephanbaum-skillvault-free-skills, stephanbaum-skillvault-free-skills
  tier: coding
  category: stephanbaum-skillvault-free-skills
  origin: imported
  source_url: https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/ai-draft-report-fact-checker
  source_license: MIT
  source_author: SkillVault Studio (stephan-baum)
---

# AI Draft Report Fact Checker

> Discovered in StephanBaum/skillvault-free-skills skill, imported from [StephanBaum/skillvault-free-skills](https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/ai-draft-report-fact-checker) (MIT, by SkillVault Studio (stephan-baum)) and normalised for SkilLab.

## When to use

- Use when the user asks to fact-check a draft, verify AI-generated stats, audit a pitch deck, or catch fake links before publishing.
- Not for: requests outside discovered in stephanbaum/skillvault-free-skills. Say so and suggest a better-suited skill.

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

### AI Draft, Pitch Deck & Report Fact-Checker

Catch hallucinated numbers, dead URLs, outdated benchmarks, and misquoted reports **before a client, investor, or reader catches them for you**. Runs free offline on pasted evidence or verifies live via optional BYOK / MCP managed Tavily tools.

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
| `search` | `node the upstream file byok-tools.mjs search --query "keyword" [--limit 10] [--out serp.json]` | `BRAVE_API_KEY` / `SERPER_API_KEY` / `SERPAPI_API_KEY` / `TAVILY_API_KEY` | Requires key or MCP |
| `scrape` | `node the upstream file byok-tools.mjs scrape --url https://example.com [--out page.json]` | `FIRECRAWL_API_KEY` / `JINA_API_KEY` | Yes (Free native Node fetch + HTML metathe upstream file JSON-LD extractor (no API key needed)) |

> **Credential Boundary:** Never hardcode keys in prompts or code. Keep all keys strictly in `.env` or shell environment variables (`BRAVE_API_KEY`, `SERPER_API_KEY`, `SERPAPI_API_KEY`, `TAVILY_API_KEY`, `FIRECRAWL_API_KEY`, `JINA_API_KEY`).

#### Step 1: Choose Verification Mode & Confirm Spend First

Always default to the cheapest verified path and **request explicit user approval before any paid BYOK API or connected MCP tool call**:

1. **Offline / Dry-Run Audit ($0.00 — Default for drafts with existing sources or sample runs):**
   Run `the upstream file report-fact-audit-engine.js` directly on structured claim JSON or `the upstream file sample-input.json`.
2. **Live Web Research Verification (`$0.0104/call`):**
   Quote and confirm before calling `node the upstream file byok-tools.mjs search` with `body: { input, model: "mini", citation_format: "numbered" }` to check disputed stats, named reports, and recent market figures across multiple web sources.
3. **Live Cited URL Extraction (`$0.0208 per 10 URLs`):**
   Quote and confirm before calling `node the upstream file byok-tools.mjs scrape` with `body: { urls: [...], query, format: "markdown" }` to confirm every cited link resolves and contains the claimed quote or number.

> **Smart defaults:** Extract the top 5–10 highest-risk numeric or named-source claims first. Assume reference year `2026` unless the user specifies otherwise.

#### Step 2: Run the Deterministic Fact Audit Engine

Save normalized claims and verification evidence to JSON and execute:

```bash
node the upstream file report-fact-audit-engine.js --input <claims.json> --out-dir ./fact-check-output --ref-year 2026
```

Deterministic checks enforced (see `the upstream file hallucination-and-source-rubric.md`):
- **Claim Risk Typing:** `HIGH_RISK_STAT`, `NAMED_SOURCE_CLAIM`, `UNLINKED_SUPERLATIVE`, `OUTDATED_YEAR`.
- **Numeric Drift (`CONTRADICTED_NUMBER`):** Flags `> 10%` relative delta between claimed and verified number, or unit mismatch (e.g., `%` vs `x` vs `$B`).
- **Freshness Check (`STALE_DATA`):** Flags figures dated `>= 3` years behind `--ref-year` unless marked evergreen/historical.
- **Link Integrity (`BROKEN_OR_PLACEHOLDER_LINK`):** Flags HTTP `>= 400`, `fetchFailed: true`, or placeholder URLs (`example.com`, `tbd`, `localhost`).
- **Quote Fidelity (`MISQUOTED_SOURCE`):** Checks whether claimed quoted phrases appear inside the retrieved `sourceExcerpt`.
- **Trust Score (0–100) & Verdict:**
  - `SAFE_TO_PUBLISH`: Trust Score `>= 85`, zero critical contradictions, zero broken links.
  - `REVISE_BEFORE_SENDING`: Trust Score `55–84` or stale/unlinked claims requiring edits.
  - `DO_NOT_PUBLISH`: Trust Score `< 55`, or any `CONTRADICTED_NUMBER`, `BROKEN_OR_PLACEHOLDER_LINK`, or `MISQUOTED_SOURCE`.

#### Step 3: Verdict-First Output Format (Anti-Waterfall)

Keep chat **under 12 lines** and lead with the decision:

1. **Verdict Header:** `VERDICT | TRUST SCORE: X/100 | VERIFIED: A/N | CRITICAL FIXES: K`
2. **Top 3 Findings:** One crisp bullet per highest-severity claim with exact drafted figure vs verified figure (or error code).
3. **Saved Files:** `./fact-check-output/fact-check-report.md`, `claims-ledger.csv`, and `fact-audit.json`.
4. **Honesty Line:** State clearly which claims were verified live vs. offline/unchecked. Never fabricate missing URLs or numbers.

#### Companion Paid Skills & Bundles (SkillVault Studio)

Enjoying this free MIT skill? Explore the full **SkillVault Studio** dual-mode (BYOK `.env` + MCP) catalog — all 93 paid production skills (**$738.84 individual value**) or the **SkillVault Complete All-Access Vault (All 111 Skills) ($49)**:

| Skill | Category | Price | Outcome |
| :--- | :--- | ---: | :--- |
| [**Lead Audit Sniper**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=ai-draft-report-fact-checker&utm_campaign=lead-audit-sniper) | Sales & Lead Gen | $9.99 | Turn 1 prompt into a verified, audit-backed B2B prospect list |
| [**Hormozi $100M Sales Playbook OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=ai-draft-report-fact-checker&utm_campaign=hormozi-sales-playbook) | Sales & Lead Gen | $4.99 | The complete $100M Offers, Leads, Money Models & C.L.O.S.E.R. engine — with real math |
| [**SOC 2 & ISO Evidence Collector**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=ai-draft-report-fact-checker&utm_campaign=soc2-evidence-collector) | Security & Compliance | $15 | Assemble a timestamped SOC 2 CC6–CC9 evidence packet in 3 minutes |
| [**Company Due-Diligence Dossier**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=ai-draft-report-fact-checker&utm_campaign=due-diligence-dossier) | Finance & Investing | $15 | Official registry, finance, news & risk flags — compiled in 1 prompt |
| [**MECE & Pyramid Problem Structuring OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=ai-draft-report-fact-checker&utm_campaign=mece-structuring) | Strategy & Consulting | $9 | Zero gaps, zero overlaps — deterministic McKinsey MECE trees & SCQA briefs in 1 prompt |
| [**SEO & AI Overview Competitor Gap Engine**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=ai-draft-report-fact-checker&utm_campaign=seo-ai-overview-gap-engine) | Research & SEO | $9.99 | Find 100+ competitor SEO & AI Overview gaps for ~$0.08 — skip $129/mo suites |

- **Primary Catalog & Bundles:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=ai-draft-report-fact-checker&utm_campaign=skillvault-funnel&utm_content=skill-md-footer
- **Whop All-Access Pass:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=ai-draft-report-fact-checker&utm_campaign=skillvault-funnel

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

Adapted from StephanBaum/skillvault-free-skills, file skills/ai-draft-report-fact-checker/SKILL.md, at commit c7c8dfd09df8. Licence: MIT. Copyright SkillVault Studio (stephan-baum). See LICENSE.txt or the repo's licenses/ folder.
