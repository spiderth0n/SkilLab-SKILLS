---
name: worldbuilding-ledger
description: Constructs fictional settings as an explicit fact ledger with category constraints and consistency checks so a story world stays coherent as it grows. Use when the user builds or extends a story world and needs its facts tracked.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/SamoTech/skills-tree/tree/e05261ab97fab36507fa840fdf9ba80ced5b7c58/agent-skills/worldbuilding
  source_license: MIT
  source_author: Ossama Hashim (https://github.com/SamoTech)
---

# Worldbuilding Ledger

> Storytelling and creative writing skill, imported from [SamoTech/skills-tree](https://github.com/SamoTech/skills-tree/tree/e05261ab97fab36507fa840fdf9ba80ced5b7c58/agent-skills/worldbuilding) (MIT, by Ossama Hashim (https://github.com/SamoTech)) and normalised for SkilLab.

## When to use

- Use when the user builds or extends a story world and needs its facts tracked for consistency.
- Not for: requests outside storytelling and creative writing. Say so and suggest a better-suited skill.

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

### Worldbuilding

Category: Creative | Level: intermediate | Stability: experimental | Version: v1

#### Description

A fictional world breaks the moment its facts disagree: the bridge was built two centuries after the plague it preceded. This skill treats worldbuilding as a ledger — every established fact recorded once, with dates, places, and in-world sources — plus mechanical checks that new material does not contradict the record. The ledger is the artifact; prose merely cites it.

#### When to Use

Use when creating or extending a fictional setting — for novels, games, or campaigns — that will outlive a single writing session and must remain internally consistent.

Do not use for improvisational settings that exist for one scene; a ledger for throwaway fiction is overhead, not value.

#### Inputs

| Input | Type | Required | Description |
|---|---|---|---|
| `facts` | `map[name -> record]` | Yes | The established fact ledger with dates and sources |
| `draft` | `list[(name, value)]` | Yes | New material proposed for the ledger |
| `constraints` | `list[rule]` | No | Category rules, e.g. event ordering or population bounds |

#### Procedure

1. Record every accepted fact exactly once with its in-world date, location, and the source that established it.
2. Check every draft fact against the ledger before it is accepted; contradictions are reported with both records.
3. Encode ordering constraints between dated events so chronology is checked mechanically, not by memory.
4. Prefer reconciling a contradiction over retconning silently; when a retcon is chosen, record it as a new ledger entry.
5. Keep the ledger versioned with the work so any chapter can be traced to the world state it was written against.
6. Leave gaps explicitly marked as unknown; unrecorded is not the same as unrestricted.

#### Outputs

| Output | Type | Description |
|---|---|---|
| `ledger` | `map[name -> record]` | The updated fact ledger |
| `contradictions` | `list[(name, recorded, proposed)]` | Draft facts that conflict with the ledger |

#### Runnable Example

```python
def check_timeline(draft, known_years):
    """Flag draft events whose years contradict the recorded ledger."""
    contradictions = []
    for name, year in draft:
        if name in known_years and known_years[name] != year:
            contradictions.append((name, known_years[name], year))
    return contradictions

known_years = {"great bridge built": 1200, "second age begins": 1350}
draft = [("great bridge built", 1200), ("second age begins", 1250), ("plague of ash", 1401)]
print(check_timeline(draft, known_years))
```

#### Failure Modes

| Failure Mode | Cause | Mitigation |
|---|---|---|
| Chronology drift | Dates held in memory across chapters | Record every dated fact in the ledger and check drafts |
| Silent retcons | Old facts rewritten without a record | Log every retcon as its own ledger entry |
| Fact duplication | One event recorded with two dates | Key facts by a single canonical name |
| Unbounded invention | New material contradicts category rules | Check drafts against recorded constraints |
| False gaps | Unknown mistaken for unrecorded | Mark unknowns explicitly in the ledger |

#### Security and Authority Boundary

Fictional worlds can contain real patterns worth protecting: place names, cultures, and communities borrowed from reality deserve respectful, researched use, and the ledger documents provenance so inherited material is cited, not erased.

#### Evidence

This skill is grounded in dated public implementation references:

1. Wikipedia’s overview of worldbuilding (https://en.wikipedia.org/wiki/Worldbuilding).
2. Wikipedia’s overview of fiction as a narrative form (https://en.wikipedia.org/wiki/Fiction).

Honest boundary: these are implementation references, not adoption or demand evidence; this entry was added under the owner-directed corpus expansion recorded in `meta/memory/DECISIONS.md`, and no demand signal is claimed for it.

#### Changelog

| Date | Version | Change |
|---|---|---|
| `2026-10` | v1 | Initial entry added under the owner-directed corpus expansion |

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Draft: <the main deliverable, following the workflow above>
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

Adapted from SamoTech/skills-tree, file agent-skills/worldbuilding/SKILL.md, at commit e05261ab97fa. Licence: MIT. Copyright Ossama Hashim (https://github.com/SamoTech). See LICENSE.txt or the repo's licenses/ folder.
