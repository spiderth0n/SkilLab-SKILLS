"""Identify and resolve the licence of an individual imported skill."""

from __future__ import annotations

import re
from pathlib import Path

LICENSE_NAME = re.compile(r"^(?:upstream-)?(?:licen[cs]e|copying)(?:$|[._-].*)", re.I)
SHORT = {
    "mit": "MIT",
    "mit license": "MIT",
    "apache-2.0": "Apache-2.0",
    "apache 2.0": "Apache-2.0",
    "cc0-1.0": "CC0-1.0",
    "cc0 1.0 universal": "CC0-1.0",
}


def detect_license(text: str) -> str | None:
    """Return the SPDX id of a supported licence text, or None if it is unknown or ambiguous."""
    t = " ".join(text.lstrip("\ufeff").lower().split())
    short = SHORT.get(t.strip("# "))
    if short:
        return short
    found = set()
    if re.search(r"apache license,?\s+version 2\.0", t):
        found.add("Apache-2.0")
    if "permission is hereby granted, free of charge" in t and "the software is provided" in t:
        found.add("MIT")
    if "cc0 1.0 universal" in t:
        found.add("CC0-1.0")
    if re.search(r"gnu (?:affero |lesser )?general public license", t):
        return None
    return found.pop() if len(found) == 1 else None


def folder_license_files(folder: Path) -> list[Path]:
    """Licence files directly inside a skill folder, including the UPSTREAM- copies made by batch imports."""
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.iterdir() if LICENSE_NAME.match(p.name) and (p.is_file() or p.is_symlink()))


def resolve_license(clone: Path, skill_file: Path, default: str) -> tuple[str, Path | None]:
    """A skill's own licence overrides its source repository's licence; unknown licences are rejected."""
    folder = skill_file.parent
    if folder == clone:
        return default, None  # the root licence belongs to the whole source repository
    files = folder_license_files(folder)
    if not files:
        return default, None
    found = set()
    for p in files:
        if p.is_symlink():
            raise ValueError(f"skill licence file is a symlink: {p}")
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            raise ValueError(f"cannot read skill licence file {p}") from exc
        lic = detect_license(text)
        if lic is None:
            raise ValueError(f"unsupported or ambiguous skill licence in {p}")
        found.add(lic)
    if len(found) != 1:
        raise ValueError(f"conflicting skill licences in {folder}: {', '.join(sorted(found))}")
    return found.pop(), files[0]
