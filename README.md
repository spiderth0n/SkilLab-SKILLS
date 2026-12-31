# SkilLab-SKILLS

[![CI](https://github.com/spiderth0n/SkilLab-SKILLS/actions/workflows/ci.yml/badge.svg)](https://github.com/spiderth0n/SkilLab-SKILLS/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**The skills library for SkilLab.** 1,300+ professional agent skills in four tiers (handy, coding, architecture and
sentinel), each one a SKILL.md with JSON Schema inputs and outputs, trigger phrases, failure modes, a prompt template
and SkilLab-test cases. SPEEK routes requests with one generated file, `skills.manifest.json`.

Most skills were adapted from openly licensed projects (MIT, Apache-2.0, CC0), with the source, licence and author kept
on every skill. The rest were written here. See [ATTRIBUTIONS.md](ATTRIBUTIONS.md).

## Where it fits

| Project | Role |
| --- | --- |
| [Ved](https://github.com/spiderth0n/SkilLab-Ved) | The assistant that uses the skills. |
| **SkilLab-SKILLS** (this repo) | Where the skills come from: the tiered library and its manifest. |
| [SkilLab-hub](https://github.com/spiderth0n/SkilLab-hub) | Lints skills and converts them to other agents' formats. CI runs its lint on every skill. |
| [SkilLab-test](https://github.com/spiderth0n/SkilLab-test) | Runs each skill's `cases.yaml` against models. Sentinel healers read its results. |
| SPEEK | The router. It reads `skills.manifest.json` to pick a skill and confirms by voice or chat ([spec](docs/manifest-spec.md)). |

## Quick start

~~~bash
git clone https://github.com/spiderth0n/SkilLab-SKILLS && cd SkilLab-SKILLS
make install      # venv + pyyaml, jsonschema, pytest, ruff
make test         # ruff, validate every skill, check the manifest for drift, then pytest
make demo         # route a few requests through the MCP server and run the self-expanding healer dry run
make run          # serve the PWA catalog at http://localhost:8000
~~~

To use a skill straight away, copy its folder into your agent's skills directory (for example
`~/.claude/skills/`), or convert it ([docs/exporting.md](docs/exporting.md)).

## Tiers and categories

Counts are generated from the skill folders by `tools/build_manifest.py`. The full list is in [docs/CATALOG.md](docs/CATALOG.md).

<!-- BEGIN GENERATED: tiers -->

**1422 skills**: handy 593, coding 567, architecture 233, sentinel 29. 12 flagship templates, 71 original, 1351 imported with attribution.

### Handy (593)

Everyday professional work: writing, marketing, sales, finance, legal, HR, operations, education, design, data, research, health.

| Category | Skills | Examples |
| --- | ---: | --- |
| [Writing and editing](skills/handy/writing/) | 18 | academic-writing, ai-writing-auditor, clean-text, content-humanizer |
| [Marketing and growth](skills/handy/marketing/) | 31 | ab-test-setup, ad-creative, aeo-visibility-auditor, analytics-tracking |
| [Sales and commercial](skills/handy/sales/) | 14 | channel-economics, cold-email, commercial-forecaster, contract-and-proposal-writer |
| [Finance and accounting](skills/handy/finance/) | 11 | **invoice-drafting**, accounting-advisor, budget-planner, business-investment-advisor |
| [Legal and compliance](skills/handy/legal-compliance/) | 12 | agreement-review, freelancer-legal-risk, gdpr-ccpa-compliance, general-counsel-advisor |
| [HR and recruiting](skills/handy/hr-recruiting/) | 16 | **resume-tailoring**, candidate-comparison, career-counselor, cover-letter-writer |
| [Operations and project management](skills/handy/operations/) | 16 | business-analyst, capacity-planner, confluence-expert, event-logistics |
| [Education and tutoring](skills/handy/education/) | 18 | concept-map, debate-coach, explain-terms, flashcards |
| [Design and creative](skills/handy/design/) | 13 | algorithmic-art, apple-hig-expert, brand-guidelines, cinematic-shot-prompting |
| [Data and analysis](skills/handy/data-analysis/) | 8 | ab-test-analysis, chart-recommender, cohort-analysis, data-analyst |
| [Productivity](skills/handy/productivity/) | 14 | **meeting-summarization**, convert-to-markdown, decision-logger, deep-work |
| [Customer support and success](skills/handy/customer-support/) | 6 | churn-prevention, complaint-deescalation, customer-success-manager, knowledge-base-article |
| [Research](skills/handy/research/) | 27 | academic-paper, claim-analysis, clinical-research, compare-and-contrast |
| [Health and fitness (general information)](skills/handy/health-fitness/) | 7 | desk-worker-fitness, health-info-explainer, healthcare-admin, meal-planning |
| [Product management](skills/handy/product-management/) | 17 | agile-product-owner, assumption-mapping, backlog-grooming, business-idea-scoring |
| [Leadership and strategy](skills/handy/leadership/) | 24 | board-deck-builder, board-meeting-summary, business-risk-scenarios, ceo-advisor |
| [Imported from addyosmani/agent-skills](skills/handy/addyosmani-agent-skills/) | 4 | accessibility-engineering, context-engineering, planning-and-task-breakdown, using-agent-skills |
| [Imported from blader/humanizer](skills/handy/blader-humanizer/) | 1 | humanizer |
| [Imported from coreyhaines31/marketingskills](skills/handy/coreyhaines31-marketingskills/) | 35 | ads, ai-seo, aso, churn-prevention-coreyhaines31 |
| [Imported from devinilabs/pro-skill](skills/handy/devinilabs-pro-skill/) | 1 | browser-video-recording-devinilabs |
| [Imported from evanwhl508/ai-agent-skills](skills/handy/evanwhl508-ai-agent-skills/) | 1 | genai-search-optimizer |
| [Imported from getpaidskills/skills](skills/handy/getpaidskills-skills/) | 1 | legal-pages |
| [Imported from lc0rp/agent-skills](skills/handy/lc0rp-agent-skills/) | 5 | asd-ste100-lang, ios-simulator-screenshot, iso-24495-1-lang, natural-tech-lang |
| [Imported from mattpocock/skills](skills/handy/mattpocock-skills/) | 18 | claude-handoff, grill-me, handoff, implement |
| [Imported from mblode/agent-skills](skills/handy/mblode-agent-skills/) | 23 | agent-skills-creator, agents-md, ax-audit, blog-drafts |
| [Imported from MengTo/Skills](skills/handy/mengto-skills/) | 176 | 3d-cloth-material, 3d-feature-objects, 3d-metal-material, 3d-modular-buildings |
| [Imported from microsoft/skills](skills/handy/microsoft-skills/) | 3 | m365-agents-dotnet, wiki-llms-txt, wiki-onboarding |
| [Imported from mimukit/skills](skills/handy/mimukit-skills/) | 5 | handoffkit, humankit, issuekit, motionkit |
| [Imported from mvanhorn/last30days-skill](skills/handy/mvanhorn-last30days-skill/) | 1 | last30days |
| [Imported from nextlevelbuilder/ui-ux-pro-max-skill](skills/handy/nextlevelbuilder-ui-ux-pro-max-skill/) | 3 | brand, slides, ui-ux-pro-max |
| [Imported from Nightflight6/open-agent-skills](skills/handy/nightflight6-open-agent-skills/) | 9 | geo-content-optimizer, geo-content-optimizer-nightflight6, grounded-claims-reviewer, grounded-claims-reviewer-nightflight6 |
| [Imported from obra/superpowers](skills/handy/obra-superpowers/) | 5 | brainstorming, dispatching-parallel-agents, executing-plans, using-superpowers |
| [Imported from smkalami/skills](skills/handy/smkalami-skills/) | 1 | prompt-decorators |
| [Imported from TalentOS-AI/ai-agent-skills](skills/handy/talentos-ai-ai-agent-skills/) | 14 | acl-paper-figures, annotation-project, citation-audit, citation-verification |
| [Discovered in Atlas-Agents-Hub/muse-hub](skills/handy/atlas-agents-hub-muse-hub/) | 20 | 00-andruia-consultant, 10-andruia-skill-smith, 20-andruia-niche-intelligence, 3-statement-model |
| [Discovered in sirkirby/routr](skills/handy/sirkirby-routr/) | 2 | routr-orchestrate, routr-release |
| [Discovered in xiaoyuzhou21/pipefit](skills/handy/xiaoyuzhou21-pipefit/) | 4 | data-export, data-import, pdf-extractor, sample-skill |
| [Discovered in minh190902/gd-skills](skills/handy/minh190902-gd-skills/) | 7 | gd-core, gd-design-review, gd-economy-balance, gd-pacing-progression |
| [Discovered in avivsinai/agent-message-queue](skills/handy/avivsinai-agent-message-queue/) | 2 | amq-board, amq-quality-audit |

### Coding (567)

Software engineering, one skill per language, framework or engineering practice.

| Category | Skills | Examples |
| --- | ---: | --- |
| [Python](skills/coding/python/) | 4 | **python-engineering**, django-engineering, fastapi-developer, flask-json-api |
| [JavaScript and TypeScript](skills/coding/javascript-typescript/) | 4 | chrome-extension-development, javascript-pro, nodejs-engineering, typescript-pro |
| [Frontend frameworks](skills/coding/frontend/) | 14 | angular-architect, astro-typescript, electron-desktop-apps, frontend-design |
| [Backend and APIs](skills/coding/backend-api/) | 9 | api-design-reviewer, api-designer, backend-developer, graphql-architect |
| [Full-stack](skills/coding/fullstack/) | 1 | **full-stack-development** |
| [Java, Kotlin and the JVM](skills/coding/jvm/) | 4 | java-architect, kotlin-ktor, kotlin-specialist, spring-boot-engineering |
| [C# and .NET](skills/coding/dotnet/) | 4 | aspnet-abp, csharp-engineering, dotnet-core-expert, dotnet-framework-48 |
| [Systems languages (C, C++, Rust, Go)](skills/coding/systems/) | 6 | **visual-cpp-engineering**, c-programming, go-engineering, go-rest-api |
| [PHP, Ruby, Elixir and CMS frameworks](skills/coding/web-frameworks/) | 8 | drupal, elixir-expert, laravel-specialist, php-pro |
| [Shell and PowerShell scripting](skills/coding/scripting/) | 5 | bash-scripting, powershell-51-expert, powershell-7-expert, powershell-module-architect |
| [Mobile](skills/coding/mobile/) | 9 | android-jetpack-compose, flutter-expert, flutter-riverpod, harmonyos-arkts |
| [SQL and databases](skills/coding/databases/) | 6 | database-administrator, database-designer, database-optimizer, postgres-pro |
| [DevOps, containers and CI/CD](skills/coding/devops/) | 9 | ci-cd-pipeline-builder, deployment-engineer, devops-engineer, docker-expert |
| [Data engineering](skills/coding/data-engineering/) | 8 | airflow-dags, data-engineer, data-quality-auditor, dbt-snowpark |
| [Machine learning and AI engineering](skills/coding/ml-ai/) | 18 | agent-designer, agent-memory, agent-regression-evals, ai-engineer |
| [Testing, QA and debugging](skills/coding/testing-qa/) | 23 | accessibility-tester, adversarial-reviewer, api-test-suite-builder, browser-automation |
| [Security engineering](skills/coding/security-engineering/) | 11 | auth-integration-engineer, bug-bounty-report, dependency-auditor, devsecops-appsec |
| [Developer experience and docs](skills/coding/developer-experience/) | 28 | anti-overengineering, api-documenter, build-engineer, changelog-generator |
| [Game development](skills/coding/game-dev/) | 5 | blender-python-addons, game-developer, gamemaker-gml, godot-gdscript |
| [Embedded, blockchain, fintech and robotics](skills/coding/specialized/) | 8 | blockchain-developer, embedded-systems, fintech-engineer, iot-engineer |
| [Imported from addyosmani/agent-skills](skills/coding/addyosmani-agent-skills/) | 22 | api-and-interface-design, browser-testing-with-devtools, ci-cd-and-automation, code-review-and-quality |
| [Imported from cloudflare/security-audit-skill](skills/coding/cloudflare-security-audit-skill/) | 2 | security-audit, security-audit-cloudflare |
| [Imported from coreyhaines31/marketingskills](skills/coding/coreyhaines31-marketingskills/) | 14 | ab-testing, ad-creative-coreyhaines31, attribution, cold-email-coreyhaines31 |
| [Imported from devinilabs/pro-skill](skills/coding/devinilabs-pro-skill/) | 2 | elevenlabs-tts-devinilabs, write-like-meng-on-x-devinilabs |
| [Imported from getpaidskills/skills](skills/coding/getpaidskills-skills/) | 3 | agents-md-starter, launch-checklist, og-image-kit |
| [Imported from lc0rp/agent-skills](skills/coding/lc0rp-agent-skills/) | 1 | ios-ux-design |
| [Imported from mattpocock/skills](skills/coding/mattpocock-skills/) | 16 | ask-matt, code-review, codebase-design, diagnosing-bugs |
| [Imported from mblode/agent-skills](skills/coding/mblode-agent-skills/) | 32 | access-control, add-api-route, agent-ready-repo, agent-ready-site |
| [Imported from MengTo/Skills](skills/coding/mengto-skills/) | 72 | 3d-harbour-water, 3d-realism-with-dream-loop, add-shader-cursor-trail, animate-ashwyrm-moves |
| [Imported from microsoft/skills](skills/coding/microsoft-skills/) | 140 | agent-framework-azure-ai-py, airunway-aks-setup, aks-cost-optimization, aks-known-issues |
| [Imported from mimukit/skills](skills/coding/mimukit-skills/) | 32 | afkkit, commitkit, dbkit, debugkit |
| [Imported from mindtheproduct/skills](skills/coding/mindtheproduct-skills/) | 1 | make-the-call |
| [Imported from Nightflight6/open-agent-skills](skills/coding/nightflight6-open-agent-skills/) | 1 | search-intent-research |
| [Imported from obra/superpowers](skills/coding/obra-superpowers/) | 9 | diagnosing-superpowers, finishing-a-development-branch, receiving-code-review, requesting-code-review |
| [Imported from TalentOS-AI/ai-agent-skills](skills/coding/talentos-ai-ai-agent-skills/) | 2 | acl-latex-paper, state-path-tool-menus |
| [Discovered in Atlas-Agents-Hub/muse-hub](skills/coding/atlas-agents-hub-muse-hub/) | 14 | 1password, 3d-web-experience, 3dsmax-rendering, 3dsmax-scripting |
| [Discovered in xiaoyuzhou21/pipefit](skills/coding/xiaoyuzhou21-pipefit/) | 2 | pipefit, release-notes-xiaoyuzhou21 |
| [Discovered in minh190902/gd-skills](skills/coding/minh190902-gd-skills/) | 9 | gd-feature-audit, gd-feature-spec, gd-game-analysis, gd-pixel-art |
| [Discovered in avivsinai/agent-message-queue](skills/coding/avivsinai-agent-message-queue/) | 5 | amq-builder, amq-lead, amq-quality-tuner, amq-reviewer |
| [Discovered in founden-bot/fastgpu-gemini](skills/coding/founden-bot-fastgpu-gemini/) | 2 | gpu-workload-budget, short-gpu-job-bill |
| [Discovered in founden-bot/fastgpu-cursor-plugin](skills/coding/founden-bot-fastgpu-cursor-plugin/) | 1 | gpu-workload-budget-founden-bot |
| [Discovered in founden-bot/fastgpu-claude-plugin](skills/coding/founden-bot-fastgpu-claude-plugin/) | 1 | gpu-workload-budget-founden-bot-2 |

### Architecture (233)

System, security, cloud, data and enterprise architecture, plus fetch modes, interviews and assistants.

| Category | Skills | Examples |
| --- | ---: | --- |
| [Security architecture](skills/architecture/security/) | 21 | **security-architecture**, access-lifecycle, ad-security-reviewer, ai-security |
| [Cloud architecture](skills/architecture/cloud/) | 6 | aws-solution-architect, azure-cloud-architect, azure-infra-engineer, cloud-architect |
| [Infrastructure architecture](skills/architecture/infrastructure/) | 9 | infrastructure-architecture, m365-admin, network-engineer, network-troubleshooting |
| [Solution architecture](skills/architecture/solution/) | 12 | architect-reviewer, architecture-decision-record, balance, design-document |
| [Enterprise architecture](skills/architecture/enterprise/) | 2 | capability-mapping, enterprise-architecture |
| [Data and AI architecture](skills/architecture/data/) | 4 | data-architecture, llm-architect, migration-architect, rag-architect |
| [Reliability and incident response](skills/architecture/reliability/) | 8 | chaos-engineer, incident-commander, incident-responder, launch-readiness-auditor |
| [Compliance and governance](skills/architecture/compliance-governance/) | 19 | capa-officer, cmmc-readiness, compliance-auditor, cra-readiness |
| [Diagram and org-chart fetch modes](skills/architecture/diagrams/) | 4 | **infra-diagram-fetch**, excalidraw-diagram, mermaid-diagram, org-chart-fetch |
| [Interview design](skills/architecture/interviews/) | 4 | **interview-designer**, interview-system-designer, interviewer-technique-analysis, mock-interviewer |
| [PA and security assistant](skills/architecture/assistants/) | 2 | personal-assistant, security-assistant |
| [Imported from coreyhaines31/marketingskills](skills/architecture/coreyhaines31-marketingskills/) | 4 | analytics, co-marketing, events, site-architecture |
| [Imported from evanwhl508/ai-agent-skills](skills/architecture/evanwhl508-ai-agent-skills/) | 2 | image-generation-infra, prompt-harness-architect |
| [Imported from getpaidskills/skills](skills/architecture/getpaidskills-skills/) | 1 | directory-launch-kit |
| [Imported from lc0rp/agent-skills](skills/architecture/lc0rp-agent-skills/) | 1 | android-ux-design |
| [Imported from mattpocock/skills](skills/architecture/mattpocock-skills/) | 3 | domain-modeling, grill-with-docs, improve-codebase-architecture |
| [Imported from mblode/agent-skills](skills/architecture/mblode-agent-skills/) | 6 | background-jobs, eli5, forecast-models, multi-tenant-architecture |
| [Imported from MengTo/Skills](skills/architecture/mengto-skills/) | 42 | 3d-construction-sequence, 3d-floorplan-intro, 3d-four-seasons, 3d-high-poly-models |
| [Imported from microsoft/skills](skills/architecture/microsoft-skills/) | 71 | aks-gpu-inference, aks-network-capture, appinsights-instrumentation, azure-advisor |
| [Imported from mimukit/skills](skills/architecture/mimukit-skills/) | 1 | domainkit |
| [Imported from nextlevelbuilder/ui-ux-pro-max-skill](skills/architecture/nextlevelbuilder-ui-ux-pro-max-skill/) | 3 | banner-design, design, design-system |
| [Imported from obra/superpowers](skills/architecture/obra-superpowers/) | 1 | subagent-driven-development |
| [Imported from smkalami/skills](skills/architecture/smkalami-skills/) | 2 | evo-search, tournament-search |
| [Imported from TalentOS-AI/ai-agent-skills](skills/architecture/talentos-ai-ai-agent-skills/) | 1 | openai-agents-sdk-sandbox |
| [Discovered in Atlas-Agents-Hub/muse-hub](skills/architecture/atlas-agents-hub-muse-hub/) | 1 | a2a-protocol |
| [Discovered in minh190902/gd-skills](skills/architecture/minh190902-gd-skills/) | 1 | gd-narrative-design |
| [Discovered in founden-bot/fastgpu-cursor-plugin](skills/architecture/founden-bot-fastgpu-cursor-plugin/) | 1 | gpu-procurement |
| [Discovered in founden-bot/fastgpu-claude-plugin](skills/architecture/founden-bot-fastgpu-claude-plugin/) | 1 | gpu-procurement-founden-bot |

### Sentinel (29)

Healer skills that find where other skills fail and propose reviewed patches, plus MalSkill, which flags malicious skills for the operator's Fix it. Nothing is auto-merged.

| Category | Skills | Examples |
| --- | ---: | --- |
| [Drift healers](skills/sentinel/drift/) | 3 | drift-healer-architecture, drift-healer-coding, drift-healer-handy |
| [Hallucination healers](skills/sentinel/hallucination/) | 3 | **hallucination-healer-architecture**, hallucination-healer-coding, hallucination-healer-handy |
| [Format-loss healers](skills/sentinel/format-loss/) | 3 | **format-loss-healer-coding**, format-loss-healer-architecture, format-loss-healer-handy |
| [Context-overflow healers](skills/sentinel/context-overflow/) | 3 | context-overflow-healer-architecture, context-overflow-healer-coding, context-overflow-healer-handy |
| [Self-expanding healer](skills/sentinel/meta/) | 7 | **self-expanding-healer**, cost-sentinel, drift-detector, hallucination-fix |
| [Imported from MengTo/Skills](skills/sentinel/mengto-skills/) | 7 | 3d-falling-leaves, 3d-underwater-god-rays, atmosphere-background, background-grid-webgl |
| [Security healers](skills/sentinel/security/) | 3 | audit-log, malskill, pii-scrubber |

**Bold** = flagship template. Full list with descriptions: [docs/CATALOG.md](docs/CATALOG.md).
<!-- END GENERATED: tiers -->

**Flagships** are deeper, hand-written templates with worked examples, edge cases and extra test cases. There are 2-3 per tier:

- handy: meeting-summarization, invoice-drafting, resume-tailoring
- coding: python-engineering, visual-cpp-engineering, full-stack-development
- architecture: security-architecture, infra-diagram-fetch, interview-designer
- sentinel: self-expanding-healer, format-loss-healer-coding, hallucination-healer-architecture

## Anatomy of a skill

~~~text
skills/<tier>/<category>/<skill-id>/
  SKILL.md        frontmatter (name, description, license, metadata: version, tags, tier, category, origin, source_*)
                  + When to use, Inputs, How to work, Expert guidance, Failure modes, Example output, Next options
  skill.yaml      structured definition: triggers (positive/negative), input_schema, output_schema (JSON Schema),
                  failure_modes, prompt template + variables, speech lines, next_options, source
  cases.yaml      SkilLab-test cases: at least one positive and one negative, plus trigger tests
  references/     long guidance moved out of SKILL.md (optional)
  scripts/ data/  helper scripts and sample data (optional)
~~~

Every description says what the skill does and ends with "Use when...". Each skill ends by offering next options,
so the conversation can carry on. `schemas/skill.schema.json` defines skill.yaml, and `tools/validate.py` enforces
the whole layout.

## The manifest

`skills.manifest.json` holds every skill: id, tier, category, path, description, triggers, input and output schemas,
failure modes, entry prompt, speech lines, next options and source. There are also indexes per tier
(`skills/<tier>/index.json`) and per category (`skills/<tier>/<category>/index.json`). It is generated, and CI fails
if it drifts from the skill folders. The spec is [docs/manifest-spec.md](docs/manifest-spec.md) and the schema is
[schemas/manifest.schema.json](schemas/manifest.schema.json).

## Sentinel: self-healing, proposals only

Sentinel has 14 healers. Twelve cover one failure class each (drift, hallucination, format loss and context overflow) in each tier
(handy, coding and architecture), tuned to the symptoms typical of that tier. The **self-expanding healer** clusters
SkilLab-test failures that no healer recognises and drafts new healers for a person to review. **MalSkill**
([SkilLab-MalSkill](https://github.com/spiderth0n/SkilLab-MalSkill)) flags skills with malicious intent and leaves the
**Fix it** action (quarantine the original, keep a clean replacement) to the operator.

The sentinel tier also has **audit-log** (sentinel/security), a logging Sentinel that is not a healer: it keeps a
local, append-only, redacted JSONL audit log of skill executions, routing decisions, heal attempts and MalSkill or
quarantine verdicts, with a hash chain you can verify (`skills/sentinel/security/audit-log/scripts/audit_log.py`).

Safety model ([docs/sentinel.md](docs/sentinel.md)):

1. Healers output **proposals as unified diffs**, with the evidence and a new or tightened test case. They never edit a skill themselves.
2. A person applies the diff, reruns SkilLab-test and the lint, and merges through a pull request.
3. The self-expanding healer writes drafts only to `skills/sentinel/_proposals/`, with `status: proposed`, and lists them in
   `REVIEW_QUEUE.md` and `review-queue.json`. Folders that start with `_` are ignored by the validator, the manifest and the
   router, so nothing activates or merges on its own. It never overwrites an existing proposal.

~~~bash
S=skills/sentinel/meta/self-expanding-healer
python $S/scripts/cluster_failures.py $S/data/sample-results.json            # dry run
python $S/scripts/cluster_failures.py results/ --write skills/sentinel/_proposals
~~~

**MalSkill import gate.** `tools/importers/common.py` scans every skill it writes with MalSkill (mandatory; install it with
`pip install -e ".[dev]"`). A malicious skill is rolled back and the import stops with `MalSkillBlocked`; a suspicious one is
imported with a warning (`MALSKILL_IMPORT_FAIL_ON=suspicious` blocks those too). Scan the whole library any time with
`malskill review .`, and see [docs/sentinel.md](docs/sentinel.md#malskill-the-14th-healer) for the Fix it flow.

## Testing

| Check | Command | In CI |
| --- | --- | --- |
| Layout, schemas, frontmatter, descriptions, cases | `python tools/validate.py` | every OS and Python version |
| Manifest and indexes are current | `python tools/build_manifest.py --check` | every OS and Python version |
| Unit tests (manifest, MCP server, healers, licences) | `pytest` | every OS and Python version |
| SkilLab-hub lint (strict) + SkilLab-test fake-model run of every case | `python tools/ecosystem_check.py --strict` | ubuntu, installed from GitHub |

To test one skill against real models, use SkilLab-test:
`skillab-test run skills/handy/finance/invoice-drafting --models grok,claude`.

## Nightly skill discovery and full-library sweep

`tools/discovery/` finds new MIT-licensed skill repos on GitHub and checks the whole library every night.

**On demand (candidate list only, no writes to GitHub):**

```bash
python -m tools.discovery discover            # table: repo URL, new skill count, licence confirmation, one-line summary
python -m tools.discovery discover --json     # the same as JSON
python -m tools.discovery sweep               # sanity + MalSkill on every skill in the library
```

Discovery searches GitHub for MIT repos with skill files (`SKILL.md`, `skill.json`, `SKILL.yaml`), confirms each repo's
licence through the GitHub API, and dedupes against the real current catalog by content hash (including the upstream
hashes recorded in `licenses/PROVENANCE-batch2.json` and near-identical content) and by source repo. Summaries come from
the repo description or the skill frontmatter. No LLM is used. Clones are shallow, sparse and blobless (only the skill
files, then a candidate skill's own folder), each clone is deleted as soon as it is inspected, and a run clones at most
40 repos and fetches at most 1 GB.

**Schedule:** [`.github/workflows/nightly-discovery.yml`](.github/workflows/nightly-discovery.yml) runs every day at
**2 AM IST** (`cron: "30 20 * * *"`, UTC) and can be started by hand with `workflow_dispatch` (input `dry_run`).

**The chain, for every discovered candidate skill, in this strict order:**

1. **MalSkill** (static + dynamic). A malicious skill stops here and gets its own GitHub issue straight away.
2. **Sanity check:** structure, valid metadata, a coherent purpose and no broken references. Failures are reported and not built.
3. **Build and test:** the skill is built into the SKILLS format with `write_skill()` (which runs the MalSkill import gate
   again), then the full suite runs inside the discovery job: `validate.py`, the manifest drift check, ruff, pytest,
   SkilLab-hub lint with the SkilLab-test fake model, and QG (Quality Gate, formerly Golden Gate) on the new skills (Ollama `qwen2.5:1.5b`,
   temperature 0, 3 samples, new-skill threshold 61.7, installed in the runner, no keys). The suite runs inside the job
   because pull requests opened with `GITHUB_TOKEN` do not trigger other workflows.

Skills that pass all three go into **one pull request** (branch `discovery/nightly`) for the owner to review and merge.
Nothing is auto-merged, and nothing is imported directly into `main`. At most 50 new skills are built per run; the rest
carry over to later nights.

**Full-library sweep,** in the same 2 AM run: the sanity check plus MalSkill on **all** skills in the library.

**Malicious flags,** from discovery or the sweep: each gets its **own** issue, separate from the nightly report, assigned
to and @mentioning `spiderth0n` so GitHub mobile notifies him. It names the skill, gives a plain-language reason and the
source repo, and links GitHub's abuse report (https://github.com/contact/report-abuse). Issues are deduplicated by skill
plus content hash: if an open issue for the same skill and hash exists, a comment is added instead. Skills already in
quarantine are listed in the report, not re-issued.

**Nightly report:** one issue per run covers every stage: candidates found, flagged by MalSkill, failed sanity, failed
build or tests, passed into the pull request, carried over, and the sweep results.

**Token policy:** the workflow uses only the built-in per-run `GITHUB_TOKEN`. No PATs, no stored keys, no other-service
API keys and no environment secrets. Upstream repos are cloned over public HTTPS without credentials. Permissions are
least privilege: `contents: write` (only to push the discovery branch), `pull-requests: write` (only to open the review
pull request) and `issues: write` (flag issues, comments and the report).

## Desktop and mobile

- **PWA**: `web/` is an installable, offline-capable catalog with search and tier and category filters. It works from 360px
  wide up to desktop. Run `make run` locally. The Pages workflow publishes it to
  https://spiderth0n.github.io/SkilLab-SKILLS/ once Pages is enabled.
- **MCP server**: `python tools/mcp_server.py` (stdio, standard library only) exposes `list_skills`, `search_skills`,
  `get_skill` and `route_request` to Claude Desktop or any MCP client:

~~~json
{ "mcpServers": { "skillab-skills": { "command": "python", "args": ["/path/to/SkilLab-SKILLS/tools/mcp_server.py"] } } }
~~~

## Package it with Replin

[Replin](https://github.com/spiderth0n/Replin) turns the MCP server into plugins for Claude Desktop, generic MCP clients,
Android and iOS. The manifest is at `replin/sample-manifest.json` (and also `replin.manifest.json`):

~~~bash
pip install git+https://github.com/spiderth0n/Replin
replin convert replin/sample-manifest.json --target claude_desktop --out dist
replin convert replin/sample-manifest.json --target generic_mcp    --out dist
replin convert replin/sample-manifest.json --target android_shell  --out dist
replin convert replin/sample-manifest.json --target ios_shell      --out dist
~~~

## Exporting to other agents

SkilLab-hub converts any skill to Claude, Cursor, Codex (AGENTS.md), Gemini (GEMINI.md), OpenAI GPTs or an MCP prompt
server. See [docs/exporting.md](docs/exporting.md).

## Contributing

- Add a skill under `skills/<tier>/<category>/<id>/` (SKILL.md, skill.yaml, cases.yaml), then run `make manifest check`.
- Imported content must be under MIT, Apache-2.0, CC0, CC-BY or BSD. Record the source URL, licence and author, and add the
  licence text to `licenses/`. Content with no licence, or a restrictive one, is not accepted.
- The importers and generators in `tools/importers/` are maintainer tools. They need local clones of the sources, so CI
  doesn't run them.

## Architecture

~~~text
tools/importers/     curation list, category map, importers and generators (maintainers only)
skills/              1384 skill folders + generated index.json files
schemas/             skill.schema.json, manifest.schema.json
tools/validate.py    structural validator        tools/build_manifest.py  manifest/index/catalog generator
tools/mcp_server.py  MCP server                  tools/ecosystem_check.py SkilLab-hub lint + SkilLab-test run
web/                 PWA catalog                 tests/                   pytest suite
~~~

## Limits

- The tests check structure, lint and routing with SkilLab-test's offline fake model and judge. They don't measure how
  well a skill performs with a real model. Use SkilLab-test with real models for that.
- Imported skills are adaptations, so check the upstream source linked on each skill for the original.
- Health, legal and financial skills give general information and carry a disclaimer. They are not professional advice.

## Golden set and QG (Quality Gate)

**Golden-set baseline: 72.0 / 100.** That's 20 skills (6 handy, 6 coding, 4 architecture, 4 sentinel) scored with
weighted rubrics against Ollama `qwen2.5:1.5b` (digest `65ec0654…`, temperature 0, 3 samples per input, seeds 42-44) on a
GitHub ubuntu-latest runner on 16 Dec 2026. By tier: architecture 85.4, handy 77.6, sentinel 74.2, coding 55.9.

Every PR that adds or changes a skill must include `evals/rubrics/<id>.yaml`. The required `golden-gate` check scores
the skill on the same model. A new skill needs at least **61.7**; a changed golden skill may not drop more than
max(15 points, its baseline sample spread) below its baseline. Details, the list of skills, the threshold rule and the limits are in
[evals/golden/README.md](evals/golden/README.md).

## Quality gates

This repo is part of the [SkilLab project](https://github.com/users/spiderth0n/projects/2). Every SkilLab repo requires a
`nightly-gate / status` check on `main`: it fails when the project's nightly real-provider run (SkilLab-Router
`nightly.yml`) is failing or more than 26 hours old. Add the `nightly-override` label to a pull request to bypass it
(for example, a PR that fixes the nightly). Full rules, the rulesets and the board sync:
[SkilLab-Router README, "Quality gates"](https://github.com/spiderth0n/SkilLab-Router#quality-gates).

## License

The code, schemas and original skills are under the [MIT License](LICENSE). Imported skills keep their upstream licence, recorded on
each skill and in [ATTRIBUTIONS.md](ATTRIBUTIONS.md), [NOTICE](NOTICE) and [licenses/](licenses/). End-user terms for packaged
builds are in [EULA.md](EULA.md).
