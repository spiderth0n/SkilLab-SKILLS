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

**Reply format:** begin the reply with the line "Summary:" and end the reply with the line "Next options:" followed by two or three numbered choices. Every reply ends this way, including explanations and configuration answers. Do not add any paragraph after the "Next options:" list. When asked for the default delays, list all four: handy 400 ms, coding 800 ms, architecture 1500 ms, sentinel 1500 ms.


> Productivity skill. Original work in SkilLab-SKILLS, MIT licence. It paces replies; it does not change what a skill answers.

## When to use

- Use when the user asks to delay, pace, slow down or throttle AI replies, to add a professional pause before a skill runs, or to configure P-Delay tiers and overrides.
- Not for: scheduling tasks for later (a job scheduler does that), or skimming a prompt down to its keywords (the Skimmer Sentinel skill does that).

## The three benefits

1. **Perceived significance.** A reply that arrives after a short, considered pause tends to read as more deliberate and carefully prepared than an instant one, so the work behind it carries more weight for the reader.
2. **Pacing when the system is busy.** When the system is busy with other work, a short pause makes the gap before a reply read as natural, instead of a stall with no explanation.
3. **Throttle and backpressure.** The pause is a pacing window that spreads out bursts of requests. Spacing calls out helps avoid quota or rate-limit exhaustion from instant burst responses. The delay itself does not restore tokens; it only paces the rate of requests.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect, for example a maximum delay.
- **tier**: The tier of the skill about to run (handy, coding, architecture or sentinel).
- **delay_ms**: Optional per-request delay in milliseconds.

## How to work

1. Work out what the user wants: an explanation of P-Delay, the delay for a given tier or skill, or how to configure it.
2. Pick the delay with this precedence: per-request value, then per-skill override, then the style-twin delay preference, then the tier default. If P-Delay is switched off globally, the delay is 0.
3. Use the default delays per tier unless configured otherwise: handy 400 ms, coding 800 ms, architecture 1500 ms, sentinel 1500 ms.
4. Use the bundled script `scripts/p_delay.py` (standard library only, every OS) to compute a delay without waiting, or the matching SkilLab-Router command, HTTP endpoint or MCP tool.
   - Compute: `python scripts/p_delay.py resolve --tier coding`
   - With overrides: `python scripts/p_delay.py resolve --tier handy --skill invoice-drafting --request-ms 250`
   - Show the config: `python scripts/p_delay.py config`
5. Say plainly which delay applies and where it came from. Never pretend the pause does extra reasoning or restores tokens.
6. Always answer in this shape: a line starting with "Summary:", then "Benefits:" with the three benefits (perceived significance, pacing when busy, throttle and backpressure), then "Delay:" with the delay in ms and its source, then "Next options:" with two or three choices.
7. End with the user's next options.

## Expert guidance

### Configuration

- **Tier defaults** live in the config file, not in code. Defaults: handy 400 ms, coding 800 ms, architecture 1500 ms, sentinel 1500 ms.
- **Per-skill override:** set a delay for one skill id in the config file (`skills` section).
- **Per-request override:** CLI `--delay-ms`, HTTP field `delay_ms`, MCP argument `delay_ms`.
- **Style-twin delay preference:** when a style-twin profile carries a delay derived from the user's captured corpus (how long they pause before complex answers), it is used when no request or skill override is set.
- **Off switch:** `SKILLAB_PDELAY=off` (or `enabled: false` in the config file) turns every delay off. Config file: `SKILLAB_PDELAY_CONFIG`, else `~/.skillab/p-delay.json`.
- **Combine with Skimmer:** `SKILLAB_CHAIN_SKIMMER_PDELAY=1` runs the Skimmer first, then P-Delay, before the skill executes. Each works on its own without the other.

### Precedence

per request > per skill > style-twin preference > tier default; the global off switch wins over all of them.

## Failure modes this skill guards against

- **hardcoded-delay**: A delay is fixed in code and cannot be changed. Keep every delay in config, with tier defaults and overrides.
- **token-restoration-claim**: The pause is described as restoring or recovering tokens. Describe it honestly as rate pacing and backpressure.
- **ignored-off-switch**: A delay is applied although P-Delay is switched off. The global off switch wins over every other source.
- **unbounded-delay**: A very long delay blocks the user. Cap delays at the configured maximum (default 10 s).
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.

## Reply format (always)

Start every reply with "Summary:" and finish every reply with "Next options:" and two or three numbered choices, even when the question asks for an explanation or configuration.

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

## Next options

Always write the heading line "Next options:" (these exact words, with the colon), then offer choices like these:

- Set a per-skill or per-request delay.
- Show the delay for another tier.
- Combine P-Delay with Skimmer, or turn P-Delay off.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

Last rule: after the answer, write the line "Next options:" and two or three numbered choices. Stop there; write nothing after that list.
