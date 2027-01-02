---
name: afd-ui-review
description: Visual and UX audit to run before shipping frontend changes. Use it after implementing or changing pages, components, themes or motion, when asked to 'test the UI', 'check for UI bugs', 'review the design', or before calling a design phase done. Runs the repo gates, renders a page x theme x viewport matrix in a real browser, and reports findings by severity.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, huytran1120-vie-agentic-skills, huytran1120-vie-agentic-skills
  tier: coding
  category: huytran1120-vie-agentic-skills
  origin: imported
  source_url: https://github.com/huytran1120/vie-agentic-skills/tree/51a20b930e2aab6924310d5bd9ca3109fc02c680/skills/afd-ui-review
  source_license: MIT
  source_author: Huy Tran (https://github.com/huytran1120)
---

# Afd UI Review

> Discovered in huytran1120/vie-agentic-skills skill, imported from [huytran1120/vie-agentic-skills](https://github.com/huytran1120/vie-agentic-skills/tree/51a20b930e2aab6924310d5bd9ca3109fc02c680/skills/afd-ui-review) (MIT, by Huy Tran (https://github.com/huytran1120)) and normalised for SkilLab.

## When to use

- Use it after implementing or changing pages, components, themes or motion, when asked to "test the UI", "check for UI bugs", "review the design", or before calling a design phase done.
- Not for: requests outside discovered in huytran1120/vie-agentic-skills. Say so and suggest a better-suited skill.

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

### UI review

Report findings as **where -> what the user sees -> fix**, most severe first. Do not report taste as a bug; do report broken rules from
`afd-design-direction`, `afd-motion` and `afd-theme-systems`. Say plainly what you did **not** check.

#### 1. Run the project gates

Use what the repo has: `npm run check`, or `lint`, `typecheck`, `test`, `build`. Any failure blocks the review. If the repo has no gates, propose
the smallest set (typecheck, lint, build, contrast script) and run what exists.

#### 2. Render matrix (real browser)

`the upstream file render-matrix.mjs` drives Playwright over pages x themes x viewports and collects console errors, CSP violations, failed requests,
horizontal overflow, the number of visible `h1`, and full-page screenshots.

```bash
npm i -D playwright-core   # or use the project's Playwright
node the upstream file render-matrix.mjs --base http://localhost:4321 \
  --pages / /about/ /writing/ --themes light dark --viewports 360x780 1440x900 --out .afd-review
```

Open the screenshots. Look at them; do not assume the numbers are enough. Use reduced motion once per page.

#### 3. Checklist by priority

1. **Accessibility (critical)**: check in every theme, including dark, text that overlaps a highlight, badge or band; text >= 4.5:1, UI and focus >= 3:1; visible focus ring on every interactive element; icon-only buttons have `aria-label`;
   one `h1`; correct `lang`; skip link works; nothing conveyed by colour alone; forms labelled; dialogs trap and return focus.
2. **Touch and interaction (critical)**: targets >= 44x44 px; hover-only affordances have a focus or tap equivalent; feedback within 100 ms.
3. **Performance (high)**: LCP < 2.5 s, CLS < 0.05, INP < 200 ms; images have dimensions; fonts do not shift layout; new JS chunks over 5 KB gz are listed and justified.
4. **Style fit (high)**: one accent per theme, one radius system, themes feel designed (not recoloured), no AI tells (`afd-design-direction` references).
5. **Layout and responsive (high)**: header fits at 360 px with brand and primary CTA on one line each and no icon shrinking; no horizontal scroll at 320 px; hero fits the first viewport; dates and numbers on one line; long words and URLs wrap
   (`overflow-wrap: anywhere` in prose and meta); text boxes do not overlap or clip.
6. **Typography and colour (medium)**: body 16-18 px, 60-70ch; diacritics not clipped; CJK has no letter-spacing or uppercase; tabular numbers in data.
7. **Animation (medium)**: each effect motivated; motion off leaves everything visible; no jank on theme switch or page transition; no timer-driven flashing;
   at most one infinite loop (a live caret or ticker).
8. **States (medium)**: empty, loading, error, long content, forbidden exist for every data screen.
9. **Navigation (high)**: current page marked (`aria-current`), language switch keeps the path, back and forward work with View Transitions, 404 offers real pages.

#### 4. Security-specific UI checks

- No new third-party origin in the network log; CSP header unchanged unless justified.
- External links use `rel="noopener noreferrer"`.
- No user-controlled string reaches the DOM through `innerHTML`; Markdown output sanitised.
- No secrets in the client bundle; no tokens in URLs.

#### 5. Output format

| Severity | Page / theme / viewport | Finding | Fix |
|---|---|---|---|

Severity: **blocker** (broken, inaccessible, security), **major** (clear rule broken), **minor** (polish). Then screenshots for anything visual.
End with "Not checked:" listing gaps (real iOS Safari, screen reader, slow network).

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

Adapted from huytran1120/vie-agentic-skills, file skills/afd-ui-review/SKILL.md, at commit 51a20b930e2a. Licence: MIT. Copyright Huy Tran (https://github.com/huytran1120). See LICENSE.txt or the repo's licenses/ folder.
