---
name: kinetic-captions-ffmpeg-shorts-cutter
description: Turn long videos or transcripts into retention-scored 9:16 Shorts/Reels with word-highlighted kinetic ASS subtitles, mobile safe-zone checks, silence-gap trimming, and ready-to-run FFmpeg cut scripts. Validates 0-3s hooks, flags captions covered by TikTok/Reels UI overlays, and exports clean cutlists plus ASS caption files. Use when the user asks for kinetic captions, ASS subtitles, or FFmpeg Shorts auto-cutting. Not for interactive multi-track editing inside Premiere or CapCut.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, stephanbaum-skillvault-free-skills, stephanbaum-skillvault-free-skills
  tier: coding
  category: stephanbaum-skillvault-free-skills
  origin: imported
  source_url: https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/kinetic-captions-ffmpeg-shorts-cutter
  source_license: MIT
  source_author: SkillVault Studio (stephan-baum)
---

# Kinetic Captions Ffmpeg Shorts Cutter

> Discovered in StephanBaum/skillvault-free-skills skill, imported from [StephanBaum/skillvault-free-skills](https://github.com/StephanBaum/skillvault-free-skills/tree/c7c8dfd09df8b4e1edbcd17efdeada8a756f0786/skills/kinetic-captions-ffmpeg-shorts-cutter) (MIT, by SkillVault Studio (stephan-baum)) and normalised for SkilLab.

## When to use

- Use when the user asks for kinetic captions, ASS subtitles, or FFmpeg Shorts auto-cutting.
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

### Kinetic Captions & Shorts Auto-Cutter (FFmpeg + ASS)

Ship crisp, word-highlighted **9:16 animated captions** in seconds—**no Python, no Whisper weights, no broken installs**.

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
| `tts` | `node the upstream file byok-tools.mjs tts --text "Spoken script..." --out ./voiceover.mp3 [--voice 21m00Tcm4TlvDq8ikWAM]` | `ELEVENLABS_API_KEY` / `OPENAI_API_KEY` | Requires key or MCP |

> **Credential Boundary:** Never hardcode keys in prompts or code. Keep all keys strictly in `.env` or shell environment variables (`ELEVENLABS_API_KEY`, `OPENAI_API_KEY`).

#### Step 1: Choose Input Path & Confirm Spend First

1. **Offline Mode ($0.00 — Default):**
   Accept pasted/file SRT text, WebVTT text, or word-level timestamp JSON (`[{ word, start, end }]`). Run `the upstream file kinetic-captions-builder.js` locally at **$0.00**.
2. **Optional Cloud Word-Timestamp Mode (~$0.0048/min):**
   If the user provides a public HTTPS video/audio URL with no transcript, quote cost and **ask for explicit user approval** before calling `node the upstream file byok-tools.mjs tts`:
   - `body.audio_url`: public HTTPS URL (YouTube/TikTok/hosted MP4/MP3)
   - `body.model_id`: `"scribe_v2"`
   - `body.timestamps_granularity`: `"word"`
   - `body.expected_duration_minutes`: realistic audio length in minutes (prevents oversized holds)

> **Smart defaults:** If the user omits style or margins, default to `style: "hormozi-pop"`, `resolution: 1080x1920`, `marginBottom: 420`, `marginRight: 160`, `maxWordsPerChunk: 3`.

#### Step 2: Run the Deterministic ASS & FFmpeg Builder

```bash
node the upstream file kinetic-captions-builder.js --input <captions.json> --out-dir ./kinetic-captions-output
```

Three built-in ASS presets (documented in `the upstream file ass-safe-zones-and-styles.md`):
- **`hormozi-pop`** — punchy bold uppercase chunks with `\fscx115\fscy115` pop-in + yellow/lime accent word
- **`karaoke-kf`** — smooth syllable/word fill sweep using true ASS `{\kf<centiseconds>}` tags
- **`highlight-pill`** — clean rounded-box high-contrast caption block with per-word emphasis

Automated QA checks:
- **Chunking:** 2–4 words per card, max 18 characters per line.
- **Reading Speed:** Flags any cue exceeding `22 chars/sec`.
- **9:16 Safe Zone Gate:** Flags `SAFE_ZONE_VIOLATION` if `marginBottom < 320` or `marginRight < 140` on `1080x1920` (prevents TikTok/Reels buttons & captions from overlapping).
- **Files Saved to `./kinetic-captions-output/`:**
  - `captions.ass` — ready for FFmpeg `libass`, Aegisub, or VLC
  - `render-short.sh` — macOS/Linux FFmpeg crop + caption burn + `-14 LUFS` loudnorm script
  - `render-short.ps1` — Windows PowerShell FFmpeg render script
  - `caption-qa-report.json` — chunk timing, CPS, safe-zone check, and verdict

#### Step 3: Verdict-First Output Format (Anti-Waterfall)

1. **Verdict Line:** `VERDICT: READY_TO_RENDER | STYLE: hormozi-pop | CUES: 14 | MAX CPS: 17.8 | SAFE ZONE: PASS`
2. **Top 3 QA Findings:** Exact safe-zone status, fastest-reading cue, and any margin/speed warnings.
3. **One-Line Render Command:** Ready to copy-paste for the user's OS (macOS/Linux or Windows).
4. **Saved Artifacts:** List generated files inside `./kinetic-captions-output/`.

#### Guardrails & Boundaries

- **Pre-spend confirmation:** Never run `node the upstream file byok-tools.mjs tts` without quoting expected cost and receiving explicit approval.
- **File safety:** Ask before overwriting existing output videos or folders outside `./kinetic-captions-output/`.
- **Honest scope:** The script creates the verified `captions.ass` and runnable FFmpeg scripts; actual MP4 encoding requires FFmpeg with `libass` installed on the user's machine.

#### Companion Paid Skills & Bundles (SkillVault Studio)

Enjoying this free MIT skill? Explore the full **SkillVault Studio** dual-mode (BYOK `.env` + MCP) catalog — all 93 paid production skills (**$738.84 individual value**) or the **SkillVault Complete All-Access Vault (All 111 Skills) ($49)**:

| Skill | Category | Price | Outcome |
| :--- | :--- | ---: | :--- |
| [**Lead Audit Sniper**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=kinetic-captions-ffmpeg-shorts-cutter&utm_campaign=lead-audit-sniper) | Sales & Lead Gen | $9.99 | Turn 1 prompt into a verified, audit-backed B2B prospect list |
| [**Hormozi $100M Sales Playbook OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=kinetic-captions-ffmpeg-shorts-cutter&utm_campaign=hormozi-sales-playbook) | Sales & Lead Gen | $4.99 | The complete $100M Offers, Leads, Money Models & C.L.O.S.E.R. engine — with real math |
| [**SOC 2 & ISO Evidence Collector**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=kinetic-captions-ffmpeg-shorts-cutter&utm_campaign=soc2-evidence-collector) | Security & Compliance | $15 | Assemble a timestamped SOC 2 CC6–CC9 evidence packet in 3 minutes |
| [**Company Due-Diligence Dossier**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=kinetic-captions-ffmpeg-shorts-cutter&utm_campaign=due-diligence-dossier) | Finance & Investing | $15 | Official registry, finance, news & risk flags — compiled in 1 prompt |
| [**MECE & Pyramid Problem Structuring OS**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=kinetic-captions-ffmpeg-shorts-cutter&utm_campaign=mece-structuring) | Strategy & Consulting | $9 | Zero gaps, zero overlaps — deterministic McKinsey MECE trees & SCQA briefs in 1 prompt |
| [**SEO & AI Overview Competitor Gap Engine**](https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=kinetic-captions-ffmpeg-shorts-cutter&utm_campaign=seo-ai-overview-gap-engine) | Research & SEO | $9.99 | Find 100+ competitor SEO & AI Overview gaps for ~$0.08 — skip $129/mo suites |

- **Primary Catalog & Bundles:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=kinetic-captions-ffmpeg-shorts-cutter&utm_campaign=skillvault-funnel&utm_content=skill-md-footer
- **Whop All-Access Pass:** https://whop.com/brussobaum-de/products?utm_source=free-skill&utm_medium=kinetic-captions-ffmpeg-shorts-cutter&utm_campaign=skillvault-funnel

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

Adapted from StephanBaum/skillvault-free-skills, file skills/kinetic-captions-ffmpeg-shorts-cutter/SKILL.md, at commit c7c8dfd09df8. Licence: MIT. Copyright SkillVault Studio (stephan-baum). See LICENSE.txt or the repo's licenses/ folder.
