---
name: niche-adapter
description: Ask the user's niche and offer once, then map the kit's top, middle and bottom funnel formats onto that niche and write a slate of ideas - 10 top-of-funnel ideas (absurd what-ifs, niche paradoxes, info shocks, each with the true comparison it needs), 5 middle, 3 bottom - each tested for 'not too niche' and each given a different style from styles/. Use when the user names a niche, business or offer and wants video ideas, a content plan, 'what should the assistant make', or says 'adapt this to my niche'.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, neochatai-super-motion-kit, neochatai-super-motion-kit
  tier: coding
  category: neochatai-super-motion-kit
  origin: imported
  source_url: https://github.com/NEOCHATAI/Super-Motion-Kit/tree/ad10827690139a56b3f5f3d860a4b334ee6a16b3/skills/niche-adapter
  source_license: MIT
  source_author: Super-Motion-Kit contributors
---

# Niche Adapter

> Discovered in NEOCHATAI/Super-Motion-Kit skill, imported from [NEOCHATAI/Super-Motion-Kit](https://github.com/NEOCHATAI/Super-Motion-Kit/tree/ad10827690139a56b3f5f3d860a4b334ee6a16b3/skills/niche-adapter) (MIT, by Super-Motion-Kit contributors) and normalised for SkilLab.

## When to use

- Use when the user names a niche, business or offer and wants video ideas, a content plan, "what should I make", or says "adapt this to my niche".
- Not for: requests outside discovered in neochatai/super-motion-kit. Say so and suggest a better-suited skill.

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

### niche-adapter

Turn "I run a ___" into a slate of ideas that can be scripted, each with the true comparison it needs and a different look. Read `the upstream file FUNNEL.md` (definitions, five worked niches, idea tests), `the upstream file HOOKS-AND-STORY.md` (paradox rules) and `the upstream file TASTE.md` first. Do not skip them: the tests below come from there.

#### 1. Ask once

Ask these in **one message** and wait. Do not ask anything else unless an answer is unusable.

1. **Your niche** in a few words (what you make or sell, and for whom).
2. **Your offer** in one line: what a viewer can do next (book, buy, call, sign up).
3. **Your middle audience**: who are the people already in your niche (customers, peers, patients, agents)?
4. **Anything off limits** (topics, claims, regulated areas such as medicine, finance, law).

Then do not ask again. Write what you understood back in two lines and continue.

If the niche is regulated (health, money, law, children), say that the middle and bottom stages need extra sourcing and no advice, and proceed.

#### 2. Map the funnel to this niche

Fill in this card first and keep it at the top of the output.

| Item | Value |
|---|---|
| Niche prop (the everyday object people in this niche know) | e.g. a car, a plate, a bicep, a house, a dashboard |
| The offer's idea in one phrase (**never named in top films**) | e.g. "small steady upgrades stack" |
| Stage one rule: what the top film may carry | the idea, not the brand |
| Middle audience | from question 3 |
| Bottom proof you can legitimately show | real screens, real results **with written permission**, or nothing yet |

#### 3. Generate the slate

Write into `projects/<niche>/IDEAS.md` (create the folder; never edit `styles/`).

##### 3.1 Ten top ideas (reach, never sells)
Mix: **4 absurd what-ifs**, **3 niche paradoxes**, **3 info shocks**. For each one give:

| Field | What to write |
|---|---|
| # and working title | |
| Type | absurd what-if / niche paradox / info shock |
| **Hook** | one plain sentence naming the impossible rule (or the true shock) and the stake, with a tiny start. Built with the layers in `the upstream file HOOKS-AND-STORY.md` |
| **The rule** | an exact formula (1% eight times a second, doubles per share, one new part a day) or, for an info shock, the claim in one line |
| **True comparison it needs** | what to look up for every milestone (4 to 6 of them), from small and silly to enormous: a thing the viewer knows, with a value to source and the primary source to try first. **Never write the value as fact** until you have fetched the source. Show the arithmetic if you computed anything |
| The quiet lesson | what it teaches that matches the offer, without naming the offer |
| Not-too-niche test | pass or fail on the three questions below, with one line each |
| **Style** | one of `styles/`, with a reason, per section 4 |
| Risk | the claim most likely to be wrong or the part that could read as a skit or as bland |

Ways to build absurd what-ifs and niche paradoxes (pick a different one for each idea):
- **Compounding:** the niche prop grows 1% per step, many steps per second (1.01^(8 x seconds)).
- **Doubling:** a second thing doubles every step; look for the step where it passes a real number (world population, a country's area).
- **Substitution:** one part replaced per day: after how many years is it a different object? The parts count is a real, sourceable number.
- **Scale swap:** the same object at the price, size or speed of a very different place.
- **Fairness flip:** every X must tell the truth / everyone gets one.
- **Niche paradox:** apply the idea to the prop itself ("what if your house were upgraded every day?", "what if your car got one new part a day?").
- **Info shock:** a true fact that sounds false about the prop, its price, its history *as a modern surprise* (never a history lesson), its geometry (e.g. area of two small things against one big one).

##### 3.2 Five middle ideas (teach, prove, name the brand once)
Formats: mistakes and the fix; two versions of the same thing and which one gets sent; a how-to in three steps; a data explainer with one sourced hero number. Each: hook (problem plus number, no unsourced timeframe), the three steps shown being done, the **one sourced fact** (platform page, named study, official guideline: URL and date), the soft brand line, the style.

##### 3.3 Three bottom ideas (clean, on brand, the offer)
No narrator. Each: the pain as a question, the real product or process on screen, the proof you are allowed to show (permission and source), one call to action, the style. If the user has no real results yet, say so and propose process films only.

#### 4. Pick a style per idea (no two share a look)

1. List `styles/*/STYLE.md` and read each one's **When to use** line. Do not trust the table below over the folder: it may have more or fewer styles than this list.
2. Assign by **fit first**, then by variety.
3. **Within one list (top, middle, bottom) no two ideas share a style.** Across lists a style may repeat, but never on consecutive posts.
4. If there are fewer styles than ideas in a list, say so, assign the best fits, and mark the rest "needs a new style: [palette, type, camera]" or "defer".
5. Match style to subject: a social post is digital, so it gets digital or UI looks; physical things can use clay, collage or cartoon.

Fit guide (check the folder for the current list):

| Style | Best for | Needs |
|---|---|---|
| paper-collage | an info shock with real photos for every beat | CC0 or public-domain photos |
| flat-2d-globe | scale and geography thought experiments | map data |
| hand-drawn-2d | a what-if with characters and faces | characters |
| clay-3d | runaway growth, "tiny thing gets huge" | a GPU, slow render |
| anime-90s | an emotional or comic story with one lead | a lead character |
| swiss-poster | an offer and its catches; rules, numbers, conditions | clear conditions |
| cartoon-3d-world | crowds, escalation, "a million of X" | a GPU, instanced crowds |
| retro-web-desktop | an internet-era story; auctions, forms, pop-ups | a dated web gag |
| newsroom-explainer | "3 mistakes and the fix" (middle) | sourced claims |
| kinetic-type-phone | a how-to with phone UI and a beat (middle) | a song grid, or narration |
| product-film | the offer from real screens (bottom) | real captures |

#### 5. The tests (run every idea through them)

**Viral bar**
1. Would someone who has never heard of the niche finish it?
2. Is the hook one plain sentence naming the rule and the stake?
3. Is there a **true comparison at every milestone**, the last the biggest laugh?
4. Is it a story, a paradox or an info shock, **not a skit**?
5. Would a viewer **send it** to a friend outside the niche?

**Not too niche**
6. Remove the jargon: still funny or surprising?
7. Is the niche only the prop, and the idea universal?
8. Does the lesson match the offer without naming it?

Reject and replace anything that fails 1, 3 or 4. Never present an idea with a failed test.

#### 6. Truth rules for the slate

- A comparison is a **to-do**, not a fact: write "needs: sourced X" until you have fetched a primary source.
- No "best", "#1" or "only"; no promised views, leads or sales; no price on a visual; no advice in regulated fields.
- No other creator's characters, footage or scripts; no real person's likeness.
- Middle claims about a platform or an industry need the platform's own page or a named study with a URL and the date read.
- Nothing about results unless real, sourced and permitted.

#### 7. Deliver

1. Show the user a **compact table** (number, title, type, hook, style) for all 18 ideas, then the full IDEAS.md path.
2. Say which three you would script first (one info shock, one paradox, one wacky what-if, each in a different style, per `the upstream file TASTE.md`), and why.
3. Ask which to write. Then start the normal pipeline in `CLAUDE.md`: script and sources, user approval before spending any credits.

#### Example (shape only; do not copy numbers)

```
Niche: independent car detailing shop. Offer: book a slot. Middle audience: car owners.
TOP 03 · niche paradox · "What if your car got one new part every day?"
  Rule: 1 part replaced per day. Comparison needs: a sourced parts count for a typical car,
  divide by 365 for years until it is a different car; is it still your car?
  Lesson: maintenance and upgrades are the product. Style: clay-3d (a car in clay, parts popping off).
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

Adapted from NEOCHATAI/Super-Motion-Kit, file skills/niche-adapter/SKILL.md, at commit ad1082769013. Licence: MIT. Copyright Super-Motion-Kit contributors. See LICENSE.txt or the repo's licenses/ folder.
