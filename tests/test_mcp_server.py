import json
import subprocess
import sys

import mcp_server


def test_tools_list():
    r = mcp_server.handle({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
    names = {t["name"] for t in r["result"]["tools"]}
    assert names == {"list_skills", "search_skills", "get_skill", "skill_scorecard", "skill_tuner", "route_request"}


def call(name, **args):
    r = mcp_server.handle({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": name, "arguments": args}})
    return json.loads(r["result"]["content"][0]["text"])


def test_route_examples():
    cases = {
        "draft an invoice for my client": "invoice-drafting",
        "summarize these meeting notes into action items": "meeting-summarization",
        "tailor my resume to this job posting": "resume-tailoring",
    }
    for request, expected in cases.items():
        ids = [m["id"] for m in call("route_request", request=request)["matches"]]
        assert expected in ids, (request, ids)


def test_list_and_get():
    out = call("list_skills", tier="sentinel")
    assert out["count"] == 31  # skill-scorecard + skill-tuner (sentinel meta) + 14 healers (13 + MalSkill) + audit-log (logging Sentinel) + skimmer (prompt skimming) + hallucination-guard (claim checks) + hallucination-fix (corrects or quarantines) + the four watching ones (rate-limit-guardian, pii-scrubber, drift-detector, cost-sentinel) + 7 imported skills tier_cues() sorts into sentinel
    skill = call("get_skill", id="invoice-drafting")
    assert skill["skill"]["tier"] == "handy"
    assert skill["skill_md"].startswith("---")


def test_errors():
    r = mcp_server.handle({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_skill", "arguments": {"id": "nope"}}})
    assert r["error"]["code"] == -32000
    assert mcp_server.handle({"jsonrpc": "2.0", "id": 4, "method": "bogus"})["error"]["code"] == -32601
    assert mcp_server.handle({"jsonrpc": "2.0", "method": "notifications/initialized"}) is None


def test_stdio_roundtrip(root):
    msgs = [{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "search_skills", "arguments": {"query": "terraform"}}}]
    p = subprocess.run([sys.executable, "tools/mcp_server.py"], cwd=root, input="\n".join(json.dumps(m) for m in msgs) + "\n",
                       capture_output=True, text=True, encoding="utf-8")
    lines = [json.loads(line) for line in p.stdout.splitlines()]
    assert [m["id"] for m in lines] == [1, 2]
    assert lines[0]["result"]["serverInfo"]["name"] == "skillab-skills"
    assert json.loads(lines[1]["result"]["content"][0]["text"])["matches"]


def test_replin_manifest_matches_tools(root):
    data = json.loads((root / "replin/sample-manifest.json").read_text(encoding="utf-8"))
    assert {t["name"] for t in data["tools"]} == {t["name"] for t in mcp_server.TOOLS}
