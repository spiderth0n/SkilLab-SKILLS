"""Import the 2026-12 batch of MIT agent-skill repos and sort them into tiers with the Router's tier_cues().

Maintainers only; CI never runs this. Usage:
    python tools/importers/import_batch2.py --sources /path/to/clones --router /path/to/SkilLab-Router/src

The clones folder holds one checkout per upstream, named owner_repo (see SOURCES). Tiers are not hand-labelled:
each skill's name, folder and description go through skillab_router.classify.tier_cues() unchanged, and the tier
with the most cues wins (ties keep the classifier's order: coding, architecture, sentinel); no cue means handy.
The category is the source repo (skills/<tier>/<owner-repo>/<skill>). Duplicates are dropped by SHA-256 of the
upstream SKILL.md with line endings normalised and whitespace collapsed, against the existing library and across
the batch (first in sorted path order wins, so MengTo/Skills beats its devinilabs/pro-skill mirror).
Writes the skills, licenses/<owner>__<repo>-MIT.txt, licenses/PROVENANCE-batch2.json and the categories block.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import ROOT, SKILLS, use_from_description  # noqa: E402
from import_sources import agent_to_skill_body, describe, git_sha, sanitize, slug, split_fm, title_of  # noqa: E402
from license_files import folder_license_files, resolve_license  # noqa: E402

# dir name -> (repo, licence file, copyright holder as written in the LICENSE)
SOURCES = {
    "MengTo_Skills": ("MengTo/Skills", "LICENSE", "2026 Meng To"),
    "Nightflight6_open-agent-skills": ("Nightflight6/open-agent-skills", "LICENSE", "2026 Nightflight6"),
    "TalentOS-AI_ai-agent-skills": ("TalentOS-AI/ai-agent-skills", "LICENSE", "2026 Jimmy Wang"),
    "addyosmani_agent-skills": ("addyosmani/agent-skills", "LICENSE", "2025 Addy Osmani"),
    "blader_humanizer": ("blader/humanizer", "LICENSE", "2025 Siqi Chen"),
    "cloudflare_security-audit-skill": ("cloudflare/security-audit-skill", "LICENSE", "2025-2026 Cloudflare, Inc."),
    "coreyhaines31_marketingskills": ("coreyhaines31/marketingskills", "LICENSE", "2025 Corey Haines"),
    "devinilabs_pro-skill": ("devinilabs/pro-skill", "LICENSE", "2026 Meng To"),
    "evanwhl508_ai-agent-skills": ("evanwhl508/ai-agent-skills", "LICENSE", "2026 Evan Wong"),
    "getpaidskills_skills": ("getpaidskills/skills", "LICENSE", "2026 GetPaid Skills"),
    "lc0rp_agent-skills": ("lc0rp/agent-skills", "LICENSE", "2026 Luke (lc0rp)"),
    "mattpocock_skills": ("mattpocock/skills", "LICENSE", "2026 Matt Pocock"),
    "mblode_agent-skills": ("mblode/agent-skills", "LICENSE.md", "2026 Matthew Blode"),
    "microsoft_skills": ("microsoft/skills", "LICENSE", "Microsoft Corporation"),
    "mimukit_skills": ("mimukit/skills", "LICENSE", "2026 Mukitul Islam Mukit"),
    "mindtheproduct_skills": ("mindtheproduct/skills", "LICENSE", "2026 Mind the Product"),
    "mvanhorn_last30days-skill": ("mvanhorn/last30days-skill", "LICENSE", "2026 Matt Van Horn"),
    "nextlevelbuilder_ui-ux-pro-max-skill": ("nextlevelbuilder/ui-ux-pro-max-skill", "LICENSE", "2024 Next Level Builder"),
    "obra_superpowers": ("obra/superpowers", "LICENSE", "2025 Jesse Vincent"),
    "smkalami_skills": ("smkalami/skills", "LICENSE", "2026 Mostapha Kalami Heris"),
}
# Excluded with reasons (see ATTRIBUTIONS.md): the catalog repo copies no skills, and one folder is Apache-2.0.
SKIP_REPOS = {"thirtysix_awesome-agent-skills": "catalog only: links to third-party skills, many unlicensed"}
SKIP_PARTS = {("nextlevelbuilder_ui-ux-pro-max-skill", "ui-styling"): "Apache-2.0 sub-licence"}
LABELS = {"handy": "Result", "coding": "Code", "architecture": "Design", "sentinel": "Findings"}
BEGIN, END = "    # BEGIN GENERATED: batch2 categories\n", "    # END GENERATED: batch2 categories\n"


def norm_hash(text: str) -> str:
    return hashlib.sha256(re.sub(r"\s+", " ", text.replace("\r\n", "\n")).strip().encode("utf-8")).hexdigest()


def category_of(repo: str) -> str:
    return slug(repo.replace("/", "-"))


def pick_tier(tier_cues, text: str) -> tuple[str, dict]:
    cues = tier_cues(text)
    return (max(cues, key=cues.get) if cues else "handy"), cues


def plan(sources: Path, tier_cues) -> dict:
    ours = {category_of(v[0]) for v in SOURCES.values()}  # this batch's own folders, so reruns are idempotent
    library = [p for p in SKILLS.rglob("SKILL.md") if p.relative_to(SKILLS).parts[1] not in ours]
    existing_hash = {norm_hash(p.read_text(encoding="utf-8")) for p in library}
    taken = {p.parent.name for p in library}
    seen: dict[str, str] = {}
    out = {"skills": [], "duplicates": [], "skipped": []}
    for d in sorted(sources.iterdir()):
        if d.name in SKIP_REPOS:
            out["skipped"].append({"repo": d.name, "reason": SKIP_REPOS[d.name]})
            continue
        if d.name not in SOURCES:
            continue
        repo = SOURCES[d.name][0]
        for p in sorted(d.rglob("SKILL.md")):
            rel = p.relative_to(d)
            if ".git" in rel.parts:
                continue
            reason = next((r for (k, part), r in SKIP_PARTS.items() if k == d.name and part in rel.parts), None)
            if reason:
                out["skipped"].append({"repo": repo, "path": rel.as_posix(), "reason": reason})
                continue
            text = p.read_text(encoding="utf-8", errors="replace")
            h = norm_hash(text)
            if h in existing_hash or h in seen:
                out["duplicates"].append({"repo": repo, "path": rel.as_posix(), "sha256": h,
                                          "duplicate_of": "existing library" if h in existing_hash else seen[h]})
                continue
            seen[h] = "%s/%s" % (repo, rel.as_posix())
            fm, body = split_fm(text)
            name = str(fm.get("name") or p.parent.name)
            desc = str(fm.get("description") or "").strip()
            tier, cues = pick_tier(tier_cues, "%s %s %s" % (name, p.parent.name.replace("-", " "), desc))
            sid = slug(name) or slug(p.parent.name)
            if sid in taken:
                owner = slug(repo.split("/")[0])
                sid = sid[: 63 - len(owner)].rstrip("-") + "-" + owner
            sid = sid[:61].rstrip("-")
            n = 2
            base = sid
            while sid in taken:
                sid, n = "%s-%d" % (base, n), n + 1
            taken.add(sid)
            out["skills"].append({"dir": d.name, "repo": repo, "path": rel.as_posix(), "id": sid, "tier": tier,
                                  "category": category_of(repo), "tier_cues": cues, "sha256": h, "name": name,
                                  "description": desc, "body": body})
    return out


def write_categories(used: set[tuple[str, str]]) -> None:
    path = Path(__file__).parent / "categories.py"
    text = path.read_text(encoding="utf-8")
    block = BEGIN + "".join('    "%s/%s": {"title": "Imported from %s", "label": "%s"},\n' % (t, c, r, LABELS[t])
                            for t, c, r in sorted(used, key=lambda x: (list(LABELS).index(x[0]), x[1]))) + END
    if BEGIN in text:
        text = text[:text.index(BEGIN)] + block + text[text.index(END) + len(END):]
    else:
        anchor = '    "sentinel/meta":'
        i = text.index("\n", text.index(anchor)) + 1
        text = text[:i] + block + text[i:]
    path.write_text(text, encoding="utf-8", newline="\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sources", required=True, type=Path)
    ap.add_argument("--router", required=True, type=Path, help="SkilLab-Router src folder (for tier_cues)")
    ap.add_argument("--reject", default="", help="file with skill ids to leave out (failed lint or validation)")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    sys.path.insert(0, str(args.router))
    from skillab_router.classify import tier_cues

    p = plan(args.sources, tier_cues)
    rejects = set(Path(args.reject).read_text().split()) if args.reject else set()
    keep = [s for s in p["skills"] if s["id"] not in rejects]
    tiers: dict[str, int] = {}
    for s in keep:
        tiers[s["tier"]] = tiers.get(s["tier"], 0) + 1
    print("candidates %d, duplicates %d, rejected %d, importing %d: %s" % (
        len(p["skills"]), len(p["duplicates"]), len(p["skills"]) - len(keep), len(keep), tiers))
    if args.dry_run:
        return 0
    used = {(s["tier"], s["category"], s["repo"]) for s in keep}
    write_categories(used)
    import importlib

    import categories
    import common
    importlib.reload(categories)
    common.CATEGORIES.update(categories.CATEGORIES)
    shas = {d: git_sha(args.sources / d) for d in SOURCES if (args.sources / d).is_dir()}
    lic = ROOT / "licenses"
    for d, (repo, lic_file, _) in SOURCES.items():
        if any(s["dir"] == d for s in keep):
            (lic / ("%s-MIT.txt" % repo.replace("/", "__"))).write_text(
                (args.sources / d / lic_file).read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    log = []
    for s in keep:
        repo, _, holder = SOURCES[s["dir"]]
        upstream = args.sources / s["dir"]
        skill_license, own_license = resolve_license(upstream, upstream / s["path"], "MIT")
        sha = shas[s["dir"]]
        folder = str(Path(s["path"]).parent.as_posix())
        url = "https://github.com/%s/tree/%s/%s" % (repo, sha, folder)
        desc = s["description"]
        use = use_from_description(desc) if desc else "the user needs %s" % title_of(s["id"]).lower()
        spec = {"id": s["id"], "tier": s["tier"], "category": s["category"], "title": title_of(s["id"]),
                "description": desc or describe(use), "use": use, "guidance": agent_to_skill_body(sanitize(s["body"])),
                "origin": "imported", "license": skill_license,
                "source": {"repo": repo, "url": url, "path": s["path"], "commit": sha[:12], "license": skill_license,
                           "author": holder},
                "tags": [s["category"]]}
        dest = common.write_skill(spec)
        src_dir = args.sources / s["dir"] / folder
        extra = []
        for f in folder_license_files(src_dir):  # per-skill licence files travel with the skill
            shutil.copyfile(f, dest / ("UPSTREAM-" + f.name if f.suffix else "UPSTREAM-%s.txt" % f.name))
            extra.append(f.name)
        shared = lic / ("%s-%s.txt" % (repo.replace("/", "__"), skill_license))
        if own_license and not shared.exists():
            shutil.copyfile(own_license, shared)
        log.append({"id": s["id"], "path": dest.relative_to(ROOT).as_posix(), "tier": s["tier"], "tier_cues": s["tier_cues"],
                    "source_repo": repo, "source_path": s["path"], "commit": sha, "license": skill_license,
                    "copyright": "Copyright (c) %s" % holder, "sha256_upstream": s["sha256"],
                    "license_text": "licenses/%s-%s.txt" % (repo.replace("/", "__"), skill_license), "skill_license_files": extra})
    (lic / "PROVENANCE-batch2.json").write_text(json.dumps({
        "classifier": "skillab_router.classify.tier_cues (unchanged); argmax of cues, handy when none",
        "dedupe": "sha256 of upstream SKILL.md, CRLF->LF, whitespace collapsed, stripped",
        "imported": log, "duplicates": p["duplicates"], "skipped": p["skipped"], "rejected": sorted(rejects)},
        indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print("wrote %d skills" % len(log))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
