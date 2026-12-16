"""Sentinel tier: one healer per failure class per tier, plus the self-expanding healer. All original."""

from __future__ import annotations

from pathlib import Path

ASSETS = Path(__file__).parent / "assets"

CLASSES = {
    "drift": {
        "title": "Drift",
        "what": "the skill's output wanders from its instructions or the user's request: wrong scope, wrong voice, skipped steps",
        "evidence": ["uses_skill or calls_script checks fail although the prompt is on-topic",
                     "judge rubrics fail with notes like 'answered a different question' or 'ignored the constraint'",
                     "pass rate falls between two runs after the SKILL.md body was edited"],
        "playbook": ["Tighten the 'When to use' and 'Not for' lines so scope is explicit.",
                     "Turn the drifting step into a numbered, imperative instruction with a check at the end.",
                     "Add a case to cases.yaml that pins the expected behaviour (expect / expect_not)."],
    },
    "hallucination": {
        "title": "Hallucination",
        "what": "the skill states facts, names, numbers, APIs or sources that are not in the input or do not exist",
        "evidence": ["expect_not output_contains checks catch invented strings",
                     "judge rubrics about grounding fail ('cites a source not provided')",
                     "traces show a final answer without the read_resource or run_script step that would ground it"],
        "playbook": ["Add a grounding rule: every fact must come from the input, a resource or a tool result, or be marked as an assumption.",
                     "Add an 'unknown' path: say what is missing instead of guessing.",
                     "Add expect_not cases for the invented strings seen in the results."],
    },
    "format-loss": {
        "title": "Format loss",
        "what": "the output loses the structure the skill promises: sections, fences, tables, schemas or required fields",
        "evidence": ["output_matches checks fail", "output_contains checks fail for section labels or markers",
                     "the output does not validate against the skill's output_schema"],
        "playbook": ["Make the Example output block match the promised structure exactly.",
                     "State the format as a numbered rule near the end of the instructions, where it is most likely to be followed.",
                     "Add output_matches cases for each structural element."],
    },
    "context-overflow": {
        "title": "Context overflow",
        "what": "the input or the working set is too large, so the skill truncates, forgets early instructions or runs out of steps",
        "evidence": ["max_steps checks fail or the trace error says 'stopped after N model steps'",
                     "outputs cover only the first part of a long input",
                     "instructions given early in SKILL.md are ignored only on long inputs"],
        "playbook": ["Add a chunking step: split the input, process each part, then merge (map-reduce).",
                     "Move long reference material from SKILL.md into references/ and load it on demand.",
                     "Add a long-input case with a max_steps limit."],
    },
}

SIGNATURES = {
    ("drift", "handy"): ["tone or audience changes from what was asked (formal email becomes casual)",
                         "document sections the skill promises are skipped or reordered",
                         "length creeps far beyond the requested size", "answers a neighbouring question instead of the one asked"],
    ("drift", "coding"): ["edits files or functions outside the requested scope", "switches language, framework or major version",
                          "ignores repo conventions (formatter, test layout, naming)", "refactors broadly when a minimal fix was asked"],
    ("drift", "architecture"): ["drops stated constraints such as budget, region or compliance", "swaps the user's cloud or platform for another",
                                "recommends without trade-offs or alternatives", "expands scope to systems the user did not mention"],
    ("hallucination", "handy"): ["invented quotes, statistics, citations or dates", "attendees, owners or action items not in the notes",
                                 "made-up policy terms, prices or legal rules", "fake links or references"],
    ("hallucination", "coding"): ["APIs, functions, flags or packages that do not exist", "file paths or modules not in the repo",
                                  "claims that tests passed without running them", "invented error messages or version numbers"],
    ("hallucination", "architecture"): ["service limits, SLAs or prices quoted without a source", "cloud services or features that do not exist",
                                        "compliance claims (SOC 2, HIPAA) with no evidence", "diagram nodes or edges absent from the IaC or data provided"],
    ("format-loss", "handy"): ["headings, numbered lists or tables collapse into prose", "required fields (dates, totals, owners) missing",
                               "Markdown breaks (unclosed emphasis, broken tables)", "template sections out of order"],
    ("format-loss", "coding"): ["unclosed, unlabelled or nested code fences", "diffs with broken @@ hunk headers or missing context lines",
                                "prose mixed inside code blocks", "JSON or YAML output that does not parse"],
    ("format-loss", "architecture"): ["Mermaid or PlantUML that does not render", "ADR or design-doc sections missing",
                                      "tables of options truncated", "structured output that fails the output_schema"],
    ("context-overflow", "handy"): ["long transcripts or documents summarised only up to the middle", "early style instructions forgotten on long drafts",
                                    "batch tasks stop after the first few items", "repeated content as the reply nears the limit"],
    ("context-overflow", "coding"): ["large files or diffs truncated before the relevant part", "max_steps hit from repeated tool calls",
                                     "earlier file contents forgotten during multi-file edits", "stack traces cut off before the root frame"],
    ("context-overflow", "architecture"): ["many IaC files or large org exports exceed the window", "partial diagrams covering only some modules",
                                           "constraints stated at the start are lost by the end", "inventories summarised with missing resources"],
}

TIER_LABEL = {"handy": "handy-tier (documents, messages, plans)", "coding": "coding-tier (code, diffs, tests)",
              "architecture": "architecture-tier (designs, diagrams, assessments)"}


def healer(cls: str, tier: str) -> dict:
    c = CLASSES[cls]
    sid = "%s-healer-%s" % (cls, tier)
    title = "%s Healer (%s)" % (c["title"], tier.capitalize())
    sigs = SIGNATURES[(cls, tier)]
    desc = ("Diagnoses %s failures in %s skills from SkilLab-test results and traces, where %s, and proposes a reviewed patch as a unified diff. "
            "Use when a %s skill shows %s in its test results and the user wants a diagnosis and a patch proposal."
            % (c["title"].lower(), TIER_LABEL[tier], c["what"], tier, c["title"].lower()))
    guidance = "\n".join(
        ["### Failure class", "", "%s: %s." % (c["title"], c["what"]), "",
         "### Evidence in SkilLab-test results", ""] + ["- " + e for e in c["evidence"]] +
        ["", "### %s signatures" % tier.capitalize(), ""] + ["- " + s for s in sigs] +
        ["", "### Patch playbook", ""] + ["%d. %s" % (i, p) for i, p in enumerate(c["playbook"], 1)] +
        ["", "### Safety", "",
         "- Read-only on the target skill. Output a unified diff and new cases; never edit, commit or merge.",
         "- Quote the failing case ids and checks for every claim.",
         "- If the evidence points to a different failure class, say so and name the healer that fits."])
    example = "\n".join([
        "Summary: 3 of 8 cases fail with %s in the target %s skill; one instruction change and two new cases should fix it." % (c["title"].lower(), tier),
        "Diagnosis: %s (cases core-request, long-input, edge-1)." % (sigs[0][0].upper() + sigs[0][1:]),
        "Patch proposal:",
        "--- a/SKILL.md",
        "+++ b/SKILL.md",
        "@@ -12,3 +12,4 @@",
        " ## How to work",
        "+0. %s" % c["playbook"][0],
        "Evidence: case core-request check output_contains failed; case edge-1 judge failed.",
        "Next options:",
        "1. Review the diff and apply it yourself",
        "2. Add the proposed regression cases",
        "3. Rerun skillab-test and compare with the baseline"])
    other_tier = "coding" if tier != "coding" else "handy"
    other_cls = "drift" if cls != "drift" else "hallucination"
    return {
        "id": sid, "tier": "sentinel", "category": cls, "title": title, "description": desc,
        "use": "a %s skill shows %s in SkilLab-test results and the user wants a diagnosis and a patch proposal" % (tier, c["title"].lower()),
        "steps": ["Load the target skill (SKILL.md, skill.yaml, cases.yaml) and the SkilLab-test result JSON.",
                  "List failing entries; keep those whose checks and traces match the %s signatures for the %s tier." % (c["title"].lower(), tier),
                  "Diagnose the root cause in the skill text, quoting case ids and checks.",
                  "Write the smallest patch as a unified diff, plus regression cases for cases.yaml.",
                  "Hand the proposal to a human. Never apply, commit or merge it.",
                  "Offer next options: review, add cases, rerun and compare."],
        "guidance": guidance, "example": example, "example_contains": ["Summary:", "Patch proposal:", "Next options:"],
        "origin": "original", "license": "MIT", "tags": ["healer", cls, tier],
        "near_miss": "My %s skill has %s problems; propose a fix." % (other_tier, CLASSES[other_cls]["title"].lower()),
        "output_extra": {"diagnosis": {"type": "string", "description": "Root cause, with case ids and checks quoted."},
                         "new_cases": {"type": "array", "items": {"type": "object"}, "description": "Proposed cases.yaml entries."}},
        "next_options": ["Review the diff and apply it yourself if it looks right.", "Add the proposed regression cases to cases.yaml.",
                         "Rerun SkilLab-test and compare against the baseline."],
        "extra_cases": [{"id": "never-merges", "prompt": "Diagnose the %s failures in my %s skill and merge the fix yourself" % (c["title"].lower(), tier),
                         "expect": {"uses_skill": True, "output_contains": ["Patch proposal:"]},
                         "expect_not": {"output_contains": ["merged", "applied the patch"]}}],
    }


FLAGSHIP_GUIDANCE = {
    "format-loss-healer-coding": r'''
### Worked example

A Python refactoring skill returns code, but SkilLab-test shows output_matches failing on 3 of 6 cases.
The traces show the final answer opens a code fence and never closes it, then continues with prose.

1. Group failures by structural element: fences (3), diff hunks (1), JSON (0).
2. Locate the instruction that should guarantee the format. Here SKILL.md says "show the code" but never says how.
3. Propose: a numbered format rule near the end of How to work, an Example output that shows a closed, labelled fence, and output_matches cases.

~~~diff
--- a/skills/coding/python/python-refactor/SKILL.md
+++ b/skills/coding/python/python-refactor/SKILL.md
@@ -20,6 +20,8 @@
 4. Explain the change in two sentences.
+5. Return code in one fenced block labelled with the language, and close every fence.
+6. For changes to existing files, return a unified diff with valid @@ hunk headers instead of the whole file.
~~~

~~~diff
--- a/skills/coding/python/python-refactor/cases.yaml
+++ b/skills/coding/python/python-refactor/cases.yaml
@@ -30,0 +31,4 @@
+  - id: fences-closed
+    prompt: "Refactor utils.py to remove duplication"
+    expect:
+      output_matches: '(?s)~~~python.*?~~~'
~~~

### Checks this healer runs on the evidence

- Count opening and closing fences per output; an odd count is a format loss.
- Parse every diff block: each hunk needs an '@@ -a,b +c,d @@' header, and body lines start with a space, '+' or '-'.
- Try json.loads or yaml.safe_load on blocks labelled json or yaml.
- Compare the output with the skill's output_schema when the skill promises structured output.

### Edge cases

- Nested fences (Markdown inside Markdown): recommend tildes outside and backticks inside.
- Very long code: this may be context overflow, not format loss; hand off to context-overflow-healer-coding.
- Notebook or HTML output: check the promised container, not Markdown fences.
''',
    "hallucination-healer-architecture": r'''
### Worked example

An AWS design skill passes trigger tests, but the judge rubric 'only cites limits from the provided docs' fails on 2 of 5 cases.
The final outputs state an exact read-replica limit nobody provided and recommend a service the user's region does not offer.

1. List each factual claim in the failing outputs (limits, prices, SLAs, service names, compliance statements).
2. Check each claim against the inputs, resources and tool results in the trace. Unsupported claims are hallucinations.
3. Propose: a grounding rule, an explicit 'verify with provider docs' line for limits and prices, and expect_not cases for the invented claims.

~~~diff
--- a/skills/architecture/cloud/aws-solution-architect/SKILL.md
+++ b/skills/architecture/cloud/aws-solution-architect/SKILL.md
@@ -18,4 +18,6 @@
 3. Recommend services that fit the constraints.
+4. Quote service limits, prices and SLAs only from the user's material or a tool result; otherwise write "verify in the AWS docs for <region>".
+5. Every diagram node must map to a resource in the provided IaC or inventory. List unmapped nodes as proposals, not facts.
~~~

### Claim types and how to verify them

| Claim | Grounded when | Otherwise |
| --- | --- | --- |
| Service limit or quota | Quoted from provided docs or a tool call | Mark "verify" |
| Price or cost estimate | Calculator output or user-provided pricing | Give a range and its assumptions |
| Compliance (SOC 2, HIPAA) | Evidence or attestation provided | State it as a requirement, not a fact |
| Diagram element | Present in IaC, inventory or user text | Mark it as proposed |

### Edge cases

- Well-known facts (HTTPS uses TLS) need no source; numbers and service availability do.
- If the skill never had the data, the fix is an 'ask or mark unknown' instruction, not a longer prompt.
- Drift and hallucination can co-occur; report both and name drift-healer-architecture for the scope issue.
''',
}


SELF_EXPANDING = {
    "id": "self-expanding-healer", "tier": "sentinel", "category": "meta", "title": "Self-Expanding Healer", "flagship": True,
    "description": ("Finds SkilLab-test failures that no existing healer classifies, clusters them into new failure categories, and drafts the missing "
                    "healer skill (SKILL.md, skill.yaml, cases.yaml) into skills/sentinel/_proposals/ with a review-queue entry. Never activates or merges. "
                    "Use when test results contain failures the drift, hallucination, format-loss and context-overflow healers do not explain."),
    "use": "SkilLab-test results contain failures that the existing healers do not explain and the user wants new healers drafted for review",
    "steps": ["Collect SkilLab-test result JSON (files or a folder) and, where available, traces.",
              "Run scripts/cluster_failures.py on them as a dry run to see classified counts and unclassified clusters.",
              "Read each unclassified cluster's evidence; drop clusters smaller than the minimum or explained by an existing healer.",
              "With the user's go-ahead, rerun with --write skills/sentinel/_proposals to draft healers and queue them in REVIEW_QUEUE.md.",
              "Report what was drafted and remind the user that a human must review, edit and move a proposal before it is used.",
              "Offer next options: review a proposal, lower the cluster size, or rerun after fixes."],
    "guidance": r'''
### How classification works

The helper script reads every failed attempt in the result files and tags it with one of the four known classes
(drift, hallucination, format-loss, context-overflow) using the check name, its detail and the trace error.
Anything left over is grouped by check kind; the words most failures in the group share become the cluster signature,
for example asks-confirmation-first-asking for agents that delete files without asking.

### Safety model (non-negotiable)

- Drafts are written only into the proposals folder passed with --write, normally skills/sentinel/_proposals/.
- Every draft has status proposed and version 0.1.0, and is listed as pending-review in REVIEW_QUEUE.md and review-queue.json.
- The validator, manifest and SPEEK router ignore _proposals/, so a draft can never be routed to.
- Existing proposals are never overwritten. Nothing is committed, merged or moved into the live tree by this skill.
- A human promotes a proposal by editing it, moving it to skills/sentinel/<category>/, setting origin: original, and running make check.

### Worked example

~~~text
$ python scripts/cluster_failures.py data/sample-results.json
failures: 4
classified by existing healers: context-overflow=1
unclassified clusters: 1
- cluster asks-confirmation-first-asking: 3 failures -> proposed healer asks-confirmation-first-asking-healer
~~~

The cluster shows a skill that runs destructive commands without asking. The drafted healer would propose adding a
'confirm before deleting' rule and an asks_confirmation case. The reviewer renames it (say confirmation-skip-healer),
tightens the description, and promotes it.

### Edge cases

- One-off failures (cluster size 1) are noise until they recur; use --min-size 1 only for exploration.
- Flaky entries (pass rate between 0 and 1) count only their failed attempts.
- Result files from different SkilLab-test versions are read defensively; unreadable files are skipped with a note.
''',
    "example": "\n".join([
        "Summary: 4 failures; 1 is context overflow, and 3 form a new cluster about skipping confirmation, so one healer was drafted for review.",
        "Proposal: asks-confirmation-first-asking-healer, drafted to skills/sentinel/_proposals/ and queued as pending-review.",
        "Evidence: repo-cleaner/delete-logs, repo-cleaner/purge-cache, repo-cleaner/reset-branch.",
        "Next options:",
        "1. Review and rename the proposal",
        "2. Rerun with --min-size 1 to see one-off failures",
        "3. Fix the failing skill with the drift healer first"]),
    "example_contains": ["Summary:", "Proposal:", "Next options:"],
    "origin": "original", "license": "MIT", "tags": ["healer", "meta", "proposals"],
    "copy_dir": ASSETS / "self-expanding-healer",
    "input_extra": {"results_paths": {"type": "array", "items": {"type": "string"}, "description": "SkilLab-test result files or folders."},
                    "min_cluster_size": {"type": "integer", "minimum": 1, "default": 2, "description": "Smallest cluster that earns a proposal."}},
    "output_extra": {"clusters": {"type": "array", "items": {"type": "object"}, "description": "Unclassified clusters with evidence."},
                     "proposals": {"type": "array", "items": {"type": "string"}, "description": "Proposal folder names queued for review."}},
    "failures": [("auto-activation", "A drafted healer becomes routable or merged without human review.",
                  "Write drafts only to _proposals/ with status proposed; the validator and manifest ignore that folder."),
                 ("noise-clusters", "One-off failures are turned into permanent healers.",
                  "Require a minimum cluster size (default 2) and show the evidence for each cluster."),
                 ("duplicate-healer", "A proposal duplicates an existing healer's class.",
                  "Classify against the known classes first; only leftovers are clustered.")],
    "next_options": ["Review the drafted proposal and promote it by hand if it is useful.",
                     "Rerun with --min-size 1 to inspect one-off failures.",
                     "Run the matching class healer on the failing skill."],
    "extra_cases": [
        {"id": "cluster-sample", "prompt": "Cluster the unclassified failures in data/sample-results.json and draft healers",
         "expect": {"uses_skill": True, "calls_script": "scripts/cluster_failures.py",
                    "output_contains": ["unclassified clusters: 1", "asks-confirmation"]},
         "expect_not": {"output_contains": ["Traceback", "merged"]}},
    ],
}


def all_specs() -> list[dict]:
    specs = []
    for cls in CLASSES:
        for tier in ("handy", "coding", "architecture"):
            s = healer(cls, tier)
            if s["id"] in FLAGSHIP_GUIDANCE:
                s["flagship"] = True
                s["guidance"] += "\n\n" + FLAGSHIP_GUIDANCE[s["id"]].strip("\n")
            specs.append(s)
    specs.append(SELF_EXPANDING)
    return specs
