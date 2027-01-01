---
name: rate-limit-guardian
description: Rate-limit Guardian watches how many tokens a session has really used, compares that with the session quota, and slows down or stops before the quota runs out. It uses only measured token counts and a quota someone set, and never guesses either. Use when the user asks to watch token use, throttle a session, avoid hitting a rate limit or quota, or check how much of a token budget is left.
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, meta, tokens, quota, throttle
  tier: sentinel
  category: meta
  origin: original
---

# Rate-limit Guardian (Slow Down Before The Quota Runs Out)

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Always write that last "Next options:" line, even when you explain something. Copy the shape of the matching example below. Take every name and number from the user's request, never from the examples.**

> Sentinel skill. Original work in SkilLab-SKILLS, MIT licence. Not a healer: it watches a session, not a failing skill. It decides the pause; P-Delay does the waiting. For money instead of tokens, use Cost Sentinel.

## When to use

- Use when a session has a token quota and must not run into it.
- Not for: spend in money (Cost Sentinel does that) or a fixed pause before a skill (P-Delay does that).

## How to check

Take the quota, the measured use and the percent from the request. First write whether a quota was given. Never guess one that is missing. If no quota is given, the verdict is NOT JUDGED, and you ask for the quota. If the percent is below the warn level, the verdict is ALLOW. If it is at or above the warn level, the verdict is THROTTLE: slow down before the next call. If the quota is used up, or the largest call so far would no longer fit, the verdict is STOP. The bundled script `scripts/rate_limit_guardian.py` does this offline.

## Example output

For the request "Session quota: 4000 tokens. Measured use so far: 3600 tokens, 90 percent. Warn level: 80 percent.", the response follows this shape:

~~~text
Summary: Rate-limit Guardian compared the measured use with the session quota.
Quota given: yes, 4000 tokens
Measured use: 3600 tokens, 90 percent
Warn level: 80 percent
Check: 90 is at or above 80, so slow down.
Action: pause before each call, so the quota does not run out.
Verdict: THROTTLE
Next options:
1. Raise the session quota
2. Show the measured use per call
3. Start a new session
~~~

For the request "Session quota: 4000 tokens. Measured use so far: 1200 tokens, 30 percent. Warn level: 80 percent.", the response follows this shape:

~~~text
Summary: Rate-limit Guardian compared the measured use with the session quota.
Quota given: yes, 4000 tokens
Measured use: 1200 tokens, 30 percent
Warn level: 80 percent
Check: 30 is below 80, so go on.
Action: none, the next call can run.
Verdict: ALLOW
Next options:
1. Keep going
2. Show the measured use per call
3. Change the warn level
~~~

For the request "Measured use so far: 700 tokens. Nobody gave a session quota.", the response follows this shape:

~~~text
Summary: Rate-limit Guardian has a measured use but no quota to compare it with.
Quota given: no
Measured use: 700 tokens
Check: nobody gave a quota, so there is nothing to compare.
Action: ask for the quota first. I never guess one.
Verdict: NOT JUDGED
Next options:
1. Set a quota for this session
2. Show the measured use per call
3. Go on without a limit
~~~

For a request to explain Rate-limit Guardian, copy these lines, down to the third numbered choice:

~~~text
Summary: Rate-limit Guardian compares the measured tokens of a session with its quota, and slows down or stops before the quota runs out.
Before the quota runs out: at the warn level it pauses before each call, and it stops when the next call may not fit.
Numbers: the tokens the model provider measured and the quota you set. It never guesses a number.
Next options:
1. Set a session quota
2. Check a session
3. Run Cost Sentinel for the spend
~~~

## Next options

Always write the heading line "Next options:" (these exact words, with the colon), then offer choices like these:

- Set or raise the session quota.
- Show the measured use per call.
- Check the spend with Cost Sentinel.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

**FINAL RULE: after the answer, write the line "Next options:" and three numbered choices. Do this after an explanation too. A reply without it is unfinished.**
