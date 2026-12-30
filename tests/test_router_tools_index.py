import copy
import json
import subprocess
import sys
import urllib.error

import build_router_tools_index as idx
import pytest
import yaml

A = "a" * 40
B = "b" * 40
C = "c" * 40


def sample():
    return {
        "schema_version": 1, "server": "skillab-router", "count": 1,
        "tools": [{"name": "sample_tool", "description": "Sample", "inputSchema": {"type": "object"},
                   "parity": {"http": {"mcp": "POST /mcp", "dedicated": []},
                              "cli": {"mcp": "skillab-router mcp --once sample_tool --args JSON", "dedicated": []}}}],
    }


@pytest.fixture
def remote(monkeypatch):
    state = {"head": A, "data": {A: sample()}}

    def get(url):
        sha = url.split("/")[-2]
        if sha not in state["data"]:
            raise urllib.error.HTTPError(url, 404, "not found", {}, None)
        return json.dumps(state["data"][sha]).encode()

    monkeypatch.setattr(idx, "remote_head", lambda: state["head"])
    monkeypatch.setattr(idx, "_get", get)
    return state


def run(root, *args):
    return idx.main(["--root", str(root), *args])


def test_generate_read_and_detect_drift(tmp_path, remote, capsys):
    assert run(tmp_path, "--check") == 1
    assert run(tmp_path) == 0
    assert run(tmp_path, "--check") == 0
    data = idx.load_index(tmp_path)
    assert data["source"]["commit"] == A
    assert data["tools"] == [{"name": "sample_tool", "pointer": "/tools/0"}]
    assert "do not edit" in (tmp_path / idx.DOC).read_text(encoding="utf-8").lower()

    capsys.readouterr()
    assert run(tmp_path, "--show", "--json") == 0
    assert json.loads(capsys.readouterr().out) == data
    assert run(tmp_path, "--show", "--live", "--json") == 0
    assert json.loads(capsys.readouterr().out)["tools"][0]["description"] == "Sample"

    for rel in (idx.INDEX, idx.DOC):
        path = tmp_path / rel
        original = path.read_text(encoding="utf-8")
        path.write_text(original + " ", encoding="utf-8")
        assert run(tmp_path, "--check") == 1
        assert run(tmp_path) == 0


def test_schema_only_changes_additions_and_removals_refresh(tmp_path, remote):
    assert run(tmp_path) == 0
    changed = copy.deepcopy(remote["data"][A])
    changed["tools"][0]["inputSchema"] = {"type": "object", "properties": {"x": {"type": "string"}}}
    remote["data"][B] = changed
    remote["head"] = B
    assert run(tmp_path, "--check") == 1
    assert run(tmp_path) == 0
    assert idx.load_index(tmp_path)["source"]["commit"] == B

    changed = copy.deepcopy(changed)
    changed["tools"] = [{"name": "another_tool", "description": "Another", "inputSchema": {}}]
    remote["data"][C] = changed
    remote["head"] = C
    assert run(tmp_path, "--check") == 1
    assert run(tmp_path) == 0
    assert [t["name"] for t in idx.load_index(tmp_path)["tools"]] == ["another_tool"]


def test_unrelated_router_commit_keeps_index_stable(tmp_path, remote):
    assert run(tmp_path) == 0
    before = (tmp_path / idx.INDEX).read_bytes()
    remote["data"][B] = sample()
    remote["head"] = B
    assert run(tmp_path, "--check") == 0
    assert run(tmp_path) == 0
    assert (tmp_path / idx.INDEX).read_bytes() == before

    data = idx.load_index(tmp_path)
    data["source"]["commit"] = C
    (tmp_path / idx.INDEX).write_text(json.dumps(data), encoding="utf-8")
    assert run(tmp_path, "--check") == 1
    assert run(tmp_path) == 0
    assert idx.load_index(tmp_path)["source"]["commit"] == B


def test_failed_or_invalid_source_does_not_overwrite(tmp_path, remote, monkeypatch):
    assert run(tmp_path) == 0
    before = {rel: (tmp_path / rel).read_bytes() for rel in (idx.INDEX, idx.DOC)}
    remote["data"][A]["count"] = 2
    assert run(tmp_path) == 2

    def fail(url):
        raise urllib.error.URLError("offline")

    monkeypatch.setattr(idx, "_get", fail)
    assert run(tmp_path, "--check") == 2
    assert before == {rel: (tmp_path / rel).read_bytes() for rel in before}


def git(path, *args):
    return subprocess.run(["git", "-C", str(path), *args], check=True, capture_output=True, text=True).stdout.strip()


def test_local_router_checkout(tmp_path):
    router = tmp_path / "router"
    router.mkdir()
    git(router, "init", "-q")
    git(router, "config", "user.name", "Replin Dev")
    git(router, "config", "user.email", "dev@example.com")
    (router / idx.MANIFEST).write_text(json.dumps(sample()), encoding="utf-8")
    git(router, "add", ".")
    git(router, "commit", "-qm", "manifest")
    out = tmp_path / "skills"
    out.mkdir()
    assert run(out, "--router-dir", str(router)) == 0
    assert idx.load_index(out)["source"]["commit"] == git(router, "rev-parse", "HEAD")
    assert run(out, "--router-dir", str(router), "--check") == 0

    changed = sample()
    changed["tools"][0]["description"] = "Uncommitted"
    (router / idx.MANIFEST).write_text(json.dumps(changed), encoding="utf-8")
    assert run(out, "--router-dir", str(router)) == 2


def test_committed_index_is_consistent_and_is_not_a_skill(root, manifest):
    data = idx.load_index(root)
    assert data["generated"] is True
    assert data["tool_count"] == len(data["tools"])
    assert idx.SHA.fullmatch(data["source"]["commit"])
    assert data["source"]["branch"] == "SkilLab-Router-V1"
    doc = (root / idx.DOC).read_text(encoding="utf-8")
    assert data["source"]["commit"] in doc
    rows = [line for line in doc.splitlines() if line.startswith("| " + chr(96))]
    assert [line.split(chr(96))[1] for line in rows] == [t["name"] for t in data["tools"]]
    assert not (root / "catalog" / "SKILL.md").exists()
    paths = {s["path"] for s in manifest["skills"]}
    assert idx.INDEX not in paths and "catalog" not in paths
    r = subprocess.run([sys.executable, str(root / "tools" / "build_router_tools_index.py"), "--show", "--json"],
                       capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout) == data


def test_workflow_uses_only_builtin_token_and_v1(root):
    text = (root / ".github" / "workflows" / "router-tools-index.yml").read_text(encoding="utf-8")
    wf = yaml.safe_load(text)
    triggers = wf.get("on", wf.get(True))  # PyYAML reads bare "on" as True
    assert {"schedule", "workflow_dispatch", "push", "pull_request"} <= set(triggers)
    assert "secrets." not in text
    assert wf["permissions"] == {"contents": "read"}
    refresh = wf["jobs"]["refresh"]
    assert refresh["permissions"] == {"contents": "write"}
    assert refresh["steps"][0]["with"] == {"ref": "SkilLab-SKILLS-V1", "token": "$" + "{{ github.token }}"}
    script = refresh["steps"][-1]["run"]
    assert "branch=SkilLab-SKILLS-V1" in script
    assert "--force" not in script
    assert "drift-check" in wf["jobs"]
