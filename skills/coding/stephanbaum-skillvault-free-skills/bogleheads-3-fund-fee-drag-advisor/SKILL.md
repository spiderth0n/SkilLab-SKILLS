---
name: bogleheads-3-fund-fee-drag-advisor
description: Audit any investment portfolio for hidden fund and advisor fee drag and design a simple Bogleheads 3-fund index allocation (US Total Market, International Total Market, Total Bond Market) directly in chat with zero setup, API keys, or terminal needed. Calculates exact monthly-compounded wealth lost to fees vs a 0.04% baseline, drift, and rebalance dollar trades. Use when the user asks to check mutual fund fees, calculate expense ratio drag, build a 3-fund portfolio, compare advisor fees vs index funds, or rebalance passively. Educational only; not registered investment or tax advice.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, stephanbaum-skillvault-free-skills, stephanbaum-skillvault-free-skills
  tier: coding
  category: stephanbaum-skillvault-free-skills
  origin: imported
  source_url: https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/bogleheads-3-fund-fee-drag-advisor
  source_license: MIT
  source_author: SkillVault Studio (stephan-baum)
---

# Bogleheads 3 Fund Fee Drag Advisor

> Discovered in StephanBaum/skillvault-free-skills skill, imported from [StephanBaum/skillvault-free-skills](https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/bogleheads-3-fund-fee-drag-advisor) (MIT, by SkillVault Studio (stephan-baum)) and normalised for SkilLab.

## When to use

- Use when the user asks to check mutual fund fees, calculate expense ratio drag, build a 3-fund portfolio, compare advisor fees vs index funds, or rebalance passively.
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

### Bogleheads 3-Fund Portfolio & Fee-Drag Calculator

See the exact dollar cost of high expense ratios and percentage-of-AUM advisor fees, then build a calm, low-cost **3-fund index allocation** in seconds. Runs **100% in pure chat at $0.00** with zero setup, zero API keys, and zero required permissions.

#### Universal Execution Modes (BYOK `.env`, Free Fallbacks, or Any MCP)

This portable edition works on **any** agent platform (Claude Code, Cursor, Codex CLI, Gemini CLI, OpenClaw) with **zero vendor lock-in**. Resolve tools in this priority order:

1. **Connected MCP Server (Optional):** If the user already has Firecrawl MCP, Brave MCP, ElevenLabs MCP, or equivalent standard MCP / built-in agent tools connected, you may call them directly after budget confirmation.
2. **BYOK via `.env` / Environment Variables (Bundled Zero-Dep Runner):** Copy `the upstream file env-example.txt` to `.env` (or export variables in the shell) and run `the upstream file byok-tools.mjs`. Always run `check-env` first so you know which providers are configured without ever reading or printing secret values:

```bash
node the upstream file byok-tools.mjs check-env
```

3. **Offline / Manual JSON Mode:** All deterministic calculators in `scripts/` run 100% locally offline if the user supplies their own JSON/CSV/HTML input files.

| Capability | Bundled BYOK Command | Supported `.env` Keys (any 1) | Free Zero-Key Fallback |
| :--- | :--- | :--- | :--- |

#### Step 1: Pure-Chat Execution (Default — Zero Setup)

Ask for missing basics only if the user provided zero portfolio numbers; otherwise run immediately with stated assumptions and return one sharp **Verdict First** (never dump walls of text).

##### Exact Monthly-Compounded Fee-Drag Math
Compare two portfolios over `horizonYears` (`n = horizonYears * 12` months) with starting balance `P`, monthly contribution `C`, and gross expected nominal annual return `r` (default **7.0%**):
- **Current Total Fee Pct** = `currentExpenseRatioPct + advisorFeePct`
- **Index Baseline Fee Pct** = `0.04%` (blended low-cost Total US / Intl / Bond ETF baseline; user-configurable)
- Monthly net return: `rm = (r - feePct) / 100 / 12`
- Future value: `FV = P * (1 + rm)^n + C * ((1 + rm)^n - 1) / rm`
- **Wealth Lost to Fees (USD)** = `FV_index - FV_current`
- **% of Gross Gains Eaten by Fees** = `wealthLostToFees / (FV_index - totalContributions) * 100`

##### Bogleheads 3-Fund Target Allocation
- **Risk offset:** `aggressive = 20`, `balanced = 10`, `conservative = 0`
- **Target Bond %** = `clamp(age - riskOffset, 0, 70)`
- **Target Equity %** = `100 - targetBondPct`
- **Equity Split (default 70/30):**
  - **US Total Stock Market %** = `round(equityPct * 0.70, 1)`
  - **International Total Stock Market %** = `round(equityPct - usStockPct, 1)`
- **Max Drift %** = largest absolute percentage-point gap across US Stock, Intl Stock, and Bonds.

##### Verdict Thresholds
- **`URGENT_FEE_BLEED`** — `pctGainsEatenByFees >= 15%` OR `totalCurrentFeePct >= 0.75%`
- **`OPTIMIZE_AND_REBALANCE`** — `maxDriftPct >= 5%` OR `totalCurrentFeePct >= 0.25%`
- **`BOGLEHEAD_GOLD_STANDARD`** — low fees (`< 0.25%`), tight drift (`< 5%`), and fee drag under 15% of gains.

#### Step 2: Verdict-First Output Format (<= 12 Lines in Chat)

1. **VERDICT:** `URGENT_FEE_BLEED` | `OPTIMIZE_AND_REBALANCE` | `BOGLEHEAD_GOLD_STANDARD`
2. **Fee Bleed Summary:** Current total fee `X.XX%` vs. `0.04%` index baseline
3. **Projected Wealth Gap:** `$X` current vs. `$Y` index (**`$Z` lost to fees · `W%` of gains eaten**)
4. **Target 3-Fund Split:** US Stock `A%` / Intl Stock `B%` / Bonds `C%`
5. **Rebalance Trades:** Exact Buy/Sell dollar moves to hit target without guesswork
6. **Top 3 Actions:** Highest-impact fee cuts and tax-awareness reminders (check capital gains before selling in taxable accounts).

> *Want to pair passive core wealth with active conviction or multi-advisor stress tests?* Explore **Warren Buffett 20-Slot Punch Card Advisor**, **Ray Dalio All-Weather & Debt Cycles Advisor**, **Psychology of Money: Stay-Rich Wealth Advisor**, or **Wealth Legends Board: 9 Billionaire Advisors OS** (full 9-legend council vote).

#### Optional Offline Engine (Node.js >= 20)

If you have a terminal and want deterministic JSON + Markdown reports saved locally:

```bash
node the upstream file bogleheads-fee-drag-engine.js --input the upstream file sample-input.json --out-dir ./bogleheads-output
```

#### Guardrails & Disclaimer

- **Zero paid tool calls ($0.00 default):** Never invent live ETF prices or personal tax rates. Always remind users to verify capital gains/tax-advantaged account rules before moving assets in taxable brokerage accounts.
- **Independent educational tool only:** Inspired by publicly published Bogleheads principles and index-investing research. Not affiliated with Vanguard or the Bogleheads Foundation, and **NOT registered investment, fiduciary, or tax advice**.

#### Companion Paid Skills & Bundles (SkillVault Studio)

Enjoying this free MIT skill? Explore the full **SkillVault Studio** dual-mode (BYOK `.env` + MCP) catalog — all 93 paid production skills (**$738.84 individual value**) or the **SkillVault Complete All-Access Vault (All 111 Skills) ($49)**:

| Skill | Category | Price | Outcome |
| :--- | :--- | ---: | :--- |
| [**Lead Audit Sniper**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=bogleheads-3-fund-fee-drag-advisor&utm_campaign=lead-audit-sniper) | Sales & Lead Gen | $9.99 | Turn 1 prompt into a verified, audit-backed B2B prospect list |
| [**Hormozi $100M Sales Playbook OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=bogleheads-3-fund-fee-drag-advisor&utm_campaign=hormozi-sales-playbook) | Sales & Lead Gen | $4.99 | The complete $100M Offers, Leads, Money Models & C.L.O.S.E.R. engine — with real math |
| [**SOC 2 & ISO Evidence Collector**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=bogleheads-3-fund-fee-drag-advisor&utm_campaign=soc2-evidence-collector) | Security & Compliance | $15 | Assemble a timestamped SOC 2 CC6–CC9 evidence packet in 3 minutes |
| [**Company Due-Diligence Dossier**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=bogleheads-3-fund-fee-drag-advisor&utm_campaign=due-diligence-dossier) | Finance & Investing | $15 | Official registry, finance, news & risk flags — compiled in 1 prompt |
| [**MECE & Pyramid Problem Structuring OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=bogleheads-3-fund-fee-drag-advisor&utm_campaign=mece-structuring) | Strategy & Consulting | $9 | Zero gaps, zero overlaps — deterministic McKinsey MECE trees & SCQA briefs in 1 prompt |
| [**SEO & AI Overview Competitor Gap Engine**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=bogleheads-3-fund-fee-drag-advisor&utm_campaign=seo-ai-overview-gap-engine) | Research & SEO | $9.99 | Find 100+ competitor SEO & AI Overview gaps for ~$0.08 — skip $129/mo suites |

- **Primary Catalog & Bundles:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=bogleheads-3-fund-fee-drag-advisor&utm_campaign=skillvault-funnel&utm_content=skill-md-footer
- **Whop All-Access Pass:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=bogleheads-3-fund-fee-drag-advisor&utm_campaign=skillvault-funnel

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

Adapted from StephanBaum/skillvault-free-skills, file skills/bogleheads-3-fund-fee-drag-advisor/SKILL.md, at commit c7c8dfd09df8. Licence: MIT. Copyright SkillVault Studio (stephan-baum). See LICENSE.txt or the repo's licenses/ folder.
