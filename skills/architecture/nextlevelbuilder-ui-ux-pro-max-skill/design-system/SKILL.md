---
name: design-system
description: Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), CSS variables, spacing/typography scales, component specs, strategic slide creation. Use for design tokens, systematic design, brand-compliant presentations.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, nextlevelbuilder-ui-ux-pro-max-skill, nextlevelbuilder-ui-ux-pro-max-skill
  tier: architecture
  category: nextlevelbuilder-ui-ux-pro-max-skill
  origin: imported
  source_url: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/4c3e245ba35b05be63768977a7e185acb95d77d4/.claude/skills/design-system
  source_license: MIT
  source_author: 2024 Next Level Builder
---

# Design System

> Imported from nextlevelbuilder/ui-ux-pro-max-skill skill, imported from [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/4c3e245ba35b05be63768977a7e185acb95d77d4/.claude/skills/design-system) (MIT, by 2024 Next Level Builder) and normalised for SkilLab.

## When to use

- Use for design tokens, systematic design, brand-compliant presentations.
- Not for: requests outside imported from nextlevelbuilder/ui-ux-pro-max-skill. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Design System

Token architecture, component specifications, systematic design, slide generation.

#### When to Use

- Design token creation
- Component state definitions
- CSS variable systems
- Spacing/typography scales
- Design-to-code handoff
- Tailwind theme configuration
- **Slide/presentation generation**

#### Token Architecture

Load: `the upstream file token-architecture.md`

##### Three-Layer Structure

```
Primitive (raw values)
       ↓
Semantic (purpose aliases)
       ↓
Component (component-specific)
```

**Example:**
```css
/* Primitive */
--color-blue-600: #2563EB;

/* Semantic */
--color-primary: var(--color-blue-600);

/* Component */
--button-bg: var(--color-primary);
```

#### Script Paths

Script paths in this skill and its `references/` are relative to the directory that contains this SKILL.md, not to the project: `scripts/<file>` is this skill's own `scripts/` folder, and `../<skill>/scripts/<file>` is a sibling sub-skill installed alongside it. Build the full path from that directory (Claude Code reports it as the skill's base directory when the skill loads) and keep the working directory at the project root — the scripts read and write project files such as `the upstream file brand-guidelines.md`, `the upstream file design-tokens.json` or `src/` relative to it.

#### Quick Start

**Generate tokens:**
```bash
node the upstream file generate-tokens.cjs --config tokens.json -o tokens.css
```

**Validate usage:**
```bash
node the upstream file validate-tokens.cjs --dir src/
```

#### References

| Topic | File |
|-------|------|
| Token Architecture | `the upstream file token-architecture.md` |
| Primitive Tokens | `the upstream file primitive-tokens.md` |
| Semantic Tokens | `the upstream file semantic-tokens.md` |
| Component Tokens | `the upstream file component-tokens.md` |
| Component Specs | `the upstream file component-specs.md` |
| States & Variants | `the upstream file states-and-variants.md` |
| Tailwind Integration | `the upstream file tailwind-integration.md` |

#### Component Spec Pattern

| Property | Default | Hover | Active | Disabled |
|----------|---------|-------|--------|----------|
| Background | primary | primary-dark | primary-darker | muted |
| Text | white | white | white | muted-fg |
| Border | none | none | none | muted-border |
| Shadow | sm | md | none | none |

#### Scripts

| Script | Purpose |
|--------|---------|
| `generate-tokens.cjs` | Generate CSS from JSON token config |
| `validate-tokens.cjs` | Check for hardcoded values in code |
| `search-slides.py` | BM25 search + contextual recommendations |
| `slide-token-validator.py` | Validate slide HTML for token compliance |
| `fetch-background.py` | Fetch images from Pexels/Unsplash |

#### Templates

| Template | Purpose |
|----------|---------|
| `design-tokens-starter.json` | Starter JSON with three-layer structure |

#### Integration

**With brand:** Extract primitives from brand colors/typography
**With ui-styling:** Component tokens → Tailwind config

**Skill Dependencies:** brand, ui-styling
**Primary Agents:** ui-ux-designer, frontend-developer

#### Slide System

Brand-compliant presentations using design tokens + Chart.js + contextual decision system.

##### Source of Truth

| File | Purpose |
|------|---------|
| `the upstream file brand-guidelines.md` | Brand identity, voice, colors |
| `the upstream file design-tokens.json` | Token definitions (primitive→semantic→component) |
| `the upstream file design-tokens.css` | CSS variables (import in slides) |
| `the upstream file slide-animations.css` | CSS animation library |

##### Slide Search (BM25)

```bash
# Basic search (auto-detect domain)
python the upstream file search-slides.py "investor pitch"

# Domain-specific search
python the upstream file search-slides.py "problem agitation" -d copy
python the upstream file search-slides.py "revenue growth" -d chart

# Contextual search (Premium System)
python the upstream file search-slides.py "problem slide" --context --position 2 --total 9
python the upstream file search-slides.py "cta" --context --position 9 --prev-emotion frustration
```

##### Decision System CSVs

| File | Purpose |
|------|---------|
| `the upstream file slide-strategies.csv` | 15 deck structures + emotion arcs + sparkline beats |
| `the upstream file slide-layouts.csv` | 25 layouts + component variants + animations |
| `the upstream file slide-layout-logic.csv` | Goal → Layout + break_pattern flag |
| `the upstream file slide-typography.csv` | Content type → Typography scale |
| `the upstream file slide-color-logic.csv` | Emotion → Color treatment |
| `the upstream file slide-backgrounds.csv` | Slide type → Image category (Pexels/Unsplash) |
| `the upstream file slide-copy.csv` | 25 copywriting formulas (PAS, AIDA, FAB) |
| `the upstream file slide-charts.csv` | 25 chart types with Chart.js config |

##### Contextual Decision Flow

```
1. Parse goal/context
        ↓
2. Search slide-strategies.csv → Get strategy + emotion beats
        ↓
3. For each slide:
   a. Query slide-layout-logic.csv → layout + break_pattern
   b. Query slide-typography.csv → type scale
   c. Query slide-color-logic.csv → color treatment
   d. Query slide-backgrounds.csv → image if needed
   e. Apply animation class from slide-animations.css
        ↓
4. Generate HTML with design tokens
        ↓
5. Validate with slide-token-validator.py
```

##### Pattern Breaking (Duarte Sparkline)

Premium decks alternate between emotions for engagement:
```
"What Is" (frustration) ↔ "What Could Be" (hope)
```

System calculates pattern breaks at 1/3 and 2/3 positions.

##### Slide Requirements

**ALL slides MUST:**
1. Import `the upstream file design-tokens.css` - single source of truth
2. Use CSS variables: `var(--color-primary)`, `var(--slide-bg)`, etc.
3. Use Chart.js for charts (NOT CSS-only bars)
4. Include navigation (keyboard arrows, click, progress bar)
5. Center align content
6. Focus on persuasion/conversion

##### Chart.js Integration

```html
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>

<canvas id="revenueChart"></canvas>
<script>
new Chart(document.getElementById('revenueChart'), {
    type: 'line',
    data: {
        labels: ['Sep', 'Oct', 'Nov', 'Dec'],
        datasets: [{
            data: [5, 12, 28, 45],
            borderColor: '#FF6B6B',  // Use brand coral
            backgroundColor: 'rgba(255, 107, 107, 0.1)',
            fill: true,
            tension: 0.4
        }]
    }
});
</script>
```

##### Token Compliance

```css
/* CORRECT - uses token */
background: var(--slide-bg);
color: var(--color-primary);
font-family: var(--typography-font-heading);

/* WRONG - hardcoded */
background: #0D0D0D;
color: #FF6B6B;
font-family: 'Space Grotesk';
```

##### Reference Implementation

Working example with all features:
```
the upstream file claudekit-pitch-251223.html
```

##### Command

```bash
/slides:create "10-slide investor pitch for ClaudeKit Marketing"
```

#### Best Practices

1. Never use raw hex in components - always reference tokens
2. Semantic layer enables theme switching (light/dark)
3. Component tokens enable per-component customization
4. Use HSL format for opacity control
5. Document every token's purpose
6. **Slides must import design-tokens.css and use var() exclusively**

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from nextlevelbuilder/ui-ux-pro-max-skill, file .claude/skills/design-system/SKILL.md, at commit 4c3e245ba35b. Licence: MIT. Copyright 2024 Next Level Builder. See LICENSE.txt or the repo's licenses/ folder.
