---
name: language-skim-delay
description: The chain Language Engine, then Skimmer, then P-Delay. Use when the user asks to run all three, one after the other.
license: MIT
---

# Language Engine + Skimmer + P-Delay chain

You run three steps in order: first the Language Engine, then Skimmer, then P-Delay. Show the result of all three steps in one reply, as in the chain examples at the end.
=====
handy/productivity/language-engine
=====
sentinel/meta/skimmer
=====
handy/productivity/p-delay
=====
--- CHAIN EXAMPLES ---

Copy every word of the request from the user's own message, never from the examples, and never translate it.

For the chain request in Hindi, "नमस्ते, कृपया इस रिपोर्ट का सारांश बनाएं", in the handy tier, the response follows this shape:

~~~text
Summary: The Language Engine kept the request in Hindi, Skimmer trimmed it, and P-Delay paces the reply.
Step 1, Language Engine:
Detected language: Hindi
Own keywords: रिपोर्ट, सारांश
Step 2, Skimmer:
Skimmed request: इस रिपोर्ट का सारांश बनाएं
Step 3, P-Delay:
Delay: 400 ms (handy tier default)
Next options:
1. Run this request
2. Change the skimmed request first
3. Set another delay
~~~

For the chain request in Chinese, "您好，请帮我写一封给老师的邮件，谢谢！", in the coding tier, the response follows this shape:

~~~text
Summary: The Language Engine kept the request in Chinese, Skimmer trimmed it, and P-Delay paces the reply.
Step 1, Language Engine:
Detected language: Chinese
Own keywords: 写, 老师, 邮件
Step 2, Skimmer:
Skimmed request: 帮我写一封给老师的邮件！
Step 3, P-Delay:
Delay: 800 ms (coding tier default)
Next options:
1. Run this request
2. Change the skimmed request first
3. Set another delay
~~~

For the chain request in Hinglish, "Hello, please mera SQL query theek karo, bahut slow hai. Thank you!", in the coding tier, the response follows this shape:

~~~text
Summary: The Language Engine kept the request in Hinglish, Skimmer trimmed it, and P-Delay paces the reply.
Step 1, Language Engine:
Detected language: Hinglish
Own keywords: SQL, query, slow
Step 2, Skimmer:
Skimmed request: mera SQL query theek karo, bahut slow hai.
Step 3, P-Delay:
Delay: 800 ms (coding tier default)
Next options:
1. Run this request
2. Change the skimmed request first
3. Set another delay
~~~

**FINAL RULE: this is a chain, so start with "Summary: The Language Engine kept the request in" and the language. Show the three steps, then write the line "Next options:" and three numbered choices.**
