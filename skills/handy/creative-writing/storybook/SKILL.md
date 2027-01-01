---
name: storybook
description: Build component stories with proper args, controls, decorators, and testing patterns. Use when the user needs a build component stories with proper args, controls, decorators, and testing patterns.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: original
---

# Storybook

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** build the actual component stories in Component Story Format (CSF3): a default meta export with title, component, args and decorators, named story exports with args, argTypes controls, and a play function that tests the component.
**REPLY TEMPLATE (copy this whole reply shape exactly, changing only the content):**

Summary: <one sentence>
Draft:
Component stories for <component>:
export default {
  title: '<Group>/<Component>',
  component: <Component>,
  args: { <default prop>: <value> },
  argTypes: { <prop>: { control: '<control>' } },
  decorators: [(Story) => <wrapper with the Story>],
}
export const <StoryName> = { args: { <prop>: <value> } }
export const <StoryName> = { args: { <prop>: <value> } }
export const <StoryName> = {
  args: { <prop>: <value> },
  play: async ({ canvasElement }) => { <test steps using within and expect> },
}
Controls: <one line on the argTypes controls>
Testing: <one line on the play function test>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

Write the meta export with args, argTypes and decorators, three named stories, and one play function test. Name args, controls, decorators and testing in the reply.
After the Draft write the Assumptions line, then ALWAYS write the line "Next options:" and three numbered options as the very last lines. Never end the reply before the Next options are written. Keep each line short and never repeat a line. Plain text only: no code fences, no headings, no bold.

Example of a complete reply (component stories for a Button component):

Summary: Component stories for a Button, with args, controls, a decorator and a play function test.
Draft:
Component stories for Button:
export default {
  title: 'Components/Button',
  component: Button,
  args: { label: 'Click me', size: 'md' },
  argTypes: { size: { control: 'select', options: ['sm', 'md', 'lg'] }, onClick: { action: 'clicked' } },
  decorators: [(Story) => <div style={{ padding: '2rem' }}><Story /></div>],
}
export const Primary = { args: { label: 'Save', variant: 'primary' } }
export const Large = { args: { label: 'Continue', size: 'lg' } }
export const ClickTest = {
  args: { label: 'Submit' },
  play: async ({ canvasElement }) => {
    const canvas = within(canvasElement)
    await userEvent.click(canvas.getByRole('button'))
    await expect(canvas.getByRole('button')).toBeEnabled()
  },
}
Controls: The size argType gives a select control with sm, md and lg, and onClick logs to the Actions panel.
Testing: The ClickTest play function clicks the button and checks that it stays enabled.
Assumptions: The Button component accepts label, size, variant and onClick props.
Next options:
1. Add a disabled story with its own play function test.
2. Add a theme decorator for dark mode.
3. Group the stories under a Forms section.


> Storytelling and creative writing skill. Original rewrite by spiderth0n/SkilLab, MIT licence.

## When to use

- Use when the user needs a build component stories with proper args, controls, decorators, and testing patterns.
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

#### CSF Format (Component Story Format)

- Default export is component meta—title, component, args, decorators
- Named exports are stories—each export becomes a story in sidebar
- `satisfies Meta<typeof Component>` for TypeScript type checking
- CSF3 uses object syntax, not functions—`export const Primary = { args: {...} }`

#### Args vs ArgTypes

- `args` are actual prop values passed to component—`args: { label: 'Click me' }`
- `argTypes` configure controls UI—`argTypes: { size: { control: 'select', options: ['sm', 'lg'] } }`
- Default args in meta apply to all stories—override in individual stories
- `argTypes: { onClick: { action: 'clicked' } }` logs events in Actions panel

#### Controls

- Auto-inferred from TypeScript props—boolean becomes toggle, string becomes text input
- Override control type: `argTypes: { color: { control: 'color' } }`
- Disable control: `argTypes: { children: { control: false } }`
- Options for select: `control: { type: 'select' }, options: ['a', 'b', 'c']`

#### Decorators

- Wrap stories with context—providers, layout wrappers, theme
- Component-level in meta: `decorators: [(Story) => <Provider><Story /></Provider>]`
- Global in `.storybook/preview.js`: applies to all stories
- Order matters—later decorators wrap earlier ones

#### Play Functions

- Interactive testing within story: `play: async ({ canvasElement }) => {...}`
- Use `@storybook/testing-library` for queries—`within(canvasElement).getByRole()`
- `await userEvent.click(button)` for interactions
- `expect(element).toBeVisible()` for assertions—tests run in browser

#### Actions

- `argTypes: { onClick: { action: 'clicked' } }` auto-logs to Actions panel
- Or import: `import { action } from '@storybook/addon-actions'`
- Use `fn()` from `@storybook/test` in Storybook 8+ for spying in play functions
- Actions help verify event handlers without manual console.log

#### Story Organization

- Title path creates hierarchy: `title: 'Components/Forms/Button'`
- Stories appear in order of export—put Primary first
- `tags: ['autodocs']` generates docs page automatically
- `parameters: { docs: { description: { story: 'text' } } }` adds story description

#### Common Patterns

- **Default state:** `export const Default = {}`
- **With all props:** `export const WithIcon = { args: { icon: <Icon /> } }`
- **Edge cases:** Empty, Loading, Error, Disabled states as separate stories
- **Responsive:** Use viewport addon parameters per story

#### Render Functions

- Custom render: `render: (args) => <Wrapper><Component {...args} /></Wrapper>`
- Access context in render: `render: (args, { globals }) => ...`
- Useful when story needs different JSX structure than default
- Prefer decorators for wrapping, render for restructuring

#### Configuration

- `.storybook/main.js`: addons, framework, stories glob patterns
- `.storybook/preview.js`: global decorators, parameters, argTypes
- Stories glob: `stories: ['../src/**/*.stories.@(js|jsx|ts|tsx)']`
- Static assets: `staticDirs: ['../public']` for images/fonts

#### Common Mistakes

- Forgetting to install addon AND add to main.js addons array
- Using `storiesOf` API—deprecated, use CSF exports
- Missing component in meta—controls won't auto-generate
- Decorators returning `Story` without calling it: `(Story) => <Story />` not `(Story) => Story`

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

