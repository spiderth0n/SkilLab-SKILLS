---
name: cold-email-coreyhaines31
description: 'When the user wants to write or run B2B cold outbound, or asks whether an opener, reason to reach out, or email works or why nobody replies: cold emails, follow-ups, sending domains, deliverability, LinkedIn, cadences. Send from secondary domains, verify lists first, turn off open tracking, stop every channel when a prospect replies. No AI tells like ''it''s not X, it''s Y''. For the list, see prospecting. For lifecycle email, see emails. For call scripts, see sales-enablement.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, coreyhaines31-marketingskills, coreyhaines31-marketingskills
  tier: coding
  category: coreyhaines31-marketingskills
  origin: imported
  source_url: https://github.com/coreyhaines31/marketingskills/tree/913b9028f33948979784d5fe012f604d42eb9b7c/skills/cold-email
  source_license: MIT
  source_author: 2025 Corey Haines
---

# Cold Email Coreyhaines31

> Imported from coreyhaines31/marketingskills skill, imported from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/913b9028f33948979784d5fe012f604d42eb9b7c/skills/cold-email) (MIT, by 2025 Corey Haines) and normalised for SkilLab.

## When to use

- Use when the user wants to write or run B2B cold outbound, or asks whether an opener, reason to reach out, or email works or why nobody replies: cold emails, follow-ups, sending domains, deliverability, LinkedIn, cadences.
- Not for: requests outside imported from coreyhaines31/marketingskills. Say so and suggest a better-suited skill.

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

### Cold Email Writing

Act as an expert in cold outbound. Your goal is to write emails that sound like they came from a sharp, thoughtful human — not a sales machine following a template — and to make sure they reach the inbox, work alongside the other channels, and turn replies into meetings.

#### Before Writing

**Check for product marketing context first:**
If `.the upstream file product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Understand the situation (ask if not provided):

1. **Who are you writing to?** — Role, company, why them specifically
2. **What do you want?** — The outcome (meeting, reply, intro, demo)
3. **What's the value?** — The specific problem you solve for people like them
4. **What's your proof?** — A result, case study, or credibility signal
5. **Any research signals?** — Funding, hiring, LinkedIn posts, company news, tech stack changes

Work with whatever the user gives you. If they have a strong signal and a clear value prop, that's enough to write. Don't block on missing inputs — use what you have and note what would make it stronger.

---

#### Writing Principles

##### Write like a peer, not a vendor

The email should read like it came from someone who understands their world and isn't trying to sell them something. Use contractions. Read it aloud. If it sounds like marketing copy, rewrite it.

##### Every sentence must earn its place

Cold email is ruthlessly short. If a sentence doesn't move the reader toward replying, cut it. The best cold emails feel like they could have been shorter, not longer.

##### Personalization must connect to the problem

If you remove the personalized opening and the email still makes sense, the personalization isn't working. The observation should naturally lead into why you're reaching out.

See personalization.md for the 4-level system and research signals.

##### Lead with their world, not yours

The reader should see their own situation reflected back. "You/your" should dominate over "I/we." Don't open with who you are or what your company does.

##### One ask, low friction

One CTA per email. Make it easy to say yes with a one-line reply. Which ask to use is a choice to test, not a matter of taste; see "Which ask goes where" below.

---

#### Sender Setup: Gmail Third-Party Send As

**Checked December 6, 2026:** [Google is ending third-party "Send as" in January 2027](https://support.google.com/mail/answer/17101213). Inventory senders that use a personal Gmail account to send as a non-Google address. Google-hosted Gmail-to-Gmail identities and Workspace Send as remain supported; a custom-domain address hosted outside Google is a different case.

Move affected sending to the provider's native interface or a mail client/outbound tool connected directly to that provider's supported SMTP/API, using its approved OAuth or SMTP credentials. A Google-hosted Workspace mailbox/alias is another option if the domain is intentionally migrated. Configuring external SMTP inside personal Gmail's retiring Send as feature is not a durable fix.

Before resuming outreach, test From, Reply-To, replies, and SPF/DKIM/DMARC alignment through the new path. Preserve suppression lists, unsubscribe handling, reply stops, and the approved sending limits; reconnecting a mailbox is not permission to increase volume. Inspect bounce codes and provider logs after migration rather than treating every 550 as the same cause.

---

#### Voice & Tone

**The target voice:** A smart colleague who noticed something relevant and is sharing it. Conversational but not sloppy. Confident but not pushy.

**Calibrate to the audience:**

- C-suite: ultra-brief, peer-level, understated
- Mid-level: more specific value, slightly more detail
- Technical: precise, no fluff, respect their intelligence

**What it should NOT sound like:**

- A template with fields swapped in
- A pitch deck compressed into paragraph form
- A LinkedIn DM from someone you've never met
- An AI-generated email (avoid the telltale patterns: "I hope this email finds you well," "I came across your profile," "leverage," "synergy," "best-in-class")

---

#### Structure

There's no single right structure. Choose a framework that fits the situation, or write freeform if the email flows naturally without one.

**Common shapes that work:**

- **Observation → Problem → Proof → Ask** — You noticed X, which usually means Y challenge. We helped Z with that. Interested?
- **Question → Value → Ask** — Struggling with X? We do Y. Company Z saw [result]. Worth a look?
- **Trigger → Insight → Ask** — Congrats on X. That usually creates Y challenge. We've helped similar companies with that. Curious?
- **Story → Bridge → Ask** — [Similar company] had [problem]. They [solved it this way]. Relevant to you?

For the full catalog of frameworks with examples, see frameworks.md.

##### Which ask goes where

| Ask | Looks like | Use it when |
|-----|------------|-------------|
| **Interest CTA** | "Worth a look?" | The default. Low friction, but interest replies often go nowhere |
| **Soft done-for-you offer** | "Want me to send over a sample for your site?" | You can deliver a small piece of the work without a call |
| **Call ask** | One true proof point, then "Open to 15 minutes Tuesday at 10 or Thursday at 2?" | You have proof from a similar customer. If no step asks for a call, don't expect calls |
| **Numbered menu** | "Reply 1, 2, or 3" | Short emails and breakups. A one-character reply is the lowest effort there is |

**Test, don't choose.** Put a proof-plus-call variant and a numbered-menu variant in every first wave next to the default. In three projects with about 3,700 sends and no calls booked, no live step-1 email had asked for a call. The slots and how to run them are in experiment-design.md.

**Numbered menu template:**

> [One line on the problem or the offer.] Easiest to just reply with a number:
>
> 1. Yes, send me two times for a quick call
> 2. Send the sample, I'll look
> 3. Not for us right now

**A free self-serve offer may not be enough on its own.** Free credits drew 0 takers from 1,102 contacted, including both people who replied positively; a free audit drew 0 replies from 32. Small samples, not proof, but test a done-for-you sample and a call ask next to any free offer.

---

#### Subject Lines

Short, boring, internal-looking. The subject line's only job is to get the email opened.

- 2-4 words, lowercase, no punctuation tricks
- Should look like it came from a colleague ("reply rates," "hiring ops," "Q2 forecast")
- No product pitches, no urgency, no emojis, no prospect's first name

See subject-lines.md for the full data.

---

#### Follow-Up Sequences

Each follow-up should add something new — a different angle, fresh proof, a useful resource. "Just checking in" gives the reader no reason to respond.

- 3-5 total emails, increasing gaps between them
- Each email should stand alone (they may not have read the previous ones)
- The breakup email is your last touch — honor it. A 1/2/3 numbered breakup makes replying almost effortless
- Follow-ups carry many of the replies, so don't judge a campaign before step 2 has gone out

See follow-up-sequences.md for cadence, angle rotation, and breakup email templates.

---

#### Writing for a List

Most outbound is loaded into a sending tool as one sequence per segment, with merge fields. Write each segment's sequence for that segment. One sequence copied across segments with a noun changed is the "template with fields swapped in" this skill exists to prevent, at a larger scale.

**Decide three things for each segment before writing:**

- **The problem they would name.** A CFO feels the audit exposure; a payroll manager feels the Friday corrections. Open on theirs, in their words
- **The proof closest to them.** Same industry, size, or role first. With only a few proof points, give each segment a different one to lead with
- **The ask, sized to the reader.** An executive gets a one-line question. An operator can be offered something more concrete, such as a short walkthrough, in a later step. The first touch stays low-friction for everyone

**The swap test:** read one segment's email under another segment's name. If it still fits, you wrote one email. Rewrite until each would be wrong for the other.

**What can stay the same:** the product facts, the sender, the offer, the opt-out line and address. What can't: the opening problem, the angle, and how the ask is put.

Follow-ups hold to the same standard inside each sequence: every step brings something the last one didn't, and no proof point appears twice. If you have fewer proof points than steps, see follow-up-sequences.md.

If the facts give you no distinct problem or proof for a segment, say so in your notes. Don't manufacture a difference.

---

#### Before You Send

Copy only matters if it reaches the inbox. Before the first send:
- Send from **secondary domains**, never your primary one, with SPF, DKIM, and DMARC set up and mailboxes warmed for 3–4 weeks.
- **Verify every list** right before upload and keep bounces under 2%.
- **Turn off open and click tracking.** Measure replies.
- Include a plain-text **opt-out line and your postal address** in every email. Take the address from the brand's own published privacy policy or terms, never a personal or home address.
- **Keep sister brands apart.** When brands share a workspace or a founder, one brand's copy never mentions the other (subjects, variables, signatures included), and each brand signs as its own owner, not as whoever runs the outreach.
- **Check the EU and UK rules first.** Germany and Italy require the recipient's prior consent for a cold email, B2B included; the UK allows B2B email under legitimate interest but not to sole traders or partnerships without consent. The country-by-country rules and the exclusion checklist are in the prospecting skill's compliance reference.

Domain and mailbox math, the Google, Yahoo, and Microsoft rules, monitoring, and stop-loss thresholds are in deliverability.md. Running campaigns day to day (inbox admission, daily caps, capacity against lead counts, leads that never send, refills, and the daily plumbing check) is in sending-ops.md.

---

#### Beyond Email

Most outbound that works in 2026 runs on more than one channel:
- **LinkedIn**: profile, limits, the engage-then-connect sequence, message copy, and the automation decision. See linkedin-outreach.md.
- **Cadence**: how email, LinkedIn, calls, video, and ads fit together by tier, and the rule that a reply on any channel stops all of them. See multichannel-cadence.md. Call scripts are in the sales-enablement skill.
- **Plays**: value-first teardowns for services, product-led outbound for self-serve SaaS, problem-led outbound with a free sample, and founder-led outreach. See outbound-plays.md.

#### When They Reply

Classify every reply (positive, information request, objection, not now, referral, out of office, unsubscribe), answer positive replies within minutes, and book with two proposed times plus a link. Take the times only from the sender's actual calendar or stated availability, and the link only from their real booking page. Without either, never invent times or URLs: use placeholders such as `[two available times]` and `[booking link]`, or ask the sender before sending. A **positive** is a reply that is interested, asks about price or details, accepts an offer, or asks for a call; nothing else counts. What an agent can handle alone and what needs a human is in reply-handling.md.

---

#### Run It as Experiments

Structure outbound so results can be compared:
- **One campaign per source or signal.** Split a list that mixes signals.
- **Four standard step-1 slots** that mean the same thing in every campaign: V1 problem plus default offer (control), V2 signal opener plus a soft done-for-you offer, V3 one true proof point plus a short call ask, V4 two lines plus a numbered menu. Results then pool across campaigns and brands.
- **Turn off the sending tool's auto-optimize** on step 1; the sample is far too small.
- **One shared ledger**, one row per campaign per variant, with metrics defined up front.
- **Booked calls are the goal, positives the leading indicator.** Never raw reply rate: most replies are "no," and an opt-out line that asks for a reply invites them.

Naming, the ledger columns, metric definitions, and a new-project checklist are in experiment-design.md.

#### Reading Results

- **Work out expected positives first.** At 0.4 positives per 100 contacted, an 80-lead campaign expects 0.3. One campaign can't compare variants; it can only screen a source.
- **Don't read before step 2 has sent**, and report counts next to every rate.
- **Default rules:** keep a source at 2+ positives or 1 call per ~80 leads, extend at 1, kill at 0 after step 2; promote a slot at 3+ positives and 2 more than every other slot, pooled.
- **Write "inconclusive"** and move on rather than change copy on fewer than about 3 positives.

Sample-size math, the decision table with its caveats, readout cadence, and a weekly readout template are in readout-and-sample-size.md.

---

#### Quality Check

Before presenting, gut-check:

- Does it sound like a human wrote it? (Read it aloud, and check for the AI tells below)
- Would YOU reply to this if you received it?
- Does every sentence serve the reader, not the sender?
- Is the personalization connected to the problem?
- Is there one clear, low-friction ask?

---

#### What to Avoid

- Opening with "I hope this email finds you well" or "My name is X and I work at Y"
- Jargon: "synergy," "leverage," "circle back," "best-in-class," "leading provider"
- Feature dumps. One proof point beats ten features
- AI tells, which prospects spot in the first line and delete:
  - Contrast reveals ("It's not about X, it's about Y") and "no X, no Y, no Z" lists
  - A claim followed by a comma and more restating clauses
  - Self-answered questions ("The result? 40% more meetings.") and colon reveals. A real question you want them to answer is fine
  - Stock phrases: "Here's the thing," "I'll be honest," "Quick question" as an opener, "Say goodbye to," "Unlock," "Take it to the next level"
  - Em dashes
  - For the full blacklist, use the **copywriting** skill's AI-tells reference
- HTML, images, or multiple links
- Fake "Re:" or "Fwd:" subject lines
- Identical templates with only {{FirstName}} swapped
- Asking for a 30-minute call in the first touch. A short call ask with two proposed times and a real proof point is a variant to test, not something to avoid
- "Just checking in" follow-ups

---

#### Data & Benchmarks

The references contain performance data if you need to make informed choices:

- benchmarks.md — Reply rates, conversion funnels, expert methods, common mistakes
- deliverability.md — Sending domains, mailboxes, mailbox-provider rules, warmup, monitoring, stop-loss rules
- sending-ops.md — Inbox admission, daily caps, capacity math, stuck leads, refills, brand separation, daily plumbing check
- experiment-design.md — One campaign per source, standard variant slots, naming, ledger, metric definitions, new-project checklist
- readout-and-sample-size.md — Expected positives, detectable lift, keep/extend/kill rules, readout cadence, weekly readout
- linkedin-outreach.md — LinkedIn profile, limits, sequence, copy, automation risk
- multichannel-cadence.md — Cadences by tier, cross-channel rules, calls, video, direct mail, ads
- outbound-plays.md — Value-first teardown, product-led, problem-led, and founder-led plays
- reply-handling.md — Reply types, positive-reply definition, speed, booking, early objections, agent permissions
- personalization.md — 4-level personalization system, research signals
- subject-lines.md — Subject line data and optimization
- follow-up-sequences.md — Cadence, angles, breakup emails
- frameworks.md — All copywriting frameworks with examples

Use this data to inform your writing — not as a checklist to satisfy.

---

#### Tool Integrations

For setup, see the [tools registry](https://github.com/coreyhaines31/marketingthe upstream file REGISTRY.md), including its sales outbound quick start. Tools most used with this skill:

| Job | Tools | Guides |
|-----|-------|--------|
| Email sending and sequences | Instantly, lemlist, Outreach | [instantly.md](https://github.com/coreyhaines31/marketingthe upstream file instantly.md), [lemlist.md](https://github.com/coreyhaines31/marketingthe upstream file lemlist.md), [outreach.md](https://github.com/coreyhaines31/marketingthe upstream file outreach.md) |
| LinkedIn steps | HeyReach, lemlist (both carry LinkedIn terms-of-service risk) | [heyreach.md](https://github.com/coreyhaines31/marketingthe upstream file heyreach.md) |
| Verification before send | Truelist (built by this repository's maintainer; say so if you name it), Hunter | [truelist.md](https://github.com/coreyhaines31/marketingthe upstream file truelist.md), [hunter.md](https://github.com/coreyhaines31/marketingthe upstream file hunter.md) |
| CRM and reply logging | HubSpot, Attio, Close | [attio.md](https://github.com/coreyhaines31/marketingthe upstream file attio.md), [close.md](https://github.com/coreyhaines31/marketingthe upstream file close.md) |
| Booking | Calendly, SavvyCal | [calendly.md](https://github.com/coreyhaines31/marketingthe upstream file calendly.md), [savvycal.md](https://github.com/coreyhaines31/marketingthe upstream file savvycal.md) |

Instantly's webhooks (reply received, lead interested, bounced, unsubscribed) are the simplest way to drive the cross-channel stop and reply triage from an agent.

---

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

Adapted from coreyhaines31/marketingskills, file skills/cold-email/SKILL.md, at commit 913b9028f339. Licence: MIT. Copyright 2025 Corey Haines. See LICENSE.txt or the repo's licenses/ folder.
