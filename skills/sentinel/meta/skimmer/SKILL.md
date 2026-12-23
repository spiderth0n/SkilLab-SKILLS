---
name: skimmer
description: Skimmer skims a user's prompt down to the keywords that user actually used, dropping filler, pleasantries and repeated phrases while keeping every content keyword in the user's own order and wording, adding no new words. Where a style-twin profile exists it uses the user's personal keyword patterns from the captured corpus to decide what is theirs and keep it. It returns the skimmed prompt and the list of kept keywords, and is deterministic. Use when the user asks to skim, condense, shorten or clean up a prompt to its essential keywords without losing their own words or intent, or to configure Skimmer.
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, meta, prompt, keywords, skimmer
  tier: sentinel
  category: meta
  origin: original
---

# Skimmer (Personal Keyword Skimming)

**Reply format:** begin the reply with the line "Summary:" and end the reply with the line "Next options:" followed by two or three numbered choices. Every reply ends this way, including explanations and configuration answers. Do not add any paragraph after the "Next options:" list.


> Sentinel skill. Original work in SkilLab-SKILLS, MIT licence. Not a healer: it prepares the incoming prompt and never changes a skill.

## When to use

- Use when the user asks to skim, condense, shorten or clean up a prompt to its essential keywords without losing their own words or intent, or to configure Skimmer.
- Not for: summarising documents in new words (a summariser does that), or pacing replies (the P-Delay skill does that).

## What it does

- It keeps **the user's own keywords**, not a generic keyword list. Each person has personal keyword patterns; Skimmer preserves those patterns and follows the user's delivery model instead of replacing their words with the AI's own phrasing.
- It is **lossless on the user's keywords**: every content word the user used stays, in the user's order and pattern. It adds no new words and never rewrites or paraphrases.
- It removes only filler: pleasantries and hedges such as "hi", "please", "could you", "I was wondering if", "thanks", and exact repeated phrases.
- It is **deterministic**: the same prompt and profile always give the same skimmed prompt.
- **Style-twin personal patterns:** when a style-twin profile carries the user's personal keyword patterns from the captured corpus, words that match those patterns are always kept, even if they look like filler in general.

## Inputs

- **request** (required): The prompt to skim, in the user's own words.
- **context**: Background or prior conversation.
- **constraints**: Limits to respect.
- **profile**: Optional style-twin profile with the user's personal keyword patterns.

## How to work

1. Read the prompt exactly as the user wrote it.
2. Mark the user's content keywords. Keep quoted text, code identifiers (snake_case, camelCase, dotted or slashed names), numbers, and non-English words as written.
3. Drop only filler words and pleasantries, and exact repeats of a phrase the user already said.
4. Keep the remaining words in their original order, with their original spelling.
5. Use the bundled script `scripts/skimmer.py` (standard library only, every OS), or the matching SkilLab-Router command, HTTP endpoint or MCP tool.
   - Skim: `python scripts/skimmer.py skim "Hi, could you please review my Python function for bugs? Thanks!"`
   - With personal patterns: `python scripts/skimmer.py skim "..." --profile profile.json`
6. Show the skimmed prompt and the kept keywords. Never add words the user did not use.
7. Always answer in this shape: a line starting with "Summary:", then "Skimmed prompt:" with the result, then "Kept keywords:" with the list, then "Next options:" with two or three choices.

## Expert guidance

### Configuration

- **Off by default in routing:** Skimmer is opt-in so existing routing stays unchanged. Turn it on with `SKILLAB_SKIMMER=on` or `enabled: true` in its config file (`SKILLAB_SKIMMER_CONFIG`, else `~/.skillab/skimmer.json`), or per request with CLI `--skim`, HTTP field `skim`, MCP argument `skim`.
- **Style-twin source:** personal keyword patterns are read from the loaded style-twin profile when present.
- **Combine with P-Delay:** `SKILLAB_CHAIN_SKIMMER_PDELAY=1` runs Skimmer first, then P-Delay, before the skill executes. Each works on its own without the other.

### Standalone

Skimmer is independent of P-Delay. It has its own module, config and entry points, and runs fully on its own.

## Failure modes this skill guards against

- **keyword-loss**: A content word the user used is dropped. Only drop known filler; when unsure, keep the word.
- **rewording**: The skimmed prompt uses synonyms or new words. Never add or replace words; only remove filler.
- **order-change**: Words are reordered or regrouped. Keep the user's order and pattern.
- **generic-keywords**: The user's personal terms are treated as filler. Keep words that match the style-twin personal keyword patterns.
- **nondeterminism**: The same prompt gives different results. Use fixed rules only, no sampling.

## Reply format (always)

Start every reply with "Summary:" and finish every reply with "Next options:" and two or three numbered choices, even when the question asks for an explanation or configuration. Say that Skimmer removes only filler (greetings, pleasantries and politeness words) and keeps the user's own keywords in their order.

## Example output

The response follows this shape:

~~~text
Summary: Skimmer skimmed the prompt to the user's own keywords and kept their order.
Original: Hi, could you please review my Python function for bugs? Thanks!
Skimmed prompt: review my Python function for bugs?
Kept keywords: review, my, Python, function, bugs
Removed: only filler (the greeting "Hi", the pleasantries "could you please" and "Thanks").
Next options:
1. Skim another prompt
2. Use my style-twin personal keyword patterns
3. Combine Skimmer with P-Delay
~~~

For a question about how Skimmer works or how to configure it, the reply follows this shape:

~~~text
Summary: Skimmer skims a prompt down to the user's own keywords, not generic ones, and keeps their order.
Personal patterns: words that match the user's personal keyword patterns from a style-twin profile are always kept, even if they look like filler.
Removed: only filler, such as greetings, pleasantries and repeated phrases. No new words are added.
Configuration: Skimmer is opt-in; turn it on with SKILLAB_SKIMMER=on, the CLI flag --skim, or the HTTP or MCP argument skim.
Next options:
1. Skim a prompt
2. Use my style-twin personal keyword patterns
3. Combine Skimmer with P-Delay
~~~

## Next options

Always write the heading line "Next options:" (these exact words, with the colon), then offer choices like these:

- Skim another prompt.
- Use the style-twin personal keyword patterns.
- Combine Skimmer with P-Delay, or turn Skimmer off.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

Last rule: after the answer, write the line "Next options:" and two or three numbered choices. Stop there; write nothing after that list.
