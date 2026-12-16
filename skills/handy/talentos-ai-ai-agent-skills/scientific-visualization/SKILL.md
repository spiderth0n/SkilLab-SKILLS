---
name: scientific-visualization
description: 'Use it after drafting ACL/EACL/ARR paper figures (with acl-paper-figures) for post-figure QA: WCAG contrast and grayscale palette audit, file metadata (PDF fonts/DPI), journal export planning, and honesty checklists. Do not replace acl-paper-figures for ACL column widths or Okabe-Ito encoding.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, talentos-ai-ai-agent-skills, talentos-ai-ai-agent-skills
  tier: handy
  category: talentos-ai-ai-agent-skills
  origin: imported
  source_url: https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/scientific-visualization
  source_license: MIT
  source_author: 2026 Jimmy Wang
---

# Scientific Visualization

> Imported from TalentOS-AI/ai-agent-skills skill, imported from [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/scientific-visualization) (MIT, by 2026 Jimmy Wang) and normalised for SkilLab.

## When to use

- Use it after drafting ACL/EACL/ARR paper figures (with acl-paper-figures) for post-figure QA: WCAG contrast and grayscale palette audit, file metadata (PDF fonts/DPI), journal export planning, and honesty checklists.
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

### Scientific visualization QA (local; from K-Dense `scientific-visualization`, MIT)

Source: https://github.com/K-Dense-AI/scientific-agent-the upstream file scientific-visualization
Commit: `a1043ef544e3a100c28e70a736b6cf32554d0677` (repo tip at install, 2026-10-19).
License: MIT — keep `LICENSE-K-Dense.md` with any copy. Cite if used in a manuscript:
Kassis et al. (2026), arXiv:2609.00065.

**Vetting (2026-10-19):** Bundled CLIs are network-free; no unexplained secrets.
Plotly/Kaleido Chrome path is optional and unused for our ACL matplotlib PDFs.
Does **not** ship ACL `COLUMN`/`TEXT` constants — keep using `acl-paper-figures`
`the upstream file acl_figstyle.py`. Rejects silent `bbox_inches="tight"` unless intentional.

#### When to use / when NOT
- **Use:** after figures exist; colour/contrast audit; greyscale separation; PDF
  metathe upstream file fonts; publisher checklist planning; integrity / deceptive-encoding review.
- **NOT:** first-pass ACL figure build (use `acl-paper-figures`); Gemini/architecture
  image generation; claiming automated pass = journal acceptance.

#### QA playbook (T1 / ACL)
1. Palette: `python the upstream file palette_audit.py --palette okabe_ito_on_white --background FFFFFF --role graphical` (and `--role normal-text` for labels).
2. File metadata: `python the upstream file image_metadata.py FIG.pdf` (and PNG); check Type 42 fonts, physical size vs ACL column/text width.
3. Export plan (advisory only): `python the upstream file export_plan.py --publisher acl` if profile exists, else treat ACL via `acl-paper-figures` widths (3.03 in / 6.30 in).
4. Manual checklist from `the upstream file publication_guidelines.md` + Final review checklist in `UPSTREAM-SKILL.md`: zero baseline for bars, named uncertainty, redundant colour, no dual axes, no decorative 3D, missing values explicit.
5. View greyscale `_grey.png` and colour PNG at print size; do not certify accessibility from CLI alone.

Upstream full text: `UPSTREAM-SKILL.md`. Assets/the upstream file references mirrored beside this file.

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

Adapted from TalentOS-AI/ai-agent-skills, file skills/scientific-visualization/SKILL.md, at commit 3b167bc71d12. Licence: MIT. Copyright 2026 Jimmy Wang. See LICENSE.txt or the repo's licenses/ folder.
