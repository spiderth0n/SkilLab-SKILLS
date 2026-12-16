---
name: plain-lang
description: Rewrite a separate copy of supplied or selected content using ISO 24495-1-aligned plain-language principles while preserving the original. Use whenever the user invokes or tags $plain-lang, asks for a plain-language version, or marks, highlights, comments on, selects, or attaches a phrase, passage, document, email, web page, PDF, DOCX, slide deck, spreadsheet text, or other text for a clearer reader-centred copy. Apply the rewrite only to the marked scope when a scope is identifiable; treat the whole supplied item as the scope otherwise.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, lc0rp-agent-skills, lc0rp-agent-skills
  tier: handy
  category: lc0rp-agent-skills
  origin: imported
  source_url: https://github.com/lc0rp/agent-skills/tree/ea65d6de52ef2122c4090295f86d13d1c0374fd6/plain-lang
  source_license: MIT
  source_author: 2026 Luke (lc0rp)
---

# Plain Lang

> Imported from lc0rp/agent-skills skill, imported from [lc0rp/agent-skills](https://github.com/lc0rp/agent-skills/tree/ea65d6de52ef2122c4090295f86d13d1c0374fd6/plain-lang) (MIT, by 2026 Luke (lc0rp)) and normalised for SkilLab.

## When to use

- Use when the user invokes or tags $plain-lang, asks for a plain-language version, or marks, highlights, comments on, selects, or attaches a phrase, passage, document, email, web page, PDF, DOCX, slide deck, spreadsheet text, or o.
- Not for: requests outside imported from lc0rp/agent-skills. Say so and suggest a better-suited skill.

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

### Plain Language

Create a clearer copy that helps the intended reader get, find, understand, and use the information. Preserve the source exactly.

#### Non-destructive copy contract

1. Identify the source and rewrite scope.
   - For selected, tagged, commented, or highlighted text, rewrite only that text.
   - For marked text inside a file, duplicate the complete file and change only the marked regions in the duplicate.
   - When the invocation applies to an attached or supplied item without a narrower mark, rewrite the complete item.
   - Treat unrelated highlights, comments, tracked changes, and annotations as content to preserve.
2. Preserve the original.
   - Do not edit, rename, move, delete, or overwrite the source.
   - For a local file, record a SHA-256 hash before work and confirm the same hash after creating the copy.
   - For cloud or connector content, leave the remote object unchanged and create a downloaded, exported, or local copy.
3. Create the copy before rewriting.
   - Use `<stem>-plain-lang.<ext>` in the source folder by default.
   - If that name exists, append `-2`, `-3`, and so on. Do not overwrite an earlier copy.
   - If the source folder is not writable, use the designated task output folder and report its location.
   - Preserve the source format. Use the relevant document, PDF, presentation, spreadsheet, or browser skill when format-aware copying is necessary.
4. Preserve all factual and operative content unless the user explicitly requests a substantive change.
   - Keep names, organizations, dates, numbers, units, formulas, citations, links, definitions, obligations, permissions, prohibitions, conditions, exceptions, qualifications, warnings, and table values accurate.
   - Do not invent facts, examples, evidence, commitments, or legal interpretations.
   - Keep the original language unless the user also asks for translation.
5. Remove only invocation markers from the copy. Preserve unrelated formatting, highlights, comments, and tracked changes.

#### Rewrite method

Infer the intended readers, their purpose, and the reading context from the source and request. Ask a question only when that missing information could materially change a high-consequence result.

Apply the four outcome tests together:

- Relevant: give readers the content they need for their purpose.
- Findable: organize and label information so readers can locate it quickly.
- Understandable: use wording, sentences, examples, and design the readers can follow.
- Usable: make actions, decisions, rights, obligations, and next steps explicit.

Use these techniques when they improve the reader outcome:

- Put the main message and required action early.
- Group related information and order it from the reader's perspective.
- Add informative headings, lists, tables, or signposts where the format permits.
- Prefer familiar, specific words. Define necessary technical terms at first use.
- Use direct syntax and active voice when the actor is known and important.
- Keep sentences and paragraphs focused. Split dense conditions carefully without changing their logic.
- State instructions in the order the reader must perform them.
- Replace vague references with precise nouns when ambiguity is possible.
- Remove repetition and background that the intended reader does not need.
- Preserve nuance. Simpler wording must not become a stronger, broader, or less qualified claim.

Do not rely on readability scores as proof of plain language. Judge whether the intended reader can find, understand, and use the content.

#### Output

For inline text, return exactly these sections:

```markdown
### Original (unchanged)
[verbatim source text]

### Plain-language copy
[rewritten text]
```

For a file, provide the new copy and report:

- the output path;
- the rewritten scope;
- confirmation that the original remained unchanged;
- any fidelity item that still needs human review, especially names, numbers, tables, links, layout, or legal effect.

#### Final checks

- Compare the copy with the source for factual, numerical, legal, and structural fidelity.
- Confirm only the intended scope changed.
- Confirm the copy is clearly distinguishable from the source.
- Recompute the source hash when a local file was involved.
- Open or render the copy when the format supports visual verification.
- Stop only after the copy exists, the source is verified unchanged, and the output location is reported.

Read the upstream file iso-24495-1.md when applying the standard to a substantial document or explaining the basis of the rewrite.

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

Adapted from lc0rp/agent-skills, file plain-lang/SKILL.md, at commit ea65d6de52ef. Licence: MIT. Copyright 2026 Luke (lc0rp). See LICENSE.txt or the repo's licenses/ folder.
