"""GitHub issues for malicious flags, and the one nightly report issue.

Malicious flag: its OWN issue, separate from the nightly report, assigned to and @mentioning the owner (spiderth0n)
so GitHub mobile notifies him. Deduplicated by skill + content hash: if an OPEN issue already carries the marker
`skillab-malskill-flag skill=<name> sha256=<hash>`, a comment is added instead of a new issue.
Skills already in quarantine are not re-issued; they are listed in the report.
"""

from __future__ import annotations

import re
from urllib.parse import quote

OWNER = "spiderth0n"
FLAG_LABEL = "malskill-flag"
REPORT_LABEL = "nightly-report"
ABUSE = "https://github.com/contact/report-abuse"
MARKER_RE = re.compile(r"skillab-malskill-flag skill=(\S+) sha256=([0-9a-f]{6,64})")


def marker(skill: str, sha: str) -> str:
    return "<!-- skillab-malskill-flag skill=%s sha256=%s -->" % (skill.replace(" ", "_"), sha)


def abuse_link(repo: str | None) -> str:
    """GitHub's abuse-report form. GitHub documents no URL parameter that pre-fills the repo, so the link is the form
    itself and the repo URL is written next to it for pasting."""
    return ABUSE + ("?content_url=" + quote("https://github.com/" + repo, safe="") if repo else "")


def plain_reason(scan: dict) -> str:
    bits = [scan.get("reason") or "MalSkill judged this skill malicious."]
    cats = []
    for f in scan.get("findings") or []:
        label = f.get("category_label") or f.get("category")
        if label and label not in cats:
            cats.append(label)
    if cats:
        bits.append("What MalSkill saw: " + ", ".join(cats).lower() + ".")
    return " ".join(bits)


def flag_body(flag: dict) -> str:
    repo = flag.get("source_repo") or ""
    lines = [
        "@%s a skill was flagged as **malicious** by MalSkill." % OWNER,
        "",
        "- **Skill:** `%s`" % flag["skill"],
        "- **Why:** %s" % plain_reason(flag["scan"]),
        "- **Risk score:** %s/100 (verdict: %s)" % (flag["scan"].get("score", "?"), flag["scan"].get("verdict", "?")),
        "- **Source repo:** %s" % (("https://github.com/" + repo) if repo else "original to SkilLab-SKILLS"),
        "- **Found by:** %s" % flag.get("origin", "nightly sweep"),
        "- **Content hash:** `%s`" % flag["sha256"],
        "- **Report abuse to GitHub:** %s%s" % (ABUSE, (" (repo to report: https://github.com/%s)" % repo) if repo else ""),
        "",
        "Nothing was imported or changed. Review it, and use MalSkill's Fix it flow if it is in the library.",
        "",
        marker(flag["skill"], flag["sha256"]),
    ]
    return "\n".join(lines)


class IssueTracker:
    def __init__(self, gh, dry_run: bool = False) -> None:
        self.gh = gh
        self.dry_run = dry_run
        self._open: list[dict] | None = None
        self.actions: list[dict] = []

    def open_issues(self) -> list[dict]:
        if self._open is None:
            self._open = list(self.gh.open_issues())
        return self._open

    def find_flag(self, skill: str, sha: str) -> dict | None:
        want = (skill.replace(" ", "_"), sha)
        for issue in self.open_issues():
            for m in MARKER_RE.finditer(issue.get("body") or ""):
                if (m.group(1), m.group(2)) == want:
                    return issue
        return None

    def flag(self, flag: dict) -> dict:
        """Open the skill's own issue, or comment on the open one for the same skill and hash."""
        existing = self.find_flag(flag["skill"], flag["sha256"])
        if existing:
            body = ("@%s MalSkill flagged `%s` again (same content hash `%s`) during %s. Still open for review."
                    % (OWNER, flag["skill"], flag["sha256"], flag.get("origin", "the nightly run")))
            if not self.dry_run:
                self.gh.comment(existing["number"], body)
            act = {"action": "commented", "issue": existing.get("html_url") or "#%s" % existing["number"], **flag}
        else:
            title = "MalSkill: malicious skill flagged: %s" % flag["skill"]
            url = "(dry run: not opened)"
            if not self.dry_run:
                issue = self.gh.create_issue(title, flag_body(flag), [FLAG_LABEL])
                self.gh.assign(issue["number"], [OWNER])
                self.open_issues().append(issue)
                url = issue.get("html_url") or "#%s" % issue.get("number")
            act = {"action": "opened", "issue": url, **flag}
        self.actions.append(act)
        return act

    def report(self, title: str, body: str) -> str:
        if self.dry_run:
            return "(dry run: report issue not opened)"
        issue = self.gh.create_issue(title, body, [REPORT_LABEL])
        return issue.get("html_url") or "#%s" % issue.get("number")
