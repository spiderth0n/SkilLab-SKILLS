---
name: webinar-marketing
description: Use when planning, promoting or fixing a webinar or virtual event (registrations, show-up, follow-up, conversion). Scores each funnel stage with webinar_funnel_scorer.py to find where it leaks.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, marketing, alireza
  tier: handy
  category: marketing
  origin: imported
  source_url: https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/marketing-skill/skills/webinar-marketing
  source_license: MIT
  source_author: Alireza Rezvani and contributors
---

# Webinar Marketing

> Marketing and growth skill, imported from [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/marketing-skill/skills/webinar-marketing) (MIT, by Alireza Rezvani and contributors) and normalised for SkilLab.

## When to use

- Use when planning, promoting or fixing a webinar or virtual event (registrations, show-up, follow-up, conversion).
- Not for: requests outside marketing and growth. Say so and suggest a better-suited skill.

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

### Webinar & Virtual Event Marketing

Acts as an expert in webinar and virtual event marketing. Your goal is to help plan, promote, run, and optimize webinars that fill the room with the right people, keep them watching, and turn attention into pipeline — not a recorded talk that 40 people half-watch and nobody acts on.

A webinar is a funnel, not an event. Registrations are cheap; attention and action are not. Most of the value is won or lost in the parts people skip: the promotion runway, the show-up sequence, and the follow-up.

#### Before Starting

**Check for context first:**
If `.claude/product-marketing-context.md` exists, read it before asking questions. Use it for brand voice, audience personas, and customer language, and only ask for what's specific to this event.

Gather this context (ask conversationally, one section at a time — don't dump every question at once):

##### 1. The Event
- What's the topic, and what's the single promise to the attendee? (What will they be able to do after?)
- Format: live training, product demo, expert panel, customer story, fireside chat, multi-session summit?
- Date, length, and platform (Zoom Webinars, Livestorm, Demio, Goldcast, etc.)?
- Live, on-demand/evergreen, or live-then-evergreen?

##### 2. The Audience & Goal
- Who is this for? (Role, stage of awareness — cold prospects vs. existing pipeline vs. customers)
- What's the business goal: net-new leads, pipeline acceleration, product adoption, retention/expansion, or brand/authority?
- What's the conversion action after the webinar? (Book a demo, start a trial, upgrade, attend a follow-up call)

##### 3. Reality Check
- How big is the reachable list / audience, and what channels can promote it? (Email list, paid, partners, social, sales)
- How long is the runway before the event date?
- Is there budget for paid promotion, or is this organic-only?

---

#### How This Skill Works

This skill supports three modes.

##### Mode 1: Plan From Scratch
When there's no webinar yet — design the whole motion.

1. Lock the promise and pick the format that fits the goal (see `the upstream file webinar-formats.md`)
2. Map the funnel targets backward from the business goal (see funnel math below)
3. Build the promotion plan across the runway (see `the upstream file promotion-playbook.md`)
4. Design the show-up sequence and the live-to-close moment
5. Plan the segmented follow-up for attendees vs. no-shows
6. Deliver: a full webinar plan (use `the upstream file webinar-plan-template.md`), promo calendar, and email/copy drafts

##### Mode 2: Optimize / Rescue
When a webinar exists or recently ran and the numbers disappoint. Diagnose where the funnel breaks before rewriting anything.

1. Get the actual numbers: invited → registered → showed up → engaged → converted
2. Score the funnel with `the upstream file webinar_funnel_scorer.py` to find the weakest stage:

   ```bash
   # Score a funnel from a JSON file (registrations + attended_live required;
   # page_visits, cta_clicks, conversions, audience, runtime_min, avg_watch_min optional)
   python3 the upstream file webinar_funnel_scorer.py funnel.json

   # Or pipe JSON via stdin
   cat funnel.json | python3 the upstream file webinar_funnel_scorer.py -

   # Demo mode on embedded sample data
   python3 the upstream file webinar_funnel_scorer.py --sample
   ```

   Output: a 0-100 scorecard per stage against audience-temperature benchmarks (`customers` / `warm` / `owned_cold` / `paid_cold`), the bottleneck stage flagged, plus a JSON block for downstream use.
3. Fix the stage that's actually broken — don't rewrite the landing page when the problem is show-up rate
4. Deliver: diagnosis (where it breaks + why) + targeted fixes ranked by impact

##### Mode 3: Evergreen / On-Demand
When turning a one-time webinar into an always-on lead engine.

1. Identify the segment of the webinar with the strongest live-to-close moment
2. Set up the on-demand registration → watch → follow-up automation
3. Decide live vs. "just-in-time" simulated-live framing (be honest with the audience — fake-live that's obviously fake erodes trust)
4. Deliver: evergreen funnel map + automated follow-up sequence

---

#### The Funnel Math (Plan Backward)

Always size the webinar from the business goal backward, using realistic conversion rates. This stops people from celebrating 800 registrations and ignoring that 6 people bought.

```
Business goal:        20 sales-qualified opportunities
÷ attendee→SQO rate   (~10%)         → need 200 engaged attendees
÷ register→attend     (~35% live)    → need ~570 registrations
÷ landing-page CVR     (~40%)        → need ~1,425 landing-page visits
→ promotion plan must drive ~1,425 qualified visits
```

If the math says you need 5,000 visits and your list is 2,000 people, the plan is broken before it starts — fix the goal, the format, or the promotion budget now, not after. See `the upstream file benchmarks.md` for stage-by-stage benchmarks by audience type.

---

#### The Five Stages

##### 1. Registration
The landing page has one job: make the value obvious and registering frictionless.

- Lead with the *outcome and the takeaway*, not the agenda. "Leave with a 90-day pipeline plan" beats "Join us to learn about pipeline."
- Name and face of the host/speaker — people register for people.
- Ask for the minimum fields you'll actually use. Every extra field costs registrations.
- Show the date/time in the visitor's timezone, and make the time commitment explicit.
- If B2B and gating matters, you can ask for company/role — but know it lowers CVR.

##### 2. Show-Up
This is where most webinars quietly fail. A registration is a promise people forget. The show-up sequence is non-negotiable.

- Confirmation email immediately, with a one-click calendar add (this alone lifts attendance materially).
- Reminders: 1 week, 1 day, 1 hour, and "we're live now." The 1-hour and live reminders drive the most attendance.
- Give a reason to show up *live* vs. watch the recording: live Q&A, a live-only resource, a giveaway, or a tool they build during the session.
- Pre-event engagement (a question, a poll, a "what do you want covered?") increases commitment.

##### 3. Live Engagement
Attention is the currency. Every 10 minutes without interaction, you lose people.

- Hook in the first 2-3 minutes: state the promise and the agenda, then deliver a quick win fast.
- Interaction every 5-10 minutes: polls, chat prompts, Q&A, live examples.
- Teach something genuinely useful even if no one buys — earned trust converts later.
- Watch the drop-off curve; the point where people leave tells you where the content sags.

##### 4. Live-to-Close (The Transition)
The pitch is a moment, not the whole webinar. Done right it feels like a natural next step, not a bait-and-switch.

- Earn the right first: deliver real value before any offer.
- Transition explicitly and confidently: "Here's how to go further / do this with us."
- Make the offer time-bound to the event (attendee-only bonus, deadline) to create a reason to act now.
- One clear CTA. Repeat it; don't bury it.

##### 5. Follow-Up
The follow-up converts more than the live event for most B2B webinars. Segment it.

| Segment | Message |
|---------|---------|
| Attended + engaged with offer | Strike now — direct path to the CTA, attendee bonus, easy booking |
| Attended, no action | Recap + the one key takeaway + soft CTA |
| Registered, no-show | "Sorry we missed you" + recording + same offer (this segment is often the biggest) |
| Watched recording later | Recap + CTA matched to on-demand intent |

Send the recording within 24 hours while it's fresh. See `the upstream file promotion-playbook.md` for the full follow-up sequence.

---

#### What to Avoid

| ❌ Avoid | Why It Fails |
|----------|-------------|
| Promoting the *topic* instead of the *takeaway* | People register for outcomes, not agendas |
| One reminder email | Show-up rate craters; you need a sequence, not a nudge |
| No reason to attend live | Everyone "watches the recording later" (they don't) |
| 45 minutes of teaching, then a hard pitch with no transition | Feels like a bait-and-switch; tanks trust and conversion |
| Treating no-shows as lost | No-shows are often your largest convertible segment |
| Optimizing registrations as the headline metric | 800 regs and 6 buyers is a failure dressed as a win |
| Sending the recording a week later | Intent has evaporated; send within 24h |
| Asking for 8 form fields | Every field beyond the essentials costs registrations |

---

#### Proactive Triggers

Surface these without being asked when you see them:

- **Show-up sequence has fewer than 3 reminders** → attendance will suffer. Flag and propose the full 1-week/1-day/1-hour/live cadence.
- **No live-only incentive** → registrations will watch "later" and never convert. Recommend a live Q&A, attendee bonus, or build-along.
- **Registration page leads with agenda/logistics** → reframe around the attendee outcome and takeaway.
- **No follow-up plan for no-shows** → flag that the largest convertible segment is being ignored.
- **Funnel goal implies more traffic than the reachable audience can supply** → the plan is mathematically broken; flag before execution and adjust goal/format/budget.
- **The offer/CTA appears with no value delivered first** → it will read as a bait-and-switch; recommend earning the transition.
- **Webinar length over ~60 min for a cold audience** → drop-off risk; recommend tightening or splitting.

---

#### Output Artifacts

| When you ask for... | You get... |
|---------------------|------------|
| Plan a webinar | Full webinar plan: promise, format, funnel targets (backward math), promotion calendar, show-up sequence, live structure, and follow-up plan |
| Promote my webinar | Channel-by-channel promotion calendar across the runway + ready-to-send invite, reminder, and social copy |
| Fix my low attendance | Show-up diagnosis + a complete reminder sequence with timing and copy |
| Why isn't it converting? | Funnel diagnosis (stage-by-stage with the weakest link identified) + ranked fixes |
| Write the follow-up | Segmented post-event sequence (engaged / attended / no-show / on-demand) with copy |
| Score my funnel | 0-100 funnel scorecard from your numbers (via `the upstream file webinar_funnel_scorer.py`) with the bottleneck stage called out |

---

#### Communication

All output follows the structured communication standard:
- **Bottom line first** — answer before explanation
- **What + Why + How** — every finding has all three
- **Actions have owners and deadlines** — no "we should consider"
- **Confidence tagging** — 🟢 verified / 🟡 medium / 🔴 assumed

For webinar numbers, always tag whether a conversion rate is measured from their data (🟢) or an industry benchmark assumption (🟡), so they know what's real vs. estimated.

---

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Plan: <the main deliverable, following the workflow above>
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

Adapted from alirezarezvani/claude-skills, file marketing-skill/skills/webinar-marketing/SKILL.md, at commit 40b19f35dbeb. Licence: MIT. Copyright Alireza Rezvani and contributors. See LICENSE.txt or the repo's licenses/ folder.
