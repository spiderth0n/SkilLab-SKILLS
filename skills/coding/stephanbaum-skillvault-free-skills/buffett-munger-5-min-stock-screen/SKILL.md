---
name: buffett-munger-5-min-stock-screen
description: Run a fast 5-minute Warren Buffett and Charlie Munger 10-point stock and moat screen directly in chat with zero setup, API keys, or terminal needed. Checks Circle of Competence, 5 durable moat sources, Owner Earnings quality, Debt-to-Earnings safety, ROE/ROIC hurdle, quick fair multiple and 30% Margin of Safety buy-below price, and top 3 Munger inversion failure flags. Use when the user asks to quickly screen a stock, check a moat, spot value traps, or do a Buffett/Munger sniff test. Educational only; not registered investment advice.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, stephanbaum-skillvault-free-skills, stephanbaum-skillvault-free-skills
  tier: coding
  category: stephanbaum-skillvault-free-skills
  origin: imported
  source_url: https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/buffett-munger-5-min-stock-screen
  source_license: MIT
  source_author: SkillVault Studio (stephan-baum)
---

# Buffett Munger 5 Min Stock Screen

> Discovered in StephanBaum/skillvault-free-skills skill, imported from [StephanBaum/skillvault-free-skills](https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/buffett-munger-5-min-stock-screen) (MIT, by SkillVault Studio (stephan-baum)) and normalised for SkilLab.

## When to use

- Use when the user asks to quickly screen a stock, check a moat, spot value traps, or do a Buffett/Munger sniff test.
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

### Buffett & Munger 5-Minute Stock & Moat Screener

Kill mediocre ideas and hidden value traps in **5 minutes flat** — before you spend hours buried in 10-K filings. Runs **100% in pure chat at $0.00** with zero setup, zero API keys, and zero required permissions.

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

Ask for missing basics only if the user gave zero numbers; otherwise run immediately with stated assumptions and return one sharp **Verdict First** (never dump walls of text).

##### Gate 0: Circle of Competence ("Too Hard" Pile)
Can you explain in **one plain sentence** how this business makes money and what it will look like in 10 years? If **No**, stop immediately and return `KILL_TOO_HARD_OR_TRAP`.

##### The 10-Point Buffett & Munger Quick Scorecard (1 point each)
1. **Simple, predictable business model** (understands unit economics & customer lock-in).
2. **Pricing power** (can raise prices 5%+ without losing core customers).
3. **At least 2 moat sources** (switching costs, network effects, cost scale, brand, or regulatory license).
4. **High return on capital** (5-year avg ROE or ROIC >= 15% without heavy leverage).
5. **Real cash earnings** (Free Cash Flow / Owner Earnings >= 80% of Net Income).
6. **Conservative balance sheet** (Total Debt <= 4× annual Owner Earnings / Net Income).
7. **Low capital intensity** (Maintenance CapEx <= 35% of Operating Cash Flow).
8. **Aligned management** (insider ownership or disciplined buybacks/dividends, no serial dilution).
9. **No fatal Munger inversion risk** (no existential tech obsolescence, single-customer cliff, or fraud red flag).
10. **Sensible price with Margin of Safety** (current price <= 70% of conservative fair value).

##### Quick Fair Value & 30% Margin of Safety Estimate
- Estimate **Owner Earnings** = `Net Income + D&A − Maintenance CapEx` (fallback: `Free Cash Flow`).
- Apply conservative multiple:
  - Low-moat / flat growth: **10×**
  - Solid moat / steady growth: **15×**
  - Elite compounder (score >= 8/10, ROIC >= 20%): **20×**
- **30% Margin of Safety Buy-Below Price** = `(Owner Earnings × Fair Multiple + Net Cash − Total Debt) ÷ Diluted Shares × 0.70`.

##### Verdict Thresholds
- **`INVESTIGATE_DEEP`** — Score **>= 8/10**, Gate 0 passed, Debt <= 4×, no fatal inversion flag.
- **`WATCHLIST_WAIT`** — Score **6–7/10** (good business, too pricey or 1–2 fixable flags).
- **`KILL_TOO_HARD_OR_TRAP`** — Score **<= 5/10**, Gate 0 failed, Debt > 6×, or fatal inversion risk.

#### Step 2: Verdict-First Output Format (<= 12 Lines in Chat)

1. **VERDICT:** `INVESTIGATE_DEEP` | `WATCHLIST_WAIT` | `KILL_TOO_HARD_OR_TRAP` (**Score: X/10**)
2. **Moat & Cash Quality:** Primary moat source + Owner Earnings / Net Income ratio `%`
3. **Quick Price Band:** Est. Fair Value vs. **30% Buy-Below Price** vs. Current Price
4. **Top 3 Munger Inversion Failure Flags:** Concrete ways this bet loses permanent capital
5. **Next Step:** Deep-dive or move on.

> *Ready to go deeper on an `INVESTIGATE_DEEP` winner?* Load **Warren Buffett 20-Slot Punch Card Advisor** (10-year Owner Earnings DCF + live Nasdaq financials), **Charlie Munger Inversion & 25-Bias Decision Advisor**, or **Wealth Legends Board: 9 Billionaire Advisors OS** (full 9-legend council vote).

#### Optional Offline Batch Script (Node.js >= 20)

If the user has a terminal and wants repeatable JSON/Markdown scoring over local fixtures:

```bash
node the upstream file buffett-quick-screen.js --input the upstream file sample-input.json --out-dir ./buffett-screen-output
```

#### Guardrails & Disclaimer

- **Zero paid tool calls ($0.00 default):** Never invent live stock prices or financial figures; mark user-provided vs. assumed inputs explicitly. Always require explicit user confirmation before any external fetch or file write.
- **Independent educational tool only:** Inspired by publicly published books and shareholder letters. Not affiliated with Warren Buffett, Charlie Munger, or Berkshire Hathaway, and **NOT registered investment, fiduciary, or tax advice**.

#### Companion Paid Skills & Bundles (SkillVault Studio)

Enjoying this free MIT skill? Explore the full **SkillVault Studio** dual-mode (BYOK `.env` + MCP) catalog — all 93 paid production skills (**$738.84 individual value**) or the **SkillVault Complete All-Access Vault (All 111 Skills) ($49)**:

| Skill | Category | Price | Outcome |
| :--- | :--- | ---: | :--- |
| [**Lead Audit Sniper**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=buffett-munger-5-min-stock-screen&utm_campaign=lead-audit-sniper) | Sales & Lead Gen | $9.99 | Turn 1 prompt into a verified, audit-backed B2B prospect list |
| [**Hormozi $100M Sales Playbook OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=buffett-munger-5-min-stock-screen&utm_campaign=hormozi-sales-playbook) | Sales & Lead Gen | $4.99 | The complete $100M Offers, Leads, Money Models & C.L.O.S.E.R. engine — with real math |
| [**SOC 2 & ISO Evidence Collector**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=buffett-munger-5-min-stock-screen&utm_campaign=soc2-evidence-collector) | Security & Compliance | $15 | Assemble a timestamped SOC 2 CC6–CC9 evidence packet in 3 minutes |
| [**Company Due-Diligence Dossier**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=buffett-munger-5-min-stock-screen&utm_campaign=due-diligence-dossier) | Finance & Investing | $15 | Official registry, finance, news & risk flags — compiled in 1 prompt |
| [**MECE & Pyramid Problem Structuring OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=buffett-munger-5-min-stock-screen&utm_campaign=mece-structuring) | Strategy & Consulting | $9 | Zero gaps, zero overlaps — deterministic McKinsey MECE trees & SCQA briefs in 1 prompt |
| [**SEO & AI Overview Competitor Gap Engine**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=buffett-munger-5-min-stock-screen&utm_campaign=seo-ai-overview-gap-engine) | Research & SEO | $9.99 | Find 100+ competitor SEO & AI Overview gaps for ~$0.08 — skip $129/mo suites |

- **Primary Catalog & Bundles:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=buffett-munger-5-min-stock-screen&utm_campaign=skillvault-funnel&utm_content=skill-md-footer
- **Whop All-Access Pass:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=buffett-munger-5-min-stock-screen&utm_campaign=skillvault-funnel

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

Adapted from StephanBaum/skillvault-free-skills, file skills/buffett-munger-5-min-stock-screen/SKILL.md, at commit c7c8dfd09df8. Licence: MIT. Copyright SkillVault Studio (stephan-baum). See LICENSE.txt or the repo's licenses/ folder.
