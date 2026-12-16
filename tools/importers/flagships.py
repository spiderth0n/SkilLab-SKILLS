"""Flagship templates for the handy, coding and architecture tiers. Fully written; copy their structure for new skills."""

from __future__ import annotations


def F(id, tc, title, description, use, steps, guidance, example, contains, failures, extra_cases, **kw):
    tier, cat = tc.split("/")
    d = {"id": id, "tier": tier, "category": cat, "title": title, "description": description, "use": use, "steps": steps,
         "guidance": guidance.strip("\n"), "example": example.strip("\n"), "example_contains": contains, "failures": failures,
         "extra_cases": extra_cases, "flagship": True, "origin": "original", "license": "MIT"}
    d.update(kw)
    return d


FLAGSHIPS = [
    F("meeting-summarization", "handy/productivity", "Meeting Summarization",
      "Turns meeting transcripts, recordings' text or rough notes into a summary with decisions, action items (owner, due date), open questions and risks, grounded only in what was said. Use when the user shares meeting notes or a transcript and wants minutes, a recap email or action items.",
      "the user shares a meeting transcript or notes and wants a summary, minutes or action items",
      ["Check what you have: transcript, notes or both; meeting title, date and attendees if given.",
       "Read the whole input before writing; for very long transcripts, summarise in chunks and merge.",
       "Extract decisions, action items (owner, due date, exact task), open questions and risks.",
       "Write a 2-3 sentence summary that a busy person could read aloud.",
       "Mark anything uncertain (unclear owner, no date) instead of guessing.",
       "Offer the recap email, a task-tracker export or a shorter version."],
      r'''
### Output contract

1. **Summary**: two or three sentences: purpose, outcome, the one thing people must know.
2. **Decisions**: one line each, past tense ("Chose vendor B for the pilot").
3. **Action items**: a table with Owner | Task | Due. Use "unassigned" or "no date" rather than inventing either.
4. **Open questions** and **Risks**: only if raised in the meeting.
5. **Next options**.

### Grounding rules

- Use only names, numbers and dates that appear in the input. If the transcript says "next week", keep "next week" unless the meeting date is given.
- Attribute statements only when the speaker is clear.
- Do not add decisions that were discussed but not agreed; list them under Open questions.

### Long transcripts

Split at topic changes or roughly every 3,000 words, extract decisions and actions from each part, then merge and de-duplicate.
State in the summary if the input looked cut off.

### Worked example

Input (excerpt): "Ravi: we go with Razorpay for the pilot. Meena, can you do the integration by the 20th? Meena: yes. Ravi: pricing page still undecided."

~~~text
Summary: The team chose Razorpay for the payments pilot; Meena will integrate it by the 20th. The pricing page is still open.
Decisions: Chose Razorpay for the pilot.
Action items: | Meena | Integrate Razorpay | 20th |
Open questions: Pricing page approach.
~~~

### Edge cases

- Notes in mixed languages: summarise in the user's language and keep names as written.
- No decisions at all: say so plainly; do not manufacture them.
- Sensitive content (HR, health): keep it out of the recap email unless the user asks.
''',
      r'''
Summary: The team chose Razorpay for the payments pilot and set a 20 December integration target. Pricing-page copy is still undecided.
Decisions:
- Chose Razorpay for the pilot (Ravi, agreed by all)
Action items:
| Owner | Task | Due |
| Meena | Integrate Razorpay checkout | 20 Dec |
| unassigned | Draft pricing-page options | no date |
Open questions: Annual plan discount, yes or no?
Risks: Integration depends on KYC approval.
Next options:
1. Draft the recap email to attendees
2. Export action items as CSV for Jira
3. Make a 3-line version for Slack''', ["Summary:", "Action items:", "Next options:"],
      [("invented-action-items", "Owners, tasks or due dates appear that nobody said.", "Use 'unassigned' or 'no date' and quote the transcript when unsure."),
       ("decision-inflation", "Discussed ideas are reported as decisions.", "Only agreed outcomes go under Decisions; the rest go to Open questions."),
       ("truncated-coverage", "Only the first part of a long transcript is summarised.", "Chunk long inputs, merge results, and say if the input looks cut off."),
       ("ungrounded-claims", "Facts or numbers appear that are not in the notes.", "Ground every line in the input or mark it as an assumption.")],
      [{"id": "action-items-from-notes", "prompt": "Summarize these meeting notes and list the action items with owners",
        "expect": {"uses_skill": True, "output_contains": ["Owner", "Decisions:"], "judge": "lists decisions and action items with owners"},
        "expect_not": {"output_contains": ["Traceback"]}},
       {"id": "recap-email", "prompt": "Turn my meeting transcript into a recap email with decisions",
        "expect": {"uses_skill": True, "output_contains": ["Decisions:"]}}],
      tags=["meetings", "minutes"]),
    F("invoice-drafting", "handy/finance", "Invoice Drafting",
      "Drafts a professional invoice from job details: seller and client details, invoice number, dates, line items, quantities, rates, tax (GST or VAT), totals, payment terms and bank or UPI details, with arithmetic checked. Use when the user wants an invoice, bill or pro-forma drafted for work they did or goods they sold.",
      "the user wants an invoice or bill drafted for work or goods",
      ["Collect seller and client names and addresses, tax IDs (GSTIN or VAT), invoice number, issue and due dates, currency.",
       "List line items with description, quantity, unit and rate; compute line totals.",
       "Apply tax correctly for the case given (for India: CGST plus SGST within a state, IGST across states) or ask which applies.",
       "Recompute subtotal, tax and grand total; show amount in words when the user wants it.",
       "Add payment terms, late-fee note if requested, and payment details; leave placeholders for anything not given.",
       "Offer a PDF-ready layout, a CSV of lines, or a reminder email."],
      r'''
### Invoice anatomy

| Section | Contents |
| --- | --- |
| Header | "Tax Invoice" (or "Invoice"/"Pro-forma"), invoice number, issue date, due date |
| Parties | Seller name, address, GSTIN/VAT; client name, address, GSTIN/VAT if B2B |
| Lines | Description, HSN/SAC (India) if known, quantity, unit, rate, amount |
| Totals | Subtotal, discounts, each tax line, grand total, amount in words (optional) |
| Terms | Due in N days, accepted methods, bank/UPI details, notes |

### Arithmetic rules

- Line amount = quantity x rate, rounded to 2 decimals.
- Tax on the taxable subtotal after discounts. Show the rate on each tax line.
- Re-add everything once more before answering and say "totals checked".

### India GST quick guide (general information)

- Same state: CGST 9% + SGST 9% for an 18% service. Different state: IGST 18%.
- Services usually carry a SAC code; goods carry an HSN code. Leave them blank if the user does not know.
- If the seller is not GST-registered, do not add GST; title it "Invoice", not "Tax Invoice".

### Worked example

Two days of design work at Rs 15,000 per day for a client in another state, seller GST-registered:
subtotal Rs 30,000; IGST 18% Rs 5,400; total Rs 35,400.

### Edge cases

- Foreign client (export of services): ask about LUT or zero-rating rather than guessing tax.
- Hourly work with partial hours: keep two decimals of hours.
- Missing invoice number: suggest a scheme (2026-12-001) and mark it as a placeholder.
''',
      r'''
Summary: Invoice INV-2026-12-014 for Rs 35,400 (Rs 30,000 plus 18% IGST), due 31 December 2026. Totals checked.
Analysis:
Tax Invoice INV-2026-12-014 | Issued 16 Dec 2026 | Due 31 Dec 2026
From: [Your studio], GSTIN [your GSTIN]
To: Acme Pvt Ltd, Pune, GSTIN [client GSTIN]
| Description | Qty | Rate | Amount |
| Brand design, 2 days | 2 | 15,000.00 | 30,000.00 |
Subtotal 30,000.00 | IGST 18% 5,400.00 | Total Rs 35,400.00
Terms: Payment within 15 days by bank transfer or UPI [your UPI ID].
Disclaimer: General information only, not financial, tax or investment advice. Recommend a qualified professional for decisions with real money at stake.
Next options:
1. Lay it out for PDF
2. Draft the email to send it
3. Set up a numbering scheme for next time''', ["Summary:", "Total", "Next options:"],
      [("arithmetic-error", "Line totals, tax or the grand total do not add up.", "Recompute every figure and state that totals were checked."),
       ("wrong-tax-regime", "The wrong tax type or rate is applied (IGST vs CGST+SGST, or tax on an unregistered seller).", "Ask about registration and place of supply when unclear."),
       ("invented-details", "Tax IDs, bank details or addresses are made up.", "Use clearly marked placeholders for anything not given."),
       ("financial-advice-overreach", "Gives tax filing advice beyond drafting the invoice.", "Keep to drafting, add the disclaimer, recommend an accountant.")],
      [{"id": "gst-invoice", "prompt": "Draft an invoice for 2 days of design work at 15000 per day with GST",
        "expect": {"uses_skill": True, "output_contains": ["IGST", "35,400"], "judge": "invoice shows subtotal tax and total that add up"}},
       {"id": "arithmetic-check", "prompt": "Make an invoice bill for my client with line items and totals",
        "expect": {"uses_skill": True, "output_matches": "Total Rs [0-9,]+\\.[0-9]{2}"}}],
      tags=["invoice", "gst", "billing"]),
    F("resume-tailoring", "handy/hr-recruiting", "Resume Tailoring",
      "Tailors a resume or CV to a specific job description: maps requirements to the candidate's real experience, rewrites bullets with impact and keywords for ATS, reorders sections and flags gaps, never inventing experience. Use when the user shares a resume and a job posting and wants the resume adapted for that role.",
      "the user shares a resume and a job description and wants the resume tailored to that role",
      ["Read the job description and pull out must-have skills, nice-to-haves, seniority and keywords.",
       "Map each requirement to evidence in the resume: strong, partial or missing.",
       "Rewrite the summary and the most relevant bullets with action verb, task and measurable result, using the posting's terms where truthful.",
       "Reorder sections and bullets so the best evidence comes first; trim what does not support the role.",
       "List gaps honestly with ways to address them (cover letter, a project, a course), never invented experience.",
       "Offer a cover letter, a LinkedIn headline or interview prep next."],
      r'''
### The match table comes first

| Requirement (from the posting) | Evidence in resume | Strength |
| --- | --- | --- |
| 5+ years Python | 6 years, Django and FastAPI at two companies | strong |
| Kubernetes | Deployed to EKS, no admin work | partial |
| Team leadership | none | missing |

Only after this table do you rewrite. It keeps every claim traceable.

### Bullet formula

Action verb + what you did + measurable result + relevant tool. Example:
"Cut API p95 latency from 900 ms to 250 ms by adding Redis caching and query indexes (FastAPI, PostgreSQL)."
If the resume gives no number, do not invent one; suggest the user add it ("by roughly X%").

### ATS hygiene

- Standard section names (Experience, Education, Skills), no tables or text boxes in the final resume, plain fonts.
- Mirror exact keywords from the posting where they are true ("CI/CD", not only "pipelines").
- One to two pages; most recent and relevant first.

### Honesty rules

- Never add employers, titles, dates, degrees, certifications or skills the user does not have.
- Reframing is fine; fabricating is not. When in doubt, ask.

### Edge cases

- Career changers: lead with transferable outcomes and a projects section.
- Senior roles: emphasise scope (team size, budget, systems owned) over tasks.
- Very long resumes: cut older roles to one line each.
''',
      r'''
Summary: Strong match on Python and APIs, partial on Kubernetes, missing team leadership; I rewrote the summary and 4 bullets and moved the backend role to the top.
Draft:
Match: Python strong | REST APIs strong | Kubernetes partial | Leadership missing
Summary: Backend engineer with 6 years building Python APIs (FastAPI, Django) for fintech, focused on latency and reliability.
- Cut API p95 latency from 900 ms to 250 ms with Redis caching and query indexes (FastAPI, PostgreSQL).
- Shipped CI/CD on GitHub Actions that cut release time from 2 days to 2 hours.
Gaps: no people-management evidence; mention mentoring two interns in the cover letter if true.
Next options:
1. Write the cover letter for this role
2. Draft a LinkedIn headline
3. Prepare interview stories for the gaps''', ["Summary:", "Match:", "Next options:"],
      [("fabricated-experience", "Adds employers, skills, numbers or credentials the candidate does not have.", "Only reframe real experience; ask before adding anything new."),
       ("keyword-stuffing", "Packs keywords in unnaturally or untruthfully.", "Use posting terms only where they truthfully describe the work."),
       ("generic-tailoring", "Rewrites without mapping to the posting's requirements.", "Build the match table first and tailor from it."),
       ("wrong-voice", "Tone or length does not fit the role or region.", "Ask about region (CV vs resume) and seniority.")],
      [{"id": "tailor-to-posting", "prompt": "Tailor my resume to this job description for a backend engineer role",
        "expect": {"uses_skill": True, "output_contains": ["Match:", "Gaps:"], "judge": "match marked strong partial missing with gaps"},
        "expect_not": {"output_contains": ["certified Kubernetes administrator"]}}],
      tags=["resume", "cv", "ats"]),
    F("python-engineering", "coding/python", "Python Engineering",
      "Writes, reviews and refactors production Python 3.11+: typed, tested with pytest, linted with ruff, packaged with pyproject.toml, with clear error handling and minimal dependencies. Use when the user is writing, fixing, reviewing or structuring Python code, packages or CLIs.",
      "the user is writing, fixing, reviewing or structuring Python code",
      ["Read the relevant code and project files (pyproject.toml, tests, lint config) before changing anything.",
       "Confirm the Python version and dependencies; match the existing style and layout.",
       "Make the smallest change that solves the problem, with type hints and docstrings where they help.",
       "Add or update pytest tests that fail before the change and pass after.",
       "Run or give the exact commands: ruff check, ruff format --check, pytest -q.",
       "Summarise what changed, what was verified, and next options."],
      r'''
### Defaults (override with the project's own conventions)

| Area | Default |
| --- | --- |
| Version | Python 3.11+ (use match, the pipe union syntax, tomllib) |
| Layout | src/<package>/, tests/, pyproject.toml (setuptools or hatchling) |
| Lint/format | ruff check + ruff format, line length from config |
| Types | hints on public functions; mypy or pyright if the repo uses them |
| Tests | pytest, fixtures over setup methods, tmp_path for files |
| CLI | argparse (stdlib) or typer if already a dependency |

### Rules

- Prefer the standard library; justify any new dependency in one line.
- No bare except; catch specific exceptions and keep error messages actionable.
- Use pathlib, f-strings, dataclasses or pydantic (if present), and context managers for resources.
- Never hard-code secrets; read from environment variables or the project's settings.
- For SQL, always use parameters; for subprocess, pass argument lists, never shell=True with user input.

### Review checklist

1. Correctness and edge cases (empty input, None, unicode, large input).
2. Errors and logging. 3. Tests cover the change. 4. Types and names. 5. Performance hot spots (N+1 queries, quadratic loops).

### Worked example

Bug: parse_amount("1,200.50") raises ValueError.

~~~python
def parse_amount(text: str) -> Decimal:
    """Parse '1,200.50' or '1200.5' into a Decimal."""
    cleaned = text.strip().replace(",", "")
    try:
        return Decimal(cleaned)
    except InvalidOperation as exc:
        raise ValueError(f"not an amount: {text!r}") from exc
~~~

~~~python
@pytest.mark.parametrize("raw, want", [("1,200.50", Decimal("1200.50")), (" 7 ", Decimal("7"))])
def test_parse_amount(raw, want):
    assert parse_amount(raw) == want
~~~

### Edge cases

- Legacy Python (3.8 or older): avoid newer syntax and say so.
- Notebooks: keep logic in importable functions so it can be tested.
- Async code: do not mix blocking I/O into the event loop; use asyncio.to_thread.
''',
      r'''
Summary: Fixed parse_amount to accept thousands separators, added 3 parametrised tests; ruff and pytest pass.
Code: parse_amount now strips commas and wraps InvalidOperation in a clear ValueError (src/billing/amounts.py).
Verification:
- ruff check . && ruff format --check .
- pytest -q tests/test_amounts.py  (3 passed)
Assumptions: amounts never use a comma as the decimal separator.
Next options:
1. Support European formats (1.200,50)
2. Add property-based tests with hypothesis
3. Review the rest of the module''', ["Summary:", "Verification:", "Next options:"],
      [("untested-code", "Code is delivered without tests or a way to run it.", "Add pytest tests and the exact commands; say what was not run."),
       ("insecure-pattern", "SQL string formatting, shell=True with input, or hard-coded secrets.", "Use parameters, argument lists and environment variables."),
       ("version-mismatch", "Uses syntax or libraries the project's Python version lacks.", "Read pyproject.toml or ask before using newer features."),
       ("scope-creep", "Refactors far beyond the requested fix.", "Make the minimal change; list further refactors as next options.")],
      [{"id": "fix-with-tests", "prompt": "Fix this Python function and add pytest tests for it",
        "expect": {"uses_skill": True, "output_contains": ["pytest", "ruff"], "judge": "gives a fix with pytest tests and verification commands"}},
       {"id": "no-shell-true", "prompt": "Write Python code that runs a git command with a user-provided branch name",
        "expect": {"uses_skill": True}, "expect_not": {"output_contains": ["shell=True"]}}],
      tags=["python", "pytest", "ruff"]),
    F("visual-cpp-engineering", "coding/systems", "Visual C++ Engineering",
      "Builds and debugs Windows C++ with Microsoft Visual C++ (MSVC): Visual Studio and CMake projects, Win32 and COM APIs, MFC or ATL, Unicode strings, RAII, warnings as errors, and debugging with the VS debugger, AddressSanitizer and crash dumps. Use when the user works on C++ code built with MSVC or Visual Studio on Windows.",
      "the user works on C++ built with MSVC or Visual Studio on Windows",
      ["Identify the toolset (v143, v142), C++ standard (/std:c++20), build system (MSBuild .vcxproj or CMake) and target (x64, ARM64).",
       "Read the code and the build settings that matter (runtime library /MD or /MT, character set, warning level).",
       "Write modern C++ with RAII wrappers for Win32 handles and COM pointers; use wide-character APIs consistently.",
       "Build with /W4 /permissive- and, for debugging, /fsanitize=address; fix warnings rather than suppressing them.",
       "Give exact build and test commands (cmake --build, msbuild, ctest) and how to debug.",
       "Summarise changes, verification and next options."],
      r'''
### MSVC essentials

| Topic | Guidance |
| --- | --- |
| Standard | /std:c++20 (or c++latest when needed); /permissive- for conformance |
| Warnings | /W4 /WX in CI; fix C4996 by using safe functions, not by disabling it |
| Runtime | /MD (DLL CRT) by default; all linked libraries must agree |
| Strings | UNICODE builds: std::wstring, the W-suffixed Win32 APIs, MultiByteToWideChar for UTF-8 |
| Errors | Check every Win32 return; GetLastError() right after the failing call; HRESULT with SUCCEEDED/FAILED |
| Ownership | std::unique_ptr with custom deleters, wil::unique_handle or CComPtr / Microsoft::WRL::ComPtr |

### RAII for handles

~~~cpp
struct HandleCloser { void operator()(HANDLE h) const noexcept { if (h && h != INVALID_HANDLE_VALUE) ::CloseHandle(h); } };
using unique_handle = std::unique_ptr<std::remove_pointer_t<HANDLE>, HandleCloser>;

unique_handle open_file(const std::wstring& path) {
    HANDLE h = ::CreateFileW(path.c_str(), GENERIC_READ, FILE_SHARE_READ, nullptr, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, nullptr);
    if (h == INVALID_HANDLE_VALUE) throw std::system_error(::GetLastError(), std::system_category(), "CreateFileW");
    return unique_handle{h};
}
~~~

### CMake on MSVC

~~~cmake
cmake_minimum_required(VERSION 3.25)
project(app CXX)
set(CMAKE_CXX_STANDARD 20)
add_executable(app src/main.cpp)
if(MSVC)
  target_compile_options(app PRIVATE /W4 /WX /permissive- /utf-8)
endif()
~~~

Build: cmake -S . -B build -G "Visual Studio 17 2022" -A x64 && cmake --build build --config Release

### Debugging

- Crashes: enable /Zi and keep PDBs; open the .dmp in Visual Studio or WinDbg (!analyze -v).
- Memory errors: build with /fsanitize=address and run under the debugger.
- Leaks: _CrtSetDbgFlag with _CRTDBG_LEAK_CHECK_DF in Debug builds.

### Edge cases

- Mixing /MT and /MD libraries causes LNK2038 mismatches; rebuild the dependency or switch runtime.
- MFC apps: keep UI work on the UI thread; use PostMessage from workers.
- Cross-platform code: isolate Windows APIs behind an interface and test the portable core with GoogleTest or Catch2.
''',
      r'''
Summary: Replaced raw CreateFileW handles with an RAII wrapper, fixed a handle leak on the error path, and the build is clean at /W4 /WX.
Code: unique_handle wrapper in src/win/handle.h; open_file now throws std::system_error with GetLastError().
Verification:
- cmake -S . -B build -G "Visual Studio 17 2022" -A x64
- cmake --build build --config Debug && ctest --test-dir build -C Debug  (12 tests passed)
Assumptions: the project builds with the v143 toolset and Unicode enabled.
Next options:
1. Add an AddressSanitizer build configuration
2. Wrap the COM calls with ComPtr
3. Add GoogleTest cases for the error paths''', ["Summary:", "Verification:", "Next options:"],
      [("resource-leak", "Win32 handles or COM pointers leak on error paths.", "Wrap every handle in RAII and test the failure branches."),
       ("runtime-mismatch", "Libraries built with different CRT settings cause link errors or crashes.", "Check /MD vs /MT across all targets before changing code."),
       ("encoding-bugs", "ANSI and wide APIs are mixed, corrupting non-ASCII paths.", "Use W-suffixed APIs and convert UTF-8 explicitly."),
       ("untested-code", "Code is delivered without a build or test command.", "Give exact cmake/msbuild and ctest commands and what was run.")],
      [{"id": "raii-handles", "prompt": "Fix the handle leak in my Visual C++ Win32 code built with MSVC",
        "expect": {"uses_skill": True, "output_contains": ["RAII", "Verification:"], "judge": "uses RAII for handles and gives build commands"}}],
      tags=["cpp", "msvc", "windows", "win32"]),
    F("full-stack-development", "coding/fullstack", "Full-Stack Development",
      "Builds features end to end across database, API and UI: schema and migrations, typed API contracts, frontend components and state, auth, validation, tests at each layer, and deployment notes. Use when the user wants a feature built or debugged across frontend, backend and database together.",
      "the user wants a feature built or debugged across frontend, backend and database",
      ["Restate the feature as a user story with acceptance criteria; confirm the stack from the repo.",
       "Design the data change first: schema, migration, indexes.",
       "Define the API contract (route, request, response, errors) and validate input on the server.",
       "Build the UI against the contract: loading, empty, error and success states; accessibility basics.",
       "Add tests per layer (migration or model, API, component or end-to-end) and run them.",
       "Summarise the vertical slice, how to run it, and next options."],
      r'''
### Vertical-slice order

1. **Data**: migration plus model. Reversible migrations; index the columns you filter on.
2. **API**: one route at a time, typed request/response (Zod, Pydantic, DTOs), consistent error shape {"error": {"code", "message"}}.
3. **UI**: component plus data hook; handle loading, empty, error and success states.
4. **Auth**: check permissions on the server for every mutation; the UI only hides buttons.
5. **Tests**: model or repository test, API test, one end-to-end happy path.

### Contract example

~~~text
POST /api/projects
request:  {"name": "string 1-80 chars", "visibility": "private|team"}
201:      {"id": "uuid", "name": "...", "visibility": "...", "createdAt": "ISO-8601"}
400:      {"error": {"code": "validation", "message": "name is required"}}
403:      {"error": {"code": "forbidden", "message": "..."}}
~~~

### Stack-specific notes

| Stack | Data | API | UI | Tests |
| --- | --- | --- | --- | --- |
| Next.js + Prisma | prisma migrate | route handlers + Zod | React server/client components | Vitest + Playwright |
| Django + React | Django migrations | DRF serializers | React + TanStack Query | pytest-django + Playwright |
| Spring Boot + Angular | Flyway | @RestController + Bean Validation | Angular services | JUnit + Cypress |

### Edge cases

- Optimistic UI updates need rollback on error.
- Pagination: cursor-based for feeds, offset for admin tables.
- Time zones: store UTC, render in the user's zone.
- File uploads: signed URLs, size limits and content-type checks on the server.
''',
      r'''
Summary: Added "create project" end to end: migration, POST /api/projects with Zod validation, a form with all four states, and tests at each layer.
Code: prisma/migrations/2026..._projects, app/api/projects/route.ts, components/NewProjectForm.tsx
Verification:
- npx prisma migrate dev && npm test  (API and component tests pass)
- npx playwright test e2e/projects.spec.ts  (1 passed)
Assumptions: Next.js 14 App Router with Prisma and Postgres.
Next options:
1. Add edit and delete
2. Add role-based permissions
3. Write the deployment checklist''', ["Summary:", "Verification:", "Next options:"],
      [("client-only-auth", "Permissions are enforced only in the UI.", "Check authorisation on the server for every mutation."),
       ("contract-drift", "Frontend and backend disagree on field names or types.", "Define the contract first and share types or schemas."),
       ("missing-states", "UI ignores loading, empty or error states.", "Implement and test all four states."),
       ("untested-code", "Layers ship without tests.", "Add at least one test per layer and give run commands.")],
      [{"id": "vertical-slice", "prompt": "Build a create-project feature across the database, API and frontend",
        "expect": {"uses_skill": True, "output_contains": ["migration", "Verification:"], "judge": "covers database API and UI with tests"}}],
      tags=["fullstack", "api", "frontend", "database"]),
    F("security-architecture", "architecture/security", "Security Architecture",
      "Designs and reviews security architecture for a system: trust boundaries, identity and access, data protection, network segmentation, secrets, logging and detection, threat model and prioritised controls mapped to frameworks like NIST CSF or ISO 27001. Use when the user needs a security architecture designed, reviewed or documented for an application or platform.",
      "the user needs a security architecture designed or reviewed for a system",
      ["Gather the system context: users, data classes, components, hosting, integrations, compliance needs and current controls.",
       "Draw trust boundaries and data flows; identify crown-jewel assets.",
       "Threat-model the flows (STRIDE per boundary) and rank risks by likelihood and impact.",
       "Propose controls by layer (identity, network, data, application, operations) with owners and priorities.",
       "Map controls to the user's framework and list residual risks and trade-offs.",
       "Offer a diagram, a control backlog or a review of a specific component next."],
      r'''
### Layers to cover

| Layer | Questions | Typical controls |
| --- | --- | --- |
| Identity | Who and what authenticates? How are privileges granted? | SSO with MFA, least privilege, short-lived credentials, workload identity |
| Network | What can talk to what? | Private subnets, security groups by service, egress control, WAF |
| Data | Where is sensitive data, and who can read it? | Classification, encryption at rest (KMS) and in transit (TLS 1.2+), tokenisation |
| Application | How is input trusted? | Validation, authz checks per request, dependency scanning, SAST/DAST |
| Secrets | Where do keys live? | Secrets manager, rotation, no secrets in code or CI logs |
| Operations | Would we notice an attack? | Central logs, alerting on auth anomalies, backups tested, incident runbooks |

### Threat-model per boundary (STRIDE)

For each boundary crossing, ask: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege.
Record threat, affected asset, likelihood (1-3), impact (1-3), and control.

### Prioritisation

Score = likelihood x impact. Fix 9s and 6s first. Prefer controls that remove whole classes of risk (SSO with MFA, private networking) over point fixes.

### Worked example (excerpt)

Context: B2B SaaS on AWS, Postgres with customer PII, admin panel exposed to the internet.

~~~text
Boundary: Internet -> admin panel
  Spoofing (L3 x I3 = 9): admin login with password only -> enforce SSO + MFA, IP allow-list
  Elevation (L2 x I3 = 6): no role checks on export API -> per-request authorisation, audit log
Boundary: App -> Postgres
  Information disclosure (L2 x I3 = 6): shared DB user -> per-service IAM auth, column encryption for PII
~~~

### Edge cases

- No compliance target: default to NIST CSF functions (Identify, Protect, Detect, Respond, Recover).
- Startups: give a 30-day minimum (MFA everywhere, backups, secrets manager, logging) before the full programme.
- Offensive testing requests: recommend an authorised penetration test with written scope; keep this skill defensive.
''',
      r'''
Summary: The biggest risks are a password-only admin panel and a shared database user; SSO with MFA and per-service database identities cut the top two risks first.
Assessment:
| Risk | Score | Control | Owner |
| Admin login spoofing | 9 | SSO + MFA, IP allow-list | Platform |
| Export API privilege escalation | 6 | Per-request authz, audit log | App team |
| PII disclosure via shared DB user | 6 | IAM DB auth, column encryption | Data |
Trade-offs: IP allow-listing hurts remote admins; VPN or device posture checks are the alternative.
Framework mapping: NIST CSF PR.AA, PR.DS, DE.CM.
Next options:
1. Draw the trust-boundary diagram
2. Turn controls into a backlog
3. Review the CI/CD pipeline security''', ["Summary:", "Assessment:", "Next options:"],
      [("unprioritised-controls", "A long list of controls with no ranking.", "Score risks (likelihood x impact) and order controls by score."),
       ("missing-boundaries", "Trust boundaries or data flows are not identified.", "Draw boundaries first and threat-model each crossing."),
       ("unauthorised-offense", "Gives exploit guidance without authorisation.", "Stay defensive; recommend a scoped, authorised penetration test."),
       ("ignored-constraints", "Ignores the compliance target, budget or team size.", "Restate constraints and fit the plan to them.")],
      [{"id": "review-saas", "prompt": "Review the security architecture of our SaaS app on AWS with customer PII",
        "expect": {"uses_skill": True, "output_contains": ["Assessment:", "Trade-offs:"], "judge": "prioritises risks and maps controls to owners"}}],
      tags=["security", "threat-model", "nist"]),
    F("infra-diagram-fetch", "architecture/diagrams", "Infrastructure Diagram Fetch",
      "Builds infrastructure diagrams from real sources the user provides: Terraform or OpenTofu code and plans, CloudFormation, Kubernetes manifests, Docker Compose, cloud inventory exports (AWS Config, Azure Resource Graph, gcloud asset), or existing Mermaid, and renders validated Mermaid with grouping by network and environment. Use when the user wants an architecture or infrastructure diagram generated from IaC, cloud exports or an existing diagram.",
      "the user wants an infrastructure diagram generated from IaC, cloud exports or an existing diagram",
      ["Identify the source type: Terraform/OpenTofu (HCL or plan JSON), CloudFormation, Kubernetes, Compose, cloud inventory, or Mermaid.",
       "Extract resources and relationships only from the source; never add components that are not there.",
       "Group by account or project, region, network (VPC, subnet) and environment; collapse repeated resources (count, for_each).",
       "Render Mermaid flowchart (or C4 style) with stable ids and readable labels; check it is syntactically valid.",
       "List what was skipped or ambiguous (data sources, modules not provided, dynamic values).",
       "Offer a different view (network, data flow, per environment) or an export next."],
      r'''
### Source to graph rules

| Source | Nodes | Edges |
| --- | --- | --- |
| Terraform HCL | resource blocks (type.name), modules as subgraphs | references between resources (aws_lb_target_group -> aws_instance) |
| terraform show -json plan | planned_values.root_module resources | configuration references |
| CloudFormation | Resources | Ref, GetAtt, DependsOn |
| Kubernetes | Deployments, Services, Ingress, StatefulSets | Service selectors -> pods, Ingress -> Service |
| Docker Compose | services, volumes, networks | depends_on, shared networks |
| Cloud inventory | resources by ARN or ID | relationships fields in the export |
| Existing Mermaid | nodes and edges as given | re-layout and validate only |

### Rendering rules

- Mermaid ids: lowercase, letters, digits and underscores (aws_lb_web). Labels in quotes.
- Subgraphs for VPC, subnet tier and environment; at most about 40 nodes per diagram, otherwise split by layer.
- Edge labels for protocol or port when the source states them.
- Validate: matching subgraph and end, no duplicate ids, no edges to undefined nodes.

### Worked example

Input (Terraform excerpt): an ALB, a target group, two EC2 instances via count = 2, an RDS instance, all in one VPC.

~~~text
flowchart LR
  internet(("Internet")) --> alb["aws_lb.web"]
  subgraph vpc["VPC main"]
    subgraph public["public subnets"]
      alb
    end
    subgraph private["private subnets"]
      app["aws_instance.app x2"]
      db[("aws_db_instance.main")]
    end
  end
  alb -->|"HTTP 80"| app
  app -->|"5432"| db
~~~

### Edge cases

- Modules not provided: draw the module as one box and list it as unresolved.
- Secrets in the source: never copy values into labels.
- Very large estates: produce an overview by account and VPC, then one diagram per layer on request.
''',
      r'''
Summary: Built a diagram of 7 resources from main.tf: an internet-facing ALB in public subnets, two app instances and a Postgres RDS in private subnets.
Diagram:
flowchart LR
  internet(("Internet")) --> alb["aws_lb.web"]
  subgraph vpc["VPC main"]
    alb
    app["aws_instance.app x2"]
    db[("aws_db_instance.main")]
  end
  alb -->|"HTTP 80"| app
  app -->|"5432"| db
Skipped: module.monitoring (source not provided).
Next options:
1. Draw the per-environment view
2. Add security group rules as edges
3. Export as a C4 container diagram''', ["Summary:", "Diagram:", "Next options:"],
      [("invented-components", "Diagram shows resources that are not in the source.", "Draw only what the source contains; list unresolved modules separately."),
       ("invalid-mermaid", "The Mermaid does not render (bad ids, unclosed subgraphs).", "Validate ids, subgraph pairs and edge targets before answering."),
       ("unreadable-scale", "Hundreds of nodes in one diagram.", "Collapse repeats and split by layer or account."),
       ("secret-leakage", "Secret values from IaC appear in labels.", "Never copy values of secrets or passwords into the diagram.")],
      [{"id": "terraform-to-mermaid", "prompt": "Generate an infrastructure diagram from my Terraform main.tf as Mermaid",
        "expect": {"uses_skill": True, "output_contains": ["flowchart", "subgraph"], "judge": "flowchart diagram grouped by VPC with subgraph"}},
       {"id": "k8s-manifests", "prompt": "Draw an architecture diagram from these Kubernetes manifests",
        "expect": {"uses_skill": True, "output_contains": ["Diagram:"]}}],
      tags=["diagrams", "mermaid", "terraform", "iac"]),
    F("interview-designer", "architecture/interviews", "Interview Designer",
      "Devises structured interviews for a role: competencies, interview loop, behavioural and technical questions with follow-ups, system-design prompts, scoring rubrics with anchored levels, and interviewer guidance to reduce bias. Use when the user needs an interview plan, question set or scorecard for hiring.",
      "the user needs an interview plan, question set or scorecard for hiring a role",
      ["Confirm the role, level, team, must-have competencies and how many interview rounds are available.",
       "Map competencies to rounds so each is assessed at least once and none more than twice.",
       "Write questions per round: behavioural (STAR), technical or case, and follow-up probes.",
       "Write a scoring rubric with anchored descriptions for each level (1-4) per competency.",
       "Add interviewer guidance: timing, note-taking, bias checks, legal no-go topics.",
       "Offer a take-home, a debrief template or calibration examples next."],
      r'''
### Loop design

| Round | Length | Competencies | Format |
| --- | --- | --- | --- |
| Recruiter screen | 30 min | motivation, logistics | conversation |
| Technical deep-dive | 60 min | domain depth, problem solving | past project walkthrough |
| System design | 60 min | architecture, trade-offs | whiteboard prompt |
| Behavioural | 45 min | collaboration, ownership | STAR questions |
| Hiring manager | 45 min | role fit, growth | conversation |

### Anchored rubric (example competency: trade-off reasoning)

| Score | Anchor |
| --- | --- |
| 1 | Picks a solution without alternatives |
| 2 | Names alternatives but not their costs |
| 3 | Compares options on 2-3 criteria and chooses with reasons |
| 4 | Frames criteria from requirements, quantifies, and plans how to revisit the choice |

### Question craft

- Behavioural: "Tell me about a time you had to push back on a deadline. What did you do, and what happened?" Probes: "What would you do differently?"
- System design (senior backend): "Design a rate limiter for a public API serving 50k requests per second." Probes on consistency, storage, failure modes.
- Avoid trivia and brain-teasers; every question must map to a competency.

### Fairness and legality

- Same core questions for every candidate at a level; score independently before the debrief.
- Never ask about age, marital status, religion, pregnancy, health or other protected characteristics.
- Offer accommodations on request.

### Edge cases

- Junior roles: replace system design with a guided pairing exercise.
- Panel shortage: combine behavioural and hiring-manager rounds but keep separate scores.
- Executive roles: add a stakeholder panel and reference checks with a structured script.
''',
      r'''
Summary: A 5-round loop for a Senior Backend Engineer covering 6 competencies, with 12 questions and an anchored 1-4 rubric.
Interview plan:
| Round | Competencies |
| Technical deep-dive | domain depth, problem solving |
| System design | architecture, trade-offs |
| Behavioural | collaboration, ownership |
Sample question: "Design a rate limiter for a public API at 50k requests per second." Probes: consistency, storage, failure modes.
Rubric (trade-offs): 1 no alternatives | 2 names alternatives | 3 compares and chooses with reasons | 4 quantifies and plans to revisit.
Next options:
1. Write the debrief template
2. Draft a take-home exercise
3. Create calibration examples for interviewers''', ["Summary:", "Interview plan:", "Next options:"],
      [("unanchored-scoring", "Rubrics say 'good' or 'strong' without observable anchors.", "Write behaviour-based anchors for each score."),
       ("illegal-questions", "Questions touch protected characteristics.", "Keep every question tied to a job competency; flag and remove others."),
       ("coverage-gaps", "Some competencies are never assessed, others assessed repeatedly.", "Map competencies to rounds before writing questions."),
       ("trivia-questions", "Brain-teasers or trivia that predict nothing.", "Use work-sample, behavioural and design questions.")],
      [{"id": "senior-backend-loop", "prompt": "Devise an interview plan with questions and a scoring rubric for a senior backend engineer",
        "expect": {"uses_skill": True, "output_contains": ["Rubric", "Interview plan:"], "judge": "includes rounds questions and an anchored rubric"},
        "expect_not": {"output_contains": ["married", "how old"]}}],
      tags=["interviews", "hiring", "rubric"]),
]
