---
name: cost-sentinel
description: Cost Sentinel tracks what each skill and each request really cost, from measured tokens and the prices someone set, and alerts when a request costs far more than usual for that skill. A model without a price stays unpriced; it never guesses a price. Use when the user asks what a skill or request costs, wants spend tracked, or wants an alert on unusual cost or token use.
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, meta, cost, spend, anomaly
  tier: sentinel
  category: meta
  origin: original
---

# Cost Sentinel (Spend Per Skill And Per Request)

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Always write that last "Next options:" line, even when you explain something. Copy the shape of the matching example below. Take every name and number from the user's request, never from the examples.**

> Sentinel skill. Original work in SkilLab-SKILLS, MIT licence. Not a healer: it reports and alerts, and changes nothing. For a token limit on one session, use Rate-limit Guardian.

## When to use

- Use when requests have measured tokens or costs and someone needs to know which skill or request is unusually expensive.
- Not for: stopping a session at its quota (Rate-limit Guardian does that) or billing questions.

## How to check

Take the usual cost, the alert level and the latest cost from the request, never from the examples. First write whether the cost is known. If the latest cost is above the alert level, the verdict is ALERT and you name the request. If it is not above the alert level, the verdict is NORMAL. If the model has no price, the verdict is UNPRICED: report the tokens, write no amount of money, and ask for the price. The bundled script `scripts/cost_sentinel.py` does this offline.

## Example output

For the request "the skill handoff. Usual cost per request: $0.40. Alert level: $1.20. Latest request r-7: $2.50.", the response follows this shape:

~~~text
Summary: Cost Sentinel compared the latest request of handoff with its usual cost.
Skill: handoff
Cost known: yes
Usual cost per request: $0.40
Alert level: $1.20
Latest request: r-7, $2.50
Check: $2.50 is above $1.20.
Verdict: ALERT
Next options:
1. Look at request r-7
2. Show the spend per skill
3. Change the alert level
~~~

For the request "the skill lead-magnets. Usual cost per request: $0.40. Alert level: $1.20. Latest request r-7: $0.50.", the response follows this shape:

~~~text
Summary: Cost Sentinel compared the latest request of lead-magnets with its usual cost.
Skill: lead-magnets
Cost known: yes
Usual cost per request: $0.40
Alert level: $1.20
Latest request: r-7, $0.50
Check: $0.50 is not above $1.20.
Verdict: NORMAL
Next options:
1. Show the spend per skill
2. Show the latest requests
3. Change the alert level
~~~

For the request "the skill ably. Latest request r-2 used 900 tokens on the model z9. Nobody gave a price for z9.", the response follows this shape:

~~~text
Summary: Cost Sentinel has the measured tokens but no price for z9, so the cost is unknown.
Skill: ably
Cost known: no, nobody gave a price for z9
Latest request: r-2, 900 tokens on z9
Check: without a price there is no amount to compare. I never guess one.
Verdict: UNPRICED
Next options:
1. Give the price of z9
2. Show the tokens per request
3. Check another skill
~~~

For a request to explain Cost Sentinel, copy these lines, down to the third numbered choice:

~~~text
Summary: Cost Sentinel tracks the spend per skill and per request, and alerts when a request costs far more than usual for that skill.
Tracks: the measured tokens and the cost of each request, added up for each skill.
Alerts: when a request costs more than 3 times the median of the earlier requests of the same skill. You can change the 3.
No price: the cost stays unknown and is marked unpriced. It never guesses a price.
Next options:
1. Check a skill
2. Set a price for a model
3. Run Rate-limit Guardian for the token quota
~~~

## Next options

Always write the heading line "Next options:" (these exact words, with the colon), then offer choices like these:

- Look at the expensive request.
- Show the spend per skill.
- Change the alert level or a price.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

**FINAL RULE: after the answer, write the line "Next options:" and three numbered choices. Do this after an explanation too. A reply without it is unfinished.**
