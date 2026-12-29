---
name: eu-us-company-kyb-checker
description: Use when the user asks to verify a European or US company against official government registries (KYB), check EU VAT VIES numbers, detect dissolved or newly formed shell entities, confirm a counterparty's legal standing before onboarding or invoicing, or generate a KYB verification register via BYOK .env company registry CLI, free SEC EDGAR fallback, or any connected KYB MCP.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, stephanbaum-skillvault-free-skills, stephanbaum-skillvault-free-skills
  tier: coding
  category: stephanbaum-skillvault-free-skills
  origin: imported
  source_url: https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/eu-us-company-kyb-checker
  source_license: MIT
  source_author: SkillVault Studio (stephan-baum)
---

# EU Us Company Kyb Checker

> Discovered in StephanBaum/skillvault-free-skills skill, imported from [StephanBaum/skillvault-free-skills](https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/eu-us-company-kyb-checker) (MIT, by SkillVault Studio (stephan-baum)) and normalised for SkilLab.

## When to use

- Use when the user asks to verify a European or US company against official government registries (KYB), check EU VAT VIES numbers, detect dissolved or newly formed shell entities, confirm a counterparty's legal standing before on.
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

### EU & US Official Company KYB Checker

Verify whether a prospect, vendor, SaaS customer, or agency partner is an active, legitimately registered entity across US Secretary of State and European commercial registers—powered by **free Corpo API register search** via BYOK .env or any connected MCP and a deterministic KYB scoring script.

#### Universal Execution Modes (BYOK `.env`, Free Fallbacks, or Any MCP)

This portable edition works on **any** agent platform (Claude Code, Cursor, Codex CLI, Gemini CLI, OpenClaw) with **zero vendor lock-in**. Resolve tools in this priority order:

1. **Connected MCP Server (Optional):** If the user already has Firecrawl MCP, Brave MCP, ElevenLabs MCP, or equivalent standard MCP / built-in agent tools connected, you may call them directly after budget confirmation.
2. **BYOK via `.env` / Environment Variables (Bundled Zero-Dep Runner):** Copy `the upstream file env-example.txt` to `.env` (or export variables in the shell) and run `the upstream file byok-tools.mjs`. Always run `check-env` first so you know which providers are configured without ever reading or printing secret values:

```bash
node the upstream file byok-tools.mjs check-env
```

3. **Free Zero-Key Fallbacks Available Immediately:** `company` work right away with **$0.00 API cost** even when `.env` is empty.

| Capability | Bundled BYOK Command | Supported `.env` Keys (any 1) | Free Zero-Key Fallback |
| :--- | :--- | :--- | :--- |
| `company` | `node the upstream file byok-tools.mjs company --query "Acme Corp" [--jurisdiction us_de] [--out company.json]` | `OPENCORPORATES_API_TOKEN` / `COMPANIES_HOUSE_API_KEY` / `APOLLO_API_KEY` / `SEC_USER_AGENT` | Yes (Free public OpenCorporates/SEC EDGAR company lookup (optional key raises rate limits)) |

> **Credential Boundary:** Never hardcode keys in prompts or code. Keep all keys strictly in `.env` or shell environment variables (`OPENCORPORATES_API_TOKEN`, `COMPANIES_HOUSE_API_KEY`, `APOLLO_API_KEY`, `SEC_USER_AGENT`).

#### Standalone Execution Map (BYOK .env, Free Fallbacks, or Standard MCP)

| Step | Purpose | BYOK .env / standard MCP tools | Typical Cost |
| :--- | :--- | :--- | :--- |
| Register Coverage | Check supported countries/states & fields | `node the upstream file byok-tools.mjs company` | **Free ($0.00)** |
| Official Search | Search official business registers by name or reg ID | `node the upstream file byok-tools.mjs company` | **Free ($0.00)** |
| Official Profile | Pull full legal standing, status & incorporation date | `node the upstream file byok-tools.mjs company` | ~$0.065/call |
| KYB Verify | Official register cross-verification verdict | `node the upstream file byok-tools.mjs company` | ~$0.065/call |
| EU VAT VIES | Validate EU VAT ID status & registered entity name | `node the upstream file byok-tools.mjs company` | ~$0.065/call |
| Fast VAT Fallback | Cross-check VAT format & VIES status | `node the upstream file byok-tools.mjs company` | ~$0.0281/call |

> Failed tool calls via BYOK / local CLI cost **$0.00**. `the upstream file kyb-risk-check.js` runs 100% locally offline with zero external network calls.

#### Inputs to Collect (Smart Defaults Supported)

Infer defaults when given a short prompt:
1. **Company name(s)** or **registration number / EU VAT ID**
2. **Jurisdiction hint** (optional, e.g., `de`, `gb`, `us_de`, `fr`)
3. **Mode** (`free-search` default, `full-kyb`, or `dry-run` on `the upstream file sample-kyb.json` at **$0.00**)

#### Step 1: Mandatory Pre-Spend Budget Receipt

Before calling any paid verification tool (`node the upstream file byok-tools.mjs company`, `.profile`, `.vat.verify`, `node the upstream file byok-tools.mjs company`), present this receipt and wait for explicit approval:

| Tier | Scope | Tools Called | Est. Cost |
| :--- | :--- | :--- | ---: |
| **Tier 0 (Free — Default)** | Coverage check + official register search + deterministic KYB card | `node the upstream file byok-tools.mjs company` & `.search` + Node scorer | **$0.00** |
| **Tier 1 (Recommended — 1 Entity)** | Official register profile + KYB verify + EU VAT VIES check | `.profile` + `.verify` + `.vat.verify` | **~$0.13 – $0.20** |
| **Tier 2 (Batch Onboarding — 5 Entities)** | Full profile + VAT check across up to 5 vendors | Up to 10 paid verification calls | **~$0.45 – $0.75** |

Ask: *"Reply **Tier 0** (Free), **Tier 1 (~$0.19)**, or **Tier 2 (~$0.65)** to proceed."*

#### Step 2: $0.00 Dry-Run Sample Test (Optional)

Run the bundled deterministic engine against the included 4-entity sample fixture at $0.00 cost:

```bash
node the upstream file kyb-risk-check.js --input the upstream file sample-kyb.json --out-dir ./kyb-check-output --as-of 2026-11-22
```

#### Step 3: Query Official Business Registers

1. Call `node the upstream file byok-tools.mjs company` if jurisdiction availability needs confirmation, then run `node the upstream file byok-tools.mjs company` (**Free**) with the exact legal name or registration number.
2. If Tier 1+ is approved, enrich each candidate with `node the upstream file byok-tools.mjs company` or `node the upstream file byok-tools.mjs company`, and validate any supplied EU VAT ID via `node the upstream file byok-tools.mjs company` (or `node the upstream file byok-tools.mjs company`).
3. Save normalized entity records into `kyb-raw.json` with fields: `tradingName`, `legalName`, `registrationNumber`, `jurisdiction`, `status`, `incorporationDate`, `vatNumber`, `vatStatus`, `address`, and `sourceUrl`. Never invent dates or registration IDs—use `Unconfirmed` if missing.

#### Step 4: Deterministic KYB Scoring & Verification Card

Read `the upstream file kyb-jurisdiction-checklist.md` and `the upstream file kyb-card-template.md`, then run:

```bash
node the upstream file kyb-risk-check.js --input kyb-raw.json --out-dir ./kyb-check-output
```

Review `./kyb-check-output/kyb-register.csv`, `./kyb-check-output/kyb-verification-card.md`, and `./kyb-check-output/kyb-report.json`, and summarize every `HOLD` or `REVIEW` flag clearly for the operator.

#### Example Session

- **Prompt:** `"Run a quick EU KYB & VAT check on Example Robotics GmbH (DE319482710) before we sign their vendor agreement."`
- **Execution:** Runs free `node the upstream file byok-tools.mjs company` → presents Tier 1 receipt → confirms active Handelsregister status & valid VIES VAT → runs `node the upstream file kyb-risk-check.js` → delivers timestamped `PASS` verification card (96/100 score).

#### Verdict-First Output (Anti-Waterfall Rule)

Always open your chat reply with a crisp **Verdict Summary** (<= 10 lines — never dump raw registry payloads or JSON into chat):
- **KYB Clearance Verdict** (`PASS`, `MANUAL REVIEW`, or `HIGH RISK`) + legal entity status & jurisdiction.
- **Top 3 Registry & Sanctions Checks** (official registration ID, active standing, officer/UBO & sanctions flags).
- **Missing Verification Steps** (any manual registry docs still needed before onboarding).
- **Saved Artifact Paths** pointing to `./kyb-check-output/` (`kyb-register.csv`, KYB card report, and summary JSON).

#### Known Limitations & Boundaries

- Automated KYB checks summarize public registry & VIES data for operational onboarding triage; this skill does **not** perform regulated AML/KYC sanctions screening or replace licensed legal/compliance advice.
- Requires **Node.js >= 20** for `the upstream file kyb-risk-check.js`.

#### Companion Paid Skills & Bundles (SkillVault Studio)

Enjoying this free MIT skill? Explore the full **SkillVault Studio** dual-mode (BYOK `.env` + MCP) catalog — all 93 paid production skills (**$738.84 individual value**) or the **SkillVault Complete All-Access Vault (All 111 Skills) ($49)**:

| Skill | Category | Price | Outcome |
| :--- | :--- | ---: | :--- |
| [**Lead Audit Sniper**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=eu-us-company-kyb-checker&utm_campaign=lead-audit-sniper) | Sales & Lead Gen | $9.99 | Turn 1 prompt into a verified, audit-backed B2B prospect list |
| [**Hormozi $100M Sales Playbook OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=eu-us-company-kyb-checker&utm_campaign=hormozi-sales-playbook) | Sales & Lead Gen | $4.99 | The complete $100M Offers, Leads, Money Models & C.L.O.S.E.R. engine — with real math |
| [**SOC 2 & ISO Evidence Collector**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=eu-us-company-kyb-checker&utm_campaign=soc2-evidence-collector) | Security & Compliance | $15 | Assemble a timestamped SOC 2 CC6–CC9 evidence packet in 3 minutes |
| [**Company Due-Diligence Dossier**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=eu-us-company-kyb-checker&utm_campaign=due-diligence-dossier) | Finance & Investing | $15 | Official registry, finance, news & risk flags — compiled in 1 prompt |
| [**MECE & Pyramid Problem Structuring OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=eu-us-company-kyb-checker&utm_campaign=mece-structuring) | Strategy & Consulting | $9 | Zero gaps, zero overlaps — deterministic McKinsey MECE trees & SCQA briefs in 1 prompt |
| [**SEO & AI Overview Competitor Gap Engine**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=eu-us-company-kyb-checker&utm_campaign=seo-ai-overview-gap-engine) | Research & SEO | $9.99 | Find 100+ competitor SEO & AI Overview gaps for ~$0.08 — skip $129/mo suites |

- **Primary Catalog & Bundles:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=eu-us-company-kyb-checker&utm_campaign=skillvault-funnel&utm_content=skill-md-footer
- **Whop All-Access Pass:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=eu-us-company-kyb-checker&utm_campaign=skillvault-funnel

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

Adapted from StephanBaum/skillvault-free-skills, file skills/eu-us-company-kyb-checker/SKILL.md, at commit c7c8dfd09df8. Licence: MIT. Copyright SkillVault Studio (stephan-baum). See LICENSE.txt or the repo's licenses/ folder.
