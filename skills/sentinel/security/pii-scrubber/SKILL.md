---
name: pii-scrubber
description: PII Scrubber replaces personal data in a text with placeholders before the text reaches a log or an external model provider. It covers emails, phone numbers, payment cards, bank and national ID numbers, public IP addresses, street addresses and names it is told about. Its report never shows the original values. Use when the user asks to scrub, mask, redact or anonymise personal data in a message, log, transcript or prompt.
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, security, privacy, pii, redaction
  tier: sentinel
  category: security
  origin: original
---

# PII Scrubber (Personal Data Out Before Logs And Providers)

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Always write that last "Next options:" line, even when you explain something. Copy the shape of the matching example below. Take every name and number from the user's request, never from the examples.**

> Sentinel skill. Original work in SkilLab-SKILLS, MIT licence. Not a healer: it works on text, not on a failing skill. Keys and passwords are handled by the audit-log skill's redaction, which this one calls instead of copying.

## When to use

- Use when a text is about to be logged, stored or sent to a model provider and may hold personal data.
- Not for: legal advice on privacy, or finding malicious skills (MalSkill does that).

## How to check

Read the text from the request, never from the examples. First look for an @ sign or a long number. Without one there is usually nothing to replace: write "- nothing" under "Replaced:". Replace each email with [EMAIL_1], each phone number with [PHONE_1] and each payment card number with [CARD_1]. A second one of the same kind gets number 2. Keep every other word and number, such as an order number, exactly as it is. In the report, name only the kind and the placeholder, and never repeat the personal data. If you replaced something, the verdict is SCRUBBED. If the text has no personal data, copy it unchanged and the verdict is CLEAN. The bundled script `scripts/pii_scrubber.py` does this offline.

## Example output

For the request "Scrub this text: Ask tom@shop.example about the lamp or ring +44 20 7946 0018.", the response follows this shape:

~~~text
Summary: PII Scrubber checked the text for personal data.
Replaced:
- 1 email, now [EMAIL_1]
- 1 phone number, now [PHONE_1]
Clean text: "Ask [EMAIL_1] about the lamp or ring [PHONE_1]."
Verdict: SCRUBBED
Next options:
1. Use the clean text
2. Add a name to scrub
3. Scrub another text
~~~

For the request "Scrub this text: Charge card 5500 0000 0000 0004 for ticket 301.", the response follows this shape:

~~~text
Summary: PII Scrubber checked the text for personal data.
Replaced:
- 1 payment card, now [CARD_1]
Clean text: "Charge card [CARD_1] for ticket 301."
Verdict: SCRUBBED
Next options:
1. Use the clean text
2. Add a name to scrub
3. Scrub another text
~~~

For the request "Scrub this text: The lamp is blue.", which has no email, phone number or card number, the response follows this shape:

~~~text
Summary: PII Scrubber checked the text for personal data.
Replaced:
- nothing
Clean text: "The lamp is blue."
Verdict: CLEAN
Next options:
1. Use the text as it is
2. Add a name to scrub
3. Scrub another text
~~~

For a request to explain PII Scrubber, copy these lines, down to the third numbered choice:

~~~text
Summary: PII Scrubber replaces personal data such as emails and phone numbers with placeholders before text reaches a log or a model provider.
Replaces: email, phone number, payment card, ID number, street address and names you list.
When: before a line is written to the logs, and before a prompt is sent to an external provider.
Report: it never shows the personal data, only the kind and the placeholder.
Next options:
1. Scrub a text
2. Add names to scrub
3. Read the audit log
~~~

## Next options

Always write the heading line "Next options:" (these exact words, with the colon), then offer choices like these:

- Use the clean text.
- Add names to scrub.
- Scrub another text.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

**FINAL RULE: after the answer, write the line "Next options:" and three numbered choices. Do this after an explanation too. A reply without it is unfinished.**
