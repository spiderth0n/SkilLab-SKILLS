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
| [danielmiessler/fabric](https://github.com/danielmiessler/fabric) (patterns) | 0ba0e07 | MIT | Daniel Miessler and contributors | 74 |
| [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) | b044f95 | CC0-1.0 | PatrickJS and contributors | 47 |
| [f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts) (prompts.csv) | 0b5fb18 | CC0-1.0 | Fatih Kadir Akın and contributors | 35 |
| [anthropics/skills](https://github.com/anthropics/skills) | c82f95b | Apache-2.0 (per skill) | Anthropic | 7 |
| Original to this repo | - | MIT | SkilLab-SKILLS contributors | 56 |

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
