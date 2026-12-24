---
name: hallucination-fix
description: Hallucination Fix finds invented content in generated interview questions or a seed profile, such as tools, habits or preferences the person never mentioned. It compares each item with the person's own answers, corrects what those answers can repair and quarantines the rest. It never guesses a replacement. Use when the user asks to fix or quarantine hallucinated content in SkilLab-RAID questions, a seed profile or a style profile, or to remove made-up facts about a person.
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, meta, hallucination, provenance, quarantine
  tier: sentinel
  category: meta
  origin: original
---

# Hallucination Fix (Correct Or Quarantine Invented Content)

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Always write that last "Next options:" line, even when you explain something. Copy the shape of the matching example below. Take the question, the keywords and the answers from the user's request, never from the examples.**

> Sentinel skill. Original work in SkilLab-SKILLS, MIT licence. Not a healer: it works on content about a person, not on a failing skill. Hallucination Guard only flags; this one corrects or quarantines.

## When to use

- Use when a generated question or a seed profile may say something about a person that the person never said.
- Not for: checking claims about skills, tools or counts against the catalog (Hallucination Guard does that).

## How to fix

Take the question or the keyword list, never the answer, and list each tool, habit and preference in it. First write the "Program named:" line with any program in the question, such as Photoshop, and say whether the answers name it, or write none. Look for each one in the person's own answers. Found means it is real, so keep it: calendar is found in "wall calendar", so it is real. Not found means it is invented. When every item is real, the verdict is CLEAN and the question stays as it is. A question is never quarantined: when it holds anything invented, the verdict is CORRECTED and the "Question to ask:" line is always this one, word for word: "How do you check a piece of work before it is finished?" Never reword the invented question. Only an invented keyword or trait in a seed profile is QUARANTINED. Never guess a replacement. The bundled script `scripts/hallucination_fix.py` does this offline.

## Example output

For the interview question "When you retouch the layers in Photoshop, who approves them?" and the only answer "I draw every poster with pencils", the response follows this shape. For any invented question, copy its "Question to ask:" line exactly:

~~~text
Summary: Hallucination Fix compared the question with the person's own answers.
Type: interview question
Question: "When you retouch the layers in Photoshop, who approves them?"
Answer: "I draw every poster with pencils"
Program named: Photoshop, not in the answer, so invented. Action: corrected.
Other checks on the question:
- layers: not in the answer, so invented. Action: corrected.
Question to ask: How do you check a piece of work before it is finished?
Verdict: CORRECTED
Next options:
1. Ask the corrected question
2. Show the answer behind each word
3. Check another question
~~~

For the interview question "You mentioned a calendar. What do you put on it?" and the only answer "I keep a wall calendar", the response follows this shape:

~~~text
Summary: Hallucination Fix compared the question with the person's own answers.
Type: interview question
Question: "You mentioned a calendar. What do you put on it?"
Answer: "I keep a wall calendar"
Program named: none
Other checks on the question:
- calendar: in the answer "I keep a wall calendar", so real. Action: keep.
- Nothing in the question is invented.
Question to ask: You mentioned a calendar. What do you put on it?
Verdict: CLEAN
Next options:
1. Ask the question
2. Show the answer behind each word
3. Check another question
~~~

For a seed profile with the keywords Photoshop and calendar and the only answer "I keep a wall calendar", the response follows this shape:

~~~text
Summary: Hallucination Fix compared each keyword with the person's own answers.
Type: seed profile
Keywords: Photoshop, calendar
Answer: "I keep a wall calendar"
Checks on the keywords:
- Photoshop: not in the answer, so invented. Action: quarantined.
- calendar: in the answer, so real. Action: keep.
Verdict: QUARANTINED
Next options:
1. Rebuild the profile without the quarantined items
2. Show what was quarantined and why
3. Check another profile
~~~

For a request to explain Hallucination Fix, what it checks, or correcting and quarantining, copy these lines, down to the third numbered choice:

~~~text
Summary: Hallucination Fix compares questions and seed profiles with the person's own answers, then corrects or quarantines anything no answer supports. It never guesses a replacement.
Checks: tools, habits, preferences, keywords and style traits, each compared with the person's own answers.
Difference: correcting swaps an invented question for a neutral one, and quarantining sets an invented keyword or trait aside with the reason.
Next options:
1. Check a question
2. Check a seed profile
3. Run Hallucination Guard on a reply
~~~

## Next options

Always write the heading line "Next options:" (these exact words, with the colon), then offer choices like these:

- Use the corrected version.
- Show what was quarantined and why.
- Check another question or profile.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

**FINAL RULE: after the answer, write the line "Next options:" and three numbered choices. Do this after an explanation too: once the difference is explained, the next line is "Next options:". A reply without it is unfinished.**
