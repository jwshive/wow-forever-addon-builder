#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify repository structure, licensing, links, and public-content boundaries."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skill" / "wow-forever-addon-builder"
REQUIRED = (
    "LICENSE", "NOTICE", "DCO", "LICENSING.md", "THIRD_PARTY_NOTICES.md",
    "CONTRIBUTING.md", "SECURITY.md", "CODE_OF_CONDUCT.md", "CHANGELOG.md", "VERSION",
)
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
LINK = re.compile(r"\[[^\]]+\]\((?!https?://|mailto:|#)([^)#]+)(?:#[^)]+)?\)")
PRIVATE_MARKERS = (
    "Mc" + "Awesome",
    "C:" + "\\Users\\",
    "D:" + "\\Projects\\",
    "F:" + "\\World of Warcraft",
)


def main() -> int:
    errors: list[str] = []
    for name in REQUIRED:
        if not (ROOT / name).is_file():
            errors.append(f"missing required repository file: {name}")
    if not (SKILL / "SKILL.md").is_file():
        errors.append("missing canonical SKILL.md")
    version_path = ROOT / "VERSION"
    if version_path.is_file() and not SEMVER.fullmatch(version_path.read_text(encoding="utf-8").strip()):
        errors.append("VERSION is not numeric Semantic Versioning")

    for path in ROOT.rglob("*"):
        if ".git" in path.parts or not path.is_file() or path.suffix.lower() not in {".md", ".py", ".yml", ".yaml", ".txt"}:
            continue
        text = path.read_text(encoding="utf-8", errors="strict")
        for marker in PRIVATE_MARKERS:
            if marker in text:
                errors.append(f"private marker {marker!r} in {path.relative_to(ROOT)}")
        if path.suffix.lower() == ".md":
            for target in LINK.findall(text):
                resolved = (path.parent / target).resolve()
                try:
                    resolved.relative_to(ROOT)
                except ValueError:
                    errors.append(f"relative link escapes repository in {path.relative_to(ROOT)}: {target}")
                    continue
                if not resolved.exists():
                    errors.append(f"broken relative link in {path.relative_to(ROOT)}: {target}")

    try:
        object_format = subprocess.run(
            ["git", "rev-parse", "--show-object-format"], cwd=ROOT,
            check=True, capture_output=True, text=True,
        ).stdout.strip()
        if object_format != "sha256":
            errors.append(f"repository object format is {object_format!r}, expected 'sha256'")
    except (OSError, subprocess.CalledProcessError) as exc:
        errors.append(f"could not determine Git object format: {exc}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("OK: repository structure, licensing, links, and SHA-256 object format")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
