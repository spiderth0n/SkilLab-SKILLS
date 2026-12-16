"""Original (non-flagship) skills that fill domain gaps. Lean but complete."""

from __future__ import annotations


def S(id, tc, title, description, use, steps, example, label, **kw):
    tier, cat = tc.split("/")
    d = {"id": id, "tier": tier, "category": cat, "title": title, "description": description, "use": use,
         "steps": steps, "example": example.strip("\n"),
         "example_contains": ["Summary:", label + ":", "Next options:"], "origin": "original", "license": "MIT"}
    d.update(kw)
    return d


LEAN = [
    S("drawing-prompts", "handy/design", "Drawing Prompts",
      "Turns an idea into a precise prompt for an image model, an SVG drawing or a Mermaid sketch, with subject, composition, style, palette and negative prompts. Use when the user wants something drawn, illustrated or diagrammed and needs the prompt or vector code.",
      "the user wants an illustration, icon or diagram drawn and needs an image prompt, SVG or Mermaid code",
      ["Ask what the drawing is for (slide, logo, poster, diagram) and the target tool if it matters.",
       "Pin down subject, composition, camera or viewpoint, style, palette, lighting and aspect ratio.",
       "Write the prompt in the target tool's idiom; for SVG write valid, minimal markup with a viewBox; for diagrams write Mermaid.",
       "Add a negative prompt or exclusions, and one or two variations.",
       "End with next options such as a different style or a vector version."],
      """Summary: A flat, two-colour icon of a paper plane for the app's send button.
Design: Prompt: "minimal flat vector icon, paper plane taking off, centred, 2 colours (#1E88E5, white), thick rounded strokes, no text, no gradients, square 1:1"
Negative: photorealism, shadows, text, busy background
SVG: <svg viewBox="0 0 24 24"><path d="M2 21l21-9L2 3v7l15 2-15 2z" fill="#1E88E5"/></svg>
Assumptions: the icon sits on a white button at 24px.
Next options:
1. Try a line-art variant
2. Export a 3-icon matching set
3. Turn it into a Mermaid flow for the send process""", "Design"),
    S("support-reply-drafter", "handy/customer-support", "Support Reply Drafter",
      "Drafts empathetic, accurate customer support replies from a ticket, policy notes and order details, with a clear next step and no promises the policy does not allow. Use when the user pastes a customer message and wants a reply ready to send.",
      "the user pastes a customer support ticket and wants a reply drafted",
      ["Identify the customer's actual problem, emotion and what they asked for.",
       "Check the facts given (order, plan, policy); never invent refunds, dates or features.",
       "Draft: acknowledge, answer or fix, give one clear next step, sign off in the brand voice.",
       "Flag anything that needs a human decision (exceptions, legal threats, safety).",
       "Offer a shorter variant or a macro version."],
      """Summary: A calm reply apologising for the late parcel and offering the tracking link plus a shipping refund the policy allows.
Reply: Hi Priya, I'm sorry your order #4821 is late. It's with the courier and due Thursday: [tracking link]. I've refunded the Rs 99 shipping fee, which you'll see in 3-5 working days. If it hasn't arrived by Friday, reply here and I'll send a replacement.
Assumptions: the shipping-fee refund is within agent authority.
Next options:
1. Make it shorter for chat
2. Turn it into a reusable macro
3. Draft an internal note for the courier escalation""", "Reply"),
    S("knowledge-base-article", "handy/customer-support", "Knowledge Base Article",
      "Writes a help-centre article from a support thread, product notes or a resolved ticket: title phrased as the customer's question, steps, screenshot placeholders and troubleshooting. Use when the user wants a support or FAQ article written.",
      "the user wants a help-centre or FAQ article written from tickets or product notes",
      ["Phrase the title as the question customers actually ask.",
       "Write a one-line answer first, then numbered steps with exact UI labels.",
       "Add a troubleshooting section for the top two failure cases and a 'still stuck' path.",
       "Mark where screenshots go and list related articles.",
       "Suggest tags and next options."],
      """Summary: An article answering "How do I reset my password?" in five steps with two troubleshooting tips.
Reply: # How do I reset my password?
Short answer: use "Forgot password" on the sign-in page.
1. Open the sign-in page. 2. Click Forgot password. 3. Enter your email. 4. Open the link within 30 minutes. 5. Choose a new password.
Troubleshooting: no email after 5 minutes, check spam; link expired, start again.
Next options:
1. Add screenshot placeholders
2. Translate it
3. Write the companion article on 2-step verification""", "Reply"),
    S("complaint-deescalation", "handy/customer-support", "Complaint De-escalation",
      "Plans and scripts the response to an angry or escalated customer complaint: acknowledge, own, resolve, follow up, with escalation triggers. Use when the user faces an upset customer, a public complaint or an escalation and wants wording and a plan.",
      "the user faces an angry customer complaint or escalation and needs wording",
      ["Separate the feelings from the facts and the ask.",
       "Write an opening that acknowledges without blame or defensiveness.",
       "Offer a concrete resolution within policy and a time-bound follow-up.",
       "List escalation triggers (legal threats, safety, media) and who to involve.",
       "Offer a public-reply version if the complaint is on social media."],
      """Summary: Acknowledge the double charge, refund it today, and follow up in 24 hours.
Reply: "You're right to be frustrated; being charged twice isn't acceptable. I've refunded the duplicate Rs 2,400 just now and I'll confirm tomorrow once it shows."
Escalate if: the customer mentions a chargeback or legal action.
Next options:
1. Draft the public social reply
2. Write the follow-up message
3. Summarise for the team retro""", "Reply"),
    S("job-description-writer", "handy/hr-recruiting", "Job Description Writer",
      "Writes inclusive, specific job descriptions with outcomes, must-have versus nice-to-have skills, level, pay range placeholder and hiring process. Use when the user needs a job posting or role description written or improved.",
      "the user needs a job description or job posting written",
      ["Confirm role, level, team, location or remote policy and pay range.",
       "Lead with the mission and three outcomes for the first year.",
       "Split must-have from nice-to-have; remove biased or exclusionary wording.",
       "Describe the hiring process and timeline.",
       "Offer a short social-post version."],
      """Summary: A senior backend engineer posting focused on three first-year outcomes, with 5 must-haves and 3 nice-to-haves.
Draft: Senior Backend Engineer (Payments), Remote India, Rs [range]
In your first year you will: cut checkout latency by 30%, ship UPI autopay, mentor two engineers.
Must have: 5+ years Go or Java; distributed systems; SQL; on-call experience; clear writing.
Nice to have: payments domain, Kafka, PCI DSS.
Next options:
1. Write the LinkedIn post
2. Build the interview loop with interview-designer
3. Draft the scorecard""", "Draft"),
    S("onboarding-plan-builder", "handy/hr-recruiting", "Onboarding Plan Builder",
      "Builds a 30-60-90 day onboarding plan for a new hire with goals, people to meet, training and check-ins. Use when the user is onboarding a new employee and wants a structured plan.",
      "the user is onboarding a new employee and wants a 30-60-90 day plan",
      ["Ask the role, level, start date, manager and buddy.",
       "Set one outcome per phase and the first-week checklist (access, tools, intros).",
       "List people to meet, training and the first small win.",
       "Schedule check-ins and how success is judged at day 90.",
       "Offer a welcome email draft."],
      """Summary: A 90-day plan for a new product designer with a shipped small feature by day 30.
Draft: Week 1: laptop, Figma, Jira access; meet PM, eng lead, research. Day 30: ship the empty-state redesign. Day 60: own the onboarding flow. Day 90: present a research-backed roadmap item.
Check-ins: weekly 1:1, day-30/60/90 reviews.
Next options:
1. Draft the welcome email
2. Turn it into a checklist
3. Adapt it for an engineer""", "Draft"),
    S("performance-review-writer", "handy/hr-recruiting", "Performance Review Writer",
      "Writes balanced, evidence-based performance reviews and self-reviews from notes, goals and examples, using situation-behaviour-impact. Use when the user must write a performance review, self-review or peer feedback.",
      "the user must write a performance review, self-review or peer feedback",
      ["Collect goals, examples and the rating scale.",
       "Use situation-behaviour-impact for each strength and growth area.",
       "Avoid personality labels and biased language; stick to observable work.",
       "End with two growth goals that are specific and measurable.",
       "Offer a shorter calibration summary."],
      """Summary: Strong delivery on the billing migration; growth area is earlier risk communication.
Draft: Strength: During the billing migration (S) Anil wrote the rollback plan and ran two rehearsals (B), so cut-over had zero downtime (I).
Growth: Flag schedule risk at the first slip, not at the deadline.
Goals: lead one design review per quarter; publish weekly risk notes.
Next options:
1. Write the self-review version
2. Shorten for calibration
3. Draft peer feedback""", "Draft"),
    S("nda-reviewer", "handy/legal-compliance", "NDA Reviewer",
      "Reviews a non-disclosure agreement clause by clause: mutuality, definition of confidential information, term, exclusions, remedies and governing law, and flags unusual or one-sided terms. Use when the user shares an NDA and wants it explained or checked before signing.",
      "the user shares an NDA and wants it checked before signing",
      ["Identify the parties, direction (mutual or one-way) and purpose.",
       "Walk through each key clause and compare with common market terms.",
       "Flag one-sided, unusual or missing terms with a suggested redline.",
       "List questions to ask the other side.",
       "Add the legal disclaimer and recommend lawyer review for anything material."],
      """Summary: A one-way NDA with a 10-year term and no residuals clause; two terms are worth pushing back on.
Analysis: Term 10 years (common: 2-5). Definition covers oral information without written confirmation (broad). Exclusions present. Injunctive relief one-sided.
Suggested redlines: term 3 years; oral disclosures confirmed in writing within 30 days.
Disclaimer: General information only, not legal advice. Laws vary by jurisdiction; recommend review by a qualified lawyer before relying on it.
Next options:
1. Draft the redline email
2. Make it mutual
3. Check the governing law clause""", "Analysis"),
    S("privacy-policy-drafter", "handy/legal-compliance", "Privacy Policy Drafter",
      "Drafts a plain-language privacy policy outline from a product's actual data flows: what is collected, why, legal bases, sharing, retention, rights and contact. Use when the user needs a privacy policy or privacy notice drafted for an app or site.",
      "the user needs a privacy policy or privacy notice drafted",
      ["List the data actually collected, by source, purpose and processor.",
       "Map each purpose to a legal basis where GDPR or India's DPDP Act applies.",
       "Draft sections in plain language with retention periods and user rights.",
       "Mark every placeholder the user must confirm.",
       "Add the disclaimer and recommend legal review."],
      """Summary: A seven-section privacy notice for a fitness app that collects email, workouts and crash logs.
Analysis: 1 Who we are. 2 Data we collect (email, workout logs, crash reports via [processor]). 3 Why (account, features, stability). 4 Legal bases. 5 Sharing. 6 Retention: workouts until account deletion; logs 90 days. 7 Your rights and contact.
Disclaimer: General information only, not legal advice. Laws vary by jurisdiction; recommend review by a qualified lawyer before relying on it.
Next options:
1. Draft the cookie notice
2. Write the in-app consent text
3. Check it against GDPR articles 13-14""", "Analysis"),
    S("budget-planner", "handy/finance", "Budget Planner",
      "Builds a monthly personal or team budget from income and expenses, with categories, targets, a savings rate and a simple tracking table. Use when the user wants to plan a budget, cut spending or see where money goes.",
      "the user wants to plan a monthly budget or cut spending",
      ["Gather income, fixed costs and variable spending (or estimates).",
       "Group into needs, wants and savings and compare with a 50/30/20 style baseline.",
       "Propose targets and the two biggest levers to change.",
       "Give a tracking table the user can paste into a spreadsheet.",
       "Add the disclaimer for anything beyond budgeting."],
      """Summary: On Rs 90,000 take-home, needs are 62%; trimming food delivery and subscriptions frees Rs 7,500 a month.
Analysis: Needs Rs 56,000 | Wants Rs 24,000 | Savings Rs 10,000 (11%). Target savings 20%: cut delivery Rs 5,000, unused subscriptions Rs 2,500.
Disclaimer: General information only, not financial, tax or investment advice. Recommend a qualified professional for decisions with real money at stake.
Next options:
1. Build the spreadsheet version
2. Plan an emergency fund
3. Review the subscriptions list""", "Analysis"),
    S("expense-report-builder", "handy/finance", "Expense Report Builder",
      "Turns receipts, card exports or notes into a clean expense report with dates, categories, currency conversion notes, totals and policy flags. Use when the user needs an expense report or reimbursement claim prepared.",
      "the user needs an expense report or reimbursement claim prepared",
      ["Extract each expense: date, vendor, amount, currency, category, purpose.",
       "Flag missing receipts, duplicates and items over policy limits.",
       "Total by category and overall; note exchange rates used.",
       "Produce a table ready for the claim form.",
       "Offer a short note for the approver."],
      """Summary: Six expenses from the Bengaluru trip total Rs 18,640; one taxi receipt is missing.
Analysis: | Date | Vendor | Category | Amount |
| 03 Dec | IndiGo | Travel | Rs 9,200 |
| 03 Dec | Uber | Local transport | Rs 640 (receipt missing) |
Totals: Travel Rs 9,200; Hotel Rs 6,800; Meals Rs 2,000; Local Rs 640.
Disclaimer: General information only, not financial, tax or investment advice. Recommend a qualified professional for decisions with real money at stake.
Next options:
1. Draft the approver note
2. Export as CSV
3. Check against the travel policy""", "Analysis"),
    S("sop-writer", "handy/operations", "SOP Writer",
      "Writes standard operating procedures with purpose, scope, roles, numbered steps, checks, exceptions and revision history. Use when the user wants a business process documented as an SOP, checklist or procedure for non-engineers.",
      "the user wants a business process documented as an SOP or checklist",
      ["Confirm the process boundaries, owner and who performs each step.",
       "Write numbered, single-action steps with the system or form named.",
       "Add quality checks, exceptions and what to do when a step fails.",
       "Include a revision table and review date.",
       "Offer a one-page checklist version."],
      """Summary: A 9-step SOP for processing vendor invoices, owned by Finance Ops.
Plan: Purpose, scope, roles (AP clerk, approver). Steps: 1 Receive invoice in the AP inbox. 2 Match to PO in the ERP. 3 Check the GST number. 4-9 approve, post, pay, archive.
Exceptions: no PO, send to the buyer within 1 day.
Next options:
1. Make the checklist version
2. Draw it as a flowchart
3. Add a RACI table""", "Plan"),
    S("lesson-plan-builder", "handy/education", "Lesson Plan Builder",
      "Builds a lesson plan with learning objectives, prior knowledge, timed activities, differentiation, assessment and homework for a given age group and duration. Use when a teacher or trainer wants a lesson or workshop planned.",
      "a teacher or trainer wants a lesson or workshop planned",
      ["Confirm subject, level, duration, class size and available materials.",
       "Write measurable objectives (students will be able to...).",
       "Plan timed activities: hook, teach, practise, check, close.",
       "Add differentiation for support and stretch, and an exit ticket.",
       "Offer worksheets or slides as next steps."],
      """Summary: A 45-minute Grade 7 lesson on ratios using recipes, ending with a 3-question exit ticket.
Lesson: Objective: students can simplify ratios and scale a recipe. 0-5 hook: scale a lemonade recipe. 5-20 teach. 20-35 pair practice. 35-40 check. 40-45 exit ticket.
Support: ratio bars. Stretch: three-part ratios.
Next options:
1. Make the worksheet
2. Build the quiz with quiz-builder
3. Plan the follow-up lesson""", "Lesson"),
    S("spreadsheet-formula-helper", "handy/data-analysis", "Spreadsheet Formula Helper",
      "Writes and explains Excel and Google Sheets formulas (XLOOKUP, SUMIFS, FILTER, QUERY, ARRAYFORMULA, pivots) for the user's actual columns, and fixes broken ones. Use when the user needs a spreadsheet formula written, explained or debugged.",
      "the user needs an Excel or Google Sheets formula written or fixed",
      ["Ask for the sheet layout (column letters, headers, ranges) and the app.",
       "Write the formula for their exact ranges, with absolute references where needed.",
       "Explain each part in one line and give a worked example.",
       "Mention edge cases (blanks, numbers stored as text, errors) and wrap with IFERROR if it helps.",
       "Offer a pivot or chart as a next step."],
      """Summary: Use SUMIFS to total March sales for the North region.
Findings: =SUMIFS(D:D, B:B, "North", A:A, ">="&DATE(2026,3,1), A:A, "<"&DATE(2026,4,1))
D is amount, B region, A date. Returns 0 if nothing matches.
Next options:
1. Make it dynamic with a month dropdown
2. Build a pivot table instead
3. Chart the monthly totals""", "Findings"),
    S("chart-recommender", "handy/data-analysis", "Chart Recommender",
      "Recommends the right chart for a dataset and message (trend, comparison, composition, distribution, relationship), with axis, labelling and accessibility guidance. Use when the user asks which chart to use or how to visualise data clearly.",
      "the user asks which chart to use or how to visualise their data",
      ["Identify the message (what should the viewer conclude) and the data types.",
       "Recommend one chart and one alternative, with why.",
       "Specify axes, sorting, labels, colour use and what to remove.",
       "Note accessibility: colour-blind safe palette, direct labels.",
       "Offer code (matplotlib, Vega-Lite) or spreadsheet steps."],
      """Summary: Use a sorted horizontal bar chart to compare revenue across 12 products.
Findings: Chart: horizontal bars, sorted descending, direct value labels, one highlight colour for the top 3. Alternative: dot plot. Avoid: pie chart (12 slices).
Next options:
1. Generate matplotlib code
2. Do the spreadsheet steps
3. Draft the slide headline""", "Findings"),
    S("survey-analysis", "handy/data-analysis", "Survey Analysis",
      "Analyses survey results: response rates, closed-question distributions, cross-tabs, NPS or CSAT, and themes from open-text answers, with sample-size caveats. Use when the user has survey data or responses to analyse.",
      "the user has survey responses to analyse",
      ["Check sample size, response rate and obvious bias.",
       "Summarise each closed question; compute NPS or CSAT if relevant.",
       "Cross-tab by the segments that matter.",
       "Code open-text answers into themes with counts and quotes from the data.",
       "Give caveats and next options."],
      """Summary: NPS is +18 from 312 responses; onboarding confusion is the top detractor theme.
Findings: Promoters 41%, passives 36%, detractors 23%. Detractor themes: onboarding (38), pricing (21), bugs (14). Enterprise NPS +31 vs SMB +9.
Caveat: response rate 12%, likely skewed to engaged users.
Next options:
1. Draft the exec summary
2. Chart the themes
3. Plan follow-up interviews""", "Findings"),
    S("health-info-explainer", "handy/health-fitness", "Health Info Explainer",
      "Explains health topics, lab terms and medical jargon in plain language with general, evidence-based information, red-flag symptoms and questions to ask a doctor, never a diagnosis. Use when the user asks what a health term, test result or condition means in general.",
      "the user asks what a health term, test result or condition means",
      ["Explain the term in plain language and what it generally measures or means.",
       "Give typical ranges or factors only as general context, not a verdict on the user.",
       "List red-flag symptoms that need urgent care.",
       "Suggest questions to ask their doctor.",
       "Always include the disclaimer."],
      """Summary: HbA1c reflects average blood sugar over about three months; your doctor interprets it with your history.
Guidance: General reference: below 5.7% is usually considered normal, 5.7-6.4% the prediabetes range, 6.5% and above the diabetes range in many guidelines.
Questions for your doctor: Should I repeat the test? What lifestyle changes matter most for me?
Disclaimer: General information only, not medical advice. Encourage the user to talk to a qualified health professional, and to seek urgent care for red-flag symptoms.
Next options:
1. Explain fasting glucose too
2. List general lifestyle factors
3. Prepare questions for the appointment""", "Guidance"),
    S("sleep-routine-planner", "handy/health-fitness", "Sleep Routine Planner",
      "Builds a general, habit-based sleep routine from the user's schedule: consistent wake time, wind-down, light, caffeine and screen timing, with when to see a professional. Use when the user wants better sleep habits or a bedtime routine.",
      "the user wants better sleep habits or a bedtime routine",
      ["Ask wake time, current bedtime, work pattern and main problem.",
       "Anchor a consistent wake time and a wind-down window.",
       "Add light, caffeine, exercise and screen timing guidance.",
       "Say when to see a professional (snoring with pauses, insomnia lasting months).",
       "Include the disclaimer."],
      """Summary: Keep a 6:30 wake time every day and start winding down at 22:00.
Guidance: 06:30 wake and daylight within 30 minutes; caffeine before 13:00; 22:00 dim lights, no work email; 22:45 in bed.
See a professional if: loud snoring with breathing pauses or insomnia lasting months.
Disclaimer: General information only, not medical advice. Encourage the user to talk to a qualified health professional, and to seek urgent care for red-flag symptoms.
Next options:
1. Make a 2-week tracking sheet
2. Adjust for night shifts
3. Add a short evening stretch routine""", "Guidance"),
    S("source-credibility-check", "handy/research", "Source Credibility Check",
      "Assesses how trustworthy a source, article or claim is using lateral reading: author, outlet, evidence, date, conflicts of interest and corroboration. Use when the user asks whether a source or article can be trusted or cited.",
      "the user asks whether an article, website or source can be trusted",
      ["Identify who published it, who wrote it and when.",
       "Check the evidence offered: data, primary sources, methods.",
       "Look for conflicts of interest and corroboration by independent sources.",
       "Rate credibility (high, medium, low) with reasons.",
       "Suggest better sources if needed."],
      """Summary: Medium credibility: a vendor blog citing its own survey of 200 customers.
Findings: Author: vendor marketing team. Evidence: self-run survey, no methodology. Date: 2025. Conflict: sells the product reviewed. Corroboration: none found in the text provided.
Next options:
1. Find independent sources to check
2. Extract the claims to verify
3. Write a citation note""", "Findings"),
    S("bash-scripting", "coding/scripting", "Bash Scripting",
      "Writes safe, portable Bash and POSIX shell scripts with strict mode, quoting, argument parsing, traps and ShellCheck-clean style. Use when the user needs a shell script written, reviewed or fixed.",
      "the user needs a Bash or shell script written or fixed",
      ["Confirm the target shell and OS (Bash on Linux, macOS zsh, POSIX sh).",
       "Use set -euo pipefail, quote every expansion, and parse arguments with getopts.",
       "Add a usage message, traps for cleanup and a dry-run for destructive actions.",
       "Keep it ShellCheck clean and explain any non-obvious line.",
       "Give the command to test it."],
      """Summary: A script that backs up a folder to a dated tarball and keeps the last 7.
Code: #!/usr/bin/env bash
set -euo pipefail
[ $# -ge 1 ] || { echo "usage: backup.sh DIR [DEST]" >&2; exit 2; }
src="$1"; dest="$HOME/backups"; [ $# -lt 2 ] || dest="$2"
mkdir -p "$dest"; tar -czf "$dest/$(basename "$src")-$(date +%F).tgz" -C "$(dirname "$src")" "$(basename "$src")"
ls -1t "$dest"/*.tgz | tail -n +8 | xargs -r rm --
Verification: shellcheck backup.sh && ./backup.sh ./notes /tmp/bk
Next options:
1. Add a cron entry
2. Add a dry-run flag
3. Port it to PowerShell""", "Code"),
    S("regex-builder", "coding/developer-experience", "Regex Builder",
      "Builds, explains and tests regular expressions for a given engine (PCRE, Python re, JavaScript, Go RE2), with matching and non-matching examples. Use when the user needs a regex written, explained or debugged.",
      "the user needs a regular expression written, explained or debugged",
      ["Ask the engine and get examples that must and must not match.",
       "Write the simplest regex that works, then explain it piece by piece.",
       "Test against the examples and list edge cases.",
       "Warn about catastrophic backtracking and engine differences.",
       "Show usage code in the user's language."],
      """Summary: A Python regex that matches Indian PIN codes (6 digits, not starting with 0).
Code: ^[1-9][0-9]{5}$
Matches: 302001, 110011. Rejects: 012345, 30200, 3020011.
Verification: python -c "import re; print(bool(re.fullmatch(r'[1-9][0-9]{5}', '302001')))"
Next options:
1. Allow a space after 3 digits
2. Use it in a form validator
3. Write unit tests""", "Code"),
    S("godot-gdscript", "coding/game-dev", "Godot GDScript",
      "Writes idiomatic Godot 4 GDScript: scenes and nodes, signals, typed variables, physics process, input maps and resource files. Use when the user builds a game or tool in the Godot engine.",
      "the user builds a game in the Godot engine with GDScript",
      ["Confirm the Godot version (3.x or 4.x) and node setup.",
       "Use typed GDScript, signals over polling, and @export for tunables.",
       "Put movement in _physics_process and input in actions from the Input Map.",
       "Explain the scene tree changes needed.",
       "Suggest how to test it in the editor."],
      """Summary: A typed CharacterBody2D script with walk and jump.
Code: extends CharacterBody2D
@export var speed := 220.0
@export var jump_velocity := -380.0
func _physics_process(delta: float) -> void:
    velocity.y += get_gravity().y * delta
    velocity.x = Input.get_axis("left", "right") * speed
    move_and_slide()
Verification: run the scene and check jump height in the debugger.
Next options:
1. Add coyote time and jump buffering
2. Add an animation state machine
3. Write a GUT test""", "Code"),
    S("github-actions-workflows", "coding/devops", "GitHub Actions Workflows",
      "Writes and fixes GitHub Actions workflows: triggers, matrices, caching, secrets, reusable workflows, permissions and deployment environments. Use when the user needs a CI/CD workflow YAML for GitHub or a failing workflow fixed.",
      "the user needs a GitHub Actions workflow written or fixed",
      ["Detect the stack and what must run (lint, test, build, deploy).",
       "Set least-privilege permissions, pinned action versions and caching.",
       "Use a matrix only where it adds value, and concurrency to cancel stale runs.",
       "Keep secrets in environments; never echo them.",
       "Explain how to verify the run."],
      """Summary: A CI workflow that runs ruff and pytest on Python 3.11-3.13 with pip caching.
Code: on: [push, pull_request]
permissions: {contents: read}
jobs: test on ubuntu-latest, matrix python 3.11/3.12/3.13; steps: checkout, setup-python with pip cache, pip install -e .[dev], ruff check ., pytest -q
Verification: push a branch and check the Actions tab.
Next options:
1. Add a release job
2. Add Windows and macOS
3. Cache test data""", "Code"),
    S("airflow-dags", "coding/data-engineering", "Airflow DAGs",
      "Writes Apache Airflow DAGs with the TaskFlow API: schedules, retries, idempotent tasks, sensors, connections and data-aware scheduling. Use when the user builds or debugs Airflow pipelines.",
      "the user builds or debugs Apache Airflow DAGs",
      ["Confirm the Airflow version and executor.",
       "Use TaskFlow, idempotent tasks keyed by the logical date, and retries with backoff.",
       "Keep heavy work out of the DAG file's top level.",
       "Use connections and variables, never hard-coded secrets.",
       "Explain how to test with airflow dags test."],
      """Summary: A daily DAG that loads yesterday's orders to the warehouse, idempotent by date.
Code: @dag(schedule="@daily", start_date=datetime(2026, 1, 1), catchup=False, default_args={"retries": 3})
def orders():
    @task
    def extract(ds=None): ...
    @task
    def load(path): ...
    load(extract())
Verification: airflow dags test orders 2026-12-15
Next options:
1. Add a data quality check
2. Add an SLA alert
3. Backfill a month""", "Code"),
    S("c-programming", "coding/systems", "C Programming",
      "Writes and reviews C (C11/C17) with careful memory management, bounds checks, error handling, Makefiles or CMake, and sanitizer-based testing. Use when the user writes, reviews or debugs C code.",
      "the user writes, reviews or debugs C code",
      ["Confirm the C standard, compiler and platform.",
       "Check every allocation, length and return value; avoid undefined behaviour.",
       "Prefer snprintf, size_t lengths and explicit ownership comments.",
       "Build with -Wall -Wextra and test with AddressSanitizer and UBSan.",
       "Explain fixes in terms of the bug they prevent."],
      """Summary: Fixed an off-by-one buffer overflow in read_line and added ASan to the build.
Code: char buf[256]; if (!fgets(buf, sizeof buf, fp)) return -1; buf[strcspn(buf, "\\n")] = '\\0';
Verification: cc -std=c17 -Wall -Wextra -fsanitize=address,undefined main.c && ./a.out < input.txt
Next options:
1. Add unit tests with Unity
2. Write the CMakeLists.txt
3. Review the rest of the file""", "Code"),
    S("infrastructure-architecture", "architecture/infrastructure", "Infrastructure Architecture",
      "Designs infrastructure for a workload: compute, networking, storage, identity, environments, IaC layout, backup and DR targets, with costed trade-offs. Use when the user needs an infrastructure design or review for on-prem, cloud or hybrid.",
      "the user needs an infrastructure design or review",
      ["Gather workload profile, SLOs, RPO/RTO, compliance, budget and team skills.",
       "Propose network zones, compute, storage, identity and environment layout.",
       "Lay out IaC modules and state, plus backup and DR.",
       "Give trade-offs, a rough cost and the main risks.",
       "Offer a diagram via infra-diagram-fetch."],
      """Summary: Two-AZ VPC with private EKS, RDS Multi-AZ and nightly snapshots meets the 99.9% SLO at about $3.1k a month.
Design: Network: VPC /16, public ALB subnets, private app and data subnets, NAT per AZ. Compute: EKS managed node groups. Data: RDS Postgres Multi-AZ, PITR 7 days. DR: RPO 15 min, RTO 2 h via snapshot restore in a second region.
Trade-offs: a single region keeps cost down, but a regional outage means an RTO of 2 h.
Next options:
1. Draw the diagram
2. Write the Terraform module layout
3. Run a security architecture review""", "Design"),
    S("solution-architecture", "architecture/solution", "Solution Architecture",
      "Shapes a solution for a business requirement: context, quality attributes, building blocks, integration, data flow, build-vs-buy and a phased delivery plan. Use when the user needs a solution design or architecture proposal for a project.",
      "the user needs a solution design or architecture proposal for a project",
      ["Restate business goals, users and quality attributes (latency, availability, cost).",
       "Draw the context and main building blocks with their responsibilities.",
       "Decide integration and data flow; consider build versus buy.",
       "Give trade-offs, risks and a phased plan.",
       "Offer an ADR for the key decision."],
      """Summary: A modular monolith with an event outbox meets the launch date; split payments out later if volume demands.
Design: Blocks: web app, API (modular monolith), Postgres, outbox to SQS, payments via provider. Integration: webhooks in, events out. Phase 1 MVP in 10 weeks, phase 2 analytics.
Trade-offs: a monolith is faster to ship; microservices are deferred until the team grows past three squads.
Next options:
1. Write the ADR
2. Draw the C4 context diagram
3. Estimate effort""", "Design"),
    S("enterprise-architecture", "architecture/enterprise", "Enterprise Architecture",
      "Produces enterprise architecture views: business capabilities, application portfolio rationalisation, target state, roadmaps and governance principles, TOGAF-aligned but pragmatic. Use when the user works on enterprise-wide architecture, portfolio or target-state planning.",
      "the user works on enterprise architecture, application portfolio or target-state planning",
      ["Clarify the business strategy and the scope (division, enterprise).",
       "Map capabilities to applications and owners; mark overlaps and gaps.",
       "Rate applications (tolerate, invest, migrate, eliminate).",
       "Draft target state, transition roadmap and principles.",
       "List governance decisions needed."],
      """Summary: Three CRMs overlap on customer management; consolidate on one by 2028.
Design: Capability 'Customer management': CRM-A (sales), CRM-B (service), legacy C (partners). Ratings: A invest, B migrate, C eliminate. Roadmap: 2027 migrate service, 2028 retire C.
Trade-offs: consolidation saves licences but needs a 9-month data migration.
Next options:
1. Build the capability map
2. Draft architecture principles
3. Plan the migration with migration-architect""", "Design"),
    S("capability-mapping", "architecture/enterprise", "Capability Mapping",
      "Builds a business capability map (levels 1-3) from strategy documents, org data or process lists, with heat-mapping by maturity, investment or risk. Use when the user wants a capability map or heat map for a business or division.",
      "the user wants a business capability map or heat map",
      ["Gather the value streams, org units and processes provided.",
       "Name capabilities as nouns (what, not how), levels 1 to 3.",
       "Heat-map by the user's chosen dimension.",
       "Output as a table and a Mermaid mindmap.",
       "Suggest next steps such as portfolio mapping."],
      """Summary: A level-2 capability map of 6 domains and 24 capabilities, with payments and KYC flagged red for maturity.
Design: L1 Customer: onboarding, KYC (red), support. L1 Money movement: payments (red), reconciliation (amber).
Mermaid: mindmap root((Bank)) Customer Onboarding KYC
Trade-offs: level 3 detail is skipped to keep the map readable on one page.
Next options:
1. Map applications onto it
2. Add investment levels
3. Present it as a one-pager""", "Design"),
    S("data-architecture", "architecture/data", "Data Architecture",
      "Designs data platforms: sources, ingestion, storage layers (lake, warehouse, lakehouse), modelling, governance, lineage, quality and access, with trade-offs. Use when the user needs a data platform, warehouse or analytics architecture.",
      "the user needs a data platform, warehouse or analytics architecture",
      ["List sources, volumes, latency needs, consumers and compliance.",
       "Choose ingestion (batch, CDC, streaming) and storage layers.",
       "Define modelling (medallion, dimensional), governance, lineage and quality checks.",
       "Give costs, trade-offs and a phased plan.",
       "Offer a diagram."],
      """Summary: CDC from Postgres into a lakehouse with bronze, silver and gold layers serves daily BI and near-real-time fraud features.
Design: Ingest: Debezium CDC to Kafka; batch for SaaS via Fivetran. Storage: Iceberg on S3. Model: medallion; gold as a star schema. Governance: catalog, PII tags, row-level access.
Trade-offs: a lakehouse avoids double storage but needs stronger platform skills.
Next options:
1. Draw the data flow
2. Define data quality checks
3. Plan the migration""", "Design"),
    S("org-chart-fetch", "architecture/diagrams", "Org Chart Fetch",
      "Builds an org chart from provided HR exports, CSV, JSON or directory data (name, title, manager), validates the hierarchy (cycles, orphans, multiple roots) and renders it as Mermaid or a nested list. Use when the user supplies people and reporting-line data and wants an org chart.",
      "the user supplies HR, CSV or directory data and wants an org chart",
      ["Only use the data the user provides; never look people up or guess reporting lines.",
       "Map columns to id, name, title and manager; ask if ambiguous.",
       "Validate: cycles, missing managers, duplicate ids, multiple roots.",
       "Render a Mermaid flowchart TD (or a nested list for large orgs) and team counts.",
       "Respect privacy: omit personal fields that are not needed."],
      """Summary: 14 people in 3 teams under the CTO; one person's manager id is missing.
Diagram: flowchart TD
  cto["Asha R. - CTO"] --> eng["Vikram S. - Eng Manager"]
  cto --> data["Meera K. - Data Lead"]
  eng --> dev1["Rohit P. - Engineer"]
Issues: E-112 (Kiran) lists manager E-999, which is not in the file.
Next options:
1. Show only managers
2. Add team headcounts
3. Export as CSV with levels""", "Diagram"),
    S("personal-assistant", "architecture/assistants", "Personal Assistant",
      "A personal assistant skill that turns requests into organised plans: prioritised to-do lists, schedules, reminder text, follow-up drafts and decision summaries, always confirming before anything is sent or booked. Use when the user wants their day, tasks, follow-ups or errands organised.",
      "the user wants their day, tasks, follow-ups or errands organised",
      ["Capture every task, deadline and constraint the user mentions.",
       "Prioritise (deadline, impact, effort) and propose a schedule with buffers.",
       "Draft any messages or reminders, but never send, book or pay without explicit confirmation.",
       "Keep a short running list of open items.",
       "End with clear next options."],
      """Summary: Three must-dos today: file the GST return by 6 pm, call the plumber, and send the deck to Neha.
Plan: 09:30-10:30 GST return; 11:00 call the plumber (draft message ready); 14:00 polish the deck; 15:00 send the deck to Neha (awaiting your OK). Deferred: book the dentist on Friday.
Trade-offs: the deck slips to 15:00 so the GST deadline is safe.
Next options:
1. Send the deck email after you approve it
2. Set reminder texts for 5:30 pm
3. Plan tomorrow""", "Plan"),
    S("security-assistant", "architecture/assistants", "Security Assistant",
      "A defensive security assistant skill for everyday questions: is this email phishing, is this link or attachment safe, how to secure an account, what to do after a breach, and basic hardening checklists. Use when the user has a practical security question or suspects phishing, compromise or a scam.",
      "the user suspects phishing, a scam or a compromised account, or asks a practical security question",
      ["Triage urgency: active compromise, money at risk, or general question.",
       "Analyse only what the user shares; point out the concrete red flags.",
       "Give a short, ordered action list (change password, revoke sessions, enable 2FA, contact the bank).",
       "Stay defensive: no help attacking others or bypassing controls.",
       "Offer a follow-up checklist."],
      """Summary: This is very likely phishing: the sender domain is paypa1-support.com and the link goes to a different site.
Plan: Red flags: look-alike domain, urgent threat, mismatched link. Do now: don't click; report it as phishing; if you entered your password, change it and enable 2FA; check recent account activity.
Trade-offs: none; reporting costs nothing and protects others.
Next options:
1. Walk through securing the account
2. Check another suspicious message
3. Make a family security checklist""", "Plan", security=True),
    S("architecture-decision-record", "architecture/solution", "Architecture Decision Record",
      "Writes architecture decision records (ADRs) in the Nygard or MADR format: context, decision drivers, options with pros and cons, decision, consequences and status. Use when the user wants an ADR written or a technical decision documented.",
      "the user wants an ADR written or a technical decision documented",
      ["Capture the decision, context and drivers from the user.",
       "List at least two options with honest pros and cons.",
       "State the decision, consequences (good and bad) and status.",
       "Link related ADRs and the review date.",
       "Offer to compare more options."],
      """Summary: ADR-014 picks PostgreSQL over MongoDB for orders because of transactions and reporting needs.
Design: Status: accepted. Context: orders need multi-row transactions and SQL reporting. Options: Postgres, MongoDB, DynamoDB. Decision: Postgres 16 on RDS. Consequences: strong consistency and SQL; schema migrations required.
Trade-offs: a less flexible schema than MongoDB.
Next options:
1. Add a cost comparison
2. Write the follow-up ADR on read replicas
3. Draw the context diagram""", "Design"),
]
