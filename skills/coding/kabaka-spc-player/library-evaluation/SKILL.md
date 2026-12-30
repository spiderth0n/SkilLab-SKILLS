---
name: library-evaluation
description: Evaluate build-vs-buy decisions and compare libraries using structured criteria and evidence. Use when the user needs a evaluate build-vs-buy decisions and compare libraries using structured criteria and evidence.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/library-evaluation
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Library Evaluation

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/library-evaluation) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a evaluate build-vs-buy decisions and compare libraries using structured criteria and evidence.
- Not for: requests outside discovered in kabaka/spc-player. Say so and suggest a better-suited skill.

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

### Library Evaluation

Use this skill when deciding between building a component from scratch or adopting an existing library, and when comparing multiple library options.

#### When to Use

- Selecting a framework, library, or tool
- Deciding whether to build custom or use existing
- Evaluating a dependency for security, maintenance, or fitness
- Periodic review of existing dependencies

#### Build vs. Buy Decision

Ask these questions before writing custom code:

1. **Does a mature library exist?** Check npm, GitHub, and community recommendations.
2. **Does it fit our constraints?** Client-side only, reasonable bundle size, TypeScript support, permissive license.
3. **Is it maintained?** Recent commits, responsive to issues, multiple contributors.
4. **What's the cost of adoption?** Integration effort, learning curve, API surface we'd actually use.
5. **What's the cost of building?** Development time, testing, ongoing maintenance.
6. **What's the switching cost?** How tightly would we couple to this library?

Default to using a library when a good one exists. Build custom only when:

- No library fits the specific requirements (e.g., SNES DSP emulation).
- The library would be the majority of the bundle for a small feature.
- The library is unmaintained and the domain is simple enough to own.

#### Comparison Criteria

| Criterion          | How to Assess                                               |
| ------------------ | ----------------------------------------------------------- |
| Bundle size        | Check bundlephobia.com or `npm pack`                        |
| TypeScript support | Native types preferred over @types/                         |
| Maintenance        | Commit frequency, issue response time, release cadence      |
| Community          | GitHub stars, npm downloads, Stack Overflow activity        |
| License            | Must be MIT, Apache-2.0, BSD, or similar permissive license |
| API quality        | Is the API ergonomic? Does it encourage correct usage?      |
| Tree-shakability   | Does it support ESM and dead-code elimination?              |
| Dependencies       | Fewer transitive deps = less supply chain risk              |
| Browser support    | Must work on all target platforms                           |

#### Output

Present findings as a comparison table with a recommendation and rationale. Note risks and migration path if the library becomes unmaintained.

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

Adapted from kabaka/spc-player, file .github/skills/library-evaluation/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
