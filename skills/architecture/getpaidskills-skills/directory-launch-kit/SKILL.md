---
name: directory-launch-kit
description: Prepares a product for submission to launch platforms and directories (Product Hunt, Show HN, BetaList, Uneed, Fazier, SaaSHub, TinyLaunch, AI tool directories, agent-skill marketplaces, Reddit, V2EX) without submitting any request itself. Picks only the directories the product fits, writes the copy for each form within its field limits from one product.json, resizes screenshots to each platform's sizes (Product Hunt 1270x760 gallery and 240x240 thumbnail, 1200x630 OG), builds a tracker CSV, re-checks prices and rules on the live pages, and later verifies which listings went live and whether their backlinks are follow or nofollow. Use when the user asks where to launch, how to submit to Product Hunt or AI directories, wants launch copy, a directory list, backlinks, or a launch tracker.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, getpaidskills-skills, getpaidskills-skills
  tier: architecture
  category: getpaidskills-skills
  origin: imported
  source_url: https://github.com/getpaidskills/skills/tree/55b8840c90535f90405923bb2cce5d648158ddb0/skills/directory-launch-kit
  source_license: MIT
  source_author: 2026 GetPaid Skills
---

# Directory Launch Kit

> Imported from getpaidskills/skills skill, imported from [getpaidskills/skills](https://github.com/getpaidskills/skills/tree/55b8840c90535f90405923bb2cce5d648158ddb0/skills/directory-launch-kit) (MIT, by 2026 GetPaid Skills) and normalised for SkilLab.

## When to use

- Use when the user asks where to launch, how to submit to Product Hunt or AI directories, wants launch copy, a directory list, backlinks, or a launch tracker.
- Not for: requests outside imported from getpaidskills/skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### directory-launch-kit

Goal: the user gets a short, honest list of directories that fit their product, ready-to-paste copy
for each form, correctly sized images, and a tracker, and **they** do every submission and payment.
This skill never creates accounts, submits forms, pays, upvotes or posts on the user's behalf.

#### Step 1 — Read the product, don't invent it

Collect, from the repo and the live site (ask only for what is missing):

| Field | Where to find it |
|---|---|
| name, url (live `https://`, own domain) | site metadata, `package.json`, README |
| tagline (≤ 60 chars) and description (≤ 500) | the home page hero and meta description |
| pricing | the pricing page, exactly as written |
| ai / open_source / developer_tool / agent_skills | what the product actually is |
| competitors | ask the user (SaaSHub needs them) |
| maker_comment | **the user's own words**: draft it with them, never post it for them |
| logo + 2–5 real screenshots | `public/`, or capture the live site (Step 3) |

Write it to `product.json` using `the upstream file product.example.json` as the shape. Copy rules are in
`the upstream file copy-guide.md`. Never add numbers, testimonials, user counts or "#1" claims the user can't
prove; directories reject them and readers stop trusting the page.

#### Step 2 — Re-check the directory data

```bash
python3 the upstream file check_directories.py            # OK / CHANGED / BLOCKED / DOWN per directory
```
`the upstream file directories.json` records each directory's submit URL, observed cost, rules and the date
it was read. Before you quote any price, open that directory's page (browser if BLOCKED or CHANGED)
and say the date you read it. Update the JSON when something changed.

#### Step 3 — Real screenshots

Use screenshots of the real product, not mockups. If the site is live, capture it:
```bash
npx playwright screenshot --viewport-size=1440,900 https://example.com shot-1.png
npx playwright screenshot --viewport-size=1440,900 https://example.com/pricing shot-2.png
```
(or any browser at 1440×900). Show the product doing its job: the main screen, a result, pricing.
Sizes per platform: `the upstream file assets.md`.

#### Step 4 — Build the kit

```bash
python3 the upstream file make_kit.py --product product.json --out launch-kit
```
Writes:
- `launch-kit/copy.md`: one section per directory: submit URL, observed cost and date, rules, each
  form field with `n/limit`, the maker comment. Fields over a limit are flagged `OVER LIMIT` and the
  script exits 1: shorten the text in `product.json` with the user and re-run. It never truncates.
- `launch-kit/tracker.csv`: id, directory, submit_url, cost_observed, checked, backlink_required,
  status, submitted_on, listing_url, link_rel, notes. Re-running keeps statuses already recorded.
- `launch-kit/images/`: `ph-thumbnail-240.png`, `logo-512.png`, `og-1200x630.png`,
  `gallery-N-1270x760.png`, `screenshot-N-1920x1080.png`, letterboxed (never cropped), each < 3 MB.

Directories the product doesn't fit are skipped with the reason (AI-only directories for non-AI
products, OpenAlternative for closed source, DevHunt for non-dev tools, agent-skill marketplaces
unless `agent_skills: true`). Show HN gets a warning if trying the product needs a signup.

#### Step 5 — Order the submissions (no dates, just order)

1. Free directories with long review queues first (Fazier free, Dang.ai free, SaaSHub, Launching
   Next, Uneed free): their queues run while you finish the rest.
2. Communities where the user must be present to answer (Show HN, Indie Hackers, Reddit, V2EX): one
   at a time, only when the user can reply to comments for the next hours.
3. Product Hunt: a draft first, launch when the user can stay on it all day.
4. Paid upgrades only if the user decides the price is worth it; list them with the observed price
   and date and let the user choose. Never pay or enter a card.

Directories that require a backlink (marked in `copy.md`): tell the user exactly which badge/link
the directory wants and where it will appear on their site, and add it only if they agree.

#### Step 6 — Track what went live

After the user submits, they paste each listing URL into `tracker.csv`. Then:
```bash
python3 the upstream file check_listing.py --tracker launch-kit/tracker.csv --domain example.com --write
```
marks rows `live` (with `follow` / `nofollow`), `no-link` or `error`.

#### Rules

- Never submit, sign up, pay, upvote, comment or post for the user. Draft; they act.
- BetaList offers an official agent API that only drafts (betalist.com/agent): you may create the
  draft **only if the user asks**, then hand them the claim link; they review, pay and publish.
- SaaSHub explicitly asks AI agents to let the human submit: don't automate it.
- No vote rings, no "please upvote" messages, no fake accounts. Product Hunt and HN penalise them.
- Quote prices only as "observed on <date> at <url>".

#### Files

- `the upstream file make_kit.py`: product.json → copy.md, tracker.csv, images/
- `the upstream file check_directories.py`: live re-check of every directory page and recorded price
- `the upstream file check_listing.py`: confirm listings link to you, follow vs nofollow
- `the upstream file test_kit.py`: self-test (offline)
- `the upstream file directories.json`: the data (26 directories, checked 2026-11-03)
- `the upstream file directories.md`: the same as a readable table
- `the upstream file copy-guide.md`: taglines, descriptions, Show HN titles, the maker comment
- `the upstream file assets.md`: image sizes per platform and how to capture them

#### Done when

- [ ] `product.json` contains only facts from the product and the user's own words
- [ ] `check_directories.py` was run and CHANGED/BLOCKED rows were read by hand
- [ ] `make_kit.py` exits 0 (no OVER LIMIT fields) and the images were opened and look right
- [ ] The user has `copy.md`, `tracker.csv` and `images/`, and knows the order to submit in

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from getpaidskills/skills, file skills/directory-launch-kit/SKILL.md, at commit 55b8840c9053. Licence: MIT. Copyright 2026 GetPaid Skills. See LICENSE.txt or the repo's licenses/ folder.
