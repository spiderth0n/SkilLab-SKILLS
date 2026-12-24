---
name: p-delay
description: P-Delay (Professional Delay) adds a configurable, considered pause before a skill runs, so replies are paced instead of instant bursts. It explains the three benefits (a considered response reads as more deliberate, pacing makes gaps read as natural when the system is busy, and the pause works as a throttle or backpressure window that spreads out bursts and helps avoid quota or rate-limit exhaustion), picks the delay from per-tier defaults, per-skill and per-request overrides, the style-twin delay preference or the global off switch, and reports the delay it would apply. Use when the user asks to delay, pace, slow down or throttle AI replies, to add a professional pause before a skill runs, or to configure P-Delay tiers and overrides.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, productivity, delay, pacing, throttle
  tier: handy
  category: productivity
  origin: original
---

# P-Delay (Professional Delay)

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Always write that last "Next options:" line, even for explanations or configuration questions. Copy the shape of the Example output below.**

> Productivity skill. Original work in SkilLab-SKILLS, MIT licence. It paces replies; it does not change what a skill answers.

## When to use

- Use when the user asks to delay, pace, slow down or throttle AI replies, to add a professional pause before a skill runs, or to configure P-Delay tiers and overrides.
- Not for: scheduling tasks for later, or skimming a prompt down to its keywords (the Skimmer Sentinel skill does that).

## The three benefits

1. **Perceived significance.** A reply that arrives after a short, considered pause tends to read as more deliberate and carefully prepared, so the work behind it carries more weight for the reader.
2. **Pacing when the system is busy.** When the system is busy with other work, a short pause makes the gap before a reply read as natural.
3. **Throttle and backpressure.** The pause is a pacing window that spreads out bursts of requests. Spacing calls out helps avoid quota or rate-limit exhaustion from instant burst responses. The delay itself does not restore tokens; it only paces the rate of requests.

## How to work

1. Pick the delay with this precedence: per-request value, then per-skill override, then the style-twin delay preference, then the tier default. If P-Delay is switched off globally (`SKILLAB_PDELAY=off`), the delay is 0.
2. Default delays per tier: handy 400 ms, coding 800 ms, architecture 1500 ms, sentinel 1500 ms. When asked for the default delays, list all four.
3. Overrides: per skill in the config file (`skills` section); per request with CLI `--delay-ms`, HTTP field `delay_ms` or MCP argument `delay_ms`; the style-twin delay preference comes from a profile derived from the user's captured corpus. The bundled script `scripts/p_delay.py` computes a delay without waiting.
4. Say plainly which delay applies and where it came from. Never pretend the pause does extra reasoning or restores tokens.
5. Combine with Skimmer: `SKILLAB_CHAIN_SKIMMER_PDELAY=1` runs Skimmer first, then P-Delay, before the skill executes.
6. A style-twin package must carry a delay above 0 ms, because the pause is what turns installable software into something you work with. Set it with `--delay-ms`, `package_delay_ms` in the config file or `SKILLAB_PDELAY_PACKAGE_MS`; without one, packaging stops with an error.

## Example output

The response follows this shape:

~~~text
Summary: P-Delay adds a configurable pause before a skill runs; for the coding tier the default is 800 ms.
Benefits:
1. Perceived significance: a considered pause makes the reply read as more deliberate.
2. Pacing when busy: gaps before a reply read as natural while other work runs.
3. Throttle and backpressure: spacing out bursts helps avoid quota or rate-limit exhaustion.
Default delays: handy 400 ms, coding 800 ms, architecture 1500 ms, sentinel 1500 ms.
Delay: 800 ms (coding tier default)
Precedence: per request > per skill > style-twin preference > tier default; SKILLAB_PDELAY=off turns it off.
Next options:
1. Set a per-skill delay for one skill
2. Show the delay for another tier
3. Combine P-Delay with Skimmer
~~~

For a question that asks what P-Delay is, its benefits, the default delays, or how to override or turn it off, the reply follows this shape:

~~~text
Summary: P-Delay (Professional Delay) adds a configurable, considered pause before a skill runs, so replies are paced instead of instant bursts.
Benefits:
1. Perceived significance: a considered pause makes the reply read as more deliberate.
2. Pacing when busy: gaps before a reply read as natural while other work runs.
3. Throttle and backpressure: spacing out bursts helps avoid quota or rate-limit exhaustion.
Default delays: handy 400 ms, coding 800 ms, architecture 1500 ms, sentinel 1500 ms.
Overrides: per skill in the config file, per request with --delay-ms or the delay_ms field, or the style-twin delay preference. SKILLAB_PDELAY=off turns P-Delay off.
Next options:
1. Set a per-skill delay for one skill
2. Show the delay for another tier
3. Combine P-Delay with Skimmer
~~~

## Next options

Always write the heading line "Next options:" (these exact words, with the colon), then offer choices like these:

- Set a per-skill or per-request delay.
- Show the delay for another tier.
- Combine P-Delay with Skimmer, or turn P-Delay off.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

**FINAL RULE: the last part of your reply is the line "Next options:" and three numbered choices.**
