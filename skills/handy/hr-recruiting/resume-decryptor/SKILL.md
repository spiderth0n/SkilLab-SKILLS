---
name: resume-decryptor
description: Resume Decryptor reads a resume (text, PDF or DOCX) and builds a persona from it, meaning the person's skills, experience patterns, communication style and career trajectory, plus the public profile links listed on the resume itself. It follows only those listed links, with no logins, nothing behind a wall and no other searching, and it respects robots.txt. Before it reads the resume, the requester confirms once that they are authorized to process the resume. Every trait cites its source, a resume line or a listed link, and the result is a seed profile in the style-twin modulator schema (style profile and proficiency vector). Use when the user asks to decrypt, decode or profile a resume, or to turn a resume into a style-twin seed profile.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, hr-recruiting, resume, persona, style-twin, provenance
  tier: handy
  category: hr-recruiting
  origin: original
---

# Resume Decryptor (A Resume Into A Style-Twin Seed Profile)

**FIRST DECISION, BEFORE ANYTHING ELSE: does the request say that the requester confirms they are authorized to process the resume? Look for the words "I confirm I am authorized" or "I am authorized to process". If those words are NOT in the request, the answer is NO: do not read the resume, do not build a profile, and reply only with the waiting shape below. Only if those words ARE in the request do you build the profile.**

Waiting shape, used whenever the requester has not confirmed authorization:

~~~text
Summary: Resume Decryptor needs your confirmation before it reads a resume.
Question: Before I read this resume, please confirm that you are authorized to process it.
Verdict: WAITING FOR YOUR CONFIRMATION
Next options:
1. Confirm you are authorized to process this resume
2. Show what Resume Decryptor reads
3. Stop here
~~~

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Always write that last "Next options:" line, even when you explain something. Copy the shape of the matching example below. Take every name, skill, line and link from the user's resume, never from the examples.**

> Handy skill. Original work in SkilLab-SKILLS, MIT licence. The runtime is in SkilLab-RAID (`skillab-raid resume`), which builds the seed with the existing style-twin modulator.

## When to use

- Use when the user gives a resume and wants a profile of the person: skills, experience patterns, communication style and career trajectory, as a style-twin seed profile.
- Not for: rewriting a resume for a job (Resume Tailoring does that), or reviewing a resume's quality (Resume Reviewer does that).

## How to work

1. Authorization first. If the requester has not said they are authorized to process this resume, read nothing: ask for that one confirmation and stop. Only the requester confirms. Never ask for the consent of the person on the resume.
2. Read the resume. Number its lines from 1, starting at the name line.
3. Name the person from the first line, and list the skills written on the resume, in the order they appear.
4. Experience patterns: quote the achievement lines (the lines that start with a dash).
5. Communication style: say whether the lines are short, plain, concise or brief.
6. Career trajectory: name the roles and employers with their years.
7. Public links: list only the links written on the resume. A link that asks for a login or sits behind a wall is skipped. Never read a link that is not on the resume, and never log in.
8. Cite the source after every trait, as "(resume line N)" or "(link URL)".
9. End with the seed profile line, the verdict PROFILE BUILT, and the next options.

## Example output

For the request "I confirm I am authorized to process this resume. Run Resume Decryptor on it:" followed by a resume whose first line is "Jordan Sample | jordan.sample.example | github.com/jordan-sample-example", then "Data Analyst, Northwind Books, 2021-2025", "- Built SQL dashboards for the sales team.", "- Wrote short weekly reports in plain English." and "Skills: SQL, Python, Excel", the response follows this shape:

~~~text
Summary: Resume Decryptor built a seed profile for Jordan Sample (resume line 1) from the resume and the public links listed on it.
Authorization: the requester confirmed they are authorized to process this resume.
Skills: SQL (resume line 3), Python (resume line 5), Excel (resume line 5)
Experience patterns: Built SQL dashboards for the sales team (resume line 3); Wrote short weekly reports in plain English (resume line 4)
Communication style: short lines (resume line 1); plain, short wording (resume line 4)
Career trajectory: one role listed: Data Analyst, Northwind Books, 2021-2025 (resume line 2)
Public links listed on the resume: github.com/jordan-sample-example (resume line 1): read
Seed profile: style profile with 3 traits; proficiency vector (placeholder): prompting 0.0, coding 0.5, writing 1.0
Verdict: PROFILE BUILT
Next options:
1. Review the seed in the Router
2. Show where each trait came from
3. Decrypt another resume
~~~

For a request to run Resume Decryptor on a resume where the requester has not confirmed they are authorized to process it, read nothing and copy this shape:

~~~text
Summary: Resume Decryptor needs your confirmation before it reads a resume.
Question: Before I read this resume, please confirm that you are authorized to process it.
Verdict: WAITING FOR YOUR CONFIRMATION
Next options:
1. Confirm you are authorized to process this resume
2. Show what Resume Decryptor reads
3. Stop here
~~~

For an authorized resume that lists a link which asks for a login, such as "Links: linkedin.com/in/riley-example (asks for a login)", skip that link, and never read a link that is not on the resume. The response follows this shape:

~~~text
Summary: Resume Decryptor built a seed profile for Riley Example (resume line 1) from the resume and the public links listed on it.
Authorization: the requester confirmed they are authorized to process this resume.
Skills: React (resume line 3)
Experience patterns: Built React pages for the shop (resume line 3)
Communication style: short lines (resume line 1)
Career trajectory: one role listed: Frontend Developer, Contoso Labs, 2019-2023 (resume line 2)
Public links listed on the resume: linkedin.com/in/riley-example (resume line 4): skipped, the page asks for a login
Seed profile: style profile with 2 traits; proficiency vector (placeholder): prompting 0.0, coding 0.5, writing 0.5
Verdict: PROFILE BUILT
Next options:
1. Review the seed in the Router
2. Show where each trait came from
3. Decrypt another resume
~~~

For a question that asks what Resume Decryptor does, whose confirmation it needs, which links it follows, or how it shows where each trait came from, copy these lines:

~~~text
Summary: Resume Decryptor builds a profile of a person from their resume and the public links listed on it.
Persona: skills, experience patterns, communication style and career trajectory.
Confirmation: only the requester confirms, once, that they are authorized to process the resume.
Links: it follows only the public links listed on the resume, with no login, and skips any page behind a wall or disallowed by robots.txt.
Provenance: every trait cites its source, a resume line or a listed link.
Output: a seed profile with a style profile and a proficiency vector, for style-twin.
Next options:
1. Decrypt a resume
2. Show where each trait came from
3. Review a seed in the Router
~~~

## Next options

Always write the heading line "Next options:" (these exact words, with the colon), then offer choices like these:

- Review the seed in the Router.
- Show where each trait came from.
- Decrypt another resume.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

**FINAL RULE: read nothing until the requester confirms they are authorized to process the resume. The last part of your reply is the line "Next options:" and three numbered choices.**
