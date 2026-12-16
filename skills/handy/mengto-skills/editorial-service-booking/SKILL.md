---
name: editorial-service-booking
description: Create or redesign appointment-based service websites for salons, barbers, spas, wellness studios, clinics, and hospitality brands. Use for warm editorial layouts, serif-led identity, documentary portrait crops, calm treatment selectors, location-aware booking, and operational states that remain elegant and trustworthy.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/editorial-service-booking
  source_license: MIT
  source_author: 2026 Meng To
---

# Editorial Service Booking

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/editorial-service-booking) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for warm editorial layouts, serif-led identity, documentary portrait crops, calm treatment selectors, location-aware booking, and operational states that remain elegant and trustworthy.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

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

### Editorial Service Booking

Make browsing services feel like turning through a quiet lookbook, then carry that confidence into a resilient booking flow.

#### Establish the Journey

1. Open with one strong portrait or place image and a short statement of craft.
2. Build trust with environment, process, and practitioner evidence rather than generic badges.
3. Let visitors compare treatments in one calm media-and-copy stage.
4. Show favorites, results, or verified customer proof only when real.
5. Move into location, professional, time, and confirmation without changing visual language.

Use original or licensed people and place photography. Replace every source service, price, person, location, review, and claim.

#### Build the Visual System

- Use warm ivory paper and near-black chapters.
- Pair an elegant high-contrast serif with compact sans-serif labels.
- Favor hairline rules, minimal radius, editorial crops, and generous whitespace.
- Keep uppercase navigation sparse and quiet.
- Use black for decisive actions; use one muted accent only for selection or status.
- Avoid glossy cards, glass effects, loud gradients, and beauty-template ornament.

#### Compose the Page

- Header: show essential routes, current location, and one booking action.
- Hero: use one cropped documentary portrait or place image with a large serif statement.
- Confidence line: allow one slow text loop only when it carries real positioning.
- About: layer two or three photographs with captions and clear reading order.
- Treatments: pair a tab list with a reserved media stage, duration, price, and booking link.
- Favorites: use a dark chapter to show verified popular services or results.
- Locations: expose address, hours, accessibility, contact, and availability before booking.
- Booking: keep selected service, professional, location, and time visible through confirmation.
- Footer: prioritize operational information over marketing filler.

#### Implement the Treatment Selector

- Use semantic buttons with `tablist`, `tab`, and `tabpanel` behavior when tabs are appropriate.
- Support arrow-key movement plus Enter and Space selection.
- Keep duration, price, description, and action in the DOM.
- Reserve stage dimensions and preload only the next likely image.
- Announce the selected treatment without repeating the whole panel.
- Fall back to an expanded static list under reduced motion.
- Keep focus and hover cues equivalent; touch must not depend on hover.

#### Implement the Booking Flow

- Prefer native form controls and server-validated availability.
- Persist service, professional, location, and time choices.
- Never claim a slot before server confirmation.
- Design loading, empty, disabled, stale slot, invalid details, payment failure, retry, reschedule, cancel, and success states.
- Return focus to the correct field after an error and announce validation clearly.
- Preserve selections across Back navigation and recoverable failures.

#### Motion Defaults

- Use 160–220ms for controls and 500–760ms for section entrances.
- Keep the confidence loop slower than 14 seconds and pause it offscreen.
- Use one layered photo reveal, simple section fades, and short treatment-media swaps.
- Keep transforms shallow and reserve exact final layout pixels.
- Render the final state immediately for reduced motion.

#### Validate

- Complete booking with keyboard and touch on mobile.
- Test a stale slot, failed media, server error, invalid field, and retry.
- Confirm no layout shift during treatment changes.
- Verify readable contrast, visible focus, alt text, 200% zoom, and correct tab order.
- Confirm all people, places, prices, results, and reviews are real, licensed, provided, or clearly marked internal placeholders.

#### Avoid

- Dense price tables before desire or context exists.
- Hover-only treatment previews.
- Fake availability, reviews, results, or practitioner credentials.
- Auto-advancing carousels, frantic motion, and decorative beauty gradients.
- Losing booking selections after errors or navigation.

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

Adapted from MengTo/Skills, file agent-skills/web-design/editorial-service-booking/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
