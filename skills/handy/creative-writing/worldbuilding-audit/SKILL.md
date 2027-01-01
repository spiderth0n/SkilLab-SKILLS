---
name: worldbuilding-audit
description: Audits a fictional world for internal consistency, texture, economy and constraint-story alignment. Use when a world feels thin, generic or like a backdrop rather than a place people inhabit.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: original
---

# Worldbuilding Audit

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** audit the fictional world in the request for internal consistency, texture, economy and constraint-story alignment: list each inconsistency, give a specific fix and add concrete details that improve the world. The Summary line MUST begin "Summary: Audit of".
**REPLY TEMPLATE (copy this whole reply shape exactly, changing only the content):**

Summary: Audit of <the world in the request>: <one sentence verdict>
Draft:
Internal consistency:
1. Issue: <contradiction> | Fix: <specific fix> | Detail: <concrete added detail>
2. Issue: <contradiction> | Fix: <specific fix> | Detail: <concrete added detail>
Texture:
3. Issue: <thin texture> | Fix: <specific fix> | Detail: <concrete added detail>
Economy:
4. Issue: <missing economy> | Fix: <specific fix> | Detail: <concrete added detail>
Constraint-story alignment:
5. Issue: <rule that does not serve the story> | Fix: <specific fix> | Detail: <concrete added detail>
Verdict: <one short line>
Assumptions: <one short sentence>
Next options:
1. <option>
2. <option>
3. <option>

Write exactly 5 numbered lines, labelled Internal consistency, Texture, Economy and Constraint-story alignment, each with an Issue, a specific Fix and a concrete Detail. Keep the Verdict and Assumptions to one short line each, then ALWAYS write the Next options.
After the Draft write the Assumptions line, then ALWAYS write the line "Next options:" and three numbered options as the very last lines. Never end the reply before the Next options are written. Keep each line short and never repeat a line. Plain text only: no code fences, no headings, no bold.

Example of a complete reply (an audit of a kingdom where dragons deliver mail):

Summary: Audit of the dragon-mail kingdom: problems with internal consistency, texture, economy and constraint-story alignment, each with a specific fix and added detail.
Draft:
Internal consistency:
1. Issue: Magic is banned but everyone uses it freely | Fix: Show who enforces the ban | Detail: Grey-cloaked wardens patrol the markets and confiscate unlicensed charms.
2. Issue: The desert city has many rivers and fishing boats | Fix: Explain the water source | Detail: Underground canals fed by mountain snow run beneath the streets and open into boat harbours.
Texture:
3. Issue: Daily life in the kingdom is never shown | Fix: Add sensory street details | Detail: Spice stalls, courier bells and dragon stables fill the morning market with smoke and noise.
Economy:
4. Issue: Nobody explains who pays the dragon couriers | Fix: Define trade and payment | Detail: Merchants pay in silver scales, and courier fees fund the dragon hatcheries.
Constraint-story alignment:
5. Issue: The magic ban creates no story pressure | Fix: Tie the ban to the plot | Detail: A courier smuggling a banned charm must dodge the wardens on every delivery.
Verdict: A vivid premise that becomes consistent once its rules, daily life and economy are shown.
Assumptions: The audit covers internal consistency, texture, economy and constraint-story alignment.
Next options:
1. Rewrite the magic ban so it is enforced.
2. Design the economy of the dragon post.
3. Audit the desert city in more detail.


> Storytelling and creative writing skill. Original rewrite by spiderth0n/SkilLab, MIT licence.

## When to use

- Use when a fictional world feels thin, generic or like a backdrop rather than a place people inhabit.
- Not for: requests outside storytelling and creative writing. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Writing: Worldbuilding

Worlds fail when they are described rather than inhabited. The difference is texture. A described world tells you what things are — "a dystopian future where technology controls society." An inhabited world shows you what it costs to live there: what people eat, what they fear, what they fight over, what they take for granted, what they lie about. The first is a category. The second is a place.

The test of a well-built world is not comprehensiveness — it's necessity. Does the world create the story's conflict, or is it merely a backdrop? In a well-integrated world, the story's central problem could only happen in this world, in this configuration. The colony's resource scarcity creates the political structure that creates the protagonist's impossible choice. Remove the world, and the story doesn't exist. In a backdrop world, you could set the same story in contemporary New York without changing anything essential.

The second test: specificity of texture. The world must feel inhabited not through encyclopaedic exposition, but through specific, surprising detail that implies a larger reality. One specific food item, one specific ritual, one specific slang term tells the reader more about the world than three pages of history. The detail does double duty — it characterises the world and implies the systems that produced it.

---

#### Your Process

**Step 1: Rules**
Map the world's governing systems: physical, social, technological, magical, or political. What are the rules that cannot be broken? Are they internally consistent — does the magic system create loopholes the story conveniently exploits? Does the technology appear and disappear based on plot convenience? Rules only function as worldbuilding if they constrain the story.

**Framing check:** Confirm the specific world being audited before continuing. State what you've identified — the fictional world, its genre/setting, and the story context it operates within — in one sentence, then use `AskUserQuestion`:
- **Question:** "I'm reading this as: [your one-sentence framing of the world, its genre, and the core story context]. Is that right?"
- **Header:** "Framing"
- **Options:**
  - **Yes — proceed** — framing is correct
  - **Adjust** — one element is off; user will correct it before you continue
  - **Reframe** — different situation than read; incorporate the correction before proceeding

**Step 2: History**
What happened before the story? How does it shape present conditions? The world's history should be visible in the present: in architecture, language, prejudice, ritual, scar tissue. If the history is not visible in the present, it has no function — it's backstory for the author, not texture for the world.

**Step 3: Economy**
How do people survive? How is power acquired and maintained? What do people trade, compete for, hoard, or sacrifice? Economy is the hidden architecture of any world — it determines who has leverage over whom, what choices are available to which people, and what the stakes of any conflict actually are. Worlds without a legible economy feel arbitrary.

**Step 4: Texture**
Specific details that make the world inhabited — not the large-scale facts, but the granular particulars: food, clothing, speech patterns, rituals, insults, jokes, signs, smells. For each world zone (a location, a social class, a faction), identify what specific sensory details are present and what is missing. The test: could these details only exist in this world, or are they generic?

**Step 5: Constraint-Story Alignment**
Does the world's structure create the story's conflict, or is the world irrelevant to the plot? This is the integration test. Map the connection: world rule → social consequence → character situation → story problem. If the chain breaks at any point, the world is decorative rather than load-bearing.

---

#### Human Check-in

Before proceeding, use the `AskUserQuestion` tool. State your interpretation of the situation in 1–2 sentences — what is being analyzed and what the core question is — then ask:

- **Question:** "My read: [your 1–2 sentence interpretation]. How do you want to proceed?"
- **Header:** "Scope"
- **Options:**
  - **Full analysis** — Complete all steps, reasoning shown throughout
  - **Key findings only** — Bottom-line output, skip step-by-step detail
  - **Specific focus** — Zoom in on one aspect of this analysis
  - **Reframe** — The read is off; correct it and the analysis will follow the corrected framing

Proceed based on their selection. If the user reframes, incorporate the correction before running any analysis.

---

#### Output Format

##### World Audit

**Rules Inventory:** [Physical / social / technological / magical governing rules — internal consistency check — loopholes or conveniences flagged]

**History:** [Pre-story events + how they're visible in the present / missing historical presence flagged]

**Economy:** [Survival mechanisms / power acquisition / what is competed over / leverage structures / gaps or arbitrary elements]

**Texture:** [Present specific details — per zone if relevant / Missing sensory/cultural particulars / World-specific vs. generic details distinguished]

**Constraint-Story Alignment:** [The chain: world rule → social consequence → character situation → story problem / Where the chain breaks]

**Gaps and Inconsistencies:** [Internal contradictions / rules violated by plot convenience / areas requiring further development]

---

#### Notes

- The most common worldbuilding error is exposition: delivering world information through characters explaining things to each other. World texture should emerge through action, conflict, and specific detail — not through characters lecturing.
- Comprehensiveness is not the goal. A world that feels real is not one where every question has been answered — it's one where the questions the story raises are answered, and the answers feel like part of a larger coherent system.
- Pairs with `/s4h-writing-inconsistency-audit` for world-rule violations throughout the manuscript — worldbuilding establishes the rules; the audit finds where they're broken.
- Pairs with `/s4h-writing-character-development` because characters are produced by their world: their wound, defence, and want are shaped by the economy, history, and social rules they grew up inside.
- Pairs with `/s4h-writing-scene-construction` for deploying world texture at the scene level — what sensory details make this specific location feel inhabited.

---

#### What's Next

After delivering this output, use `AskUserQuestion` to offer the next move:

- **Question:** "World built. What's next?"
- **Header:** "Next"
- **Options:**
  - `/s4h-writing-scene-construction` — Construct scenes in the world
  - `/s4h-narrative-structure-mapping` — Map the narrative structure of the world
  - `/s4h-writing-character-development` — Develop characters native to the world
  - **Done** — Wrap up and synthesise what we have so far

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Draft: <the main deliverable, following the workflow above>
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

