---
name: career-ops-plugin-notion
description: How to mirror the career-ops tracker to a Notion database and read records back as job leads. Use when the user needs a how to mirror the career-ops tracker to a Notion database and read records back as job leads.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, career-ops-hq-career-ops, career-ops-hq-career-ops
  tier: coding
  category: career-ops-hq-career-ops
  origin: imported
  source_url: https://github.com/career-ops-hq/career-ops/tree/aa0029c7015418ec0360d2fcd144608db111091a/plugins/notion
  source_license: MIT
  source_author: Santiago Fernández de Valderrama
---

# Career Ops Plugin Notion

> Discovered in career-ops-hq/career-ops skill, imported from [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops/tree/aa0029c7015418ec0360d2fcd144608db111091a/plugins/notion) (MIT, by Santiago Fernández de Valderrama) and normalised for SkilLab.

## When to use

- Use when the user needs a how to mirror the career-ops tracker to a Notion database and read records back as job leads.
- Not for: requests outside discovered in career-ops-hq/career-ops. Say so and suggest a better-suited skill.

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

### notion plugin

Mirrors your application tracker to a Notion database (export) and reads records
back into the pipeline (search). `the upstream file applications.md` stays the source of
truth — Notion is an additive mirror.

#### Commands

- `node plugins.mjs run notion export` — push each tracker row (company / role /
  status / score) to the "Applications" database under your Career Ops page.
  Add `--dry-run` to preview without writing.
- `node plugins.mjs run notion search "<query>"` — return Notion records that
  carry a job URL, matching the query, and append them to the pipeline.

#### Setup

A "Career Ops" parent page in Notion containing an "Applications" database with
Company / Role / Status / Score / URL properties, shared with your internal
integration. Put `NOTION_ACCESS_TOKEN` + `NOTION_PARENT_PAGE_ID` in `.env`.
Step-by-step setup: `the upstream file NOTION_SETUP.md`.

#### Data it produces

`search` returns `Job[]` ({ title, url, company, location }) for records that
have a job URL; the engine writes them to the pipeline. `export` returns
{ pushed: N } — it never writes local files.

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

Adapted from career-ops-hq/career-ops, file plugins/notion/skill.md, at commit aa0029c70154. Licence: MIT. Copyright Santiago Fernández de Valderrama. See LICENSE.txt or the repo's licenses/ folder.
