"""The unknown-language handler reuses the Language Engine's scripts; the copies must stay the same."""
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "skills/handy/productivity/language-engine/scripts"
UNKNOWN = ROOT / "skills/handy/productivity/unknown-language-handler/scripts"


@pytest.mark.parametrize("name", ["language_engine.py", "lexicon.json", "translit.py"])
def test_unknown_language_handler_has_the_same_engine(name):
    assert (ENGINE / name).read_bytes() == (UNKNOWN / name).read_bytes()
