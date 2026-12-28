---
name: career-ops-plugin-apify
description: How to scan a job source through an Apify actor as a keyed provider. Use when the user needs a how to scan a job source through an Apify actor as a keyed provider.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, career-ops-hq-career-ops, career-ops-hq-career-ops
  tier: handy
  category: career-ops-hq-career-ops
  origin: imported
  source_url: https://github.com/career-ops-hq/career-ops/tree/aa0029c7015418ec0360d2fcd144608db111091a/plugins/apify
  source_license: MIT
  source_author: Santiago Fernández de Valderrama
---

# Career Ops Plugin Apify

> Discovered in career-ops-hq/career-ops skill, imported from [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops/tree/aa0029c7015418ec0360d2fcd144608db111091a/plugins/apify) (MIT, by Santiago Fernández de Valderrama) and normalised for SkilLab.

## When to use

- Use when the user needs a how to scan a job source through an Apify actor as a keyed provider.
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

### apify plugin

A keyed provider: runs an Apify actor and maps its dataset items into the
scanner. It fires ONLY on a `portals.yml` entry that sets `provider: apify` —
never via auto-detection. Put `APIFY_TOKEN` in `.env`.

#### portals.yml entry

```yaml
tracked_companies:
  - name: "Indeed — VP Engineering (Chicago)"
    provider: apify
    actor: misceres/indeed-scraper
    input: { position: "VP of Engineering", location: "Chicago, IL", maxItems: 25 }
    field_map:
      title:    [positionName, title]    # array = first non-empty wins
      url:      url
      company:  [company, companyName]
      location: [location, formattedLocation]
```

#### Then

`node scan.mjs` runs the provider for that entry and writes the results to the
pipeline like any other source. An optional `field_map.description` caches the
JD locally under `jds/`.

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

Adapted from career-ops-hq/career-ops, file plugins/apify/skill.md, at commit aa0029c70154. Licence: MIT. Copyright Santiago Fernández de Valderrama. See LICENSE.txt or the repo's licenses/ folder.
