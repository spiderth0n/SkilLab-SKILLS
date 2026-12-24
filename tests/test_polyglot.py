"""The Polyglot skill's bundled script: offline language detection and the standardized prompt."""
import json
import subprocess
import sys


def run(root, *args):
    script = root / "skills/handy/productivity/polyglot/scripts/polyglot.py"
    r = subprocess.run([sys.executable, str(script), *args], cwd=root, capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


def test_detect(root):
    assert run(root, "detect", "कृपया मुझे एक ईमेल लिखने में मदद करें")["code"] == "hi"
    assert run(root, "detect", "¿Puedes revisar mi función de Python?")["code"] == "es"
    assert run(root, "detect", "Write a cold email to a new sales lead")["code"] == "en"


def test_prepare_uses_skimmer_and_keeps_code(root):
    r = run(root, "prepare", "Hola, ¿puedes revisar `parse_v2`? Gracias", "--english", "Hello, could you please review it? Thanks")
    assert r["ok"] and "Hello" in r["removed"]
    assert r["standardized"] == "review it? (keep exactly: `parse_v2`)"
    assert r["confirmation"].startswith("Esto es lo que voy a usar:")
    assert run(root, "prepare", "Escribe un correo para mi cliente")["ok"] is False  # no translation given: nothing is invented
