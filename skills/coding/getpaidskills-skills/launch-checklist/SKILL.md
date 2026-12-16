---
name: launch-checklist
description: Pre-launch audit for a website or SaaS - checks SEO tags (title, description, canonical, lang, Open Graph), robots.txt, sitemap.xml, favicon and apple-touch-icon, real 404 status, HTTPS redirect, legal pages (privacy, terms, refund), image alt text, page weight and response time, plus a payment self-check (webhook signature, raw body, idempotency, refunds, secrets, success-page grants), then lists the problems and fixes them in the codebase. Ships a no-dependency crawler script (audit_site.py) that produces a pass/warn/fail report. Use when the user says they are about to launch, ship, go live, submit to Product Hunt or AI directories, or asks 'is my site ready', 'SEO check', 'why is my site not indexed', or wants a launch checklist, or asks whether their payment or webhook setup is safe.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, getpaidskills-skills, getpaidskills-skills
  tier: coding
  category: getpaidskills-skills
  origin: imported
  source_url: https://github.com/getpaidskills/skills/tree/55b8840c90535f90405923bb2cce5d648158ddb0/skills/launch-checklist
  source_license: MIT
  source_author: 2026 GetPaid Skills
---

# Launch Checklist

> Imported from getpaidskills/skills skill, imported from [getpaidskills/skills](https://github.com/getpaidskills/skills/tree/55b8840c90535f90405923bb2cce5d648158ddb0/skills/launch-checklist) (MIT, by 2026 GetPaid Skills) and normalised for SkilLab.

## When to use

- Use when the user says they are about to launch, ship, go live, submit to Product Hunt or AI directories, or asks "is my site ready", "SEO check", "why is my site not indexed", or wants a launch checklist, or asks whether their p.
- Not for: requests outside imported from getpaidskills/skills. Say so and suggest a better-suited skill.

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

### launch-checklist

Run the automated audit, fix what fails in the code, re-run until clean, then walk through the
manual items the script cannot see. Report to the user what you changed and what still needs them.

#### Step 1 — Run the audit

Against the production URL if it exists, otherwise a local production build
(`npm run build && npm start`, not the dev server — dev servers add scripts and skip caching):

```bash
python3 the upstream file audit_site.py https://example.com            # text report
python3 the upstream file audit_site.py http://localhost:3000 --max-pages 30 --json > audit.json
```

What it checks (details in `the upstream file checks.md`):
- Per page: `<title>` (10–60 chars), meta description (50–160), exactly one `<h1>`, `<html lang>`,
  viewport, canonical (absolute, same host), og:title/description/image, twitter:card,
  `<img>` without `alt`, HTML size, response time, `noindex` on pages you probably want indexed,
  duplicate titles/descriptions across pages.
- Site: `/robots.txt` exists and does not `Disallow: /` everything, references a sitemap;
  `/sitemap.xml` (or the one named in robots) parses and its URLs return 200 on the same host;
  favicon reachable; apple-touch-icon; a random URL returns **404** (not 200 or a redirect to home);
  http→https redirect (for https sites); links to privacy policy / terms (and refund policy if
  the site sells something); `/llms.txt` presence (informational only).

Exit code 1 when any FAIL. Pages crawled: start URL + same-host links, up to `--max-pages` (default 20).

#### Step 2 — Fix in the codebase

Detect the framework and use the matching recipe. For Next.js App Router,
`the upstream file fixes-nextjs.md` has drop-in `robots.ts`, `sitemap.ts`, `not-found.tsx`, `metadata`,
icon conventions. Generic HTML/other frameworks: `the upstream file fixes-generic.md`.

Rules:
- Fix the root cause (shared layout / metadata helper), not page by page, when the issue repeats.
- Never add `noindex` or block crawlers without asking.
- Missing legal pages: generate them with the `legal-pages` skill if installed; otherwise tell the
  user — do not invent legal text inline.
- Missing OG images: use the `og-image-kit` skill if installed.

#### Step 3 — Re-run until no FAIL

Re-run the same command. WARN items: fix the cheap ones, list the rest for the user.

#### Step 4 — Manual items (script cannot verify)

Go through `the upstream file manual-checklist.md` with the user — analytics installed, error tracking,
transactional email deliverability (SPF/DKIM/DMARC), payment flow tested end-to-end with a real
small payment, backups, uptime monitor, Search Console / Bing Webmaster verification and sitemap
submission, status of the domain's renewal. Mark each as done / not applicable / user to do.

#### Step 4b — Payment self-check (if the site takes money)

```bash
python3 the upstream file payment_check.py --src . --provider creem          # code scan
python3 the upstream file payment_check.py --url http://localhost:3000        # probes a running build
python3 the upstream file payment_check.py --url http://localhost:3000 --secret "$CREEM_WEBHOOK_SECRET"  # test-mode secret only
```
FAILs: webhook accepts unsigned or forged requests, parses JSON before verifying, no dedupe on
event id, success page grants access, payment secrets in `NEXT_PUBLIC_*` or committed, webhook
redirects or sits behind a bot challenge. Fix them, re-run, then do the manual card tests in
`the upstream file payment-checks.md` (success card, decline card, refund, dashboard resend, cancel).
Never pass a live webhook secret. `the upstream file test_payment_check.py` is the script's own test.
Test, spec and fixture files (`*.test.ts`, `*.spec.tsx`, `test_*.py`, anything under `tests/`, `e2e/`,
`__tests__/`, `fixtures/`) are not judged as handlers or success pages, because they post unsigned
requests and insert rows on purpose; they are still scanned for committed live keys. The report says
how many were skipped (`INFO test files`).

#### Report format

```
Launch audit for <url> — <date>
FAIL fixed: …   (file:line changed)
WARN fixed: …
Still open (needs you): …
Manual checklist: x/y done
```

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

Adapted from getpaidskills/skills, file skills/launch-checklist/SKILL.md, at commit 55b8840c9053. Licence: MIT. Copyright 2026 GetPaid Skills. See LICENSE.txt or the repo's licenses/ folder.
