---
name: regex-builder
description: Builds, explains and tests regular expressions for a given engine (PCRE, Python re, JavaScript, Go RE2), with matching and non-matching examples. Use when the user needs a regex written, explained or debugged.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, developer-experience
  tier: coding
  category: developer-experience
  origin: original
---

# Regex Builder

> Developer experience and docs skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user needs a regular expression written, explained or debugged.
- Not for: requests outside developer experience and docs. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Ask the engine and get examples that must and must not match.
2. Write the simplest regex that works, then explain it piece by piece.
3. Test against the examples and list edge cases.
4. Warn about catastrophic backtracking and engine differences.
5. Show usage code in the user's language.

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
Summary: A Python regex that matches Indian PIN codes (6 digits, not starting with 0).
Code: ^[1-9][0-9]{5}$
Matches: 302001, 110011. Rejects: 012345, 30200, 3020011.
Verification: python -c "import re; print(bool(re.fullmatch(r'[1-9][0-9]{5}', '302001')))"
Next options:
1. Allow a space after 3 digits
2. Use it in a form validator
3. Write unit tests
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
