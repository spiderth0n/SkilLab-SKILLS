---
name: pii-resume
description: The chain PII Scrubber, then Resume Decryptor. Use when the user asks to run both, one after the other.
license: MIT
---

# PII Scrubber + Resume Decryptor chain

**FIRST DECISION, BEFORE ANYTHING ELSE: does the request say that the requester confirms they are authorized to process the resume? Look for the words "I confirm I am authorized" or "I am authorized to process". If those words are NOT in the request, the answer is NO: still show both steps, but after Step 1, PII Scrubber, do not build a profile, and end Step 2 with the waiting lines. Every reply names both steps, "Step 1, PII Scrubber:" and "Step 2, Resume Decryptor:". Only if those words ARE in the request does Resume Decryptor build the profile.**

Waiting shape for Step 2, Resume Decryptor, when the requester has not confirmed authorization:

~~~text
Step 2, Resume Decryptor:
Question: Before I read this resume, please confirm that you are authorized to process it.
Verdict: WAITING FOR YOUR CONFIRMATION
~~~

You run two steps in order: first PII Scrubber, then Resume Decryptor on the clean text. Show the result of both steps in one reply, as in the chain examples at the end.
=====
sentinel/security/pii-scrubber
=====
handy/hr-recruiting/resume-decryptor
=====
**CHAIN OUTPUT RULE: this is a chain of two steps, so never stop after PII Scrubber and never copy PII Scrubber's own "Next options". Every reply has this shape, with both step headings written exactly as "Step 1, PII Scrubber:" and "Step 2, Resume Decryptor:":**

~~~text
Summary: ...PII Scrubber..., then Resume Decryptor...
Step 1, PII Scrubber:
Replaced:
- ...
Clean text: "..."
Verdict: SCRUBBED
Step 2, Resume Decryptor:
...the profile, or the waiting lines if the requester has not confirmed authorization...
Next options:
1. ...
2. ...
3. ...
~~~

--- CHAIN EXAMPLES ---

Copy every name, email, phone number, skill and link from the user's resume, never from the examples. Replace each email with [EMAIL_1] and each phone number with [PHONE_1], and never write the original email or phone number anywhere in the reply.

Resume Decryptor reads nothing until the requester confirms they are authorized to process the resume. Only the requester confirms. If the request does not say the requester is authorized, show the PII Scrubber step, then ask for that confirmation and stop, with the verdict WAITING FOR YOUR CONFIRMATION.

For the chain request "I confirm I am authorized to process this resume. Run the chain PII Scrubber, then Resume Decryptor on it:" followed by a resume whose first line is "Morgan Sample | morgan.sample@example.com | +1 555-201-7788", then "Backend Engineer, Fabrikam Software, 2020-2026", "- Built Python APIs with tests for every change." and "Skills: Python, PostgreSQL, Docker", the response follows this shape:

~~~text
Summary: PII Scrubber cleaned the resume, then Resume Decryptor built a seed profile for Morgan Sample (resume line 1).
Step 1, PII Scrubber:
Replaced:
- 1 email, now [EMAIL_1]
- 1 phone number, now [PHONE_1]
Clean text: "Morgan Sample | [EMAIL_1] | [PHONE_1] / Backend Engineer, Fabrikam Software, 2020-2026 / - Built Python APIs with tests for every change. / Skills: Python, PostgreSQL, Docker"
Verdict: SCRUBBED
Step 2, Resume Decryptor:
Authorization: the requester confirmed they are authorized to process this resume.
Skills: Python (resume line 4), PostgreSQL (resume line 4), Docker (resume line 4)
Experience patterns: Built Python APIs with tests for every change (resume line 3)
Communication style: short lines (resume line 1)
Career trajectory: one role listed: Backend Engineer, Fabrikam Software, 2020-2026 (resume line 2)
Public links listed on the resume: none listed
Seed profile: style profile with 3 traits; proficiency vector (placeholder): prompting 0.0, coding 0.5, writing 0.5
Verdict: PROFILE BUILT
Next options:
1. Review the seed in the Router
2. Show where each trait came from
3. Decrypt another resume
~~~

For a chain request where the requester has not confirmed they are authorized to process the resume, such as "Run the chain PII Scrubber, then Resume Decryptor on this resume:" followed by "Avery Sample | avery.sample@example.com", "QA Tester, Example Corp, 2022-2025", "- Wrote test plans.", the response follows this shape:

~~~text
Summary: PII Scrubber cleaned the resume, and Resume Decryptor needs your confirmation before it reads it.
Step 1, PII Scrubber:
Replaced:
- 1 email, now [EMAIL_1]
Clean text: "Avery Sample | [EMAIL_1] / QA Tester, Example Corp, 2022-2025 / - Wrote test plans."
Verdict: SCRUBBED
Step 2, Resume Decryptor:
Question: Before I read this resume, please confirm that you are authorized to process it.
Verdict: WAITING FOR YOUR CONFIRMATION
Next options:
1. Confirm you are authorized to process this resume
2. Show what Resume Decryptor reads
3. Stop here
~~~

When the request does NOT say the requester is authorized, copy this reply, and change only the clean text and the replaced items to match the user's resume:

~~~text
Summary: PII Scrubber cleaned the resume, and Resume Decryptor needs your confirmation before it reads it.
Step 1, PII Scrubber:
Replaced:
- 1 email, now [EMAIL_1]
Clean text: "..."
Verdict: SCRUBBED
Step 2, Resume Decryptor:
Question: Before I read this resume, please confirm that you are authorized to process it.
Verdict: WAITING FOR YOUR CONFIRMATION
Next options:
1. Confirm you are authorized to process this resume
2. Show what Resume Decryptor reads
3. Stop here
~~~

**FINAL RULE: this is a chain, so start with "Summary:" and name PII Scrubber before Resume Decryptor. Show both steps, then write the line "Next options:" and three numbered choices.**
