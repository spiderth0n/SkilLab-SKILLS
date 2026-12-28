---
name: career-ops-plugin-gmail
description: How to pull job leads from a Gmail label into the career-ops pipeline. Use when the user needs a how to pull job leads from a Gmail label into the career-ops pipeline.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, career-ops-hq-career-ops, career-ops-hq-career-ops
  tier: handy
  category: career-ops-hq-career-ops
  origin: imported
  source_url: https://github.com/career-ops-hq/career-ops/tree/aa0029c7015418ec0360d2fcd144608db111091a/plugins/gmail
  source_license: MIT
  source_author: Santiago Fernández de Valderrama
---

# Career Ops Plugin Gmail

> Discovered in career-ops-hq/career-ops skill, imported from [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops/tree/aa0029c7015418ec0360d2fcd144608db111091a/plugins/gmail) (MIT, by Santiago Fernández de Valderrama) and normalised for SkilLab.

## When to use

- Use when the user needs a how to pull job leads from a Gmail label into the career-ops pipeline.
- Not for: requests outside discovered in career-ops-hq/career-ops. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### gmail plugin

Reads a Gmail label, extracts clean job URLs from authentic (DMARC-passing)
emails, and returns them as leads. The engine writes them to the pipeline.

#### Command

- `node plugins.mjs run gmail` — ingest new leads from the configured label.

#### Setup

Put `GMAIL_CLIENT_ID` + `GMAIL_CLIENT_SECRET` + `GMAIL_REFRESH_TOKEN` in `.env`
(an OAuth Desktop client + a refresh token from the consent flow). Configure the
label + lookback in `config/plugins.yml`:

```yaml
plugins:
  gmail: { enabled: true, label: "Job Leads", days_back: 7 }
```

#### Data it produces

`Job[]` ({ title, url, company, location }) — the engine de-dups against the
pipeline and appends new ones. It maintains its own processed-message cursor in
`the upstream file gmail-state.json`, under your data root, to avoid re-reading the same
emails.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Result: <the main deliverable, following the workflow above>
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

Adapted from career-ops-hq/career-ops, file plugins/gmail/skill.md, at commit aa0029c70154. Licence: MIT. Copyright Santiago Fernández de Valderrama. See LICENSE.txt or the repo's licenses/ folder.
