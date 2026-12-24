"""The Language Engine skill's bundled script. Its own tests are in SkilLab-Lingo, which also checks that this copy is identical."""
import json
import subprocess
import sys

import pytest

SCRIPT = "skills/handy/productivity/language-engine/scripts/language_engine.py"


def run(root, *args):
    r = subprocess.run([sys.executable, str(root / SCRIPT), *args], cwd=root, capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


@pytest.mark.parametrize("text, code, trimmed", [
    ("कृपया मेरे ग्राहक के लिए इनवॉइस बनाओ। धन्यवाद!", "hi", "मेरे ग्राहक के लिए इनवॉइस बनाओ।"),
    ("Hola, resume esta reunión. ¡Gracias!", "es", "resume esta reunión."),
    ("مرحبا، اكتب ملخص هذا الاجتماع. شكرا!", "ar", "اكتب ملخص هذا الاجتماع."),
])
def test_trims_without_translating(root, text, code, trimmed):
    r = run(root, "understand", text)
    assert r["language"]["code"] == code and r["trimmed"] == trimmed
    assert all(k["text"] in text for k in r["keywords"])


def test_a_language_it_does_not_support(root):
    assert run(root, "understand", "请给我的客户写一封邮件")["ok"] is False
