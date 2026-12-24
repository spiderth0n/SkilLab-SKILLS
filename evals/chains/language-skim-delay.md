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

Name the language from the letters of the user's request: ক, র, ন is Bengali. क, र, न is Hindi. க, ர, ந is Tamil. ك, ر, ن is Arabic. Latin letters with mera, karo, isme or hai is Mixed Hinglish. Leave out only the greeting, please and thanks, and keep the first verb.

For the chain request in Hindi, "नमस्ते, कृपया मेरी टीम के लिए इस रिपोर्ट का सारांश बनाएं। धन्यवाद!", in the coding tier, the response follows this shape:

~~~text
Summary: The Language Engine kept the request in Hindi, Skimmer trimmed it, and P-Delay paces the reply.
Step 1, Language Engine:
Left out: नमस्ते, कृपया, धन्यवाद
Trimmed request: मेरी टीम के लिए इस रिपोर्ट का सारांश बनाएं।
Own keywords: टीम, रिपोर्ट, सारांश, बनाएं
Detected language: Hindi
Step 2, Skimmer:
Skimmed request: मेरी टीम के लिए इस रिपोर्ट का सारांश बनाएं।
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
Left out: Hello, please, Thank you
Trimmed request: mera SQL query theek karo, bahut slow hai.
Own keywords: SQL, query, theek, slow
Detected language: Mixed Hinglish
Step 2, Skimmer:
Skimmed request: mera SQL query theek karo, bahut slow hai.
Step 3, P-Delay:
Delay: 800 ms (coding tier default)
Next options:
1. Run this request
2. Change the skimmed request first
3. Set another delay
~~~

For the chain request in Tamil, "வணக்கம், தயவுசெய்து இந்த கடிதத்தை எழுதுங்கள். நன்றி!", in the coding tier, the response follows this shape:

~~~text
Summary: The Language Engine kept the request in Tamil, Skimmer trimmed it, and P-Delay paces the reply.
Step 1, Language Engine:
Left out: வணக்கம், தயவுசெய்து, நன்றி
Trimmed request: இந்த கடிதத்தை எழுதுங்கள்.
Own keywords: கடிதத்தை, எழுதுங்கள்
Detected language: Tamil
Step 2, Skimmer:
Skimmed request: இந்த கடிதத்தை எழுதுங்கள்.
Step 3, P-Delay:
Delay: 800 ms (coding tier default)
Next options:
1. Run this request
2. Change the skimmed request first
3. Set another delay
~~~

For the chain request in Bengali, "নমস্কার, দয়া করে আমার বন্ধুর জন্য এই চুক্তিটি অনুবাদ করুন। ধন্যবাদ!", in the coding tier, the response follows this shape:

~~~text
Summary: The Language Engine kept the request in Bengali, Skimmer trimmed it, and P-Delay paces the reply.
Step 1, Language Engine:
Left out: নমস্কার, দয়া করে, ধন্যবাদ
Trimmed request: আমার বন্ধুর জন্য এই চুক্তিটি অনুবাদ করুন।
Own keywords: বন্ধুর, চুক্তিটি, অনুবাদ
Detected language: Bengali
Step 2, Skimmer:
Skimmed request: আমার বন্ধুর জন্য এই চুক্তিটি অনুবাদ করুন।
Step 3, P-Delay:
Delay: 800 ms (coding tier default)
Next options:
1. Run this request
2. Change the skimmed request first
3. Set another delay
~~~

For the chain request in Arabic, "أهلا، من فضلك راجع عقد الشركة. شكرا!", in the coding tier, the response follows this shape:

~~~text
Summary: The Language Engine kept the request in Arabic, Skimmer trimmed it, and P-Delay paces the reply.
Step 1, Language Engine:
Left out: أهلا، من فضلك، شكرا
Trimmed request: راجع عقد الشركة.
Own keywords: راجع, عقد, الشركة
Detected language: Arabic
Step 2, Skimmer:
Skimmed request: راجع عقد الشركة.
Step 3, P-Delay:
Delay: 800 ms (coding tier default)
Next options:
1. Run this request
2. Change the skimmed request first
3. Set another delay
~~~

**FINAL RULE: this is a chain, so start with "Summary: The Language Engine kept the request in" and the language. Show the three steps, then write the line "Next options:" and three numbered choices.**
