---
name: abstract-writing
description: Writing abstracts that get papers read — structured content, the 5-sentence core, and journal-specific constraints. Use when the user needs a writing abstracts that get papers read — structured content, the 5-sentence core, and journal-specific constraints.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, atlas-agents-hub-muse-hub, atlas-agents-hub-muse-hub
  tier: handy
  category: atlas-agents-hub-muse-hub
  origin: imported
  source_url: https://github.com/Atlas-Agents-Hub/muse-hub/tree/42df6aa0b2b4740580a13e5a92c4391a3961b5ca/collections/library/skills/abstract-writing
  source_license: MIT
  source_author: Muse AI Agent Presets contributors
---

# Abstract Writing

> Discovered in Atlas-Agents-Hub/muse-hub skill, imported from [Atlas-Agents-Hub/muse-hub](https://github.com/Atlas-Agents-Hub/muse-hub/tree/42df6aa0b2b4740580a13e5a92c4391a3961b5ca/collections/library/skills/abstract-writing) (MIT, by Muse AI Agent Presets contributors) and normalised for SkilLab.

## When to use

- Use when the user needs a writing abstracts that get papers read — structured content, the 5-sentence core, and journal-specific constraints.
- Not for: requests outside discovered in atlas-agents-hub/muse-hub. Say so and suggest a better-suited skill.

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

### Abstract Writing

#### Working setup

Use the files, project settings, and connected tools available for this task. Read the relevant reference before changing an unfamiliar API or format. Run included commands from this skill folder, using the project's actual inputs.

#### When to use

- Writing the abstract for a paper, preprint, or conference submission
- Condensing a finished paper to 150–300 words without losing the findings
- Adapting one abstract across journals with different formats and limits
- Writing conference abstracts that get accepted for talks
- Diagnosing why an abstract fails to convey the work

#### Core concepts

- **The 5-sentence core:** (1) context — why this matters; (2) gap — what's unknown; (3) method — what you did; (4) results — what you found, with key numbers; (5) conclusion — what it means. Every effective abstract contains all five, whatever the journal's headings.
- **Numbers, not adjectives:** "increased by 43%" beats "increased substantially"; "n = 1,204" beats "a large sample". The abstract is where quantitative claims earn reading.
- **Standalone readability:** the abstract must make sense without the paper — define essential abbreviations, don't cite references (or keep to an absolute minimum where allowed), don't point at figures.
- **Tense discipline:** past tense for what you did and found; present tense for established knowledge and conclusions ("X is associated with Y").
- **The promise contract:** every claim in the abstract must appear in the body — abstracts get fact-checked against papers, and mismatches kill credibility.
- **Keyword thinking:** the title + abstract are what search indexes see — include the field's standard terms (not just your lab's pet names) so the right readers find it.

- **The "so what" test:** after drafting, ask what a reader gains from this abstract alone — if the answer is vague, the findings aren't stated concretely enough.
- **Structured vs unstructured:** structured abstracts (Background/Methods/Results/Conclusions) force completeness; unstructured ones need the same content in flowing prose — either way, all five core sentences must appear.
- **Keyword strategy:** include the field's standard terms (not just your lab's pet names) — the abstract is what search engines and indexing services see.

#### Practical workflow

##### 1. Draft from the 5-sentence core

1. Write one sentence for each: context, gap, method, results, conclusion. Don't worry about length yet.
2. Expand results to 2–3 sentences if the findings need it — results are the abstract's center of gravity (~40% of words).
3. Check: could a non-specialist in your field understand what was done and found? If not, the jargon density is too high.

##### 2. Compress ruthlessly

1. Cut throat-clearing ("In recent years, there has been growing interest in...") — start with the substance.
2. Replace phrases with words ("due to the fact that" → "because"); delete "very", "quite", "rather", "notably" on sight.
3. Merge sentences sharing a subject; prefer one precise verb over verb+noun constructions ("we measured" not "we performed measurements of").

##### 3. Adapt to the venue

1. **Structured abstracts** (Background/Methods/Results/Conclusions): fill each heading with its content — don't let Methods balloon; Results still dominate.
2. **Word limits:** 150 words (letters journals) vs 250–300 — prioritize in order: results, conclusion, method, gap, context. Cut context first, never results.
3. **Conference abstracts:** emphasize the question and the punchline — reviewers select for talks based on clarity of the takeaway.

##### 4. Verify and polish

1. Fact-check every number against the paper — abstract errors are the most visible errors.
2. Read it aloud: if you stumble, the sentence is too long — abstracts reward short sentences.
3. Test: hand it to a colleague outside the subfield; ask what the paper found. Their answer is what the abstract actually says.

##### 5. Adapt the abstract to the venue

1. Check the target journal's format: word limit (150–300), structured or not, the upstream file citation policy, abbreviation rules — format violations irritate editors before review starts.
2. For conferences: emphasize the question and the punchline over methods — program committees select for clarity of contribution.
3. For preprints: the abstract plus title is the entire first impression — invest disproportionately; it's also what gets indexed and summarized by AI tools.

##### 6. Quick-reference checklist

- [ ] All five core sentences present (context, gap, method, key result, meaning)
- [ ] Key quantitative result with uncertainty included
- [ ] Method described in one clause, not a paragraph
- [ ] No citations, figure references, or undefined abbreviations
- [ ] Written LAST, after all numbers are final
- [ ] "So what" test passed — a reader gains something from the abstract alone
- [ ] Word limit and format (structured/unstructured) match the venue
- [ ] Field-standard keywords included for discoverability

#### Common pitfalls

- **Adjective abstracts:** "novel", "robust", "significant" without numbers — claims without evidence don't survive the abstract.
- **Method-heavy, result-light:** 60% of words on how, one vague sentence on what was found — invert the ratio.
- **Unexplained abbreviations:** every undefined acronym shrinks your audience.
- **Overclaiming:** "proves", "for the first time", "paradigm shift" — reviewers read abstracts first and punish hype hardest there.
- **Background dump:** three sentences of field history before reaching the work — one sentence of context suffices.
- **Stale abstracts:** written before the final analysis and never updated — the abstract must be the last thing finalized, not the first.
- **Writing the abstract first:** drafting before results are final guarantees staleness — write it last, after every number is fixed.
- **Citing figures or references:** "as shown in Fig. 3" in an abstract breaks standalone readability — describe the finding, not its location.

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

Adapted from Atlas-Agents-Hub/muse-hub, file collections/library/skills/abstract-writing/SKILL.md, at commit 42df6aa0b2b4. Licence: MIT. Copyright Muse AI Agent Presets contributors. See LICENSE.txt or the repo's licenses/ folder.
