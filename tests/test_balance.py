"""The Balance skill's bundled script, and the numbers its SKILL.md quotes."""
import json
import re
import subprocess
import sys

FOLDER = "skills/architecture/solution/balance"


def run(root, tmp_path, *args):
    env = {"SKILLAB_BALANCE_CONFIG": str(tmp_path / "balance.json"), "PYTHONUTF8": "1"}
    import os

    env = {**{k: v for k, v in os.environ.items() if not k.startswith("SKILLAB_BALANCE")}, **env}
    return subprocess.run([sys.executable, str(root / FOLDER / "scripts/balance.py"), *args], cwd=root, env=env,
                          capture_output=True, text=True, encoding="utf-8")


def test_ids_are_looked_up_in_the_manifest(root, tmp_path):
    r = run(root, tmp_path, "check", "code-review", "docker-expert", "commit-craft", "invoice-drafting", "--json")
    rep = json.loads(r.stdout)
    assert r.returncode == 1 and rep["verdict"] == "refuse"
    assert rep["corrective_mix"]["remove"] == {"coding": 2} and rep["corrective_mix"]["add"] == {"architecture": 1, "sentinel": 1}
    assert run(root, tmp_path, "check", "no-such-skill").returncode == 2


def test_the_table_in_the_skill_matches_the_script(root, tmp_path):
    text = (root / FOLDER / "SKILL.md").read_text(encoding="utf-8")
    rows = re.findall(r"- (\d) of (\d) = \d+%: (\w+)", text)
    assert len(rows) == 7
    for top, n, verdict in rows:
        rest = int(n) - int(top)  # the other skills are spread over the other two main tiers
        mix = f"coding={top},handy={rest - rest // 2},architecture={rest // 2}"
        assert f"Verdict: {verdict}" in run(root, tmp_path, "check", "--mix", mix).stdout, mix
