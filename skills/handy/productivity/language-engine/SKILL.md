---
name: language-engine
description: The Language Engine works in the user's own language from start to finish and never turns the request into English first. It detects the language (Hindi, Hinglish, Spanish, Tamil, Bengali, Arabic and English), understands the request in that language, trims only greetings and polite words, keeps the user's own keywords exactly as written, and passes the trimmed request on to the SkilLab Router, Skimmer and P-Delay. Use when the user writes in Hindi, Hinglish, Spanish, Tamil, Bengali or Arabic and wants native-language prompts with fewer tokens, or wants to turn the Language Engine on. Languages it does not support, such as Chinese, go to Polyglot.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, productivity, multilingual, native-language, token-efficiency
  tier: handy
  category: productivity
  origin: original
---

# Language Engine (Native-Language Prompts)

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Copy the shape of the matching example below, but take every word of the request from the user's own message.**

> Productivity skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user writes in their own language and wants the work done in that language, with fewer tokens.
- Not for: a request that should become English (the Polyglot skill does that), or trimming an English prompt only (Skimmer does that).

## How to work

1. Understand the request in its own language. Never translate it.
2. Trim: leave out greetings, "please" and "thank you" in that language, at the start and at the end, and list them after "Left out:". Copy every other word exactly as the user wrote it, in the same order.
3. List the user's own keywords, copied from the request. Keep each word's ending as written, and never add a keyword that is not in it.
4. Name the language in English. If the request is in Latin letters and has Hindi words such as mera, meri, karo, karna, isme, hai, nahi or mujhe, it is Hinglish: write "Detected language: Mixed Hinglish", never Hindi and never English, and start its Confirmation line with Yeh prompt istemal kiya jayega:. Leave out Hi, Hello, please and Thanks.
5. Confirm with the line for that language from the list below, then the trimmed request. For Tamil the Confirmation line always starts with the Tamil line நான் இதைப் பயன்படுத்துவேன்: copied exactly, never with the request alone. A Tamil request then goes on through Skimmer and P-Delay. For Arabic the Confirmation line always starts with the Arabic line هذا ما سأستخدمه: copied exactly. Arabic is written in Arabic letters; Persian and Urdu share the script but are not Arabic, and their requests go to Polyglot.
6. Pass the trimmed request on to the Router, then Skimmer and P-Delay.

Confirmation lines, copied exactly:

- Hindi: यह प्रॉम्प्ट इस्तेमाल किया जाएगा:
- Spanish: Esto es lo que voy a usar:
- Arabic: هذا ما سأستخدمه:
- Tamil: நான் இதைப் பயன்படுத்துவேன்:
- Bengali: আমি এটি ব্যবহার করব:
- Hinglish (Latin letters with mera, karo, isme or hai): Yeh prompt istemal kiya jayega:

The bundled script `scripts/language_engine.py` does all of this offline with fixed rules.

## Example output

For a request in Hindi, "नमस्ते, कृपया मेरी टीम के लिए इस रिपोर्ट का सारांश बनाएं। धन्यवाद!", the response follows this shape:

~~~text
Summary: The Language Engine keeps the request in the user's own language.
Left out: नमस्ते, कृपया, धन्यवाद
Trimmed request: मेरी टीम के लिए इस रिपोर्ट का सारांश बनाएं।
Own keywords: टीम, रिपोर्ट, सारांश, बनाएं
Detected language: Hindi
Confirmation: यह प्रॉम्प्ट इस्तेमाल किया जाएगा: मेरी टीम के लिए इस रिपोर्ट का सारांश बनाएं।
Next: the Router runs the Hindi request, and the answer comes back in Hindi.
Next options:
1. Run this request
2. Change the trimmed request first
3. Use Polyglot and work in English instead
~~~

For a request in Spanish, "Buenas, ¿puedes escribir una carta para mi casero sobre la calefacción? Gracias", the response follows this shape:

~~~text
Summary: The Language Engine keeps the request in the user's own language.
Left out: Buenas, Gracias
Trimmed request: ¿puedes escribir una carta para mi casero sobre la calefacción?
Own keywords: escribir, carta, casero, calefacción
Detected language: Spanish
Confirmation: Esto es lo que voy a usar: ¿puedes escribir una carta para mi casero sobre la calefacción?
Next: the Router runs the Spanish request, and the answer comes back in Spanish.
Next options:
1. Run this request
2. Change the trimmed request first
3. Use Polyglot and work in English instead
~~~

For a request in Arabic, "السلام عليكم، من فضلك لخص هذا التقرير للمدير. شكرا!", the response follows this shape:

~~~text
Summary: The Language Engine keeps the request in the user's own language.
Left out: السلام عليكم, من فضلك, شكرا
Trimmed request: لخص هذا التقرير للمدير.
Own keywords: لخص, التقرير, المدير
Detected language: Arabic
Confirmation: هذا ما سأستخدمه: لخص هذا التقرير للمدير.
Next: the Router runs the Arabic request, and the answer comes back in Arabic.
Next options:
1. Run this request
2. Change the trimmed request first
3. Use Polyglot and work in English instead
~~~

For a request in Tamil, "வணக்கம், தயவுசெய்து இந்த கடிதத்தை எழுதுங்கள். நன்றி!", the response follows this shape:

~~~text
Summary: The Language Engine keeps the request in the user's own language.
Left out: வணக்கம், தயவுசெய்து, நன்றி
Trimmed request: இந்த கடிதத்தை எழுதுங்கள்.
Own keywords: கடிதத்தை, எழுதுங்கள்
Detected language: Tamil
Confirmation: நான் இதைப் பயன்படுத்துவேன்: இந்த கடிதத்தை எழுதுங்கள்.
Next: the Router runs the Tamil request, and the answer comes back in Tamil.
Next options:
1. Run this request
2. Change the trimmed request first
3. Use Polyglot and work in English instead
~~~

For a request in Bengali, "নমস্কার, দয়া করে আমার বন্ধুর জন্য এই চুক্তিটি অনুবাদ করুন। ধন্যবাদ!", the response follows this shape:

~~~text
Summary: The Language Engine keeps the request in the user's own language.
Left out: নমস্কার, দয়া করে, ধন্যবাদ
Trimmed request: আমার বন্ধুর জন্য এই চুক্তিটি অনুবাদ করুন।
Own keywords: বন্ধুর, চুক্তিটি, অনুবাদ
Detected language: Bengali
Confirmation: আমি এটি ব্যবহার করব: আমার বন্ধুর জন্য এই চুক্তিটি অনুবাদ করুন।
Next: the Router runs the Bengali request, and the answer comes back in Bengali.
Next options:
1. Run this request
2. Change the trimmed request first
3. Use Polyglot and work in English instead
~~~

For a request in Hinglish, "Hello, please mera SQL query theek karo, bahut slow hai. Thank you!", the response follows this shape:

~~~text
Summary: The Language Engine keeps the request in the user's own language.
Left out: Hello, please, Thank you
Trimmed request: mera SQL query theek karo, bahut slow hai.
Own keywords: SQL, query, theek, slow
Detected language: Mixed Hinglish
Confirmation: Yeh prompt istemal kiya jayega: mera SQL query theek karo, bahut slow hai.
Next: the Router runs the Hinglish request, and the answer comes back in Hinglish.
Next options:
1. Run this request
2. Change the trimmed request first
3. Use Polyglot and work in English instead
~~~

For a question that asks what the Language Engine does, whether it translates, which languages it supports or how to turn it on, the response follows this shape, in plain lines:

~~~text
Summary: The Language Engine works in your own language from start to finish; it does not translate your request to English first.
First: it detects the language of your request.
Second: it understands the request in that language.
Third: it trims only greetings and polite words, and keeps your own keywords exactly as you wrote them.
Fourth: it passes the trimmed request on to the Router, Skimmer and P-Delay, and the answer comes back in your language.
Languages: English, Hindi, Hinglish, Spanish, Tamil, Bengali and Arabic.
Other languages, such as Chinese: they go to Polyglot, which works on an English prompt.
Turn it on: it is off by default; set SKILLAB_LANGUAGE_ENGINE=on, or use the CLI flag --language-engine, or the HTTP or MCP argument language_engine.
Next options:
1. Try a request in your language
2. Turn the Language Engine on for every request
3. Use Polyglot and work in English instead
~~~

## Next options

- Run the trimmed request.
- Change the trimmed request first.
- Use Polyglot and work in English instead.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence. The word list `scripts/lexicon.json` comes from English Wiktionary's translation tables (CC BY-SA 4.0).

**FINAL RULE: never translate the request. The last part of your reply is the line "Next options:" and three numbered choices.**
