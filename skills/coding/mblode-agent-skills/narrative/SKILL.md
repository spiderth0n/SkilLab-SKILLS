---
name: narrative
description: Builds and tests a story spine before production. Use when asked to 'find the story', diagnose a failed audience read, or carry one idea across slides, film, animation, web or an article.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, mblode-agent-skills, mblode-agent-skills
  tier: coding
  category: mblode-agent-skills
  origin: imported
  source_url: https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/narrative
  source_license: MIT
  source_author: 2026 Matthew Blode
---

# Narrative

> Imported from mblode/agent-skills skill, imported from [mblode/agent-skills](https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/narrative) (MIT, by 2026 Matthew Blode) and normalised for SkilLab.

## When to use

- Use when asked to "find the story", diagnose a failed audience read, or carry one idea across slides, film, animation, web or an article.
- Not for: requests outside imported from mblode/agent-skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Narrative

Use this to decide **what changes for the audience, and which beat earns that change**. Hand an agreed spine to presentation-creator for deck production or ghostwriter for voice. Neither a copyedit nor a rendering request needs this workshop.

#### Run two diamonds

This is our narrative workshop adaptation of the [Design Council's Double Diamond](https://www.designcouncil.org.uk/the upstream file framework-for-innovation) and [Pixar's peer-review loop](https://www.youtube.com/watch?v=FBcwt3QlY_8&t=99s), not a studio's prescribed method.

1. **Discover (open the problem).** From the brief, collect a fact, a plausible but wrong expectation, and a competing audience need. Separate evidence from conjecture. List at least two different questions the piece could answer. For a revision, work backward from the first place the audience got lost, not from the requested fix.
2. **Define (close on a read).** Pick one audience in one situation. Write: “Going in, they expect __ because __. At __ they should infer __ from __. Afterwards they can __.” Name a wrong but plausible reading that would fail. Identify promises you cannot substantiate. Save this card out of view of testers.
3. **Develop (open the solutions).** Draft two genuinely different ways to earn that inference: change point of view, reveal order or evidence, not adjectives. State the cost of each. Pick the cheapest contrast that could disprove the risk. Make the actual rough artifact, not a plan to make it.
4. **Deliver (close through a test).** Show the artifact alone, in its intended order or navigation mode, without the brief, desired read, or commentary. Ask for a retelling or action first, then the cue that led to it. Record version, reader type and the first divergent beat. A fresh model can flag ambiguity; label it as a proxy, not audience validation.
5. **Revise or stop.** In a Braintrust-style debrief, ask “What did you expect here?”, “What changed your mind?”, then “What might explain the mismatch?” Put proposed fixes in a separate column. The author chooses one change at the earliest failed inference. Recut the same rough and retest with a fresh reader using the same task. Stop when the defined read and action survive and the evidence supports them. On repeated misses, reopen the problem; if access, budget or evidence runs out, deliver the last version with the gate explicitly untested or failed. No publishing, recruiting, or paid production is implied.

#### Grill me mode

Ask **one** consequential question, give your recommended answer and the tradeoff, then wait. Start at the earliest uncertainty that would change the artifact: reader, prediction, evidence, or choice. Use the reply to update the card before asking anything else. Do not ask for information already supplied. When working unattended, mark a reversible assumption and test it; do not impersonate the decision maker.

#### What to return

Give the decision card, rejected alternative, readable or playable rough, and screening evidence. If a read failed, include the changed cue and retest result. If no reader was available, deliver the rough and an explicitly unrun test rather than inventing a revision. A nonfiction piece can follow a process, comparison or contested claim without inventing a protagonist.

#### Pick a chapter, not the whole shelf

| When you need to… | Read |
| --- | --- |
| Find the first broken inference or run the room | Diagnostic bible or workshop sheets |
| Repair a weak commitment, a sagging middle or an unearned reversal | Beginnings and middles |
| Pay off a promise or test the argument behind a choice | Endings or theme as argument |
| Locate a missing turn without imposing a page count | Danvers and Arndt crosswalk |
| Compare the same idea in five formats | One change, five forms |
| Rehearse a spoken reveal or a decision deck | Slides and talks |
| Stage a choice in a shot or teach a relationship through motion | Live action or animation |
| Test an interaction state or an evidence-led claim | Websites and product UI or articles and blogs |
| Take an agreed spine into film production without spending on a guess | Video-studio handoff |

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
Assumptions: <anything inferred that the user should confirm>
Next options:
1. <refine or extend this result>
2. <a related follow-up task>
3. <hand off to a neighbouring SkilLab skill>
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Source and licence

Adapted from mblode/agent-skills, file skills/narrative/SKILL.md, at commit 63e973e12d9b. Licence: MIT. Copyright 2026 Matthew Blode. See LICENSE.txt or the repo's licenses/ folder.
