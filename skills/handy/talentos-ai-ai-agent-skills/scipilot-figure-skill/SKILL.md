---
name: scipilot-figure-skill
description: 'Use as a visualization advisor before or while revising scientific data figures: chart-type choice, anti-pattern interception (dual Y, pie, rainbow, truncated axes, mean bars with tiny n), and visual self-check checklists. Complements acl-paper-figures; does not replace ACL print-size style. Use when the user needs a use as a visualization advisor before or while revising scientific data figures: chart-type choice, anti-pattern interception (dual Y, pie, rainbow, truncated axes, mean bars with tiny n), and visual self-check checklists.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, talentos-ai-ai-agent-skills, talentos-ai-ai-agent-skills
  tier: handy
  category: talentos-ai-ai-agent-skills
  origin: imported
  source_url: https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/scipilot-figure-skill
  source_license: MIT
  source_author: 2026 Jimmy Wang
---

# Scipilot Figure Skill

> Imported from TalentOS-AI/ai-agent-skills skill, imported from [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/scipilot-figure-skill) (MIT, by 2026 Jimmy Wang) and normalised for SkilLab.

## When to use

- Use when the user needs a use as a visualization advisor before or while revising scientific data figures: chart-type choice, anti-pattern interception (dual Y, pie, rainbow, truncated axes, mean bars with tiny n), and visual self-check checklists.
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

### SciPilot figure advisor (local; from Haojae/scipilot-figure-skill, MIT)

Source: https://github.com/Haojae/scipilot-figure-skill
Commit: `43098ddb9e6a6d142218540c114f9ed38922fc42` (2026-10-19 install).
License: MIT — keep `LICENSE-scipilot.txt`. Upstream skill last push 2026-06-15.

**Vetting (2026-10-19):** Local matplotlib/seaborn/plotly tooling; optional
SciencePlots/pypdf/kaleido degrade gracefully. No required API keys. Scripts do
not exfiltrate. **Does not** draw schematics/flowcharts/teasers — those stay on
TikZ / `acl-paper-figures` canvas figures. No ACL column constants — keep
`acl_figstyle.py`.

#### When to use / when NOT
- **Use:** picking chart type; auditing for viz pitfalls; visual review checklist
  after render; advising against dual axes / pie / rainbow / bad truncation.
- **NOT:** installing Auto `paper-figure` defaults (`tab10`, `bbox_inches=tight`);
  replacing Okabe-Ito + ACL widths; generating architecture diagrams.

#### Anti-pattern checklist (from `the upstream file viz_pitfalls.md`)
Fail if present without justification: mean bars with n<10/group and no raw points;
dual Y-axis for unrelated vars; pie/3D pie; Y truncated to exaggerate bar diffs;
rainbow/jet; connecting categorical means with lines; one figure with >1 core claim;
colour-only encoding without marker/hatch/label; legend colliding with data;
text <6 pt at final size; JPEG for line art; silent `bbox_inches=tight` changing
print size.

#### Visual review (from `the upstream file visual_review.md`)
After PNG render: missing glyphs / clipped text / overlapping ticks; legend over
data; panel-label alignment; greyscale separability; consistent scales across
panels; caption-ready uncertainty naming.

Upstream full text: `UPSTREAM-SKILL.md`. See `references/` and `scripts/`.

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

Adapted from TalentOS-AI/ai-agent-skills, file skills/scipilot-figure-skill/SKILL.md, at commit 3b167bc71d12. Licence: MIT. Copyright 2026 Jimmy Wang. See LICENSE.txt or the repo's licenses/ folder.
