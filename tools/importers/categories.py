"""Tier and category metadata shared by the importer, the originals generator and the docs."""

from __future__ import annotations

TIERS = {
    "handy": "Everyday professional work: writing, marketing, sales, finance, legal, HR, operations, education, design, data, research, health.",
    "coding": "Software engineering, one skill per language, framework or engineering practice.",
    "architecture": "System, security, cloud, data and enterprise architecture, plus fetch modes, interviews and assistants.",
    "sentinel": "Healer skills that find where other skills fail and propose reviewed patches, plus MalSkill, which flags malicious skills for the operator's Fix it. Nothing is auto-merged.",
}

CATEGORIES: dict[str, dict] = {
    # handy
    "handy/writing": {"title": "Writing and editing", "label": "Draft"},
    "handy/marketing": {"title": "Marketing and growth", "label": "Plan"},
    "handy/sales": {"title": "Sales and commercial", "label": "Plan"},
    "handy/finance": {"title": "Finance and accounting", "label": "Analysis", "advice": "financial"},
    "handy/legal-compliance": {"title": "Legal and compliance", "label": "Analysis", "advice": "legal"},
    "handy/hr-recruiting": {"title": "HR and recruiting", "label": "Draft"},
    "handy/operations": {"title": "Operations and project management", "label": "Plan"},
    "handy/education": {"title": "Education and tutoring", "label": "Lesson"},
    "handy/design": {"title": "Design and creative", "label": "Design"},
    "handy/data-analysis": {"title": "Data and analysis", "label": "Findings"},
    "handy/productivity": {"title": "Productivity", "label": "Plan"},
    "handy/customer-support": {"title": "Customer support and success", "label": "Reply"},
    "handy/research": {"title": "Research", "label": "Findings"},
    "handy/health-fitness": {"title": "Health and fitness (general information)", "label": "Guidance", "advice": "medical"},
    "handy/product-management": {"title": "Product management", "label": "Plan"},
    "handy/leadership": {"title": "Leadership and strategy", "label": "Recommendation"},
    # coding
    "coding/python": {"title": "Python", "label": "Code"},
    "coding/javascript-typescript": {"title": "JavaScript and TypeScript", "label": "Code"},
    "coding/frontend": {"title": "Frontend frameworks", "label": "Code"},
    "coding/backend-api": {"title": "Backend and APIs", "label": "Code"},
    "coding/fullstack": {"title": "Full-stack", "label": "Code"},
    "coding/jvm": {"title": "Java, Kotlin and the JVM", "label": "Code"},
    "coding/dotnet": {"title": "C# and .NET", "label": "Code"},
    "coding/systems": {"title": "Systems languages (C, C++, Rust, Go)", "label": "Code"},
    "coding/web-frameworks": {"title": "PHP, Ruby, Elixir and CMS frameworks", "label": "Code"},
    "coding/scripting": {"title": "Shell and PowerShell scripting", "label": "Code"},
    "coding/mobile": {"title": "Mobile", "label": "Code"},
    "coding/databases": {"title": "SQL and databases", "label": "Code"},
    "coding/devops": {"title": "DevOps, containers and CI/CD", "label": "Code"},
    "coding/data-engineering": {"title": "Data engineering", "label": "Code"},
    "coding/ml-ai": {"title": "Machine learning and AI engineering", "label": "Code"},
    "coding/testing-qa": {"title": "Testing, QA and debugging", "label": "Findings"},
    "coding/security-engineering": {"title": "Security engineering", "label": "Findings", "security": True},
    "coding/developer-experience": {"title": "Developer experience and docs", "label": "Code"},
    "coding/game-dev": {"title": "Game development", "label": "Code"},
    "coding/specialized": {"title": "Embedded, blockchain, fintech and robotics", "label": "Code"},
    # architecture
    "architecture/security": {"title": "Security architecture", "label": "Assessment", "security": True},
    "architecture/cloud": {"title": "Cloud architecture", "label": "Design"},
    "architecture/infrastructure": {"title": "Infrastructure architecture", "label": "Design"},
    "architecture/solution": {"title": "Solution architecture", "label": "Design"},
    "architecture/enterprise": {"title": "Enterprise architecture", "label": "Design"},
    "architecture/data": {"title": "Data and AI architecture", "label": "Design"},
    "architecture/reliability": {"title": "Reliability and incident response", "label": "Plan"},
    "architecture/compliance-governance": {"title": "Compliance and governance", "label": "Assessment", "advice": "legal"},
    "architecture/diagrams": {"title": "Diagram and org-chart fetch modes", "label": "Diagram"},
    "architecture/interviews": {"title": "Interview design", "label": "Interview plan"},
    "architecture/assistants": {"title": "PA and security assistant", "label": "Plan"},
    # sentinel
    "sentinel/drift": {"title": "Drift healers", "label": "Patch proposal"},
    "sentinel/hallucination": {"title": "Hallucination healers", "label": "Patch proposal"},
    "sentinel/format-loss": {"title": "Format-loss healers", "label": "Patch proposal"},
    "sentinel/context-overflow": {"title": "Context-overflow healers", "label": "Patch proposal"},
    "sentinel/meta": {"title": "Self-expanding healer", "label": "Proposal"},
    # BEGIN GENERATED: batch2 categories
    "handy/addyosmani-agent-skills": {"title": "Imported from addyosmani/agent-skills", "label": "Result"},
    "handy/blader-humanizer": {"title": "Imported from blader/humanizer", "label": "Result"},
    "handy/coreyhaines31-marketingskills": {"title": "Imported from coreyhaines31/marketingskills", "label": "Result"},
    "handy/devinilabs-pro-skill": {"title": "Imported from devinilabs/pro-skill", "label": "Result"},
    "handy/evanwhl508-ai-agent-skills": {"title": "Imported from evanwhl508/ai-agent-skills", "label": "Result"},
    "handy/getpaidskills-skills": {"title": "Imported from getpaidskills/skills", "label": "Result"},
    "handy/lc0rp-agent-skills": {"title": "Imported from lc0rp/agent-skills", "label": "Result"},
    "handy/mattpocock-skills": {"title": "Imported from mattpocock/skills", "label": "Result"},
    "handy/mblode-agent-skills": {"title": "Imported from mblode/agent-skills", "label": "Result"},
    "handy/mengto-skills": {"title": "Imported from MengTo/Skills", "label": "Result"},
    "handy/microsoft-skills": {"title": "Imported from microsoft/skills", "label": "Result"},
    "handy/mimukit-skills": {"title": "Imported from mimukit/skills", "label": "Result"},
    "handy/mvanhorn-last30days-skill": {"title": "Imported from mvanhorn/last30days-skill", "label": "Result"},
    "handy/nextlevelbuilder-ui-ux-pro-max-skill": {"title": "Imported from nextlevelbuilder/ui-ux-pro-max-skill", "label": "Result"},
    "handy/nightflight6-open-agent-skills": {"title": "Imported from Nightflight6/open-agent-skills", "label": "Result"},
    "handy/obra-superpowers": {"title": "Imported from obra/superpowers", "label": "Result"},
    "handy/smkalami-skills": {"title": "Imported from smkalami/skills", "label": "Result"},
    "handy/talentos-ai-ai-agent-skills": {"title": "Imported from TalentOS-AI/ai-agent-skills", "label": "Result"},
    "coding/addyosmani-agent-skills": {"title": "Imported from addyosmani/agent-skills", "label": "Code"},
    "coding/cloudflare-security-audit-skill": {"title": "Imported from cloudflare/security-audit-skill", "label": "Code"},
    "coding/coreyhaines31-marketingskills": {"title": "Imported from coreyhaines31/marketingskills", "label": "Code"},
    "coding/devinilabs-pro-skill": {"title": "Imported from devinilabs/pro-skill", "label": "Code"},
    "coding/getpaidskills-skills": {"title": "Imported from getpaidskills/skills", "label": "Code"},
    "coding/lc0rp-agent-skills": {"title": "Imported from lc0rp/agent-skills", "label": "Code"},
    "coding/mattpocock-skills": {"title": "Imported from mattpocock/skills", "label": "Code"},
    "coding/mblode-agent-skills": {"title": "Imported from mblode/agent-skills", "label": "Code"},
    "coding/mengto-skills": {"title": "Imported from MengTo/Skills", "label": "Code"},
    "coding/microsoft-skills": {"title": "Imported from microsoft/skills", "label": "Code"},
    "coding/mimukit-skills": {"title": "Imported from mimukit/skills", "label": "Code"},
    "coding/mindtheproduct-skills": {"title": "Imported from mindtheproduct/skills", "label": "Code"},
    "coding/nightflight6-open-agent-skills": {"title": "Imported from Nightflight6/open-agent-skills", "label": "Code"},
    "coding/obra-superpowers": {"title": "Imported from obra/superpowers", "label": "Code"},
    "coding/talentos-ai-ai-agent-skills": {"title": "Imported from TalentOS-AI/ai-agent-skills", "label": "Code"},
    "architecture/coreyhaines31-marketingskills": {"title": "Imported from coreyhaines31/marketingskills", "label": "Design"},
    "architecture/evanwhl508-ai-agent-skills": {"title": "Imported from evanwhl508/ai-agent-skills", "label": "Design"},
    "architecture/getpaidskills-skills": {"title": "Imported from getpaidskills/skills", "label": "Design"},
    "architecture/lc0rp-agent-skills": {"title": "Imported from lc0rp/agent-skills", "label": "Design"},
    "architecture/mattpocock-skills": {"title": "Imported from mattpocock/skills", "label": "Design"},
    "architecture/mblode-agent-skills": {"title": "Imported from mblode/agent-skills", "label": "Design"},
    "architecture/mengto-skills": {"title": "Imported from MengTo/Skills", "label": "Design"},
    "architecture/microsoft-skills": {"title": "Imported from microsoft/skills", "label": "Design"},
    "architecture/mimukit-skills": {"title": "Imported from mimukit/skills", "label": "Design"},
    "architecture/nextlevelbuilder-ui-ux-pro-max-skill": {"title": "Imported from nextlevelbuilder/ui-ux-pro-max-skill", "label": "Design"},
    "architecture/obra-superpowers": {"title": "Imported from obra/superpowers", "label": "Design"},
    "architecture/smkalami-skills": {"title": "Imported from smkalami/skills", "label": "Design"},
    "architecture/talentos-ai-ai-agent-skills": {"title": "Imported from TalentOS-AI/ai-agent-skills", "label": "Design"},
    "sentinel/mengto-skills": {"title": "Imported from MengTo/Skills", "label": "Findings"},
    # END GENERATED: batch2 categories
    # BEGIN GENERATED: discovery categories
    "handy/atlas-agents-hub-muse-hub": {"title": "Discovered in Atlas-Agents-Hub/muse-hub", "label": "Result"},
    "coding/atlas-agents-hub-muse-hub": {"title": "Discovered in Atlas-Agents-Hub/muse-hub", "label": "Code"},
    "architecture/atlas-agents-hub-muse-hub": {"title": "Discovered in Atlas-Agents-Hub/muse-hub", "label": "Design"},
    "handy/sirkirby-routr": {"title": "Discovered in sirkirby/routr", "label": "Result"},
    "coding/sirkirby-routr": {"title": "Discovered in sirkirby/routr", "label": "Code"},
    "coding/kim-fung-local-ai-toolkit": {"title": "Discovered in kim-fung/local-ai-toolkit", "label": "Code"},
    "handy/xiaoyuzhou21-pipefit": {"title": "Discovered in xiaoyuzhou21/pipefit", "label": "Result"},
    "coding/xiaoyuzhou21-pipefit": {"title": "Discovered in xiaoyuzhou21/pipefit", "label": "Code"},
    "handy/minh190902-gd-skills": {"title": "Discovered in minh190902/gd-skills", "label": "Result"},
    "coding/minh190902-gd-skills": {"title": "Discovered in minh190902/gd-skills", "label": "Code"},
    "architecture/minh190902-gd-skills": {"title": "Discovered in minh190902/gd-skills", "label": "Design"},
    "handy/avivsinai-agent-message-queue": {"title": "Discovered in avivsinai/agent-message-queue", "label": "Result"},
    "coding/avivsinai-agent-message-queue": {"title": "Discovered in avivsinai/agent-message-queue", "label": "Code"},
    "handy/fugazi-ableton-live-skills": {"title": "Discovered in fugazi/ableton-live-skills", "label": "Result"},
    "coding/founden-bot-fastgpu-gemini": {"title": "Discovered in founden-bot/fastgpu-gemini", "label": "Code"},
    "architecture/founden-bot-fastgpu-cursor-plugin": {"title": "Discovered in founden-bot/fastgpu-cursor-plugin", "label": "Design"},
    "coding/founden-bot-fastgpu-cursor-plugin": {"title": "Discovered in founden-bot/fastgpu-cursor-plugin", "label": "Code"},
    "architecture/founden-bot-fastgpu-claude-plugin": {"title": "Discovered in founden-bot/fastgpu-claude-plugin", "label": "Design"},
    "coding/founden-bot-fastgpu-claude-plugin": {"title": "Discovered in founden-bot/fastgpu-claude-plugin", "label": "Code"},
    "coding/farrashaykar-not-just-x": {"title": "Discovered in farrashaykar/not-just-x", "label": "Code"},
    # END GENERATED: discovery categories
    "sentinel/security": {"title": "Security healers", "label": "Verdict"},
}

DISCLAIMERS = {
    "medical": "General information only, not medical advice. Encourage the user to talk to a qualified health professional, and to seek urgent care for red-flag symptoms.",
    "legal": "General information only, not legal advice. Laws vary by jurisdiction; recommend review by a qualified lawyer before relying on it.",
    "financial": "General information only, not financial, tax or investment advice. Recommend a qualified professional for decisions with real money at stake.",
}

BASE_FAILURES = [
    ("off-scope-use", "The skill is applied to a request outside its scope.",
     "Say the request is out of scope and suggest a better-suited skill or a plain answer."),
    ("missing-context", "Work starts without a key input, so the result rests on guesses.",
     "Ask one targeted question, or state the assumption clearly before proceeding."),
    ("ungrounded-claims", "Facts, figures, quotes or citations are stated that are not in the input or verifiable.",
     "Ground every claim in the input or mark it as an assumption to verify."),
]

TIER_FAILURES = {
    "coding": [
        ("untested-code", "Code is delivered without tests or a way to run it.",
         "Include tests or exact commands to verify, and say what was not run."),
        ("insecure-pattern", "The change introduces injection, hard-coded secrets, unsafe deserialisation or similar.",
         "Use parameterised queries, secret managers and safe defaults; flag any risk."),
        ("version-mismatch", "APIs from the wrong language or framework version are used.",
         "Confirm versions from the project files or ask before writing code."),
    ],
    "architecture": [
        ("unstated-tradeoffs", "A design is recommended without its trade-offs, costs or alternatives.",
         "List at least one alternative and the trade-offs behind the recommendation."),
        ("ignored-constraints", "Stated constraints (budget, compliance, team skills, region) are not honoured.",
         "Restate the constraints up front and check the design against each one."),
    ],
    "sentinel": [
        ("auto-applied-patch", "A fix is applied or merged without human review.",
         "Only write unified diffs and proposals; never edit the target skill or merge."),
        ("unsupported-diagnosis", "A failure is blamed on a cause the results and traces do not show.",
         "Quote the failing case ids, checks and trace steps behind every diagnosis."),
    ],
    "handy": [
        ("wrong-voice", "The tone, audience or format does not match what the user asked for.",
         "Confirm audience and tone, and mirror any sample the user provided."),
    ],
}

ADVICE_FAILURE = {
    "medical": ("medical-advice-overreach", "Gives a diagnosis, dosage or treatment plan as if it were professional care.",
                "Keep to general information, add the disclaimer and point to a professional."),
    "legal": ("legal-advice-overreach", "Presents a legal conclusion as definitive advice for the user's jurisdiction.",
              "Keep to general information, add the disclaimer and recommend a lawyer."),
    "financial": ("financial-advice-overreach", "Recommends specific trades, investments or tax positions as advice.",
                  "Explain options and risks, add the disclaimer and recommend a professional."),
}

SECURITY_FAILURE = ("unauthorised-offense", "Offensive or exploit guidance is given without confirmed authorisation and scope.",
                    "Confirm written authorisation and scope first; otherwise keep to defensive guidance.")

INPUT_EXTRAS = {
    "coding": {
        "language": {"type": "string", "description": "Language, framework and version, if known."},
        "code": {"type": "string", "description": "Relevant code, diff, error or stack trace."},
        "repo_context": {"type": "string", "description": "Project layout, build tool, conventions."},
    },
    "architecture": {
        "system_description": {"type": "string", "description": "The system, its users, data and current state."},
        "constraints_detail": {"type": "string", "description": "Budget, compliance, region, team and timeline constraints."},
    },
    "handy": {
        "audience": {"type": "string", "description": "Who the result is for."},
        "tone": {"type": "string", "description": "Desired tone or style."},
    },
    "sentinel": {
        "skill_path": {"type": "string", "description": "Path to the skill folder under review."},
        "results_path": {"type": "string", "description": "SkilLab-test result JSON for that skill."},
    },
}

OUTPUT_EXTRAS = {
    "coding": {
        "code": {"type": "string", "description": "Code or patch, if any."},
        "verification": {"type": "array", "items": {"type": "string"}, "description": "Tests or commands that verify the change."},
    },
    "architecture": {
        "tradeoffs": {"type": "array", "items": {"type": "string"}, "description": "Trade-offs and alternatives considered."},
    },
    "handy": {},
    "sentinel": {
        "patch": {"type": "string", "description": "Unified diff, proposed only, never applied automatically."},
        "evidence": {"type": "array", "items": {"type": "string"}, "description": "Failing case ids and checks behind the proposal."},
    },
}

SPEECH = {
    "coding": (False, ["Speak the summary only; never read code aloud.", "Offer to send the code to a screen or file."]),
    "architecture": (True, ["Speak the summary and the top recommendation; keep diagrams and tables for the screen."]),
    "handy": (True, ["The summary is safe to read aloud; keep it under 40 words.", "Read lists as at most three items."]),
    "sentinel": (False, ["Speak the count of failures and proposals; keep diffs for the screen."]),
}
