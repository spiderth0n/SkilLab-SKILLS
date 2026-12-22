"""Runs only when SkilLab-hub and SkilLab-test are installed (the ecosystem CI job installs them from GitHub)."""

import pytest

FLAGSHIPS = [
    "skills/handy/productivity/meeting-summarization",
    "skills/coding/python/python-engineering",
    "skills/architecture/security/security-architecture",
    "skills/sentinel/meta/self-expanding-healer",
]


def test_hub_lint_flagships(root):
    lint = pytest.importorskip("skillab_hub.lint")
    for path in FLAGSHIPS:
        report = lint.lint_path(root / path)
        issues = getattr(report, "issues", report)
        errors = [i for i in issues if str(getattr(i, "code", "")).startswith("E")]
        assert not errors, (path, errors)


def test_fake_model_run_flagships(root):
    pytest.importorskip("skillab_test")
    pytest.importorskip("skillab_hub")
    import ecosystem_check

    assert ecosystem_check.main(FLAGSHIPS) == 0
