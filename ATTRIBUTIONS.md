# Attributions

SkilLab-SKILLS collects professional skills from openly licensed projects and normalises them to one structure.
Only content under a licence that permits redistribution and modification was imported (MIT, Apache-2.0, CC0).
Every imported skill records its source URL (pinned to a commit), its licence and its author:

- in SKILL.md frontmatter: `metadata.source_url`, `metadata.source_license`, `metadata.source_author`
- in skill.yaml: `source: {repo, url, license, author}`
- in skills.manifest.json: `source` on each entry
- in a "Source and licence" section at the end of each SKILL.md

Full licence texts are in [licenses/](licenses/). [docs/CATALOG.md](docs/CATALOG.md) lists every skill with its source.

## Sources

| Source | Commit | Licence | Author | Skills imported |
| --- | --- | --- | --- | ---: |
| [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) | d58092e | MIT | VoltAgent and contributors | 148 |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 40b19f3 | MIT | Alireza Rezvani and contributors | 167 |
| [danielmiessler/fabric](https://github.com/danielmiessler/fabric) (patterns) | 0ba0e07 | MIT | Daniel Miessler and contributors | 75 |
| [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) | b044f95 | CC0-1.0 | PatrickJS and contributors | 47 |
| [f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts) (prompts.csv) | 0b5fb18 | CC0-1.0 | Fatih Kadir Akın and contributors | 40 |
| [anthropics/skills](https://github.com/anthropics/skills) | c82f95b | Apache-2.0 (per skill) | Anthropic | 7 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 57d90c8 | MIT | 2025 Addy Osmani | 26 |
| [blader/humanizer](https://github.com/blader/humanizer) | a7d8ee0 | MIT | 2025 Siqi Chen | 1 |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 0f8d276 | MIT | 2025-2026 Cloudflare, Inc. | 2 |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 913b902 | MIT | 2025 Corey Haines | 53 |
| [devinilabs/pro-skill](https://github.com/devinilabs/pro-skill) | 134f052 | MIT | 2026 Meng To | 3 |
| [evanwhl508/ai-agent-skills](https://github.com/evanwhl508/ai-agent-skills) | 178f40a | MIT | 2026 Evan Wong | 3 |
| [getpaidskills/skills](https://github.com/getpaidskills/skills) | 55b8840 | MIT | 2026 GetPaid Skills | 5 |
| [lc0rp/agent-skills](https://github.com/lc0rp/agent-skills) | ea65d6d | MIT | 2026 Luke (lc0rp) | 7 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 0cf239c | MIT | 2026 Matt Pocock | 37 |
| [mblode/agent-skills](https://github.com/mblode/agent-skills) | 63e973e | MIT | 2026 Matthew Blode | 61 |
| [MengTo/Skills](https://github.com/MengTo/Skills) | 3025278 | MIT | 2026 Meng To | 297 |
| [microsoft/skills](https://github.com/microsoft/skills) | a50fc3f | MIT | Microsoft Corporation | 214 |
| [mimukit/skills](https://github.com/mimukit/skills) | 70996fd | MIT | 2026 Mukitul Islam Mukit | 38 |
| [mindtheproduct/skills](https://github.com/mindtheproduct/skills) | 3fb3d46 | MIT | 2026 Mind the Product | 1 |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 736e2ea | MIT | 2026 Matt Van Horn | 1 |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 4c3e245 | MIT | 2024 Next Level Builder | 6 |
| [Nightflight6/open-agent-skills](https://github.com/Nightflight6/open-agent-skills) | 0f46355 | MIT | 2026 Nightflight6 | 10 |
| [obra/superpowers](https://github.com/obra/superpowers) | 522986d | MIT | 2025 Jesse Vincent | 15 |
| [smkalami/skills](https://github.com/smkalami/skills) | 1f180f3 | MIT | 2026 Mostapha Kalami Heris | 3 |
| [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills) | 3b167bc | MIT | 2026 Jimmy Wang | 17 |
| Original to this repo | - | MIT | SkilLab-SKILLS contributors | 56 |

## 2026-12 batch (tools/importers/import_batch2.py)

800 skills from 20 MIT repos, each LICENSE verified by file and by the GitHub licence API. Tiers come from the SkilLab-Router
`tier_cues()` classifier, unchanged (argmax of its cues, handy when none); the category is the source repo. Per-skill
provenance (source repo, path, commit, licence, copyright line, SHA-256 of the upstream SKILL.md) is in
[licenses/PROVENANCE-batch2.json](licenses/PROVENANCE-batch2.json); licence texts are in licenses/, and per-skill
upstream LICENSE files are copied into the skill folder as `UPSTREAM-LICENSE*`.

- Duplicates dropped (SHA-256 of SKILL.md, line endings normalised, whitespace collapsed): 131 (devinilabs/pro-skill 124, nextlevelbuilder/ui-ux-pro-max-skill 5, blader/humanizer 1, microsoft/skills 1).
- Rejected by validation or strict hub lint: azure-diagnostics, ea, html-reel, long-video-to-short, pr.
- Rejected by the QG sample (score below the 61.7 ship threshold on qwen2.5:1.5b, scaffolded rubrics):
  scaffold-cli 11.1, add-mouse-driven-orbit 0.0, block-first-person-camera-motion 0.0, ui-verification 33.3.
- Skipped: thirtysix/awesome-agent-skills (a catalog that links to third-party skills, many unlicensed; it copies none),
  nextlevelbuilder/ui-ux-pro-max-skill `ui-styling` (Apache-2.0 sub-licence).

## How imported content was adapted

- Descriptions rewritten as skill descriptions with a "Use when..." clause: "Use this agent" became "Use this skill",
  "You are a..." became "Act as a...", "Load whenever" became "Use whenever"; prompt-style entries (fabric, cursorrules,
  chatgpt prompts) got new descriptions written from their purpose.
- Agent-protocol sections (communication protocols, tool lists, handoffs to other agents) were removed; headings were demoted
  under an "Expert guidance" section; long guidance moved to `references/expert-guidance.md`.
- Links and paths to upstream files that were not imported became plain text ("the upstream file NAME").
- Every skill gained the same sections: when to use, inputs, how to work, failure modes, example output and next options,
  plus skill.yaml (JSON Schema input and output, triggers) and cases.yaml (SkilLab-test format).

## Skipped

**For licence reasons**

- [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills): no licence file, so nothing was imported.
- anthropics/skills `doc-coauthoring`: no LICENSE.txt in its folder.
- Document skills in anthropics/skills (docx, pdf, pptx, xlsx) and others that ship under a source-available or proprietary
  licence, or bundle large scripts: docx, pdf, pptx, xlsx, claude-api, canvas-design, skill-creator, slack-gif-creator,
  web-artifacts-builder. Out of scope: discernment-nudge, academy-guide.

**Duplicates and out of scope** (a near-identical skill was already imported or written; kept the stronger one)

- VoltAgent: ml-engineer, mobile-app-developer, devops-incident-responder, meeting-notes-synthesizer, python-pro,
  fullstack-developer, x-api-integration, telegram-ads-analyst, fitness-app-architect, design-bridge, ponder-auditor,
  surgeon-reviewer, session-historian, and multi-agent orchestration agents (except knowledge-synthesizer).
- alirezarezvani: internal-comms, chaos-engineering, docker-development, terraform-patterns, pricing-strategy, a11y-audit,
  security-pen-testing, stripe-integration-expert, ux-researcher-designer, market-research, mcp-server-builder,
  ms365-tenant-manager, isms-audit-expert, the ISO 27001 / SOC 2 / GDPR / FDA QSR / ISO 13485 audit-prep skills,
  ai-act-readiness, meetings; stock-analysis (individual financial advice); arquiteto-de-empresa (Portuguese duplicate).
- fabric: explain_math, summarize_meeting, transcribe_minutes, review_code, create_git_diff_commit, agility_story, create_flash_cards.
- awesome-chatgpt-prompts: Financial Analyst, Nutritionist, Statistician, Data Analyst, Data Scientist, Legal Advisor,
  Product Manager, Project Manager, Essay Writer, Career Coach, Virtual Fitness Coach; diagnosis-style prompts
  (AI Assisted Doctor, Virtual Doctor, Psychologist).
- awesome-cursorrules: react-native-expo, git-conventional-commit-messages, laravel-tall; r-best-practices (file not found at the pinned commit).

If you are an upstream author and want something changed or removed, open an issue.

## Discovered skills (nightly discovery)

| Source | Commit | Licence | Copyright | Skills |
| --- | --- | --- | --- | ---: |
| [Atlas-Agents-Hub/muse-hub](https://github.com/Atlas-Agents-Hub/muse-hub) | 42df6aa0b2b4 | MIT | Atlas-Agents-Hub | 35 |
| [20Youssef10/NovelForge](https://github.com/20Youssef10/NovelForge) | ddfb46055ce5 | MIT | ShinZero | 1 |
| [4citeB4U/LeeWay-Agent-Skills](https://github.com/4citeB4U/LeeWay-Agent-Skills) | 28d5a68e4561 | MIT | Leeway Industries | 2 |
| [Dragoon0x/10x-branding](https://github.com/Dragoon0x/10x-branding) | bf1ba0e841ba | MIT | 10x branding | 1 |
| [Eicbro3ding/pi-write](https://github.com/Eicbro3ding/pi-write) | d39171d7987a | MIT | Eicbro3ding | 1 |
| [alonegg/novel-suite](https://github.com/alonegg/novel-suite) | 0ba506707fb2 | MIT | novel-suite contributors | 2 |
| [badgids/Story-Film-Skills](https://github.com/badgids/Story-Film-Skills) | 5ec9daf3950a | Apache-2.0 | badgids | 3 |
| [modbender/skill-library-mcp](https://github.com/modbender/skill-library-mcp) | d9c8fe903b5b | MIT | skill-library-mcp contributors | 1 |
| [nevpit/ghostwriter](https://github.com/nevpit/ghostwriter) | 90a9f5364e68 | MIT | Nevio Salvatore | 1 |
| [nolanx-ai/nolanx.ai](https://github.com/nolanx-ai/nolanx.ai) | 973671342926 | MIT | NolanX | 1 |
| [rade-nugroho/Agentic-Enteprises-Skill](https://github.com/rade-nugroho/Agentic-Enteprises-Skill) | 526df1c1377e | MIT | daemon | 1 |
| [eddiebelaval/squire](https://github.com/eddiebelaval/squire) | 0e30f7889566 | MIT | id8Labs LLC | 1 |
| [botlearn-ai/botlearn-skills](https://github.com/botlearn-ai/botlearn-skills) | 8b5a275655f5 | MIT | BotLearn | 1 |
| [oyenet1/skill-bank](https://github.com/oyenet1/skill-bank) | 55b4b79dac75 | MIT | Bowofade Oyerinde / Bonifade Technologies | 1 |
| [gofastercloud/worldbuilder](https://github.com/gofastercloud/worldbuilder) | 0513ca0dbae5 | MIT | Dave Barton | 1 |
| [SamoTech/skills-tree](https://github.com/SamoTech/skills-tree) | e05261ab97fa | MIT | Ossama Hashim (https://github.com/SamoTech) | 1 |
| [jackterror/writers-room-story-engine](https://github.com/jackterror/writers-room-story-engine) | f146ab0a7778 | MIT | Jack Dalrymple | 1 |
| [diaryofamademan/skills](https://github.com/diaryofamademan/skills) | 42cac0dc75ed | MIT | Ian Balina | 1 |
| [Lucki74/draggy](https://github.com/Lucki74/draggy) | 66c63e835134 | Apache-2.0 | The Draggy authors | 1 |
| [lihaizhong/ai-agent-upgrade](https://github.com/lihaizhong/ai-agent-upgrade) | f8f3aee75346 | Apache-2.0 | lihaizhong | 1 |
| [rondorkerin/gamestack](https://github.com/rondorkerin/gamestack) | 0419358df314 | MIT | Arcos Labs | 1 |
| [Sugamdeol/storyloom](https://github.com/Sugamdeol/storyloom) | 5ed53cde92ac | MIT | Sugamdeol | 1 |
| [fcsouza/agent-skills](https://github.com/fcsouza/agent-skills) | 776c147ce315 | MIT | Fabricio Cavalcante | 1 |
| [zhangzhangco/film-production-skills](https://github.com/zhangzhangco/film-production-skills) | 47b2a6a43223 | MIT | zhangzhangco | 1 |
| [sethmblack/paks-skills](https://github.com/sethmblack/paks-skills) | a97079093e4f | MIT | sethmblack | 2 |
| [ciberjohn/Hermes-Skills](https://github.com/ciberjohn/Hermes-Skills) | c1d3e2592821 | MIT | João Silva | 1 |
| [hermes-hq/hodios-dist](https://github.com/hermes-hq/hodios-dist) | 88b52b644545 | CC0-1.0 | hermes-hq | 1 |
| [awesome-genmedia/skills](https://github.com/awesome-genmedia/skills) | e4e641e21e59 | MIT | each::labs | 1 |
| [derekslinz/PAI_Silenced](https://github.com/derekslinz/PAI_Silenced) | badf02f22c18 | MIT | Daniel Miessler | 1 |
| [narrastory/story-architect-skill](https://github.com/narrastory/story-architect-skill) | 55ac32b4c325 | MIT | Story Architect Skill contributors | 1 |
| [drazenbebic/skills](https://github.com/drazenbebic/skills) | fd9a054f1283 | MIT | Drazen Bebic | 1 |
