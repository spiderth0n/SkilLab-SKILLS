"""The audit-log Sentinel skill: local, append-only, redacted, hash-chained JSONL logs."""

import importlib.util
import json
import os
import socket
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/sentinel/security/audit-log/scripts/audit_log.py"


def load():
    spec = importlib.util.spec_from_file_location("skillab_audit_log", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_audit_log_is_a_sentinel_security_skill(manifest):
    s = next(s for s in manifest["skills"] if s["id"] == "audit-log")
    assert (s["tier"], s["category"], s["origin"]) == ("sentinel", "security", "original")
    assert SCRIPT.is_file()
    if os.name != "nt":
        assert os.access(SCRIPT, os.X_OK)


def test_records_events_redacts_and_verifies(tmp_path, monkeypatch):
    al = load()
    monkeypatch.delenv("SKILLAB_AUDIT_LOG", raising=False)
    for ev, skill, outcome in (("routing_decision", "cold-email", "ok"), ("malskill_verdict", "cold-email", "safe"),
                               ("skill_execution", "cold-email", "healed"), ("heal_attempt", "cold-email", "format_loss"),
                               ("heal_outcome", "cold-email", "healed")):
        al.record(ev, source="test", skill=skill, outcome=outcome, directory=tmp_path)
    al.record("skill_execution", skill="x", directory=tmp_path,
              details={"api_key": "abc123", "note": "token=s3cr3tvalue and ghp_abcdefghijklmnopqrstuvwxyz0123",
                       "nested": {"password": "hunter2"}})
    raw = (tmp_path / "audit.jsonl").read_text(encoding="utf-8")
    assert "abc123" not in raw and "s3cr3tvalue" not in raw and "ghp_abcdef" not in raw and "hunter2" not in raw
    rows = al.query(directory=tmp_path)
    assert [r["seq"] for r in rows] == [1, 2, 3, 4, 5, 6]
    assert len(al.query(event="heal_attempt", directory=tmp_path)) == 1
    assert len(al.query(skill="cold-email", directory=tmp_path)) == 5
    assert al.verify(tmp_path)["ok"]
    assert al.export(rows, "csv").splitlines()[0].startswith("seq,ts,event")
    assert json.loads(al.export(rows, "json"))[0]["event"] == "routing_decision"


def test_tampering_is_detected(tmp_path):
    al = load()
    for i in range(3):
        al.record("other", skill="s%d" % i, directory=tmp_path)
    p = tmp_path / "audit.jsonl"
    lines = p.read_text(encoding="utf-8").splitlines()
    p.write_text("\n".join([lines[0], lines[2]]) + "\n", encoding="utf-8")
    res = al.verify(tmp_path)
    assert not res["ok"] and res["problems"]


def test_rotation_and_off_switch(tmp_path, monkeypatch):
    al = load()
    monkeypatch.setenv("SKILLAB_AUDIT_MAX_BYTES", "300")
    for i in range(6):
        al.record("skill_execution", skill="s%d" % i, directory=tmp_path)
    assert list(tmp_path.glob("audit-*.jsonl"))
    assert al.verify(tmp_path)["ok"]
    monkeypatch.setenv("SKILLAB_AUDIT_LOG", "off")
    assert al.record("other", directory=tmp_path) is None


def test_default_location_is_per_user_and_no_network(tmp_path, monkeypatch):
    al = load()
    monkeypatch.delenv("SKILLAB_AUDIT_LOG_DIR", raising=False)
    assert al.log_dir().parts[-2:] == ("skillab", "audit")
    monkeypatch.setenv("SKILLAB_AUDIT_LOG_DIR", str(tmp_path / "custom"))
    assert al.log_dir() == tmp_path / "custom"
    src = SCRIPT.read_text(encoding="utf-8")
    assert "import socket" not in src and "urllib" not in src and "http" not in src.replace("https", "")

    def boom(*a, **k):
        raise AssertionError("network used")

    monkeypatch.setattr(socket, "socket", boom)
    monkeypatch.setattr(socket, "create_connection", boom)
    al.record("routing_decision", directory=tmp_path)
    assert al.verify(tmp_path)["ok"]


