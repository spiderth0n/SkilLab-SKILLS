---
name: security-code-review
description: OWASP-focused code review for client-side vulnerabilities, input validation, and dependency safety. Use when the user needs a oWASP-focused code review for client-side vulnerabilities, input validation, and dependency safety.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/security-code-review
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Security Code Review

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/security-code-review) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a oWASP-focused code review for client-side vulnerabilities, input validation, and dependency safety.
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

### Security Code Review

Use this skill when reviewing code for security vulnerabilities. Focus on the OWASP Top 10 as applicable to a client-side-only web application.

#### Priority Areas

##### 1. Injection (XSS)

- Never use `innerHTML`, `outerHTML`, or `document.write()` with user-supplied data.
- SPC metadata (ID666 tags) must be rendered with `textContent` or framework-safe rendering (React auto-escapes JSX).
- URL parameters must be validated and sanitized before use.
- No `eval()`, `Function()`, or `setTimeout(string)`.

##### 2. Broken Access Control

Minimal concern for single-user client-side app. However:

- Deep links should not expose internal state that could confuse the app.
- Service worker should only serve cached content from the same origin.

##### 3. Security Misconfiguration

- Content Security Policy must be strict: `default-src 'self'`, no `unsafe-inline` or `unsafe-eval`.
- COOP/COEP headers if SharedArrayBuffer is used.
- No sensitive data in error messages or console output.

##### 4. Vulnerable Components

- Check `npm audit` output. Block on critical/high severity.
- Prefer libraries with active maintenance and security response.
- Pin dependency versions. Use lockfile.

##### 5. Software Integrity

- Subresource Integrity (SRI) for any CDN-loaded resources.
- Service worker update integrity (verify hash before activation).
- Build reproducibility: same source should produce same output.

#### Binary Parsing Review Checklist

- [ ] All buffer reads are bounds-checked.
- [ ] No reads past buffer length.
- [ ] Integer arithmetic checks for overflow.
- [ ] String decoding handles invalid UTF-8/Shift-JIS gracefully.
- [ ] Loop iteration is bounded (max iterations to prevent infinity).
- [ ] Memory allocation is capped.

#### WASM Security

- WASM memory is isolated (sandboxed linear memory).
- Validate all data crossing the JS-WASM boundary.
- Cap WASM memory growth to prevent exhaustion.
- No raw pointer exposure to JS.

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

Adapted from kabaka/spc-player, file .github/skills/security-code-review/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
