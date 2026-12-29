---
name: meta-ad-library-spy
description: Use when the user asks to spy on competitor Facebook or Instagram ads, search the Meta Ad Library by brand or keyword, find longest-running winning ad hooks, analyze paid-social creative formats, or build an ad swipe file via BYOK .env search/scrape CLI, free native fh, or any connected Meta Ad Library MCP.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, stephanbaum-skillvault-free-skills, stephanbaum-skillvault-free-skills
  tier: coding
  category: stephanbaum-skillvault-free-skills
  origin: imported
  source_url: https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/meta-ad-library-spy
  source_license: MIT
  source_author: SkillVault Studio (stephan-baum)
---

# Meta AD Library Spy

> Discovered in StephanBaum/skillvault-free-skills skill, imported from [StephanBaum/skillvault-free-skills](https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/meta-ad-library-spy) (MIT, by SkillVault Studio (stephan-baum)) and normalised for SkilLab.

## When to use

- Use when the user asks to spy on competitor Facebook or Instagram ads, search the Meta Ad Library by brand or keyword, find longest-running winning ad hooks, analyze paid-social creative formats, or build an ad swipe file via BYO.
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

### Meta Ad Library Competitor Spy

Turn any competitor brand name, Facebook Page ID, or niche keyword into a ranked creative swipe file and hook matrix—powered by **free Meta Ad Library tools** via BYOK .env or any connected MCP and either **pure-agent in-chat scoring** (zero required installs) or the optional zero-dependency longevity Node script.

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

#### Standalone Execution Map (BYOK .env, Free Fallbacks, or Standard MCP)

| Step | Purpose | BYOK .env / standard MCP tools | Typical Cost |
| :--- | :--- | :--- | :--- |
| Search by Keyword | Pull live Meta Ad Library creatives by topic | `node the upstream file byok-tools.mjs search (or Meta Ad Library URL/JSON)` | **Free ($0.00)** |
| Brand Ad Lookup | Fetch active ads run by a Facebook Page ID | `node the upstream file byok-tools.mjs search (or brand Ad Library JSON)` | **Free ($0.00)** |
| Brand Page ID Resolve | Resolve company name to exact Page ID (optional) | `node the upstream file byok-tools.mjs search` | ~$0.0025/call |
| Full Brand Ads Fallback | Pull deep advertiser creative JSON (optional) | `node the upstream file byok-tools.mjs search` | ~$0.0025/call |
| Video Hook Transcript | Extract spoken script from winning video ads | `node the upstream file byok-tools.mjs scrape` | ~$0.0025/ad |
| Funnel Landing Scrape | Inspect destination advertorial / PDP angle | `node the upstream file byok-tools.mjs scrape` | ~$0.0065/page |

> Failed tool calls via BYOK / local CLI cost **$0.00**. All deterministic math in `the upstream file analyze-ad-swipe.js` runs 100% locally offline.

#### Inputs to Collect (Smart Defaults Supported)

Infer sensible defaults immediately if the user gives a short 1-line prompt:
1. **Target brand(s) or niche keyword** (e.g., `"Ridge Wallet"`, `"electrolyte powder"`, or Page ID)
2. **Country / Market** (default: `US`, or `DE` / `GB` / `ALL`)
3. **Max ads to analyze** (default: `30`; or pass `dry-run` to test `the upstream file sample-ads.json` at **$0.00**)

#### Step 1: Mandatory Pre-Spend Budget Receipt

Before calling any paid enrichment tool (`node the upstream file byok-tools.mjs search/scrape`, `node the upstream file byok-tools.mjs scrape`), present this exact budget receipt and wait for explicit user approval:

| Tier | Scope | Tools Called | Est. Cost |
| :--- | :--- | :--- | ---: |
| **Tier 0 (Free — Default)** | Dry-run fixture OR live Meta Ad Library search + longevity scoring | `node the upstream file byok-tools.mjs search (or Meta Ad Library URL/JSON)` / `.advertiser` + Node scorer | **$0.00** |
| **Tier 1 (Recommended)** | Tier 0 + Page ID resolution + top 5 winning video ad transcripts | + `scrapecreators` Page search & transcripts (up to 6 calls) | **~$0.02** |
| **Tier 2 (Full Funnel)** | Tier 1 + scrape top 5 winning landing pages / advertorials | + `node the upstream file byok-tools.mjs scrape` (up to 5 pages) | **~$0.05 – $0.08** |

Ask: *"Reply **Tier 0** (Free), **Tier 1 (~$0.02)**, or **Tier 2 (~$0.08)** to proceed."*

#### Step 2: $0.00 Dry-Run Sample Test (Optional)

To preview the exact output schema immediately with zero API calls, run:

```bash
node the upstream file analyze-ad-swipe.js --input the upstream file sample-ads.json --out-dir ./meta-ad-spy-output --as-of 2026-11-22
```

#### Step 3: Pull Live Meta Ad Library Data

1. Call `node the upstream file byok-tools.mjs search (or Meta Ad Library URL/JSON)` (for keyword/niche discovery) or `node the upstream file byok-tools.mjs search (or brand Ad Library JSON)` (when Page ID is known). If only a brand name is supplied and Tier 1+ is approved, resolve its Page ID via `node the upstream file byok-tools.mjs search` first.
2. Normalize pulled ad items into a JSON array (`ads-raw.json`) with fields: `adId`, `advertiser`, `headline`, `primaryText`, `cta`, `format` (`Video` / `Static` / `Carousel`), `startDate`, `isActive`, `landingUrl`, `platforms`, and optional `transcript`.
3. If Tier 1+ is approved, fetch spoken transcripts for the top 3–5 longest-running video ads via `node the upstream file byok-tools.mjs scrape`. If Tier 2 is approved, scrape top landing URLs via `node the upstream file byok-tools.mjs scrape`.

#### Step 4: Deterministic Ad-Longevity Ranking & Hook Clustering

Read `the upstream file ad-swipe-rubric.md` and `the upstream file swipe-brief-template.md`, then run the bundled zero-dependency Node engine:

```bash
node the upstream file analyze-ad-swipe.js --input ads-raw.json --out-dir ./meta-ad-spy-output
```

Inspect `./meta-ad-spy-output/winning-ads-ranked.csv`, `./meta-ad-spy-output/ad-swipe-brief.md`, and `./meta-ad-spy-output/summary.json`. Present the top 5 longest-running ads, dominant hook angle distribution, and 3 original test concepts inspired by (never copied from) the winning patterns.

#### Example Session

- **Prompt:** `"Check active Meta ads for pour-over coffee gear in the US and rank the top winning hooks."`
- **Execution:** Runs Tier 0 free `node the upstream file byok-tools.mjs search (or Meta Ad Library URL/JSON)` → writes `ads-raw.json` → executes `node the upstream file analyze-ad-swipe.js` → exports ranked CSV + swipe brief highlighting 90+ day evergreen creatives and top-converting Offer vs. Comparison hooks.

#### Verdict-First Output (Anti-Waterfall Rule)

Always open your chat reply with a crisp **Verdict Summary** (<= 10 lines — never dump raw Ad Library payloads or full tables into chat):
- **Evergreen Winners Found** (total active ads scanned + count running 60–90+ days).
- **Top 3 Proven Competitor Hooks & Angles** (advertiser, days live, core hook pattern, and counter-angle).
- **Immediate Creative Test Plan** (1 static + 2 video angles to shoot first).
- **Saved Artifact Paths** pointing to `./meta-ad-spy-output/` (`winning-ads-ranked.csv`, swipe brief, and JSON summary).

#### Known Limitations & Boundaries

- Meta Ad Library does **not** publish direct ROAS, CPA, or spend amounts for non-political ads; **days active** and creative variant count are used as objective survivorship proxies.
- **Zero required installs:** You can run the exact longevity & hook-angle ranking in chat without a terminal; **Node.js >= 20** is only needed if you want to batch-run `the upstream file analyze-ad-swipe.js` locally.
- Creative output is strictly for competitive inspiration and original testing—never duplicate trademarked copy, logos, or creator likenesses.

#### Recommended Companion Workflows (Standalone Packs)

Once you isolate a competitor's winning Meta ads, unlock the matching specialist workflow via BYOK / local CLI:
- `meta-ads-agency-suite` — All-in-one /meta spy, audit, scale, hooks, and client proposals
- `meta-ad-policy-compliance-checker` — 28-rule Meta Advertising Standards pre-flight check before launching
- `meta-video-hook-script-extractor` — Turn winning competitor video ads into 3-second hook variations
- `meta-ads-profit-scaling-calculator` — Calculate exact Break-Even ROAS and 50-conv Learning Phase budgets

#### Companion Paid Skills & Bundles (SkillVault Studio)

Enjoying this free MIT skill? Explore the full **SkillVault Studio** dual-mode (BYOK `.env` + MCP) catalog — all 93 paid production skills (**$738.84 individual value**) or the **SkillVault Complete All-Access Vault (All 111 Skills) ($49)**:

| Skill | Category | Price | Outcome |
| :--- | :--- | ---: | :--- |
| [**Lead Audit Sniper**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=meta-ad-library-spy&utm_campaign=lead-audit-sniper) | Sales & Lead Gen | $9.99 | Turn 1 prompt into a verified, audit-backed B2B prospect list |
| [**Hormozi $100M Sales Playbook OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=meta-ad-library-spy&utm_campaign=hormozi-sales-playbook) | Sales & Lead Gen | $4.99 | The complete $100M Offers, Leads, Money Models & C.L.O.S.E.R. engine — with real math |
| [**SOC 2 & ISO Evidence Collector**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=meta-ad-library-spy&utm_campaign=soc2-evidence-collector) | Security & Compliance | $15 | Assemble a timestamped SOC 2 CC6–CC9 evidence packet in 3 minutes |
| [**Company Due-Diligence Dossier**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=meta-ad-library-spy&utm_campaign=due-diligence-dossier) | Finance & Investing | $15 | Official registry, finance, news & risk flags — compiled in 1 prompt |
| [**MECE & Pyramid Problem Structuring OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=meta-ad-library-spy&utm_campaign=mece-structuring) | Strategy & Consulting | $9 | Zero gaps, zero overlaps — deterministic McKinsey MECE trees & SCQA briefs in 1 prompt |
| [**SEO & AI Overview Competitor Gap Engine**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=meta-ad-library-spy&utm_campaign=seo-ai-overview-gap-engine) | Research & SEO | $9.99 | Find 100+ competitor SEO & AI Overview gaps for ~$0.08 — skip $129/mo suites |

- **Primary Catalog & Bundles:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=meta-ad-library-spy&utm_campaign=skillvault-funnel&utm_content=skill-md-footer
- **Whop All-Access Pass:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=meta-ad-library-spy&utm_campaign=skillvault-funnel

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

Adapted from StephanBaum/skillvault-free-skills, file skills/meta-ad-library-spy/SKILL.md, at commit c7c8dfd09df8. Licence: MIT. Copyright SkillVault Studio (stephan-baum). See LICENSE.txt or the repo's licenses/ folder.
