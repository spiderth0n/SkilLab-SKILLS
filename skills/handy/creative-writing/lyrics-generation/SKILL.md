---
name: lyrics-generation
description: 'Generate song lyrics using each::sense AI. Create original lyrics for any genre with proper song structure including verses, choruses, bridges, and pre-choruses. Control mood, theme, rhyme scheme, and syllable patterns. Use for: songwriting, creative writing, jingles, poetry, rap verses, musical theater. Triggers: generate lyrics, write lyrics, song lyrics, lyric writer, songwriting, write a song, rap lyrics, chorus lyrics, verse lyrics, lyric generator, ai lyrics, poem.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/awesome-genmedia/skills/tree/e4e641e21e59561fab7ab2bb7d90889e04aed84e/lyrics-generation
  source_license: MIT
  source_author: each::labs
---

# Lyrics generation

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** write the actual original song lyrics, with verses and a chorus, not advice about lyrics and not a description of a song.
**REPLY TEMPLATE (copy this whole reply shape exactly, changing only the content):**

Summary: <one sentence>
Draft:
Title: <title>
Verse 1:
<line>
<line>
<line>
<line>
Chorus:
<line>
<line>
<line>
<line>
Verse 2:
<line>
<line>
<line>
<line>
Chorus:
<line>
<line>
<line>
<line>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

Write the lyrics themselves: two verses and a chorus, four short rhyming lines each, with the chorus repeated exactly.
After the Draft write the Assumptions line, then ALWAYS write the line "Next options:" and three numbered options as the very last lines. Never end the reply before the Next options are written. Keep each line short and never repeat a line. Plain text only: no code fences, no headings, no bold.

Example of a complete reply (song lyrics for an upbeat song about a summer road trip with friends):

Summary: Here are original song lyrics about a summer road trip with friends.
Draft:
Title: Open Road Summer
Verse 1:
Windows down and the radio loud,
Chasing the sun through a candy-cloud,
Map on the dash with a coffee stain,
Laughing so hard in the summer rain.
Chorus:
We're on the open road tonight,
Every mile feels just right,
Sing it out till the morning light,
Friends and the open road tonight.
Verse 2:
Stopped at a diner for cherry pie,
Counted the stars in a purple sky,
Promises made by a campfire glow,
Roads we will travel and never let go.
Chorus:
We're on the open road tonight,
Every mile feels just right,
Sing it out till the morning light,
Friends and the open road tonight.
Assumptions: The song is upbeat pop with a simple rhyme scheme.
Next options:
1. Add a bridge before the last chorus.
2. Rewrite the lyrics in a slower, nostalgic mood.
3. Suggest a melody and chord progression.


> Storytelling and creative writing skill, imported from [awesome-genmedia/skills](https://github.com/awesome-genmedia/skills/tree/e4e641e21e59561fab7ab2bb7d90889e04aed84e/lyrics-generation) (MIT, by each::labs) and normalised for SkilLab.

## When to use

- Use when the user needs a generate song lyrics using each::sense AI.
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

### Lyrics Generation

Generate original song lyrics with professional structure and creative depth using [each::sense](https://docs.eachlabs.ai/sense/overview) — the intelligent AI agent that automatically selects the best model for your request.

#### Quick Start

> Requires an each::labs API key. Get one at [eachlabs.ai](https://eachlabs.ai).

##### Using curl

```bash
curl -X POST https://eachsense-agent.core.eachlabs.run/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "messages": [{"role": "user", "content": "Write lyrics for an indie folk song about leaving a small town to chase your dreams. Bittersweet tone, 3 verses, a chorus, and a bridge. Use vivid imagery of back roads, train stations, and open skies."}],
    "stream": false
  }'
```

##### Using Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_EACHLABS_API_KEY",
    base_url="https://eachsense-agent.core.eachlabs.run/v1"
)

response = client.chat.completions.create(
    model="eachsense/beta",
    messages=[{"role": "user", "content": "Write lyrics for an indie folk song about leaving a small town to chase your dreams. Bittersweet tone, 3 verses, a chorus, and a bridge. Use vivid imagery of back roads, train stations, and open skies."}]
)

print(response.choices[0].message.content)
```

##### With Reference Image

```bash
curl -X POST https://eachsense-agent.core.eachlabs.run/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "messages": [{"role": "user", "content": [
              {"type": "text", "text": "Write song lyrics inspired by the mood and scene in this image. Capture the emotion, colors, and atmosphere as poetic lyrics with a verse-chorus structure."},
              {"type": "image_url", "image_url": {"url": "https://example.com/inspiration-photo.jpg"}}
            ]
          }
    ],
    "stream": false
  }'
```

> Images are sent inside messages using the OpenAI multimodal content format. Maximum 4 images per request.

##### Streaming

Set `"stream": true` for real-time SSE responses, or `"stream": false` for complete result in a single response. Streaming is useful for showing progress in UIs; non-streaming is simpler for scripts and automation.

#### Song Structure Reference

##### Structure Markers

Use these labels in your prompts and expect them in the output:

| Marker | Purpose | Typical Lines |
|--------|---------|---------------|
| **[Intro]** | Spoken or minimal opening | 1-2 lines |
| **[Verse 1/2/3]** | Narrative progression, storytelling | 4-8 lines |
| **[Pre-Chorus]** | Builds tension before chorus | 2-4 lines |
| **[Chorus]** | Main hook, central message | 4-8 lines |
| **[Bridge]** | Contrast, new perspective, key change | 4-6 lines |
| **[Outro]** | Resolution, final statement | 2-4 lines |
| **[Hook]** | Hip-hop equivalent of chorus | 2-4 lines |
| **[Ad-lib]** | Background vocals, exclamations | 1-2 lines |

##### Common Structures by Genre

| Genre | Recommended Structure |
|-------|----------------------|
| **Pop** | Verse - Pre-Chorus - Chorus - Verse - Pre-Chorus - Chorus - Bridge - Chorus |
| **Rock** | Verse - Chorus - Verse - Chorus - Solo - Chorus |
| **Hip-Hop** | Verse - Hook - Verse - Hook - Verse - Hook |
| **Country** | Verse - Chorus - Verse - Chorus - Bridge - Chorus |
| **Ballad** | Verse - Verse - Chorus - Verse - Chorus - Outro |
| **EDM** | Intro - Build - Drop - Verse - Build - Drop - Outro |

#### Prompt Tips

##### Specify the Details That Matter

The more context you give, the more tailored the lyrics:

```
"Write pop lyrics about long-distance love.
Rhyme scheme: ABAB in verses, AABB in chorus.
Mood: hopeful but aching.
Perspective: first person.
Include a metaphor about lighthouses."
```

##### Rhyme Scheme Control

| Scheme | Pattern | Example |
|--------|---------|---------|
| **ABAB** | Alternating rhymes | Lines 1&3 rhyme, 2&4 rhyme |
| **AABB** | Couplets | Consecutive lines rhyme |
| **ABCB** | Simple ballad | Only 2nd and 4th lines rhyme |
| **Free** | No strict rhyme | Poetic, conversational |
| **Internal** | Rhymes within lines | "I'm pacing, chasing, facing the dawn" |

##### Mood Keywords

```
joyful, melancholic, defiant, tender, aggressive, whimsical,
haunting, anthemic, intimate, rebellious, nostalgic, empowering,
brooding, playful, ethereal, raw, triumphant, wistful
```

#### Examples

##### Pop Love Song

```bash
curl -X POST https://eachsense-agent.core.eachlabs.run/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "messages": [{"role": "user", "content": "Write lyrics for an upbeat pop love song about meeting someone at a concert and feeling an instant connection. Structure: Verse 1, Pre-Chorus, Chorus, Verse 2, Pre-Chorus, Chorus, Bridge, Chorus. ABAB rhyme scheme in verses, catchy repetitive chorus. Include references to neon lights, bass drops, and heartbeats."}],
    "stream": false
  }'
```

##### Rap Verse

```bash
curl -X POST https://eachsense-agent.core.eachlabs.run/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "messages": [{"role": "user", "content": "Write 3 rap verses and a hook about rising from nothing and building success through hard work. Internal rhyme schemes, clever wordplay, and multisyllabic rhymes. Confident but not arrogant tone. Reference late nights, hustle, doubters, and breakthrough moments. Hip-hop style, think Kendrick Lamar meets J. Cole."}],
    "stream": false
  }'
```

##### Country Storytelling

```bash
curl -X POST https://eachsense-agent.core.eachlabs.run/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "messages": [{"role": "user", "content": "Write country song lyrics telling the story of a grandfather teaching his grandson to fish at their favorite lake. Warm and nostalgic. 3 verses, chorus, and bridge. Each verse covers a different life lesson learned by the water. Simple ABCB rhyme scheme. Imagery of sunrise, red bobbers, old tackle boxes, and quiet mornings."}],
    "stream": false
  }'
```

##### Dark Indie Rock

```bash
curl -X POST https://eachsense-agent.core.eachlabs.run/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "messages": [{"role": "user", "content": "Write brooding indie rock lyrics about insomnia and overthinking at 3 AM. Moody and introspective. Verse-Chorus-Verse-Chorus-Bridge-Chorus structure. Use metaphors of static, empty rooms, and flickering screens. Free verse style with occasional rhymes. Short punchy lines in the chorus."}],
    "stream": false
  }'
```

##### Jingle / Commercial Lyrics

```bash
curl -X POST https://eachsense-agent.core.eachlabs.run/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "messages": [{"role": "user", "content": "Write a short, catchy jingle lyric for an organic juice brand called Fresh Squeeze. 4-6 lines total. Must be upbeat, memorable, and include the brand name twice. Rhyming couplets. Focus on freshness, energy, and natural ingredients. Think earworm melody."}],
    "stream": false
  }'
```

#### Lyrics-to-Song Workflow

Generate lyrics first, then produce the full song:

```bash
# Step 1: Generate lyrics
curl -X POST https://eachsense-agent.core.eachlabs.run/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "messages": [{"role": "user", "content": "Write pop song lyrics about chasing dreams in a big city. Verse-Chorus-Verse-Chorus-Bridge-Chorus. Uplifting and determined."}],
    "stream": false
  }'

# Step 2: Use the generated lyrics to create a full song
curl -X POST https://eachsense-agent.core.eachlabs.run/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "messages": [{"role": "user", "content": "Generate an upbeat pop song, female vocal, 122 BPM, with the following lyrics:\n\n[Verse 1]\n(paste generated lyrics here)\n\n[Chorus]\n(paste generated chorus here)"}],
    "stream": false
  }'
```

#### Common Pitfalls

- **No genre or style direction** produces generic lyrics. Specify the genre and reference artists for tone.
- **Forgetting structure markers** makes it unclear where verses and choruses begin and end.
- **Too abstract** can produce lyrics that sound poetic but are not singable. Ask for "singable lyrics" if needed.
- **No syllable awareness** may produce lines that do not fit a melody. Mention "keep lines 8-10 syllables" for consistency.
- **Missing emotional arc** makes songs feel flat. Specify how the emotion should build across sections.

#### Documentation

- [each::sense Overview](https://docs.eachlabs.ai/sense/overview)
- [each::labs API](https://docs.eachlabs.ai)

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

## Source and licence

Adapted from awesome-genmedia/skills, file lyrics-generation/SKILL.md, at commit e4e641e21e59. Licence: MIT. Copyright each::labs. See LICENSE.txt or the repo's licenses/ folder.

## Additional guidance

For related requests, see [references/songwriting-techniques.md](references/songwriting-techniques.md). Follow the output instructions above.
