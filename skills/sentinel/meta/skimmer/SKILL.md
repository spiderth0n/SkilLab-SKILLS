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

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Always write that last "Next options:" line, even for explanations or configuration questions. Copy the shape of the Example output below.**

> Sentinel skill. Original work in SkilLab-SKILLS, MIT licence. Not a healer: it prepares the incoming prompt and never changes a skill.

## When to use

- Use when the user asks to skim, condense, shorten or clean up a prompt to its essential keywords without losing their own words or intent, or to configure Skimmer.
- Not for: summarising documents in new words, or pacing replies (the P-Delay skill does that).

## What it does

- It keeps **the user's own keywords**, not a generic keyword list, and preserves each person's personal keyword patterns instead of replacing their words with the AI's own phrasing.
- It is **lossless on the user's keywords**: every content word the user used stays, in the user's order and pattern. It adds no new words and never rewrites or paraphrases.
- It removes only filler: greetings, pleasantries and politeness words such as "hi", "please", "could you", "thanks", and exact repeated phrases.
- It is **deterministic**: the same prompt and profile always give the same skimmed prompt.
- **Style-twin personal patterns:** when a style-twin profile carries the user's personal keyword patterns from the captured corpus, words that match those patterns are always kept, even if they look like filler.
- Quoted text, code, identifiers, numbers and non-English words are kept as written. The bundled script `scripts/skimmer.py` skims a prompt.
- Skimmer is opt-in: turn it on with `SKILLAB_SKIMMER=on`, the CLI flag `--skim`, or the HTTP or MCP argument `skim`. It is independent of P-Delay; `SKILLAB_CHAIN_SKIMMER_PDELAY=1` runs Skimmer first, then P-Delay.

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

**FINAL RULE: the last part of your reply is the line "Next options:" and three numbered choices.**
