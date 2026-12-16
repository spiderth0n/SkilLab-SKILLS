---
name: medical-device-software
description: Use for any question about the software inside a medical device, SaMD or regulated health app - which IEC 62304 safety class (A/B/C) it is and how much process and documentation that class needs, what to record about open-source or third-party libraries (SOUP, SBOM), trace matrix and release testing, IEC 81001-5-1 security, or the FDA documentation level and 524B cyber-device duties. Checks the user's files with four scripts that cite the clause.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, compliance-governance, alireza
  tier: architecture
  category: compliance-governance
  origin: imported
  source_url: https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/ra-qm-team/medical-device-software/skills/medical-device-software
  source_license: MIT
  source_author: Alireza Rezvani and contributors
---

# Medical Device Software

> Compliance and governance skill, imported from [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/ra-qm-team/medical-device-software/skills/medical-device-software) (MIT, by Alireza Rezvani and contributors) and normalised for SkilLab.

## When to use

- Use for any question about the software inside a medical device, SaMD or regulated health app - which IEC 62304 safety class (A/B/C) it is and how much process and documentation that class needs, what to record about open-source.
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

### Medical Device Software

> **Portability:** 4 stdlib scripts, no network. Fill CSVs, run, keep the output with the software file.
> **Not a conformity assessment.** IEC 62304 is paywalled: clause markers here come from two agreeing secondary sources (🟡) and your licensed copy prevails. A notified body or FDA reviewer can read a borderline call differently.

Software files fail review in the same places: a class claimed lower than the
harm allows, an "external" risk control that lives in the same software system,
a SOUP list with "latest" as the version and no anomaly review, a trace matrix
with risk controls nobody tested, and security treated as an afterthought.
Three classifications get confused, and they use different inputs:

| Question | Decided by | Assessed |
|---|---|---|
| IEC 62304 class A/B/C (which activities) | worst-case harm, clause 4.3 + A1 Fig. 3 | **after** risk controls external to the software system |
| FDA Basic / Enhanced (what you submit) | probable risk of death or serious injury | **before** any risk controls |
| FD&C Act 524B cyber device | software + any internet-capable path (USB counts) | not risk-based |

#### Workflow

```bash
# 1 - Classify: system and item classes, FDA level, cyber device?
python the upstream file software_safety_classifier.py --inventory the upstream file software_inventory.example.csv
# 2 - Gap check: is every activity the class requires done, with evidence?
python the upstream file lifecycle_gap_check.py --class B --security --assessment the upstream file lifecycle_assessment.example.csv
# 3 - SOUP: identified, specified, anomaly lists reviewed, in the SBOM?
python the upstream file soup_register_check.py --register the upstream file soup_register.example.csv --sbom the upstream file sbom.example.cdx.json --cyber-device
# 4 - Release: every requirement tested, every risk control verified?
python the upstream file trace_matrix_check.py --matrix the upstream file trace_matrix.example.csv --class C --release
```

Class first: steps 2 to 4 take the class from step 1. `--template` prints an
empty input; `lifecycle_gap_check.py --list --class X` prints the required ids.

#### The gates block on (exit 4)

1. A claimed class below what the harm allows, or an item below its system without a segregation rationale — 62304 4.3.
2. An external risk control used to lower the class that is not itself verified — 62304 4.3 (A1).
3. A required activity NOT MET, or NA where the clause is not conditional — the class table (A1 Table A.1).
4. A SOUP item with no exact version (8.1.2), no stated requirements (5.3.3/5.3.4) or no anomaly-list review (7.1.3) for class B/C, or past end of support with no plan.
5. A class B/C risk control with no hazard or no passing test (7.3.1, 7.3.3); with `--release`, any untested requirement or open failed result without an anomaly record (5.7, 5.8).
6. A cyber device with no vulnerability monitoring on a SOUP item — 524B(b)(1).

#### Hard rules

- **Unassessed is not MET.** The gap check refuses a file that skips a required id.
- **Unclassified is class C.** Unknown inputs never round down.
- **Severity decides the class, not probability.** Only verified external controls lower it.
- **Class A still tests.** Software system testing (5.7) applies to every class since A1.
- **Mark the confidence.** 🟢 primary text checked · 🟡 secondary sources agree · 🔴 not verified. EN 62304 and EN IEC 81001-5-1 are not cited in the OJ under the MDR (🟡, checked through Decision 2026/2479 of 9 Nov 2026); never claim presumption of conformity from them, and re-check the list when a new amending decision appears.
- **Never sign or submit.** The scripts prepare evidence; the manufacturer's named people approve the class, the release and the submission.

#### Scripts

| Script | Role | Exit codes |
|---|---|---|
| `the upstream file software_safety_classifier.py` | 62304 4.3 class per system and item, segregation, FDA documentation level, 524B cyber device | 0 classified · 2 findings · 3 bad input · 4 blocked |
| `the upstream file lifecycle_gap_check.py` | 62304 activities by class (+4.4 legacy), 81001-5-1 activities with `--security` | 0 ready · 2 gaps · 3 · 4 blocked |
| `the upstream file soup_register_check.py` | 8.1.2, 5.3.3/5.3.4, 7.1.3, end of support, 81001-5-1 risk-transfer category, SBOM cross-check (CycloneDX/SPDX) | 0 pass · 2 · 3 · 4 blocked |
| `the upstream file trace_matrix_check.py` | system → software requirement → test → result, risk control → hazard, release state | 0 pass · 2 · 3 · 4 blocked |

All support `--help`, `--sample`, `--template` and `--output json`.

#### References and assets

- `the upstream file classification_and_documentation_levels.md` — 62304 class decision path, external controls, segregation, FDA Basic/Enhanced, 524B, EU status, Edition 2 (10 sources)
- `the upstream file lifecycle_requirements_by_class.md` — every clause by class, legacy software, regulatory standing (7 sources)
- `the upstream file secure_lifecycle_81001_5_1.md` — 81001-5-1 clause map, ISH1:2025 risk transfer, mapping to 524B and MDCG 2019-16 (7 sources)
- `the upstream file soup_and_traceability.md` — SOUP evidence by class, SBOM, what reviewers check in a trace matrix (8 sources)
- `assets/*.example.csv`, `the upstream file sbom.example.cdx.json` — input formats, generated from each script's `--sample`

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

Adapted from alirezarezvani/claude-skills, file ra-qm-team/medical-device-software/skills/medical-device-software/SKILL.md, at commit 40b19f35dbeb. Licence: MIT. Copyright Alireza Rezvani and contributors. See LICENSE.txt or the repo's licenses/ folder.
