---
name: venue-deadlines
description: Use when choosing where to submit a paper or tracking submission deadlines, to get official dates converted to local time plus sourced acceptance rates.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, talentos-ai-ai-agent-skills, talentos-ai-ai-agent-skills
  tier: handy
  category: talentos-ai-ai-agent-skills
  origin: imported
  source_url: https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/venue-deadlines
  source_license: MIT
  source_author: 2026 Jimmy Wang
---

# Venue Deadlines

> Imported from TalentOS-AI/ai-agent-skills skill, imported from [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/venue-deadlines) (MIT, by 2026 Jimmy Wang) and normalised for SkilLab.

## When to use

- Use when choosing where to submit a paper or tracking submission deadlines, to get official dates converted to local time plus sourced acceptance rates.
- Not for: requests outside imported from talentos-ai/ai-agent-skills. Say so and suggest a better-suited skill.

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

### Venue & deadline tracking
1. Take dates only from the official CFP page (the conference site or the workshop's own page, and ACL Rolling Review at https://aclrollingreview.org/dates for ACL-family venues). Use aggregators (aideadlin.es, ccfddl) only as leads to check.
2. Record for each venue: name, URL, abstract deadline, paper deadline, timezone stated, commitment deadline (ARR), notification date, page limits, anonymity period, and the date you checked.
3. Convert times. AoE = UTC-12. Example: `python3 -c "from datetime import datetime;from zoneinfo import ZoneInfo as Z;print(datetime(2026,12,15,23,59,tzinfo=Z('Etc/GMT+12')).astimezone(Z('Asia/Shanghai')))"` (Etc/GMT+12 means UTC-12). Use the reader's timezone and label it.
4. Acceptance rates: cite the venue's own stats or opening slides, the proceedings front matter, or the ACL wiki "Conference acceptance rates" page. Give the year and the source link, and mark any estimate as an estimate.
5. Recheck deadlines a week before. Extensions get posted on the CFP page and the venue's X/Twitter account.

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

Adapted from TalentOS-AI/ai-agent-skills, file skills/venue-deadlines/SKILL.md, at commit 3b167bc71d12. Licence: MIT. Copyright 2026 Jimmy Wang. See LICENSE.txt or the repo's licenses/ folder.
