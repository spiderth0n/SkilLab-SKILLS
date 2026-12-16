---
name: azure-appservice-deploy
description: 'Code-only deploy to Linux Azure App Service: Python, Node.js, .NET, Java, PHP. WHEN: Flask, Django, FastAPI, Express, ASP.NET Core, Spring Boot, Laravel, Symfony. DO NOT USE FOR: Bicep, Terraform, IaC.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, microsoft-skills, microsoft-skills
  tier: coding
  category: microsoft-skills
  origin: imported
  source_url: https://github.com/microsoft/skills/tree/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/skills/azure-appservice-deploy
  source_license: MIT
  source_author: Microsoft Corporation
---

# Azure Appservice Deploy

> Imported from microsoft/skills skill, imported from [microsoft/skills](https://github.com/microsoft/skills/tree/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/skills/azure-appservice-deploy) (MIT, by Microsoft Corporation) and normalised for SkilLab.

## When to use

- Use when the user needs a code-only deploy to Linux Azure App Service: Python, Node.js, .NET, Java, PHP.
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

### Azure App Service — Code Deploy

Deploys Python, Node.js, .NET, Java, or PHP code to Azure App Service Linux (P0v3 by default). Creates RG + Plan + Web App if missing. Hand off to `azure-prepare` for VNet, Key Vault, databases, or IaC. Other hosts, Windows, .NET Framework, standalone WASM, WordPress, and cross-cloud migration are out of scope.

**MCP tools used**: `mcp_azure_mcp_subscription_list`, `mcp_azure_mcp_group_list`, `mcp_azure_mcp_appservice`, `mcp_azure_mcp_azd` (when `azure.yaml` is present).

#### Workflow

**Prerequisite:** Verify the latest stable Azure CLI; update with approval and recheck if needed.

1. **Resolve context — smart defaults, minimal prompts.** Only the app name is interactive; RG (`<app>-rg`), Plan (`<app>-plan`), region (current `az` default or `eastus2`), subscription are derived. create-app.md §1.
2. **Detect framework.** Identify the deployable project from manifests or the selected `azure.yaml` service. Ask if ambiguous; read only its guide: Python, Node.js, .NET, Java, or PHP.
3. **Choose path** — selected service `host: appservice` in `azure.yaml` → deploy-azd.md; skip manual creation. Different host → hand off, not CLI fallback. No `azure.yaml` → deploy-azcli.md.
4. **Ensure RG → Plan (`P0v3 --is-linux`) → Web App (`--runtime "<runtime>"`)** exist. Before creating a plan, invoke `azure-quotas` to check quota availability. On transient ARM errors, follow transient-retry.md. create-app.md.
5. **Set startup** — follow the selected guide.
6. **Configure build** — set `SCM_DO_BUILD_DURING_DEPLOYMENT=true` only for source builds. Build Java locally (or through `azd`); let `azd` publish .NET locally.
7. **Deploy** — `azd deploy <service>` or `az webapp deploy --type <artifact-type> --track-status false --enriched-errors true` (ZIP for source; JAR/WAR/EAR for Java).
8. **STOP. Print the post-deploy message** (post-deploy-message.md) and end the turn.

##### Hard rules

- **LINUX SCRIPTS** — normalize selected shell/startup files to LF, then verify no CR bytes remain. Stop on normalization, validation or packaging failure; deploy only a fresh package.
- ⛔ **NO POST-DEPLOY VERIFICATION** — after deploy returns, do not run `az webapp log tail`, `curl`, `Invoke-WebRequest`, or any health probe. App Service needs 2–3 min to warm; a quiet log or early 5xx is not failure.
- ⛔ **SHELL SAFETY** — for `--runtime` always use colon form (e.g. `"PYTHON:3.14"`). Never pipe form (pipe is a shell operator).
- ⛔ **NEVER `az webapp up`** — deprecated. Use Step 7 commands.
- ✅ **URL FORMAT** — present endpoints as `https://...` URLs.

#### Error Handling

See errors.md for the full symptom → cause → fix matrix. Quick triage: missing plan/app → re-run Step 4; container ping timeout → check startup (Step 5); missing dependencies → check build settings (Step 6).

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

Adapted from microsoft/skills, file .github/plugins/azure-skills/skills/azure-appservice-deploy/SKILL.md, at commit a50fc3f32c92. Licence: MIT. Copyright Microsoft Corporation. See LICENSE.txt or the repo's licenses/ folder.
