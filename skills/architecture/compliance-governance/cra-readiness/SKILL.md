---
name: cra-readiness
description: Use when a company that sells software, connected devices or firmware in the EU asks whether the Cyber Resilience Act (CRA, Regulation 2024/2847) applies, has to report an actively exploited vulnerability or security incident under Article 14 (24h/72h deadlines, ENISA Single Reporting Platform), must classify products as important or critical, pick a conformity route or support period, check an SBOM, or get to CE marking by December 2027. Four deterministic scripts with cited articles.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, compliance-governance, alireza
  tier: architecture
  category: compliance-governance
  origin: imported
  source_url: https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/ra-qm-team/cra-readiness/skills/cra-readiness
  source_license: MIT
  source_author: Alireza Rezvani and contributors
---

# CRA Readiness

> Compliance and governance skill, imported from [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/ra-qm-team/cra-readiness/skills/cra-readiness) (MIT, by Alireza Rezvani and contributors) and normalised for SkilLab.

## When to use

- Use when a company that sells software, connected devices or firmware in the EU asks whether the Cyber Resilience Act (CRA, Regulation 2024/2847) applies, has to report an actively exploited vulnerability or security incident und.
- Not for: requests outside compliance and governance. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

**Disclaimer to include:** General information only, not legal advice. Laws vary by jurisdiction; recommend review by a qualified lawyer before relying on it.

## Expert guidance

### CRA Readiness

> **Portability:** 4 stdlib scripts, no network, nothing submitted anywhere. Fill CSVs, run, keep the output with the technical documentation.
> **Not legal advice and not a conformity assessment.** The manufacturer signs the declaration; on routes B+C and H a notified body decides.

The CRA has two clocks. **Article 14 reporting has applied since 11 September
2026** to every in-scope product on the EU market, including ones shipped years
ago. **Everything else applies from 11 December 2027** (Art 71(2)). Teams fail in
predictable ways: nobody can say when they became "aware", class I products are
planned on self-assessment while no harmonised standard is cited, a five-year
support period is set for a router people keep for eight, and the SBOM lists
packages but not what the product depends on.

#### Workflow

```bash
# 1 - Scope: which products, which class, which route, which CSIRT?
python the upstream file cra_scope_classifier.py --inventory the upstream file inventory.example.csv
# 2 - Report: is any Article 14 report due or overdue right now?
python the upstream file art14_report_clock.py --events the upstream file events.example.csv
# 3 - Conformity: can we sign the EU declaration of conformity?
python the upstream file annex_i_gap_check.py --assessment the upstream file assessment.example.csv
python the upstream file sbom_check.py --sbom the upstream file sbom.example.cdx.json
```

Run step 2 first whenever a vulnerability or incident is live: it is the only
step with a 24-hour deadline. `--list-categories`, `--list` and `--template`
print the Annex III/IV categories and the 39 assessment ids.

#### The gates block on (exit 4)

1. A conformity route the class does not allow (class I on module A without full harmonised standards; class II or critical on A) — Art 32.
2. A support period under five years when the product is used for five or more — Art 13(8).
3. No Member State to route Article 14 reports to — Art 14(7).
4. An Article 14 report past its deadline, or an event with no recorded awareness time — Art 14(2), 14(4).
5. An Annex I requirement NOT MET, or NA on one that applies to every product (all of Part II) — Annex I.
6. An SBOM that is not CycloneDX/SPDX JSON, names no product, or has no top-level dependencies — Annex I Part II(1).

#### Hard rules

- **Unassessed is not MET.** The gap check refuses a file that skips any of the 39 ids.
- **The clock runs from awareness, and you prove awareness.** No timestamp means the clock runs from detection.
- **Legacy is not exempt from reporting.** Products placed before 11 Dec 2027 owe Article 14 even unmodified, and after their support period ends (Art 69(3); Commission guidance).
- **Late is still owed.** Micro and small enterprises escape fines for a missed 24-hour early warning (Art 64(10)(a)), not the report.
- **Cite the article.** Every class, route and deadline call names its paragraph; borderline categories go to the notified body or authority, with Implementing Regulation (EU) 2025/2392 open.
- **Never submit for the user.** The scripts prepare; a named person submits on the SRP and signs the declaration.

#### Scripts

| Script | Role | Exit codes |
|---|---|---|
| `the upstream file cra_scope_classifier.py` | Scope (Art 2), role (Arts 19-22, 24), class (Art 7-8, Annex III/IV), routes (Art 32), legacy (Art 69), support period (Art 13(8)), reporting CSIRT (Art 14(7)) | 0 clear · 2 findings · 3 bad input · 4 blocked |
| `the upstream file art14_report_clock.py` | 24h / 72h / 14-day / one-month deadlines, content per report, user notice | 0 on time · 2 open · 3 · 4 overdue |
| `the upstream file annex_i_gap_check.py` | 39 ids across Annex I Parts I-II, Annex VII, Annex II; NA rules; evidence | 0 ready · 2 gaps · 3 · 4 blocked |
| `the upstream file sbom_check.py` | CycloneDX/SPDX JSON, primary component, top-level dependencies, versions, purl/CPE coverage | 0 pass · 2 · 3 · 4 fail |

All support `--help`, `--sample` and `--output json`.

#### References and assets

- `the upstream file reporting_article14.md` — dates, triggers, the three clocks, CSIRT routing, legacy products, penalties (7 sources)
- `the upstream file scope_classes_and_routes.md` — scope and exclusions, roles, Annex III/IV, Art 32 routes, support period (6 sources)
- `the upstream file essential_requirements_and_evidence.md` — every Annex I/II/VII item with typical evidence, retention periods, standards status (8 sources)
- `the upstream file article14_runbook.md` — standing set-up and per-event record for the SRP
- `the upstream file inventory.example.csv`, `the upstream file events.example.csv`, `the upstream file assessment.example.csv`, `the upstream file sbom.example.cdx.json` — input formats

## Failure modes this skill guards against

- **legal-advice-overreach**: Presents a legal conclusion as definitive advice for the user's jurisdiction. Keep to general information, add the disclaimer and recommend a lawyer.
- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Assessment: <the main deliverable, following the workflow above>
Assumptions: <anything inferred that the user should confirm>
Disclaimer: General information only, not legal advice. Laws vary by jurisdiction; recommend review by a qualified lawyer before relying on it.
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

Adapted from alirezarezvani/claude-skills, file ra-qm-team/cra-readiness/skills/cra-readiness/SKILL.md, at commit 40b19f35dbeb. Licence: MIT. Copyright Alireza Rezvani and contributors. See LICENSE.txt or the repo's licenses/ folder.
