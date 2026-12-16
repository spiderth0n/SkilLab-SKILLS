---
name: drawing-prompts
description: Turns an idea into a precise prompt for an image model, an SVG drawing or a Mermaid skh, with subject, composition, style, palette and negative prompts. Use when the user wants something drawn, illustrated or diagrammed and needs the prompt or vector code.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, design
  tier: handy
  category: design
  origin: original
---

# Drawing Prompts

> Design and creative skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user wants an illustration, icon or diagram drawn and needs an image prompt, SVG or Mermaid code.
- Not for: requests outside design and creative. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Ask what the drawing is for (slide, logo, poster, diagram) and the target tool if it matters.
2. Pin down subject, composition, camera or viewpoint, style, palette, lighting and aspect ratio.
3. Write the prompt in the target tool's idiom; for SVG write valid, minimal markup with a viewBox; for diagrams write Mermaid.
4. Add a negative prompt or exclusions, and one or two variations.
5. End with next options such as a different style or a vector version.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: A flat, two-colour icon of a paper plane for the app's send button.
Design: Prompt: "minimal flat vector icon, paper plane taking off, centred, 2 colours (#1E88E5, white), thick rounded strokes, no text, no gradients, square 1:1"
Negative: photorealism, shadows, text, busy background
SVG: <svg viewBox="0 0 24 24"><path d="M2 21l21-9L2 3v7l15 2-15 2z" fill="#1E88E5"/></svg>
Assumptions: the icon sits on a white button at 24px.
Next options:
1. Try a line-art variant
2. Export a 3-icon matching set
3. Turn it into a Mermaid flow for the send process
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
