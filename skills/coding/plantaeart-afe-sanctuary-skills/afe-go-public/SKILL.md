---
name: afe-go-public
description: Use when the user wants to make a private repository public, publish a package or image that has been private, or asks what changes when a repo goes public. A checklist of what to scan and fix while it is still private (history, secrets, private names, CI settings), what answers 404 until it is public and what must be flipped separately (release assets, raw URLs, updaters, installers, container packages), the order to do it in, and how to verify as an anonymous user. Never flips visibility without the owner's explicit yes.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-go-public
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Go Public

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-go-public) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when the user wants to make a private repository public, publish a package or image that has been private, or asks what changes when a repo goes public.
- Not for: requests outside discovered in plantaeart/afe-sanctuary-skills. Say so and suggest a better-suited skill.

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

### Going public

Making a repository public publishes everything that was ever committed to it, and starts several things that were quietly broken while it was private. Do the scans while it is still private, flip once, then publish and verify as a stranger would. Changing visibility, publishing a draft release or a package, and rewriting history are the owner's calls: show the step, ask, never run them on your own.

#### 1. Scan while private

- **The whole history, not the tree.** A secret deleted in a later commit is still readable. Run a history scanner (`gitleaks detect` or the project's own) and the project's private-strings scan (local paths, emails, internal host names, customer or private-project names). A secret found is **rotated first**; removing it from history comes second and is only worth doing if the owner agrees to rewrite shared history.
- **What else becomes visible**: issues and their attachments, the wiki, releases and their assets, CI run logs and artifacts of past runs (delete the sensitive ones), packages linked to the repo, `.github` templates, commit author emails.
- **Files a public repo needs**: a licence (without one nobody may legally reuse it), a README that says what it is, how to install and run it, a `SECURITY.md` that says how to report a vulnerability, `CONTRIBUTING.md` if you want contributions.
- **CI on a public repo is attack surface**: actions pinned by commit SHA, `permissions` as small as possible per job, no `pull_request_target` or `workflow_run` that runs code from a pull request with secrets, secrets never printed, no self-hosted runner for pull requests from forks, checkout without persisted credentials. A workflow audit tool (`zizmor`) checks most of it.
- **Protect the default branch**: require pull requests and the CI jobs, block force-push and deletion.

#### 2. What starts working only when it is public

Test each of these anonymously; they answer 404 or 401 today:

| What | Why |
| --- | --- |
| Raw file URLs (`raw.githubusercontent.com/...`), so any installer piped from `curl` into a shell | private repos do not serve them to anonymous users |
| Release assets (`releases/latest/download/...`), so auto-updaters and download links | anonymous access; and a **draft** release is never "latest": publish it |
| Container images and packages | a package has its own visibility, separate from the repo: set it public by hand |
| Pages and docs sites, badges, links in the README | they read the repo as a stranger |
| Packages that depend on it by git URL | they cannot clone a private repo |

Going public does not make a private **package** or **image** public, and going private again does not unpublish what was copied: treat the flip as one-way.

#### 3. Order

1. Scans clean, history decided, licence and README in, CI hardened, branch protection on (all private).
2. Tell the owner exactly what will be exposed (the history, releases, issues) and get a yes.
3. Flip the repository; then publish drafts and set packages public; then turn on secret scanning with push protection, Dependabot alerts and private vulnerability reporting.
4. **Verify as a stranger** (a logged-out browser, or a clean machine and no token): the README renders, the installer URL answers, the release asset downloads, the image pulls with no login, the updater finds the new version, the package installs.
5. Record what is still waiting (a package not yet published, an update path not yet built) in a to-do, not in your head.

#### Never

- Flip visibility, publish a release or package, or rewrite history without the owner's explicit yes for that step.
- Treat "deleted from the latest commit" as removed.
- Leave a found secret unrotated because it is "old".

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/core/afe-go-public/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
