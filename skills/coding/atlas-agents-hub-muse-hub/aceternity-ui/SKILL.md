---
name: aceternity-ui
description: Aceternity UI is a collection of animated React components (3D cards, spotlight, background beams, moving borders, wavy backgrounds) built with Tailwind CSS and the motion library, installed into your project as source through the shadcn CLI. Use when someone asks for 'animated hero section', '3D tilt card', 'spotlight effect', 'moving border button', 'Aceternity component', or 'glowing background' in a React or Next.js app.
license: Apache-2.0
metadata:
  version: 1.0.0
  tags: coding, atlas-agents-hub-muse-hub, atlas-agents-hub-muse-hub
  tier: coding
  category: atlas-agents-hub-muse-hub
  origin: imported
  source_url: https://github.com/Atlas-Agents-Hub/muse-hub/tree/42df6aa0b2b4740580a13e5a92c4391a3961b5ca/collections/library/skills/aceternity-ui
  source_license: Apache-2.0
  source_author: Muse AI Agent Presets contributors
---

# Aceternity UI

> Discovered in Atlas-Agents-Hub/muse-hub skill, imported from [Atlas-Agents-Hub/muse-hub](https://github.com/Atlas-Agents-Hub/muse-hub/tree/42df6aa0b2b4740580a13e5a92c4391a3961b5ca/collections/library/skills/aceternity-ui) (Apache-2.0, by Muse AI Agent Presets contributors) and normalised for SkilLab.

## When to use

- Use when someone asks for "animated hero section", "3D tilt card", "spotlight effect", "moving border button", "Aceternity component", or "glowing background" in a React or Next.
- Not for: requests outside discovered in atlas-agents-hub/muse-hub. Say so and suggest a better-suited skill.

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

### Aceternity UI

Use the task's actual files, connected services, and project settings. Run included helpers from this skill folder. Set `SKILL_DIR` to its full path when a command uses that variable.

#### Overview

Aceternity UI is a copy-paste component library: there is no `aceternity` runtime package. Each component is a source file served from a shadcn-compatible registry at `ui.aceternity.com/registry/<name>.json`; the shadcn CLI writes it into `components/ui/` and installs its dependencies, so you own and edit the code. Free components are installed this way; the site also sells a paid "Pro" set of templates and blocks, which is outside this skill.

Components are built with Tailwind CSS and, for most animation, the `motion` package (the successor of `framer-motion`; imports come from `motion/react`). Registry entries use the `@/lib/utils` `cn` helper, so a shadcn-initialised project is the easiest base.

#### Instructions

##### 1. Prepare the project

```bash
npx shadcn@latest init          # creates components.json and lib/utils.ts (cn helper)
```

Register the namespace in `components.json` (needs shadcn CLI 3.x):

```json
{
  "registries": {
    "@aceternity": "https://ui.aceternity.com/registry/{name}.json"
  }
}
```

##### 2. Add components

```bash
npx shadcn@latest add @aceternity/3d-card
npx shadcn@latest add @aceternity/background-beams @aceternity/spotlight
npx shadcn@latest add https://ui.aceternity.com/registry/moving-border.json   # no namespace needed

npx shadcn@latest search @aceternity -q "card"   # find components
npx shadcn@latest list @aceternity               # list everything
```

In a monorepo add `-c ./apps/web`. `npx shadcn@latest mcp init` lets an AI agent search and install from the registry itself. Always read the installed file: registry code is updated over time, and the file you get is the source of truth for props.

##### 3. Component notes (what the registry files export)

| Component | Exports / key props | Extra dependency |
|-----------|--------------------|------------------|
| `3d-card` | `CardContainer`, `CardBody`, `CardItem` (`translateZ`, `rotateX`, `as`) | none |
| `background-beams` | `BackgroundBeams` (absolute, fills parent) | `motion` |
| `spotlight` | `Spotlight` (SVG, props `className`, `fill`) | needs `animate-spotlight` in Tailwind |
| `moving-border` | `Button` (`borderRadius`, `duration`, `as`), `MovingBorder` | `motion` |
| `wavy-background` | `WavyBackground` (`colors`, `backgroundFill`, `blur`, `speed: "slow" \| "fast"`, `waveOpacity`) | `simplex-noise` |
| `glowing-stars`, `lamp` | decorative sections | `motion` |

The `spotlight` component animates through a Tailwind animation you must define. Tailwind v3 (`tailwind.config.ts`):

```ts
extend: {
  animation: { spotlight: "spotlight 2s ease .75s 1 forwards" },
  keyframes: {
    spotlight: {
      "0%": { opacity: "0", transform: "translate(-72%, -62%) scale(0.5)" },
      "100%": { opacity: "1", transform: "translate(-50%, -40%) scale(1)" },
    },
  },
}
```

On Tailwind v4 put the same values in the CSS `@theme` block (`--animate-spotlight` plus an `@keyframes spotlight` rule).

#### Examples

##### Example 1: Hero with beams and a spotlight

**User prompt:** "Give the landing page a dark hero with animated beams and a spotlight."

```bash
npx shadcn@latest add @aceternity/background-beams @aceternity/spotlight
```

```tsx
// app/page.tsx
import { BackgroundBeams } from "@/components/ui/background-beams";
import { Spotlight } from "@/components/ui/spotlight";

export default function Home() {
  return (
    <section className="relative flex h-screen flex-col items-center justify-center overflow-hidden bg-neutral-950">
      <Spotlight className="-top-40 left-0 md:left-60 md:-top-20" fill="white" />
      <BackgroundBeams />
      <h1 className="relative z-10 text-6xl font-bold text-white">Ship invoices in seconds</h1>
    </section>
  );
}
```

Result: beams animate behind the heading and the spotlight fades in once on load. Keep the text at `z-10` so it stays above the absolute-positioned effects.

##### Example 2: Pricing card that tilts on hover

**User prompt:** "Make the Pro plan card tilt in 3D when the mouse moves over it."

```bash
npx shadcn@latest add @aceternity/3d-card
```

```tsx
import { CardContainer, CardBody, CardItem } from "@/components/ui/3d-card";

export function ProPlan() {
  return (
    <CardContainer className="inter-var">
      <CardBody className="h-auto w-80 rounded-xl border border-white/10 bg-neutral-900 p-8">
        <CardItem translateZ="50" className="text-2xl font-bold text-white">Pro plan</CardItem>
        <CardItem translateZ="80" className="mt-4 text-4xl font-bold text-white">$29/mo</CardItem>
        <CardItem translateZ="40" as="button" className="mt-6 rounded-lg bg-white px-6 py-3 font-semibold text-black">
          Get started
        </CardItem>
      </CardBody>
    </CardContainer>
  );
}
```

Result: the card rotates toward the cursor and each `CardItem` floats at its own depth.

#### Guidelines

- Install through the CLI instead of retyping component code; hand-copied snippets drift from the registry.
- Components use `"use client"`; import them from client or server components in the Next.js App Router, but never call them from server-only code.
- They are dark-theme designs; check contrast in light mode.
- Canvas and SVG effects (`wavy-background`, beams) cost CPU/GPU. Load them with `next/dynamic` and `ssr: false` below the fold, and respect `prefers-reduced-motion`.
- `wavy-background` sizes its canvas to the window, so it suits full-width sections only.
- Do not stack many effects on one screen; one hero effect plus plain content reads better and scores better on Core Web Vitals.
- Older tutorials import from `framer-motion`; both packages work, but registry files now import from `motion/react`. Do not mix them without need.
- Check the license on the site before reusing Pro blocks commercially.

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

Adapted from Atlas-Agents-Hub/muse-hub, file collections/library/skills/aceternity-ui/SKILL.md, at commit 42df6aa0b2b4. Licence: Apache-2.0. Copyright Muse AI Agent Presets contributors. See LICENSE.txt or the repo's licenses/ folder.
