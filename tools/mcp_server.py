#!/usr/bin/env python3
"""Minimal MCP server (stdio, newline-delimited JSON-RPC 2.0) over the SkilLab-SKILLS manifest. Standard library only.

Tools: list_skills, search_skills, get_skill, route_request. route_request is a keyword preview of what the
SPEEK router will do with skills.manifest.json; it never runs a skill.

    python tools/mcp_server.py            # speak MCP on stdin/stdout
    python tools/mcp_server.py --once '{"name": "route_request", "arguments": {"request": "summarise my meeting notes"}}'
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "skills.manifest.json"
STOP = set("a an the and or of to in on for with my me i is are be it this that please can you could help want need".split())

TOOLS = [
    {"name": "list_skills", "description": "List skills, optionally filtered by tier and category.",
     "inputSchema": {"type": "object", "properties": {"tier": {"type": "string"}, "category": {"type": "string"}}}},
    {"name": "search_skills", "description": "Keyword search over skill names, descriptions and triggers.",
     "inputSchema": {"type": "object", "required": ["query"], "properties": {"query": {"type": "string"}, "limit": {"type": "integer"}}}},
    {"name": "get_skill", "description": "Return a skill's SKILL.md and structured definition by id.",
     "inputSchema": {"type": "object", "required": ["id"], "properties": {"id": {"type": "string"}}}},
    {"name": "route_request", "description": "Suggest the best skills for a natural-language request (keyword preview of SPEEK routing).",
     "inputSchema": {"type": "object", "required": ["request"], "properties": {"request": {"type": "string"}, "limit": {"type": "integer"}}}},
]


def words(text: str) -> set[str]:
    return {w[:6] for w in re.findall(r"[a-z0-9+#.]{2,}", text.lower()) if w not in STOP}


def load() -> list[dict]:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))["skills"]


def score(skill: dict, query: str) -> float:
    q = words(query)
    if not q:
        return 0.0
    name = words(skill["id"].replace("-", " ") + " " + skill["name"])
    desc = words(skill["description"])
    trig = words(" ".join(skill["triggers"]["positive"]))
    neg = words(" ".join(skill["triggers"]["negative"]))
    return 3 * len(q & name) + 2 * len(q & trig) + len(q & desc) - 0.5 * len(q & neg - trig - desc)


def call(name: str, args: dict) -> dict:
    skills = load()
    if name == "list_skills":
        rows = [s for s in skills if (not args.get("tier") or s["tier"] == args["tier"])
                and (not args.get("category") or s["category"] == args["category"])]
        return {"count": len(rows), "skills": [{"id": s["id"], "tier": s["tier"], "category": s["category"], "name": s["name"]} for s in rows]}
    if name in ("search_skills", "route_request"):
        query = args.get("query") or args.get("request") or ""
        limit = int(args.get("limit") or (5 if name == "search_skills" else 3))
        ranked = sorted(((score(s, query), s) for s in skills), key=lambda t: (-t[0], t[1]["id"]))
        hits = [{"id": s["id"], "path": s["path"], "score": sc, "description": s["description"], "speech_friendly": s["speech"]["friendly"]}
                for sc, s in ranked[:limit] if sc > 0]
        out = {"query": query, "matches": hits}
        out["next_options"] = (["get_skill %s to load it" % hits[0]["id"], "refine the request with more detail"] if hits
                               else ["rephrase the request", "list_skills to browse by tier"])
        return out
    if name == "get_skill":
        s = next((s for s in skills if s["id"] == args.get("id")), None)
        if not s:
            raise ValueError("no skill with id %r" % args.get("id"))
        return {"skill": s, "skill_md": (ROOT / s["path"] / "SKILL.md").read_text(encoding="utf-8")}
    raise ValueError("unknown tool %r" % name)


def handle(msg: dict) -> dict | None:
    mid, method = msg.get("id"), msg.get("method")
    try:
        if method == "initialize":
            result = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}},
                      "serverInfo": {"name": "skillab-skills", "version": "1.0.0"}}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            p = msg.get("params") or {}
            data = call(p.get("name", ""), p.get("arguments") or {})
            result = {"content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False)}]}
        elif method and method.startswith("notifications/"):
            return None
        else:
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": "method not found: %s" % method}}
    except Exception as exc:  # noqa: BLE001
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32000, "message": str(exc)}}
    return {"jsonrpc": "2.0", "id": mid, "result": result}


def main(argv: list[str] | None = None) -> int:
    # MCP over stdio is UTF-8; on Windows the pipes otherwise default to the locale code page (e.g. cp1252).
    for stream in (sys.stdin, sys.stdout):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["--once"]:
        req = json.loads(argv[1])
        print(json.dumps(call(req["name"], req.get("arguments") or {}), indent=2, ensure_ascii=False))
        return 0
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        reply = handle(msg)
        if reply is not None:
            sys.stdout.write(json.dumps(reply, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
