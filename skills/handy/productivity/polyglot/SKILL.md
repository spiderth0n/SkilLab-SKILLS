---
name: polyglot
description: Polyglot lets the user write in their own language while the work runs on one standardized English prompt. It detects the language of a request (31 languages, such as Hindi, Spanish, French, German, Portuguese, Chinese, Japanese, Arabic, Russian, Bengali, Tamil and Telugu), turns the request into a short English prompt that keeps the user's keywords, shows a one-line confirmation of that prompt in the user's language, sends the prompt through the SkilLab Router, and translates the answer back. Use when the user writes in a language other than English, asks for multilingual prompts or a translated reply, or wants to configure Polyglot or chain it with Skimmer and P-Delay.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, productivity, multilingual, translation, language
  tier: handy
  category: productivity
  origin: original
---

# Polyglot (Multilingual Prompts)

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Copy the shape of the matching example below.**

> Productivity skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user writes in a language other than English, wants a translated reply, or wants to configure Polyglot.
- Not for: translating a document as the final deliverable, or trimming an English prompt only (the Skimmer Sentinel skill does that).

## How to work

1. Detect the language of the request and name it in English.
2. Translate the request into one short English prompt. Keep the user's keywords, names, numbers and code. Leave out greetings, "please" and "thank you".
3. Confirm: copy the confirmation line for the user's language from the list below and put the English prompt after it. Never repeat the user's own message there.
4. Send the English prompt through the SkilLab Router.
5. Translate the answer back into the user's language.
6. To chain for one request, use the CLI flag `--polyglot-chain` or the argument `polyglot_chain`.

Confirmation lines:

- Hindi: यह प्रॉम्प्ट इस्तेमाल किया जाएगा:
- Spanish: Esto es lo que voy a usar:
- French: Voici ce que je vais utiliser :
- German: Das werde ich verwenden:
- Portuguese: Isto é o que vou usar:
- Chinese: 我将使用以下内容：
- Japanese: 次の内容を使用します：
- Arabic: هذا ما سأستخدمه:
- Russian: Вот что я буду использовать:
- Bengali: আমি এটি ব্যবহার করব:
- Tamil: நான் இதைப் பயன்படுத்துவேன்:
- Telugu: నేను దీన్ని ఉపయోగిస్తాను:

The bundled script `scripts/polyglot.py` detects the language offline and holds these lines for 31 languages.

## Example output

For a request in French, "Bonjour, peux-tu traduire ce contrat et résumer les risques ? Merci", the response follows this shape:

~~~text
Summary: The request is in French, and Polyglot turned it into one standardized English prompt.
Detected language: French
Standardized prompt: translate this contract and summarize the risks
Confirmation: Voici ce que je vais utiliser : translate this contract and summarize the risks
Next: the Router runs this prompt, and the answer comes back in French.
Next options:
1. Run this prompt
2. Change the prompt first
3. Reply in another language
~~~

For a request in Spanish, "Buenas, ¿puedes escribir una carta para mi casero sobre la calefacción? Gracias", the response follows this shape:

~~~text
Summary: The request is in Spanish, and Polyglot turned it into one standardized English prompt.
Detected language: Spanish
Standardized prompt: write a letter to my landlord about the heating
Confirmation: Esto es lo que voy a usar: write a letter to my landlord about the heating
Next: the Router runs this prompt, and the answer comes back in Spanish.
Next options:
1. Run this prompt
2. Change the prompt first
3. Reply in another language
~~~

For a request in Hindi, "नमस्ते, कृपया इस रिपोर्ट का सारांश बनाएं", the response follows this shape:

~~~text
Summary: The request is in Hindi, and Polyglot turned it into one standardized English prompt.
Detected language: Hindi
Standardized prompt: summarize this report
Confirmation: यह प्रॉम्प्ट इस्तेमाल किया जाएगा: summarize this report
Next: the Router runs this prompt, and the answer comes back in Hindi.
Next options:
1. Run this prompt
2. Change the prompt first
3. Reply in another language
~~~

For a question that asks what Polyglot does, step by step, which languages it detects, or how to turn it on or chain it, the response follows this shape, in plain lines, and always closes with "Next options:":

~~~text
Summary: Polyglot lets you write in your own language while the work runs on one standardized English prompt.
First: it detects the language of your request.
Second: it turns the request into a short English prompt that keeps your keywords.
Third: it shows a confirmation line in your language with that prompt.
Fourth: it sends the prompt through the SkilLab Router, which runs the right skill.
Fifth: it translates the answer back into your language.
Turn it on: it is off by default; set SKILLAB_POLYGLOT=on, or use the CLI flag --polyglot, or the HTTP or MCP argument polyglot.
Chain: SKILLAB_CHAIN_POLYGLOT_SKIMMER_PDELAY=1 runs Polyglot, then Skimmer, then P-Delay.
Languages: English, Hindi, Spanish, French, German, Portuguese, Chinese, Japanese, Arabic, Russian, Bengali, Tamil, Telugu and more.
Pick what to do next from the three choices below.
Next options:
1. Try a request in your language
2. Turn Polyglot on for every request
3. Chain Polyglot with Skimmer and P-Delay
~~~

## Next options

- Run the standardized prompt.
- Change the prompt first, or reply in another language.
- Chain Polyglot with Skimmer and P-Delay.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

**FINAL RULE: the last part of your reply is the line "Next options:" and three numbered choices.**
