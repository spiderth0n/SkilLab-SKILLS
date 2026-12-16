---
name: nis2-readiness
description: Use when a cyberattack, ransomware or outage hits a hospital, utility, transport, digital-infrastructure or other EU company and it must report under NIS2 (Directive 2022/2555) or the German NIS2UmsuCG/BSIG - 24h early warning, 72h notification, one-month final report. Also for whether a company is an essential or important entity, BSI registration, management-board liability and training (Article 20), an Article 21 gap analysis, or one incident that also triggers DORA, CRA or GDPR reports. Four deterministic scripts with cited articles.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, compliance-governance, alireza
  tier: architecture
  category: compliance-governance
  origin: imported
  source_url: https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/ra-qm-team/nis2-readiness/skills/nis2-readiness
  source_license: MIT
  source_author: Alireza Rezvani and contributors
---

# NIS2 Readiness

> Compliance and governance skill, imported from [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/ra-qm-team/nis2-readiness/skills/nis2-readiness) (MIT, by Alireza Rezvani and contributors) and normalised for SkilLab.

## When to use

- Use when a cyberattack, ransomware or outage hits a hospital, utility, transport, digital-infrastructure or other EU company and it must report under NIS2 (Directive 2022/2555) or the German NIS2UmsuCG/BSIG - 24h early warning, 7.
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

### NIS2 Readiness

> **Portability:** 4 stdlib scripts, no network, nothing submitted anywhere. Fill CSVs, run, keep the output as evidence.
> **Not legal advice.** Member State transpositions differ; the national authority decides on designation and significance.

NIS2 is an entity duty, not a product duty. It catches medium and large
companies in the 18 Annex I/II sectors, plus some of any size (DNS, TLD, trust
services, public e-comms, sole providers). Management bodies approve and
oversee the measures and can be held liable (Art 20). Germany's NIS2UmsuCG has
applied since 6 December 2025: register with the BSI within three months
(BSIG §33). Teams fail the same ways: they size the group instead of the
entity, nobody records when they became aware, the 72-hour notification is
mistaken for the last report, and DORA entities report twice.

#### Workflow

```bash
# 0 - One event, several laws: which clocks run and who gets what?
python the upstream file eu_cyber_regime_router.py --profile the upstream file profile.example.json
# 1 - Scope: essential, important, or out? Which authority, which register?
python the upstream file nis2_scope_classifier.py --entities the upstream file entities.example.csv
# 2 - Report: is an early warning, notification or final report due now?
python the upstream file nis2_incident_clock.py --incidents the upstream file incidents.example.csv
# 3 - Measures: what blocks the Article 21 baseline?
python the upstream file art21_gap_check.py --assessment the upstream file assessment.example.csv [--digital-provider]
```

Run step 2 first whenever an incident is live: it is the only step with a
24-hour deadline. `--list-sectors`, `--list-special`, `--list` and `--template`
print the Annex I/II sectors, size-independent flags and the 30 assessment ids.

#### The gates block on (exit 4)

1. An entity with no size data: size decides essential vs important vs out (Art 2(1), Art 3; Rec 2003/361).
2. A report past its deadline, or significance still unassessed 24 h after awareness (Art 23(3)-(4)).
3. An Article 21 measure NOT MET, or an id left unassessed (Art 21(2)(a)-(j)).

#### Hard rules

- **Size the entity, not the group,** but count partner and linked enterprises as Rec 2003/361 does; say which figures you used.
- **Awareness is evidence.** No logged awareness time means the clock runs from detection.
- **72 hours is not the end.** A final report is due one month after the notification; a progress report if handling is still open.
- **DORA wins for financial entities** (Art 4 lex specialis): route them to `dora-readiness`, and check whether the Member State wants a copy to the CSIRT (DORA Art 19(1)).
- **Digital providers use 2024/2690.** DNS, TLD, cloud, data centres, CDNs, MSPs, MSSPs, marketplaces, search, social networks and trust services: pass `--digital-provider` for the Annex section behind each measure and the Art 3 significance thresholds.
- **Never submit for the user.** The scripts prepare; a named person reports to the CSIRT or authority (in Germany, the BSI portal).

#### Scripts

| Script | Role | Exit codes |
|---|---|---|
| `the upstream file nis2_scope_classifier.py` | Sector (Annex I/II), size (Rec 2003/361), essential/important (Art 3), size-independent cases (Art 2(2)), DORA overlap, jurisdiction (Art 26), registration (Art 27; BSIG §33) | 0 · 2 findings · 3 bad input · 4 blocked |
| `the upstream file nis2_incident_clock.py` | Significance (Art 23(3); 2024/2690 Arts 3-14), 24h / 72h / one-month deadlines, report content, recipients informed (Art 23(1)) | 0 on time · 2 open · 3 · 4 overdue |
| `the upstream file art21_gap_check.py` | 30 ids: governance (Art 20), Art 21(2)(a)-(j), reporting, registration; 2024/2690 Annex mapping | 0 ready · 2 gaps · 3 · 4 blocked |
| `the upstream file eu_cyber_regime_router.py` | NIS2 / DORA / CRA / GDPR for one entity and event, parallel clocks, open questions | 0 · 2 open questions · 3 |

All support `--help`, `--sample` and `--output json`.

#### References and assets

- `the upstream file scope_and_registration.md` — sectors, size rules, essential vs important, jurisdiction, German BSIG thresholds and §33 registration, fines (7 sources)
- `the upstream file incident_reporting_article23.md` — significance, the three reports, 2024/2690 thresholds, overlap with DORA, CRA and GDPR (7 sources)
- `the upstream file article21_measures.md` — each measure with typical evidence and the 2024/2690 Annex section (6 sources)
- `the upstream file incident_runbook.md` — standing set-up and per-incident record
- `the upstream file entities.example.csv`, `the upstream file incidents.example.csv`, `the upstream file assessment.example.csv`, `the upstream file profile.example.json` — input formats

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

Adapted from alirezarezvani/claude-skills, file ra-qm-team/nis2-readiness/skills/nis2-readiness/SKILL.md, at commit 40b19f35dbeb. Licence: MIT. Copyright Alireza Rezvani and contributors. See LICENSE.txt or the repo's licenses/ folder.
