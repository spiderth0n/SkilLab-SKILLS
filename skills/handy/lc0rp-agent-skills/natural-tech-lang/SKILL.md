---
name: natural-tech-lang
description: Rewrite a separate copy of supplied or selected English technical content using ASD-STE100-aligned controlled natural language while preserving the original. Use whenever the user invokes or tags $natural-tech-lang, requests controlled technical English or Simplified Technical English, or marks, highlights, comments on, selects, or attaches a technical phrase, procedure, warning, maintenance instruction, description, manual, PDF, DOCX, slide, spreadsheet text, or other technical documentation for a controlled-language copy. Apply the rewrite only to the marked scope when a scope is identifiable; treat the whole supplied item as the scope otherwise.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, lc0rp-agent-skills, lc0rp-agent-skills
  tier: handy
  category: lc0rp-agent-skills
  origin: imported
  source_url: https://github.com/lc0rp/agent-skills/tree/ea65d6de52ef2122c4090295f86d13d1c0374fd6/natural-tech-lang
  source_license: MIT
  source_author: 2026 Luke (lc0rp)
---

# Natural Tech Lang

> Imported from lc0rp/agent-skills skill, imported from [lc0rp/agent-skills](https://github.com/lc0rp/agent-skills/tree/ea65d6de52ef2122c4090295f86d13d1c0374fd6/natural-tech-lang) (MIT, by 2026 Luke (lc0rp)) and normalised for SkilLab.

## When to use

- Use when the user invokes or tags $natural-tech-lang, requests controlled technical English or Simplified Technical English, or marks, highlights, comments on, selects, or attaches a technical phrase, procedure, warning, maintena.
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

### Controlled Natural Technical Language

Create a precise, consistent English technical copy that reduces ambiguity for operators, maintainers, translators, and readers who use English as an additional language. Preserve the source exactly.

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
   - Use `<stem>-natural-tech-lang.<ext>` in the source folder by default.
   - If that name exists, append `-2`, `-3`, and so on. Do not overwrite an earlier copy.
   - If the source folder is not writable, use the designated task output folder and report its location.
   - Preserve the source format. Use the relevant document, PDF, presentation, spreadsheet, or browser skill when format-aware copying is necessary.
4. Preserve technical meaning and safety content.
   - Keep identifiers, part numbers, product names, commands, code, values, units, tolerances, limits, conditions, sequence, warnings, cautions, notes, tables, references, and cross-references accurate.
   - Do not add, remove, soften, or strengthen a requirement, permission, prohibition, warning, or safety classification.
   - Do not invent a technical noun, technical verb, procedure step, causal explanation, or approved alternative.
5. Remove only invocation markers from the copy. Preserve unrelated formatting, highlights, comments, and tracked changes.

#### Rewrite method

First classify the scope as procedural text, descriptive text, a note, or mixed technical content. Keep project terminology and any governing customer, regulatory, or style requirements.

Apply these ASD-STE100-aligned controls:

- Use one consistent term for each concept.
- Use an approved general word only in its approved meaning and part of speech when the current official dictionary is available.
- Keep necessary subject-specific terms as technical nouns or technical verbs and use them consistently.
- Prefer active voice. In descriptive text, retain passive voice only when the agent is genuinely unknown and an active rewrite would change the meaning.
- Use imperative verbs for procedural instructions.
- Put one instruction in each sentence, except when actions occur at the same time.
- Keep procedural sentences at 20 words or fewer.
- Keep descriptive sentences and note sentences at 25 words or fewer.
- Give each descriptive sentence one topic. Keep each descriptive paragraph focused and at no more than six sentences.
- Use simple verb forms. Avoid progressive, perfect, and other complex verb constructions unless the applicable technical term requires them.
- Avoid ambiguous pronouns. Repeat the applicable noun when two or more antecedents are possible.
- State conditions before the instruction when the reader must know the condition first.
- Keep notes informational. Put instructions, requirements, and limits in the procedure or applicable safety statement.
- Avoid Latin abbreviations and unnecessary synonyms.
- Use American English spelling unless an official project directive requires another spelling system.

Do not force a grammatical change that makes the technical statement false. Technical accuracy has priority over mechanical conversion.

#### Conformance language

Use `ASD-STE100-aligned` or `controlled natural technical language` for ordinary rewrites. Claim `ASD-STE100 compliant` only after checking the complete text against the current official issue, including every applicable writing rule and dictionary entry. Record the issue used. If the official dictionary is unavailable, flag unverified vocabulary instead of claiming compliance.

#### Output

For inline text, return exactly these sections:

```markdown
### Original (unchanged)
[verbatim source text]

### Controlled natural technical language copy
[rewritten text]
```

For a file, provide the new copy and report:

- the output path;
- the rewritten scope;
- confirmation that the original remained unchanged;
- the ASD-STE100 issue used, if strict checking occurred;
- any unverified vocabulary or fidelity item requiring human review.

#### Final checks

- Compare every technical identifier, number, unit, limit, condition, instruction, and safety statement with the source.
- Confirm sentence-length limits and one-instruction-per-sentence treatment.
- Confirm terminology and pronoun consistency.
- Confirm only the intended scope changed.
- Recompute the source hash when a local file was involved.
- Open or render the copy when the format supports visual verification.
- Stop only after the copy exists, the source is verified unchanged, and the output location and conformance level are reported.

Read the upstream file asd-ste100.md before a substantial rewrite, a strict compliance claim, or any rewrite of safety-critical technical content.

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

Adapted from lc0rp/agent-skills, file natural-tech-lang/SKILL.md, at commit ea65d6de52ef. Licence: MIT. Copyright 2026 Luke (lc0rp). See LICENSE.txt or the repo's licenses/ folder.
