"""Re-create the imported skills from pinned upstream checkouts.

Maintainers only; CI never runs this. Usage:
    python tools/importers/import_sources.py --sources /path/to/clones

The clones folder holds one checkout per upstream, named owner_repo (see SOURCES).
Only sources whose licence allows redistribution are listed. Every imported skill
records its upstream repo, file, commit, licence and author.
"""

from __future__ import annotations

import argparse
import csv
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import ROOT, agent_to_skill, use_from_description, write_skill  # noqa: E402
from license_files import resolve_license  # noqa: E402

SOURCES = {
    "volt": {"repo": "VoltAgent/awesome-claude-code-subagents", "license": "MIT", "author": "VoltAgent and contributors",
             "license_file": "LICENSE"},
    "alireza": {"repo": "alirezarezvani/claude-skills", "license": "MIT", "author": "Alireza Rezvani and contributors",
                "license_file": "LICENSE"},
    "fabric": {"repo": "danielmiessler/fabric", "license": "MIT", "author": "Daniel Miessler and contributors",
               "license_file": "LICENSE"},
    "cursorrules": {"repo": "PatrickJS/awesome-cursorrules", "license": "CC0-1.0", "author": "PatrickJS and contributors",
                    "license_file": "LICENSE"},
    "chatgpt": {"repo": "f/awesome-chatgpt-prompts", "license": "CC0-1.0", "author": "Fatih Kadir Akin and contributors",
                "license_file": "LICENSE-CC0"},
    "anthropic": {"repo": "anthropics/skills", "license": "Apache-2.0", "author": "Anthropic, PBC",
                  "license_file": "skills/brand-guidelines/LICENSE.txt"},
}
FM = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
DROP_SECTIONS = re.compile(r"communication protocol|integration with other agents|progress tracking|delivery notification|"
                           r"context (manager|query)|team coordination|related skills|installation|tool suite", re.I)
REF_DIR = r"(?:scripts|references|reference|assets|resources|templates|examples|docs|data|agents|commands|skills)"
PATH_RE = re.compile(r"(?:\.{1,2}/)*" + REF_DIR + r"/[\w./-]+")
LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
ACRONYMS = {"api", "ai", "ml", "sql", "ui", "ux", "seo", "aeo", "cro", "prd", "llm", "mcp", "ios", "gml", "cuda", "css",
            "dbt", "ab", "cto", "ceo", "cfo", "coo", "cmo", "cpo", "chro", "ciso", "gdpr", "ccpa", "hipaa", "iso", "soc2",
            "nis2", "dora", "cmmc", "cra", "capa", "qms", "isms", "mdr", "fda", "rag", "i18n", "cli", "dx", "sre", "aws",
            "gcp", "m365", "7s", "stride", "rfp", "saas", "eu", "qa", "e2e", "bdd", "hal", "stm32", "ros2", "rest",
            "vscode", "abp", "aspnet", "json", "pr", "loe", "cpp", "php", "ad", "jvm", "ci", "cd", "it", "nlp", "secops",
            "iso27001", "iso13485", "iso42001", "arkts", "harmonyos", "latex", "ssdls", "devsecops", "appsec", "ktor"}
SPECIAL_TITLES = {"ma-playbook": "M&A Playbook", "csharp-engineering": "C# Engineering", "dotnet-core-expert": ".NET Core Expert",
                  "dotnet-framework-48": ".NET Framework 4.8 Expert", "powershell-51-expert": "PowerShell 5.1 Expert",
                  "powershell-7-expert": "PowerShell 7 Expert", "nodejs-engineering": "Node.js Engineering",
                  "nextjs-developer": "Next.js Developer", "modern-cpp": "Modern C++", "javascript-pro": "JavaScript Pro",
                  "typescript-pro": "TypeScript Pro", "graphql-architect": "GraphQL Architect", "go-engineering": "Go Engineering",
                  "fastapi-developer": "FastAPI Developer", "postgres-pro": "PostgreSQL Pro", "mlops-engineer": "MLOps Engineer",
                  "devops-engineer": "DevOps Engineer", "linkedin-content": "LinkedIn Content", "linkedin-profile-optimizer": "LinkedIn Profile Optimizer",
                  "wordpress-master": "WordPress Master", "github-actions-workflows": "GitHub Actions Workflows"}


def title_of(slug: str) -> str:
    if slug in SPECIAL_TITLES:
        return SPECIAL_TITLES[slug]
    return " ".join(w.upper() if w in ACRONYMS else w.capitalize() for w in slug.split("-"))


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:64].strip("-")


def git_sha(path: Path) -> str:
    return subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()


def split_fm(text: str) -> tuple[dict, str]:
    m = FM.match(text.replace("\r\n", "\n"))
    if not m:
        return {}, text
    try:
        data = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        data = {}
    return (data if isinstance(data, dict) else {}), text[m.end():]


def sanitize(body: str) -> str:
    """Normalise upstream Markdown so it is self-contained inside our skill folder."""
    out, skip_level, in_code = [], None, False
    for line in body.replace("\r\n", "\n").split("\n"):
        if line.lstrip().startswith(("~~~", "\x60\x60\x60")):
            in_code = not in_code
            if skip_level is None:
                out.append(line)
            continue
        if not in_code:
            m = re.match(r"^(#{1,6})\s+(.*)", line)
            if m:
                level = len(m.group(1))
                if skip_level is not None and level <= skip_level:
                    skip_level = None
                if skip_level is None and DROP_SECTIONS.search(m.group(2)):
                    skip_level = level
                    continue
                if skip_level is None:
                    heading = m.group(2).strip()
                    if re.fullmatch(r"example output", heading, re.I):
                        heading = "Upstream example output"
                    line = "#" * min(6, level + 2) + " " + heading
        if skip_level is not None:
            continue
        out.append(line)
    text = "\n".join(out)
    text = LINK_RE.sub(lambda m: m.group(0) if "://" in m.group(2) or m.group(2).startswith(("#", "mailto:")) else m.group(1), text)
    text = PATH_RE.sub(lambda m: "the upstream file " + m.group(0).rstrip("/.").rsplit("/", 1)[-1], text)
    text = re.sub(r"\bTODO\b", "to-do", text)
    text = re.sub(r"\bTBD\b", "to be decided", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def agent_to_skill_body(text: str) -> str:
    """Upstream agent prompts become skill instructions: drop agent-only phrasing in prose lines."""
    return agent_to_skill(text)


PARTICIPLES = {
    "written": "Writes", "drafted": "Drafts", "rewritten": "Rewrites", "summarized": "Summarizes", "summarised": "Summarises",
    "analysed": "Analyses", "analyzed": "Analyzes", "checked": "Checks", "converted": "Converts", "explained": "Explains",
    "reviewed": "Reviews", "translated": "Translates", "improved": "Improves", "fixed": "Fixes", "turned": "Turns",
    "compared": "Compares", "planned": "Plans", "assessed": "Assesses", "evaluated": "Evaluates", "sorted": "Sorts",
    "broken": "Breaks", "grouped": "Groups", "pulled": "Pulls", "distilled": "Distils", "listed": "Lists", "rated": "Rates",
    "generated": "Generates", "proofread": "Proofreads", "applied": "Applies", "designed": "Designs", "outlined": "Outlines",
    "kept": "Keeps", "described": "Describes", "drawn": "Draws", "built": "Builds", "identified": "Identifies",
    "managed": "Manages", "found": "Finds", "tested": "Tests", "suggested": "Suggests", "produced": "Produces",
}


def gerund(verb: str) -> str:
    base = verb
    if re.search(r"(ch|sh|x|ss)es$", verb):
        base = verb[:-2]
    elif verb.endswith("ies"):
        base = verb[:-3] + "y"
    elif verb.endswith("s") and not verb.endswith("ss"):
        base = verb[:-1]
    if base.endswith("e") and not base.endswith("ee"):
        base = base[:-1]
    return base + "ing"


def describe(use: str) -> str:
    """First sentence of a description, written from the skill's side, from a curated use phrase."""
    m = re.match(r"(?:the )?user (wants|needs|is|asks|works)\s+(.*)", use.strip().rstrip("."), re.I)
    if m:
        verb, rest = m.group(1).lower(), m.group(2)
        if verb in ("wants", "needs"):
            pm = re.match(r"(.*?)\s+(%s)\b(.*)$" % "|".join(PARTICIPLES), rest)
            text = ("%s %s%s" % (PARTICIPLES[pm.group(2)], pm.group(1), pm.group(3))) if pm else "Delivers " + rest
        elif verb == "is":
            text = "Guides " + rest
        elif verb == "asks":
            text = "Answers " + rest
        else:
            text = "Supports work " + rest
    else:
        m = re.match(r"(?:the )?user (\w+)\s+(.*)", use.strip().rstrip("."), re.I)
        text = ("Guides %s %s" % (gerund(m.group(1)), m.group(2))) if m else "Supports " + use
    return text + ", with expert guidance and a structured result."


def load_curation() -> list[dict]:
    rows = []
    for line in (Path(__file__).parent / "curation.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        parts += [""] * (5 - len(parts))
        src, name, tc, sid, use = parts[:5]
        tier, cat = tc.split("/")
        rows.append({"src": src, "name": name, "tier": tier, "category": cat, "id": sid, "use": use})
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sources", required=True, type=Path)
    args = ap.parse_args()
    S = args.sources
    dirs = {k: S / v["repo"].replace("/", "_") for k, v in SOURCES.items()}
    shas = {k: git_sha(d) for k, d in dirs.items()}
    prompts = {}
    with open(dirs["chatgpt"] / "prompts.csv", encoding="utf-8") as f:
        csv.field_size_limit(10**8)
        for row in csv.DictReader(f):
            prompts.setdefault(row["act"].strip(), row)
    alireza = {}
    for p in sorted(dirs["alireza"].rglob("SKILL.md")):
        rel = p.relative_to(dirs["alireza"])
        if rel.parts[0].startswith(".") or "templates" in rel.parts:
            continue
        d, b = split_fm(p.read_text(encoding="utf-8"))
        alireza.setdefault(str(d.get("name") or p.parent.name), (p, d, b))
    volt = {}
    for p in sorted((dirs["volt"] / "categories").rglob("*.md")):
        d, b = split_fm(p.read_text(encoding="utf-8"))
        if d.get("name"):
            volt[str(d["name"])] = (p, d, b)

    written = []
    for row in load_curation():
        src = row["src"]
        meta = SOURCES[src]
        copy_dir = None
        if src == "volt":
            p, d, body = volt[row["name"]]
            desc = str(d.get("description", ""))
        elif src == "alireza":
            p, d, body = alireza[row["name"]]
            desc = str(d.get("description", ""))
        elif src == "anthropic":
            p = dirs["anthropic"] / "skills" / row["name"] / "SKILL.md"
            d, body = split_fm(p.read_text(encoding="utf-8"))
            desc = str(d.get("description", ""))
            copy_dir = p.parent
        elif src == "fabric":
            p = dirs["fabric"] / "data" / "patterns" / row["name"] / "system.md"
            body = p.read_text(encoding="utf-8")
            body = re.sub(r"\n#+\s*INPUT\b.*\Z", "", body, flags=re.S)
            body = re.sub(r"\nINPUT:\s*\Z", "", body.rstrip())
            desc = ""
        elif src == "cursorrules":
            want = re.sub(r"-cursorrules-prompt-fil.*$|-cursorrules-pro.*$", "", row["name"])
            p = next(q for q in sorted((dirs["cursorrules"] / "rules").glob("*.mdc"))
                     if re.sub(r"-cursorrules-prompt-fil.*$|-cursorrules-pro.*$", "", q.stem) == want)
            d, body = split_fm(p.read_text(encoding="utf-8"))
            desc = ""
        elif src == "chatgpt":
            p = dirs["chatgpt"] / "prompts.csv"
            r = prompts[row["name"]]
            body = r["prompt"]
            body = re.split(r"\bMy first (?:request|sentence|suggestion|question|command|task)\b", body)[0].strip()
            body = re.sub(r"^I want you to act as", "Act as", body, flags=re.I)
            body = re.sub(r"\bI will\b", "the user will", body)
            desc = ""
        lic, own_license = resolve_license(dirs[src], p, meta["license"])
        sid = row["id"] or slug(row["name"])
        title = row["name"] if src == "chatgpt" and not row["id"] else title_of(sid)
        use = row["use"]
        if not use:
            use = use_from_description(desc) if desc else "the user needs %s" % title.lower()
        if not desc:
            desc = describe(use)
        rel_path = p.relative_to(dirs[src]).as_posix()
        folder = rel_path if src in ("fabric", "chatgpt", "cursorrules", "volt") else str(Path(rel_path).parent.as_posix())
        url = "https://github.com/%s/blob/%s/%s" % (meta["repo"], shas[src], folder) if src != "anthropic" and src != "alireza" \
            else "https://github.com/%s/tree/%s/%s" % (meta["repo"], shas[src], folder)
        spec = {
            "id": sid, "tier": row["tier"], "category": row["category"], "title": title, "description": desc, "use": use,
            "guidance": body if src == "anthropic" else agent_to_skill_body(sanitize(body)), "origin": "imported", "license": lic,
            "copy_dir": copy_dir,
            "source": {"repo": meta["repo"], "url": url, "path": rel_path + ("#" + row["name"] if src == "chatgpt" else ""),
                       "commit": shas[src][:12], "license": lic, "author": meta["author"]},
            "tags": [src],
        }
        if src == "chatgpt" and r.get("contributor"):
            spec["source"]["author"] = "%s (prompt by %s)" % (meta["author"], r["contributor"].strip())
        dest = write_skill(spec)
        written.append(dest)
        if own_license:
            preserved = dest / own_license.name
            if not preserved.exists():
                shutil.copyfile(own_license, preserved)
            licenses_dir = ROOT / "licenses"
            licenses_dir.mkdir(exist_ok=True)
            shared = licenses_dir / ("%s-%s.txt" % (meta["repo"].replace("/", "__"), lic))
            if not shared.exists():
                shared.write_text(own_license.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    lic = ROOT / "licenses"
    lic.mkdir(exist_ok=True)
    for k, meta in SOURCES.items():
        target = lic / ("%s-%s.txt" % (meta["repo"].replace("/", "__"), meta["license"]))
        target.write_text((dirs[k] / meta["license_file"]).read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    print("imported %d skills" % len(written))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
