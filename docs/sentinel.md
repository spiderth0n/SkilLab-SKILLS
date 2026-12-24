# Sentinel: the self-healing tier

Sentinel has 14 healers. Thirteen watch SkilLab-test results and propose fixes; MalSkill flags skills with malicious
intent for the operator. None of them changes a skill on its own.

The tier also holds **audit-log** (sentinel/security), a logging Sentinel that is not a healer. It keeps local,
append-only JSONL logs of skill executions, routing decisions, heal attempts and outcomes, and MalSkill and quarantine
verdicts. Logs stay on the machine (per-user data folder, or `SKILLAB_AUDIT_LOG_DIR`), secrets are redacted before
writing, files rotate by size with age and total-size retention, and a hash chain can be checked with
`python skills/sentinel/security/audit-log/scripts/audit_log.py verify`. Query and export (JSON or CSV) are built in.
SkilLab-Router writes to the same log and offers `audit-log` commands, `GET /v1/audit-log` and MCP tools.

The tier also holds **skimmer** (sentinel/meta), a prompt skill that is not a healer. It skims an incoming prompt down to the user's own keywords, keeping their order and wording and adding no words; see SkilLab-Router's README for its configuration.

The tier also holds **hallucination-guard** (sentinel/meta), a check that is not a healer. Before an output passes, it compares claims such as skill names, tiers, counts, tools, commands, versions and links with the local catalog, manifests and known facts, reports each as verified, unverified or in conflict, and gives a pass or flag verdict. Run it with `python skills/sentinel/meta/hallucination-guard/scripts/hallucination_guard.py check "<output>"`; see SkilLab-Router's README for its configuration.

The tier also holds **hallucination-fix** (sentinel/meta), the follow-up to the guard and also not a healer. It works on content about a person, such as the questions SkilLab-RAID writes and the seed profile it builds. It compares each item with the person's own answers, corrects what those answers can repair and quarantines the rest. Run it with `python skills/sentinel/meta/hallucination-fix/scripts/hallucination_fix.py check record.json`. RAID and the Router carry an identical copy of the script.

## Healers

One healer per failure class per tier, each tuned to that tier's typical symptoms:

| Failure class | handy | coding | architecture |
| --- | --- | --- | --- |
| Drift (output wanders from the skill's job or format over turns) | drift-healer-handy | drift-healer-coding | drift-healer-architecture |
| Hallucination (invented facts, APIs, figures, citations) | hallucination-healer-handy | hallucination-healer-coding | **hallucination-healer-architecture** |
| Format loss (schema, headings, code fences or tables broken) | format-loss-healer-handy | **format-loss-healer-coding** | format-loss-healer-architecture |
| Context overflow (long inputs truncated, instructions dropped) | context-overflow-healer-handy | context-overflow-healer-coding | context-overflow-healer-architecture |

Plus **self-expanding-healer** (sentinel/meta) and **malskill** (sentinel/security). Bold = flagship.

## Safety model

1. **Proposals only.** A healer reads a failing skill and its SkilLab-test result and returns a unified diff against
   SKILL.md, skill.yaml or cases.yaml, with the evidence (case id, check, detail) and a confidence. It does not apply it.
2. **Every fix comes with a test.** Each proposal adds or tightens a case in cases.yaml that fails before the fix
   and should pass after it.
3. **Human review.** A person applies the diff, reruns `skillab-test` and the hub lint, and merges through a pull request.
4. **No self-activation.** The self-expanding healer drafts new healers into `skills/sentinel/_proposals/` with
   `status: proposed`, and lists them in `REVIEW_QUEUE.md` and `review-queue.json`. Folders starting with `_` are
   not skills: the validator, the manifest builder and the router all skip them, so a proposal is inert until a
   maintainer moves it into a category folder.
5. **Never overwrite.** The clustering script refuses to replace an existing proposal folder.
6. **Scope.** Healers work only on the skill named in the failure; they don't touch other skills, other repos or code.

## Self-expanding healer

`skills/sentinel/meta/self-expanding-healer/scripts/cluster_failures.py` (standard library only):

~~~bash
S=skills/sentinel/meta/self-expanding-healer
python $S/scripts/cluster_failures.py $S/data/sample-results.json                    # dry run: print clusters
python $S/scripts/cluster_failures.py results.json --write skills/sentinel/_proposals  # draft proposals
~~~

It routes failures that match the four known classes to their healers, groups the rest by check kind and shared
words, and drafts one proposed healer (SKILL.md, skill.yaml, cases.yaml) per cluster of at least two failures.

## MalSkill: the 14th healer

`skills/sentinel/security/malskill` is the skill form of [SkilLab-MalSkill](https://github.com/spiderth0n/SkilLab-MalSkill).
It scans a skill's prompt text, embedded code, tool calls, MCP configs, API calls and data-retention behaviour, and returns a
risk score, a verdict (safe, suspicious or malicious), a plain-language reason and the offending lines in diff style.

It works differently from the other healers. It does not write patch proposals. The flow is human in the loop:

1. MalSkill flags the skill and states the reason. Nothing else happens.
2. The operator who manages the library sees a **Fix it** action: `malskill fix <skill> --operator <name>`, HTTP
   `POST /v1/fix`, or the Fix it option in SkilLab-Router's chat.
3. Fix it generates a completely new skill: every flagged line, flagged MCP server and auto-approve setting is left out, and
   everything else stays. The replacement is rescanned and kept only if it scans safe, under the original name or `<id>-clean`.
4. The flagged original moves unchanged to `_quarantine/<id>@<sha8>/` at the repo root (outside `skills/`, so the validator,
   manifest and catalog never see it). It is never deleted. `_quarantine/quarantine.json` and `_quarantine/audit.jsonl` record
   the operator, the time, the reason and both hashes.
5. SkilLab-Router never routes or runs a quarantined skill, and SkilLab-hub never adds, converts, installs or exports one.

Where it runs:

- **Import gate (mandatory):** `write_skill()` in `tools/importers/common.py` scans each skill it writes. A malicious skill
  is rolled back (an earlier version is restored) and `MalSkillBlocked` stops the import.
- **Router pre-execution check:** on by default in SkilLab-Router; `SKILLAB_ROUTER_MALSKILL=0` turns it off.
- **Golden set:** `evals/rubrics/malskill.yaml` gates the skill on the golden-set model (66.7 against the 61.7 ship threshold).

Regenerate it with the other originals: `python tools/importers/build_originals.py`.

## The four watching Sentinels

These watch and report. They are not healers, so there are still 14 of those. Each has a script that runs offline with the
standard library, and SkilLab-Router runs the same file around its own requests.

- **Rate-limit Guardian** (`meta/rate-limit-guardian`) compares the tokens a session really used with its quota. Near the quota it
  works out a pause, and it stops when the largest call so far would no longer fit. The waiting itself is P-Delay's job. Without a
  quota it says NOT JUDGED.
- **PII Scrubber** (`security/pii-scrubber`) replaces emails, phone numbers, cards, ID numbers, addresses and listed names with
  placeholders before a text is logged or sent out. For keys and passwords it calls the audit-log skill's redaction. It goes by
  patterns, so a name nobody listed stays in.
- **Drift Detector** (`meta/drift-detector`) reads QG results from different weeks and compares them with the QG baseline. It needs two
  measured weeks on the same model, and names the drift healer that can write a proposal.
- **Cost Sentinel** (`meta/cost-sentinel`) adds up spend per skill and per request, and alerts when a request costs more than 3 times the
  median of earlier ones. It has no built-in prices: a model without one stays UNPRICED.

