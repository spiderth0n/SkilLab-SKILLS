---
name: acl-latex-paper
description: Use when writing or compiling a paper for an ACL-style venue (ACL/EMNLP/NAACL/EACL/ARR/workshops) in LaTeX, including anonymization, required sections and a compile check.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, talentos-ai-ai-agent-skills, talentos-ai-ai-agent-skills
  tier: coding
  category: talentos-ai-ai-agent-skills
  origin: imported
  source_url: https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/acl-latex-paper
  source_license: MIT
  source_author: 2026 Jimmy Wang
---

# Acl LATEX Paper

> Imported from TalentOS-AI/ai-agent-skills skill, imported from [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/acl-latex-paper) (MIT, by 2026 Jimmy Wang) and normalised for SkilLab.

## When to use

- Use when writing or compiling a paper for an ACL-style venue (ACL/EMNLP/NAACL/EACL/ARR/workshops) in LaTeX, including anonymization, required sections and a compile check.
- Not for: requests outside imported from talentos-ai/ai-agent-skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### ACL-style LaTeX paper
1. Template: `git clone --depth 1 https://github.com/acl-org/acl-style-files` (or the venue's Overleaf template). Do not change margins or fonts. Use `\usepackage[review]{acl}` for submission and `[final]` for camera-ready.
2. Structure: Abstract, Intro (state contributions), Related Work, Method/Data, Experiments, Results/Analysis, Conclusion, then **Limitations** (required, unnumbered, does not count toward pages), Ethics Statement (if relevant), References, Appendix. Fill in the ARR Responsible NLP checklist.
3. Page limits: long papers 8 pages, short papers 4 (check the CFP).
4. Anonymize: no names or affiliations, refer to your own work in the third person, use anonymized repo links (anonymous.4open.science), remove PDF metadata and acknowledgments.
5. Compile:
   - Install once: `curl --proto '=https' -fsSL https://drop-sh.fullyjustified.net | sh && sudo mv tectonic /usr/local/bin/` (or `apt-get install latexmk texlive-latex-extra texlive-fonts-recommended`).
   - Build: `tectonic -X compile main.tex` or `latexmk -pdf main.tex`.
   - Check: `pdfinfo main.pdf` (page count, no author metadata), `grep -i "undefined" main.log`, and no "??" in the PDF (`pdftotext main.pdf - | grep -n '??'`).
6. Before submitting: run the citation-verification skill, confirm every figure is readable in grayscale, and check every number in the text against the tables.

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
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

Adapted from TalentOS-AI/ai-agent-skills, file skills/acl-latex-paper/SKILL.md, at commit 3b167bc71d12. Licence: MIT. Copyright 2026 Jimmy Wang. See LICENSE.txt or the repo's licenses/ folder.
