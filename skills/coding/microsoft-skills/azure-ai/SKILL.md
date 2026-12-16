---
name: azure-ai
description: 'Build and troubleshoot Azure AI Search, Speech, Document Intelligence, Content Understanding, Translator, Language, Vision, Face, Content Safety, and OpenAI apps. WHEN: vector/hybrid/semantic search, indexer, Speech SDK logs, session/result ID, transcription, TTS, OCR, CU/DI 401/RBAC, translation, glossary, CLU, LUIS, Image Analysis, API retirement. Use when the user needs a build and troubleshoot Azure AI Search, Speech, Document Intelligence, Content Understanding, Translator, Language, Vision, Face, Content Safety, and OpenAI apps.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, microsoft-skills, microsoft-skills
  tier: coding
  category: microsoft-skills
  origin: imported
  source_url: https://github.com/microsoft/skills/tree/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/skills/azure-ai
  source_license: MIT
  source_author: Microsoft Corporation
---

# Azure AI

> Imported from microsoft/skills skill, imported from [microsoft/skills](https://github.com/microsoft/skills/tree/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/skills/azure-ai) (MIT, by Microsoft Corporation) and normalised for SkilLab.

## When to use

- Use when the user needs a build and troubleshoot Azure AI Search, Speech, Document Intelligence, Content Understanding, Translator, Language, Vision, Face, Content Safety, and OpenAI apps.
- Not for: requests outside imported from microsoft/skills. Say so and suggest a better-suited skill.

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

### Azure AI Services

#### Scope and Handoffs

| Request Scope | Route To |
|---------------|----------|
| Foundry projects, agents (Prompt/Hosted/Voice), model deployments (including GPT vision and language model prompting), fine-tuning, quota, project RBAC, Foundry VNet | `microsoft-foundry` |
| Foundry IQ knowledge bases and connectors | `foundry-iq` (separate `foundry-iq-skills` plugin; if absent, say so) |
| Azure API Management AI Gateway policies (`llm-content-safety`, semantic cache, token limits) | `azure-aigateway` |
| Classic AI Search, Speech SDK/REST/batch, Document Intelligence, Content Understanding, Translator, Azure Language (text analysis, CLU, question answering, LUIS migration), Azure Vision Image Analysis/Read, Face, standalone Content Safety, OpenAI SDK | Stay in `azure-ai` |
| Roles, private endpoints, Studio storage or data handling for Document Intelligence or Content Understanding calls (including CU in the Foundry portal) | Stay in `azure-ai` |

#### Services and Diagnostic Workflows

Read the matching reference before diagnosing errors, validating local inputs, or collecting support evidence.

**Answer contract** for every diagnosis in this skill:
- End with a **Verify** step the user runs after the fix: the exact call or rerun and the expected result (for example `401001` → `200`, `201` on submit, `202` plus `Operation-Location` for asynchronous analyze, a clean rerun of the bundled tool, or a result URL on the user's own storage). Take it from the reference or the tool's `verify` field.
- Separate documented service contracts from local evidence and diagnostic leads; say explicitly when the available evidence cannot establish the cause or confirm a fix.

| Service | MCP / CLI | Preflight & Diagnostics |
|---------|-----------|-------------------------|
| **AI Search** (classic indexes, vector/hybrid/semantic queries, indexers/skillsets) | `azure__search` (`search_service_list`, `search_index_get`, `search_index_query`), `az search` | Index, query, and indexer diagnostics |
| **Speech** (STT, TTS, Fast/Batch Transcription, Batch Synthesis, SDK logs) | `azure__speech` (`speech_stt_recognize`, `speech_tts_synthesize`), `az cognitiveservices` | Speech SDK client diagnostics \| Audio & REST/batch preflight \| Request shape, auth & model expiry \| Batch storage, failures & 404s |
| **Document Intelligence** (`v4.0` Analyze, layout/OCR, custom extraction, classifiers, composed models) | `az cognitiveservices` | Input, v4 migration, and Analyze diagnostics \| Custom models, labels, and confidence |
| **Content Understanding** (analyzers, CU Studio, model defaults, custom analyzers) | `az cognitiveservices` | Setup, API versions, and defaults \| Custom analyzers \| Diagnostics |
| **Access, network, and data** for Document Intelligence and Content Understanding | `azure__role` (`role_assignment_list`), `az role`, `az network` | Roles and auth \| Studio storage \| Private networking \| Data handling \| Evidence without content |
| **Translator** (Text & Document Translation, glossaries, Blob auth, Custom Translator category) | `az cognitiveservices` | Text translation endpoint, headers & limits \| Document Translation & glossary preflight |
| **Language** (text analysis: sentiment, NER, PII, key phrases, language detection; CLU, question answering, LUIS migration) | `az cognitiveservices` | Limits, per-document errors & versions \| CLU, CQA & LUIS migration |
| **Vision** (Image Analysis 4.0/3.2, Read 3.2) and **Face** (detection, Limited Access, liveness) | `az cognitiveservices` | Image Analysis & Read \| Face |
| **Content Safety** (standalone `text:analyze`, `image:analyze`, `text:shieldPrompt`, blocklists) | `az cognitiveservices` | Standalone API preflight & diagnostics |
| **OpenAI** (direct SDK/API usage) | `az cognitiveservices` | .NET SDK |
| **Retired API versions** across the services above (`410 Gone`, `ApiVersionRetired`, LUIS, QnA Maker) | - | Lifecycle table & offline scanner |

**If Azure MCP is not enabled:** In Copilot CLI or Claude Code, ask the user to run `/mcp` and enable Azure MCP; in other hosts, ask the user to enable Azure MCP through the host's MCP configuration. Offline local preflight scripts do not require Azure MCP or Azure sign-in.

For keyless authentication patterns across Azure AI SDKs, read Azure Authentication Best Practices.

#### SDK Quick References

- **AI Search**: Python | TypeScript | .NET
- **OpenAI**: .NET
- **Vision**: Python | Java
- **Transcription**: Python
- **Translation**: Python | TypeScript
- **Document Intelligence**: .NET | TypeScript
- **Content Safety**: Python | TypeScript | Java

#### Service Documentation

- [Azure AI Search documentation](https://learn.microsoft.com/azure/search/search-what-is-azure-search)
- [Azure AI Speech documentation](https://learn.microsoft.com/azure/ai-services/speech-service/overview)
- [Azure AI Document Intelligence documentation](https://learn.microsoft.com/azure/ai-services/document-intelligence/overview)
- [Azure Content Understanding documentation](https://learn.microsoft.com/azure/ai-services/content-understanding/overview)
- [Azure AI Translator documentation](https://learn.microsoft.com/azure/ai-services/translator/overview)
- [Azure Language documentation](https://learn.microsoft.com/azure/ai-services/language-service/overview)
- [Azure Vision Image Analysis documentation](https://learn.microsoft.com/azure/ai-services/computer-vision/overview-image-analysis) | [Face documentation](https://learn.microsoft.com/azure/ai-services/face/overview-identity)
- [Azure AI Content Safety documentation](https://learn.microsoft.com/azure/ai-services/content-safety/overview)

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

Adapted from microsoft/skills, file .github/plugins/azure-skills/skills/azure-ai/SKILL.md, at commit a50fc3f32c92. Licence: MIT. Copyright Microsoft Corporation. See LICENSE.txt or the repo's licenses/ folder.
