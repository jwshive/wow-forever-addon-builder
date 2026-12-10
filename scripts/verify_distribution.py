#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify a generated skill distribution and its embedded manifest."""

from __future__ import annotations

import argparse
import glob
import hashlib
import json
import stat
import sys
import zipfile
from pathlib import Path, PurePosixPath


PROJECT = "wow-forever-addon-builder"
REQUIRED = {"SKILL.md", "LICENSE", "NOTICE", "THIRD_PARTY_NOTICES.md", "MANIFEST.json"}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify(path: Path) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    with zipfile.ZipFile(path) as archive:
        for info in archive.infolist():
            name = info.filename
            pure = PurePosixPath(name)
            if pure.is_absolute() or ".." in pure.parts or not pure.parts or pure.parts[0] != PROJECT:
                errors.append(f"unsafe or unexpected archive path: {name}")
            if name in seen:
                errors.append(f"duplicate archive member: {name}")
            seen.add(name)
            mode = info.external_attr >> 16
            if stat.S_ISLNK(mode):
                errors.append(f"symlink is not allowed: {name}")
            if info.date_time != (1980, 1, 1, 0, 0, 0):
                errors.append(f"non-deterministic timestamp: {name}")
        relative = {str(PurePosixPath(name).relative_to(PROJECT)) for name in seen if PurePosixPath(name).parts and PurePosixPath(name).parts[0] == PROJECT}
        for required in REQUIRED:
            if required not in relative:
                errors.append(f"missing required file: {required}")
        manifest_name = f"{PROJECT}/MANIFEST.json"
        if manifest_name in seen:
            manifest = json.loads(archive.read(manifest_name))
            expected = manifest.get("files", {})
            for name, wanted in expected.items():
                if name not in seen:
                    errors.append(f"manifest member missing from archive: {name}")
                elif sha256(archive.read(name)) != wanted:
                    errors.append(f"manifest checksum mismatch: {name}")
            actual = seen - {manifest_name}
            if set(expected) != actual:
                errors.append("manifest file list does not match archive members")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archives", nargs="+", type=Path)
    args = parser.parse_args(argv or sys.argv[1:])
    paths: list[Path] = []
    for path in args.archives:
        if path.exists():
            paths.append(path)
        elif any(character in str(path) for character in "*?["):
            paths.extend(Path(match) for match in glob.glob(str(path)))
        else:
            paths.append(path)
    if not paths:
        print("ERROR: no archives matched")
        return 1
    failed = False
    for path in paths:
        if not path.is_file():
            print(f"ERROR: archive does not exist: {path}")
            failed = True
            continue
        errors = verify(path)
        if errors:
            failed = True
            for error in errors:
                print(f"ERROR [{path.name}]: {error}")
        else:
            print(f"OK: {path}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
