---
name: cmmc-readiness
description: Use when a defense contractor or subcontractor is preparing for a CMMC 2.0 Level 2 self-assessment or C3PAO assessment, calculating or checking an SPRS score against NIST SP 800-171 Rev 2, deciding what can go on a POA&M, tracking POA&M closeout before Conditional status expires, or scoping assets, enclaves and cloud providers that handle CUI. Scores all 110 requirements with the 32 CFR 170.24 weights, blocks gaps that can never be deferred, and classifies the asset inventory into CMMC asset categories.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, compliance-governance, alireza
  tier: architecture
  category: compliance-governance
  origin: imported
  source_url: https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/ra-qm-team/cmmc-readiness/skills/cmmc-readiness
  source_license: MIT
  source_author: Alireza Rezvani and contributors
---

# CMMC Readiness

> Compliance and governance skill, imported from [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/ra-qm-team/cmmc-readiness/skills/cmmc-readiness) (MIT, by Alireza Rezvani and contributors) and normalised for SkilLab.

## When to use

- Use when a defense contractor or subcontractor is preparing for a CMMC 2.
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

### CMMC Readiness

> **Portability:** 3 stdlib scripts, no network, no SPRS connection. Fill CSVs, run, keep the output with the SSP.
> **Not an assessment and not legal advice.** A C3PAO or DIBCAC assessor decides MET; the Affirming Official affirms in SPRS.

Level 2 assessments fail in predictable ways: a 5-point gap someone planned to
put on a POA&M, an SSP that misses half the assets, a cloud drive holding CUI
without FedRAMP, and a Conditional status that quietly expires on day 181. Each
script catches one of these before the assessor does.

#### Workflow

```bash
# 1 - Scope: what is in the assessment, and what must the SSP say about it?
python the upstream file scope_classifier.py --inventory the upstream file inventory.example.csv
# 2 - Score: what is the SPRS score, and can we reach Conditional or Final status?
python the upstream file sprs_score.py --assessment the upstream file assessment.example.csv --output json > score.json
# 3 - Closeout: is the POA&M complete, deferrable, and on time?
python the upstream file poam_closeout.py --score score.json --poam the upstream file poam.example.csv \
  --conditional-date 2026-06-15 --as-of 2026-11-01
```

**Step 1** sorts every asset into the 32 CFR 170.19 categories (CUI, Security
Protection, Contractor Risk Managed, Specialized, Out-of-Scope) and blocks on
in-scope assets missing from the inventory or SSP, and on any cloud provider
holding CUI without FedRAMP Moderate or an equivalent body of evidence.

**Step 2** scores all 110 requirements (5, 3 or 1 point; partial credit only for
MFA and FIPS encryption; the SSP unscored but mandatory). It lists what must be
fixed before any assessment and what may go on a POA&M, and says how many points
short of 88 you would still be after fixing the blockers.

**Step 3** checks the POA&M against the score: every deferred gap has an item,
nothing ineligible is on it, every open item has an owner and a date before the
180-day deadline. It also prints the status calendar: closeout deadline, expiry,
and annual affirmation dates.

#### The gates block on (exit 4)

1. CA.L2-3.12.4 not met: no current SSP means no assessment can finish.
2. A NOT MET requirement worth more than 1 point (except SC.L2-3.13.11 encrypted but not FIPS-validated).
3. A NOT MET AC.L2-3.1.20, AC.L2-3.1.22, PE.L2-3.10.3, 3.10.4 or 3.10.5: never deferrable.
4. A score under 88 after everything deferrable is deferred.
5. POA&M items still open after the 180-day closeout deadline, or an annual affirmation missed.
6. An in-scope asset missing from the SSP or inventory, or a CSP holding CUI without FedRAMP.

#### Hard rules

- **Unassessed is not MET.** The score script refuses a file that does not list all 110 requirements.
- **MET means every objective.** The assessor tests the 320 NIST SP 800-171A objectives; one unmet objective makes the requirement NOT MET. Mark MET only with evidence per objective.
- **Score against Rev 2.** 32 CFR 170 and DFARS class deviation 2024-O0013 keep Level 2 on NIST SP 800-171 Rev 2; plan Rev 3 in the SSP roadmap, not the POA&M.
- **NA needs a reason the assessor will accept.** An NA without one is reported.
- **A POA&M is not implementation.** Deferral buys 180 days, not a waiver.
- **Never affirm for anyone.** Name the Affirming Official; the scripts only prepare the evidence.

#### Scripts

| Script | Role | Exit codes |
|---|---|---|
| `the upstream file sprs_score.py` | 110-requirement score, Conditional/Final eligibility, fix-first list | 0 final · 2 conditional · 3 bad input · 4 not eligible |
| `the upstream file poam_closeout.py` | POA&M vs score, deferral eligibility, owners, 180-day deadline, affirmation calendar | 0 ready · 2 open · 3 · 4 blocked/expired |
| `the upstream file scope_classifier.py` | Asset inventory → 170.19 categories, SSP/inventory/diagram gaps, ESP and FedRAMP checks | 0 · 2 findings · 3 · 4 blocked |

All support `--help`, `--sample` and `--output json`.

#### References and assets

- `the upstream file level2_scoring_and_status.md` — phases, weights, POA&M rules, status, affirmations (9 sources)
- `the upstream file scoping_and_providers.md` — asset categories, enclaves, ESPs and FedRAMP equivalency (6 sources)
- `the upstream file rev2_rev3_and_levels.md` — why you score Rev 2, preparing for Rev 3, Levels 1 and 3 (7 sources)
- `the upstream file assessment.example.csv`, `the upstream file poam.example.csv`, `the upstream file inventory.example.csv` — input formats
- `the upstream file assessment_readiness_signoff.md` — readiness sign-off before booking the assessment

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

Adapted from alirezarezvani/claude-skills, file ra-qm-team/cmmc-readiness/skills/cmmc-readiness/SKILL.md, at commit 40b19f35dbeb. Licence: MIT. Copyright Alireza Rezvani and contributors. See LICENSE.txt or the repo's licenses/ folder.
