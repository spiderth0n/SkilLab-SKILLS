# SkilLab-SKILLS

[![CI](https://github.com/spiderth0n/SkilLab-SKILLS/actions/workflows/ci.yml/badge.svg)](https://github.com/spiderth0n/SkilLab-SKILLS/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**The skills library for SkilLab.** 500+ professional agent skills in four tiers (handy, coding, architecture and
sentinel), each one a SKILL.md with JSON Schema inputs and outputs, trigger phrases, failure modes, a prompt template
and SkilLab-test cases. SPEEK routes requests with one generated file, `skills.manifest.json`.

Most skills were adapted from openly licensed projects (MIT, Apache-2.0, CC0), with the source, licence and author kept
on every skill. The rest were written here. See [ATTRIBUTIONS.md](ATTRIBUTIONS.md).

## Where it fits

| Project | Role |
| --- | --- |
| [Friday](https://github.com/spiderth0n/Friday) | The assistant that uses the skills. |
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

**534 skills**: handy 247, coding 184, architecture 90, sentinel 13. 12 flagship templates, 56 original, 478 imported with attribution.

### Handy (247)

Everyday professional work: writing, marketing, sales, finance, legal, HR, operations, education, design, data, research, health.

| Category | Skills | Examples |
| --- | ---: | --- |
| [Writing and editing](skills/handy/writing/) | 18 | academic-writing, ai-writing-auditor, clean-text, content-humanizer |
| [Marketing and growth](skills/handy/marketing/) | 31 | ab-test-setup, ad-creative, aeo-visibility-auditor, analytics-tracking |
| [Sales and commercial](skills/handy/sales/) | 14 | channel-economics, cold-email, commercial-forecaster, contract-and-proposal-writer |
| [Finance and accounting](skills/handy/finance/) | 11 | **invoice-drafting**, accounting-advisor, budget-planner, business-investment-advisor |
| [Legal and compliance](skills/handy/legal-compliance/) | 12 | agreement-review, freelancer-legal-risk, gdpr-ccpa-compliance, general-counsel-advisor |
| [HR and recruiting](skills/handy/hr-recruiting/) | 15 | **resume-tailoring**, candidate-comparison, career-counselor, cover-letter-writer |
| [Operations and project management](skills/handy/operations/) | 16 | business-analyst, capacity-planner, confluence-expert, event-logistics |
| [Education and tutoring](skills/handy/education/) | 18 | concept-map, debate-coach, explain-terms, flashcards |
| [Design and creative](skills/handy/design/) | 13 | algorithmic-art, apple-hig-expert, brand-guidelines, cinematic-shot-prompting |
| [Data and analysis](skills/handy/data-analysis/) | 8 | ab-test-analysis, chart-recommender, cohort-analysis, data-analyst |
| [Productivity](skills/handy/productivity/) | 10 | **meeting-summarization**, convert-to-markdown, decision-logger, deep-work |
| [Customer support and success](skills/handy/customer-support/) | 6 | churn-prevention, complaint-deescalation, customer-success-manager, knowledge-base-article |
| [Research](skills/handy/research/) | 27 | academic-paper, claim-analysis, clinical-research, compare-and-contrast |
| [Health and fitness (general information)](skills/handy/health-fitness/) | 7 | desk-worker-fitness, health-info-explainer, healthcare-admin, meal-planning |
| [Product management](skills/handy/product-management/) | 17 | agile-product-owner, assumption-mapping, backlog-grooming, business-idea-scoring |
| [Leadership and strategy](skills/handy/leadership/) | 24 | board-deck-builder, board-meeting-summary, business-risk-scenarios, ceo-advisor |

### Coding (184)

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

### Architecture (90)

System, security, cloud, data and enterprise architecture, plus fetch modes, interviews and assistants.

| Category | Skills | Examples |
| --- | ---: | --- |
| [Security architecture](skills/architecture/security/) | 21 | **security-architecture**, access-lifecycle, ad-security-reviewer, ai-security |
| [Cloud architecture](skills/architecture/cloud/) | 6 | aws-solution-architect, azure-cloud-architect, azure-infra-engineer, cloud-architect |
| [Infrastructure architecture](skills/architecture/infrastructure/) | 9 | infrastructure-architecture, m365-admin, network-engineer, network-troubleshooting |
| [Solution architecture](skills/architecture/solution/) | 11 | architect-reviewer, architecture-decision-record, design-document, design-review |
| [Enterprise architecture](skills/architecture/enterprise/) | 2 | capability-mapping, enterprise-architecture |
| [Data and AI architecture](skills/architecture/data/) | 4 | data-architecture, llm-architect, migration-architect, rag-architect |
| [Reliability and incident response](skills/architecture/reliability/) | 8 | chaos-engineer, incident-commander, incident-responder, launch-readiness-auditor |
| [Compliance and governance](skills/architecture/compliance-governance/) | 19 | capa-officer, cmmc-readiness, compliance-auditor, cra-readiness |
| [Diagram and org-chart fetch modes](skills/architecture/diagrams/) | 4 | **infra-diagram-fetch**, excalidraw-diagram, mermaid-diagram, org-chart-fetch |
| [Interview design](skills/architecture/interviews/) | 4 | **interview-designer**, interview-system-designer, interviewer-technique-analysis, mock-interviewer |
| [PA and security assistant](skills/architecture/assistants/) | 2 | personal-assistant, security-assistant |

### Sentinel (13)

Healer skills that find where other skills fail and propose reviewed patches. Proposals only, never auto-merged.

| Category | Skills | Examples |
| --- | ---: | --- |
| [Drift healers](skills/sentinel/drift/) | 3 | drift-healer-architecture, drift-healer-coding, drift-healer-handy |
| [Hallucination healers](skills/sentinel/hallucination/) | 3 | **hallucination-healer-architecture**, hallucination-healer-coding, hallucination-healer-handy |
| [Format-loss healers](skills/sentinel/format-loss/) | 3 | **format-loss-healer-coding**, format-loss-healer-architecture, format-loss-healer-handy |
| [Context-overflow healers](skills/sentinel/context-overflow/) | 3 | context-overflow-healer-architecture, context-overflow-healer-coding, context-overflow-healer-handy |
| [Self-expanding healer](skills/sentinel/meta/) | 1 | **self-expanding-healer** |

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

The sentinel tier has 12 healers, one for each failure class (drift, hallucination, format loss and context overflow) in each tier
(handy, coding and architecture). Each one is tuned to the symptoms typical of its tier. There is also a **self-expanding healer**. It clusters
SkilLab-test failures that no healer recognises and drafts new healers for a person to review.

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

## Testing

| Check | Command | In CI |
| --- | --- | --- |
| Layout, schemas, frontmatter, descriptions, cases | `python tools/validate.py` | every OS and Python version |
| Manifest and indexes are current | `python tools/build_manifest.py --check` | every OS and Python version |
| Unit tests (manifest, MCP server, healers, licences) | `pytest` | every OS and Python version |
| SkilLab-hub lint (strict) + SkilLab-test fake-model run of every case | `python tools/ecosystem_check.py --strict` | ubuntu, installed from GitHub |

To test one skill against real models, use SkilLab-test:
`skillab-test run skills/handy/finance/invoice-drafting --models grok,claude`.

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
skills/              534 skill folders + generated index.json files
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

## Golden set and quality gate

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
