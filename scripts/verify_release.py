#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify that a stable release tag matches the repository release contract."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag")
    args = parser.parse_args(argv or sys.argv[1:])
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if args.tag != f"v{version}":
        raise SystemExit(f"release tag {args.tag!r} does not match VERSION {version!r}")
    match = re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", version)
    if not match or int(match.group(1)) < 1:
        raise SystemExit("public releases require a stable version with major >= 1")
    tag_commit = git("rev-list", "-n", "1", args.tag)
    head = git("rev-parse", "HEAD")
    if tag_commit != head:
        raise SystemExit("checked-out commit does not match the release tag")
    subprocess.run(["git", "merge-base", "--is-ancestor", head, "origin/main"], cwd=ROOT, check=True)
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if not re.search(rf"^## \[{re.escape(version)}\](?:\s+-\s+\d{{4}}-\d{{2}}-\d{{2}})?\s*$", changelog, re.MULTILINE):
        raise SystemExit(f"CHANGELOG.md has no section for {version}")
    print(f"OK: {args.tag} matches VERSION, CHANGELOG.md, HEAD, and origin/main")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
