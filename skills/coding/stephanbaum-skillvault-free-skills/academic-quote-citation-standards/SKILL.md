---
name: academic-quote-citation-standards
description: Audit direct quotes, block-quote thresholds, pinpoint locators, and reference lists against APA 7, MLA 9, Chicago 17, IEEE, and Harvard rules offline. Catches APA 6-to-7 traps, MLA 9 punctuation errors, IEEE bracket bounds, missing quote page numbers, orphan citations, uncited references, and author-year mismatches with BibTeX export. Use when the user asks to check quote standards, audit APA/MLA/Chicago/IEEE citations, or match references. Not for verifying claim support or inventing bibliographic data.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, stephanbaum-skillvault-free-skills, stephanbaum-skillvault-free-skills
  tier: coding
  category: stephanbaum-skillvault-free-skills
  origin: imported
  source_url: https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/academic-quote-citation-standards
  source_license: MIT
  source_author: SkillVault Studio (stephan-baum)
---

# Academic Quote Citation Standards

> Discovered in StephanBaum/skillvault-free-skills skill, imported from [StephanBaum/skillvault-free-skills](https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/academic-quote-citation-standards) (MIT, by SkillVault Studio (stephan-baum)) and normalised for SkilLab.

## When to use

- Use when the user asks to check quote standards, audit APA/MLA/Chicago/IEEE citations, or match references.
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

### Academic Quote & Citation Standards Checker

Catch formatting mistakes, missing page locators, deprecated DOI links, and orphan citations before a desk editor or thesis supervisor flags them. Runs **100% locally or in pure chat at $0.00**.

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

#### Step 1: Detect or Confirm Target Style

Default to `apa7` unless the user specifies one of the 5 supported styles (see `the upstream file style-rules-matrix.md` for exact edge cases):

| Style | Block Quote Threshold | Direct Quote Locator | Key Trap Caught |
| :--- | :---: | :--- | :--- |
| **`apa7`** | >= 40 words | `(Author, 2024, p. 12)` / `para. 4` | 3+ authors not shortened to `et al.` on 1st cite; `and` in parens; `&` in narrative; `http://dx.doi.org/` |
| **`mla9`** | >= 45 words (~4 lines) | `(Author 12)` | Comma between author and page `(Smith, 12)` |
| **`chicago17`** | >= 100 words | `(Author 2024, 12)` | Missing year or locator on direct quotes |
| **`ieee`** | >= 40 words | `[1, p. 12]` | Bracket index out of range or non-sequential |
| **`harvard`** | >= 40 words | `(Author, 2024, p. 12)` | Missing locator or `et al.` punctuation |

#### Step 2: Run the 4 Deterministic Audit Passes

1. **Direct Quote & Block-Quote Check:** Measure word count of every inline quote (straight `"..."` and curly `“...”`). Flag quotes exceeding the style's block-quote threshold (`BLOCK_QUOTE_REQUIRED`) and direct quotes >= 5 words missing a pinpoint locator (`MISSING_DIRECT_QUOTE_LOCATOR`).
2. **Style-Specific Trap Check:** Catch `APA7_ET_AL_REQUIRED`, `APA7_AMPERSAND_IN_PARENTHETICAL`, `APA7_AND_IN_NARRATIVE`, `ET_AL_PERIOD_MISSING`, `DEPRECATED_DOI_FORMAT`, `MLA9_NO_COMMA_BEFORE_PAGE`, and `IEEE_INDEX_OUT_OF_RANGE`.
3. **Bi-Directional Cross-Match (Unicode-Safe):** Normalize diacritics (`Müller` → `muller`, `García` → `garcia`, `Sørensen` → `sorensen`) and cross-check every in-text citation against the reference list to flag:
   - **`ORPHAN_CITATION`** — cited in text, missing from bibliography (**Integrity Block**)
   - **`UNCITED_REFERENCE`** — listed in bibliography, never cited in text
   - **`YEAR_MISMATCH`** — surname matches, publication year differs (**Integrity Block**)
   - **`MALFORMED_DOI`** — non-standard DOI prefix or whitespace
4. **Bibliography Formatter & BibTeX Export:** Format structured references cleanly in the target style and emit valid `.bib` entries with proper brace escaping.

#### Optional Offline Engine (Node.js >= 20)

```bash
node the upstream file citation-standards-checker.js --input the upstream file sample-input.json --style apa7 --out-dir ./citation-output
```

Verdicts:
- **`SUBMISSION_CLEAN`** (score 90–100, 0 orphans, 0 year mismatches, 0 missing direct-quote locators)
- **`FORMAT_FIXES_REQUIRED`** (score 65–89, 0 integrity blocks)
- **`INTEGRITY_BLOCK_ORPHANS`** (score < 65 OR any orphan citation, year mismatch, or missing direct-quote locator)

#### Step 3: Verdict-First Output Format (Anti-Waterfall)

1. **Verdict Line:** `STYLE: apa7 | VERDICT: INTEGRITY_BLOCK_ORPHANS (46/100) | 1 orphan · 1 missing locator · 2 APA 7 traps`
2. **Top 3 Fixes First:** Ranked worst-first with exact corrected strings ready to paste.
3. **Clean Formatted References / BibTeX:** Show compact snippet in chat; save full outputs when `--out-dir` is requested.
4. **Saved Artifacts:** `./citation-output/citation-audit.md`, `citation-issues.csv`, `formatted-references.md`, `references.bib`, `citation-audit.json`.

> *Need to verify that your quoted paper actually exists and backs your claim?* Use **Academic Facts & Primary Source Researcher** or **Back Up Academic Claims with Real Evidence**.

#### Guardrails & Boundaries

- **Zero paid calls ($0.00):** Runs purely in chat or offline Node.js with zero API keys.
- **Zero fabricated metadata:** Never invent page numbers, DOIs, volumes, issues, or publication years; mark missing metadata explicitly as `[MISSING: page]` or `[MISSING: DOI]`.
- **Approval gate:** Always ask for explicit user approval and confirmation before modifying bibliography or manuscript files on disk.

#### Companion Paid Skills & Bundles (SkillVault Studio)

Enjoying this free MIT skill? Explore the full **SkillVault Studio** dual-mode (BYOK `.env` + MCP) catalog — all 93 paid production skills (**$738.84 individual value**) or the **SkillVault Complete All-Access Vault (All 111 Skills) ($49)**:

| Skill | Category | Price | Outcome |
| :--- | :--- | ---: | :--- |
| [**Lead Audit Sniper**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=academic-quote-citation-standards&utm_campaign=lead-audit-sniper) | Sales & Lead Gen | $9.99 | Turn 1 prompt into a verified, audit-backed B2B prospect list |
| [**Hormozi $100M Sales Playbook OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=academic-quote-citation-standards&utm_campaign=hormozi-sales-playbook) | Sales & Lead Gen | $4.99 | The complete $100M Offers, Leads, Money Models & C.L.O.S.E.R. engine — with real math |
| [**SOC 2 & ISO Evidence Collector**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=academic-quote-citation-standards&utm_campaign=soc2-evidence-collector) | Security & Compliance | $15 | Assemble a timestamped SOC 2 CC6–CC9 evidence packet in 3 minutes |
| [**Company Due-Diligence Dossier**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=academic-quote-citation-standards&utm_campaign=due-diligence-dossier) | Finance & Investing | $15 | Official registry, finance, news & risk flags — compiled in 1 prompt |
| [**MECE & Pyramid Problem Structuring OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=academic-quote-citation-standards&utm_campaign=mece-structuring) | Strategy & Consulting | $9 | Zero gaps, zero overlaps — deterministic McKinsey MECE trees & SCQA briefs in 1 prompt |
| [**SEO & AI Overview Competitor Gap Engine**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=academic-quote-citation-standards&utm_campaign=seo-ai-overview-gap-engine) | Research & SEO | $9.99 | Find 100+ competitor SEO & AI Overview gaps for ~$0.08 — skip $129/mo suites |

- **Primary Catalog & Bundles:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=academic-quote-citation-standards&utm_campaign=skillvault-funnel&utm_content=skill-md-footer
- **Whop All-Access Pass:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=academic-quote-citation-standards&utm_campaign=skillvault-funnel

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

Adapted from StephanBaum/skillvault-free-skills, file skills/academic-quote-citation-standards/SKILL.md, at commit c7c8dfd09df8. Licence: MIT. Copyright SkillVault Studio (stephan-baum). See LICENSE.txt or the repo's licenses/ folder.
