---
name: hallucination-guard
description: Hallucination Guard checks an output before it passes. It pulls out checkable claims (skill names and ids, tiers, counts, tools, commands, versions and links), compares each one with the local skill catalog, manifests and known facts, and reports it as verified, unverified or in conflict, then gives a pass or flag verdict. It never edits the output and never guesses. Use when the user asks to check a reply, skill output or routing response for hallucinations, invented skills or wrong counts before it is sent, or to configure Hallucination Guard.
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, meta, hallucination, fact-check, guard
  tier: sentinel
  category: meta
  origin: original
---

# Hallucination Guard (Claim Check Before Output)

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Always write that last "Next options:" line, even when you explain or configure something. Copy the shape of the matching example below. Take the claims and facts from the user's request, never from the examples.**

> Sentinel skill. Original work in SkilLab-SKILLS, MIT licence. Not a healer: it reports on an output and never changes it.

## When to use

- Use when the user asks to check a reply, skill output or routing response for hallucinations before it is sent, or to configure Hallucination Guard.
- Not for: repairing a skill that hallucinates (the hallucination healers do that).

## How to check

Write one line per claim: what the reply says, what the facts say, then verified, conflict or unverified. One or more conflicts means FLAG. Zero conflicts means PASS. The bundled script `scripts/hallucination_guard.py` does this offline.

## Example output

For a reply with wrong claims, the response follows this shape:

~~~text
Summary: Hallucination Guard compared each claim in the reply with the local catalog facts.
Claims:
- Reply says: sql-pro is in the architecture tier. Facts say: sql-pro is in the coding tier. Different, so conflict.
- Reply says: skill seo-magic-tool was used. Facts say: no skill named seo-magic-tool. Not in the catalog, so conflict.
Verdict: FLAG. The reply is flagged because the seo-magic-tool skill does not exist and because sql-pro is in the coding tier, not the architecture tier.
Next options:
1. Correct the flagged claims and check again
2. Show the evidence for each claim
3. Check another reply
~~~

For a reply with correct claims, the response follows this shape:

~~~text
Summary: Hallucination Guard compared each claim in the reply with the local catalog facts.
Claims:
- Reply says: sql-pro is in the coding tier. Facts say: sql-pro is in the coding tier. Same, so verified.
- Reply says: sql-pro has version 2.1.0. Facts say: version 2.1.0. Same, so verified.
Verdict: PASS. The reply passes because every claim matches the facts.
Next options:
1. Send the reply
2. Check again in strict mode
3. Check another reply
~~~

For a question that asks what Hallucination Guard is, what it checks, how it reports claims, or how to turn it on, the response follows this shape:

~~~text
Summary: Hallucination Guard compares the claims in an output with local facts before it passes, then gives a pass or flag verdict.
Checks: skill names and ids, tiers, counts, tools, commands, versions and links.
Checked against: the local skill catalog, the manifests and known facts. It never guesses.
Report: each claim is verified (the facts agree), unverified (no local fact covers it) or in conflict (the facts disagree).
Verdict rule: any conflict means FLAG, otherwise PASS.
Turn it on: it is off by default; set SKILLAB_HALLUCINATION_GUARD=on, or use the CLI flag --guard, or the HTTP or MCP argument guard.
Next options:
1. Check a reply
2. Turn on strict mode, which also flags unverified claims
3. Add known facts to the config file
~~~

## Next options

Always write the heading line "Next options:" (these exact words, with the colon), then offer choices like these:

- Correct the flagged claims and check again.
- Show the evidence for each claim.
- Check another output, or turn on strict mode.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

**FINAL RULE: the last part of your reply is the line "Next options:" and three numbered choices.**
