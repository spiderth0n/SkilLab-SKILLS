---
name: troubleshoot-observability
description: Coordinate Azure observability troubleshooting for application or agent health, runtime failures, operational latency, telemetry, monitoring, alerts, evidence-backed fixes and recovery. Use for an end-to-end observability investigation or explicit instrumentation, collection or alerting guidance. Not general resource/app/agent creation, model deployment, RBAC, cost or coding. Conceptual questions need no journey; explicit specialist requests stay direct. Actions require applicable approval.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, microsoft-skills, microsoft-skills
  tier: coding
  category: microsoft-skills
  origin: imported
  source_url: https://github.com/microsoft/skills/tree/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-observability/skills/troubleshoot-observability
  source_license: MIT
  source_author: Microsoft Corporation
---

# Troubleshoot Observability

> Imported from microsoft/skills skill, imported from [microsoft/skills](https://github.com/microsoft/skills/tree/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-observability/skills/troubleshoot-observability) (MIT, by Microsoft Corporation) and normalised for SkilLab.

## When to use

- Use for an end-to-end observability investigation or explicit instrumentation, collection or alerting guidance.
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

### Azure Observability skill plugin

Copilot chooses the next useful step; available tools execute approved operations.
This is instruction-guided routing, not a diagnostics engine or permission sandbox.

#### Current-request intent gate

On every user turn, before any journey header, diagram, discovery, onboarding
question or read, confirm a current operational observability request. "My API
is slow", an actual failure (including a failed deployment), or explicit
instrumentation/collection/alert design qualifies, including before deployment.
Conceptual questions get direct answers. Generic coding, creation, deployment
readiness, cost and unrelated topic switches get no journey, tools or onboarding.
Prior context is not sticky; clarify only genuinely ambiguous operational intent
with one minimal question. Explicit specialist requests stay direct.
Read intent details only for an ambiguous admission decision.

#### Standalone availability gate

For an admitted task, check availability before reading any cross-skill reference
or loading a sibling. Individual installation may omit them.
Use available core instructions in this bundle; their use below is conditional.
Unknown availability follows the missing-reference fallback.
Never download, install or attempt a mandatory missing sibling-file read.
Retain scope/window, evidence and budgets; report the precise handoff blocker and
smallest supported manual next step. Do not claim an absent specialist executed.
Canonical `azure-diagnostics` and `microsoft-foundry` are external dependencies:
discover them through the host under dependency selection,
never by assumed sibling paths. Missing external instructions do not block
the local evidence-only affected-path workflow or imply permission to install.
For agent/model/tool failures or AI-specific analysis, check the host's exposed
skills and load enabled, relevant `microsoft-foundry` instructions before
choosing a core fallback. Not bundled does not mean unavailable. Follow the
dependency selection checkpoint; unknown discovery is not confirmed absence.

#### Select one path

Load only the applicable guidance below, not every reference.

| Current need | Instructions to select |
|---|---|
| Find telemetry or resolve missing target/source | Available `connect-observability` |
| Broad health | Available `assess-observability-health` |
| Completed ranked health, no finding selected | Ask for selection; never auto-select rank 1 or reassess |
| Named alert, failure, slow operation or selected finding | Bounded affected-path investigation; host-discover canonical `azure-diagnostics` for service-specific expertise or `microsoft-foundry` for AI-specific expertise when needed |
| Missing scope/access or a live-read plan | Scope and permissions |
| Specialist handoff or additional capability need | Selection, then only the relevant matching/setup/trace contract |
| Evidenced issue: what should I do? | Next actions: supported fix, mitigation, PR/config proposal or alert/collection prevention |
| Effective change: did it work? | Available `verify-observability-fix` with supplied comparable evidence |
| Recovery verdict: how do I keep watching? | Monitoring follow-up |
| Explicit setup/design | Applicable available specialist; no invented gap or implicit provisioning |

#### Boundaries and presentation

Reuse confirmed source/schema, UTC window, selected findings and consumed/remaining
budgets. Supplied evidence needs no cloud, installation, scripts, jobs or saves.
Discover actual operations and access; no guessed tool names or topology.
Missing/denied/empty/stale/partial/failed/throttled evidence remains distinct;
insufficient evidence is INCONCLUSIVE, and correlation is not causation.
Reads, sensitive content, connections/sign-in, edits/persistence, jobs/traffic
and deployment/alert/infrastructure changes retain separate applicable approvals.
A "continue" retains only covered unexpired consent; honor stops and declines.

At journey entry, before a scope/approval question or specialist handoff, read
the indicator and show its fenced Mermaid
stepper below actual **Using:** / **Stage:**. Telemetry mapping stays within
Detect or Investigate; it does not postpone presentation. Repeat only at meaningful
transitions. On reported rendering failure use its text fallback, not an SVG file.
Locally inspected guidance uses **Instructions read:** and **host activation
unverified**. Show **Discovered:** only for relevant capabilities actually found;
discovery/loading is not execution.
Apply next actions at a substantive result or plan
review: explain missing source or the exact next action and separate approval.
Report planned tools separately from actual outcomes, skips and fallback.

Remediate means options and a reviewed plan, not automatic changes. Validate
means recovery comparison first, then optional monitoring; dashboards, quiet
alerts, deployment success and better evaluation scores are not recovery proof.
No dashboard or monitoring setup is required. Runtime/host behavior remains
unverified by offline instruction tests.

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

Adapted from microsoft/skills, file .github/plugins/azure-observability/skills/troubleshoot-observability/SKILL.md, at commit a50fc3f32c92. Licence: MIT. Copyright Microsoft Corporation. See LICENSE.txt or the repo's licenses/ folder.
