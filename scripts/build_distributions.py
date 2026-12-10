#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Build deterministic OpenAI and Anthropic skill distributions."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path, PurePosixPath


PROJECT = "wow-forever-addon-builder"
REQUIRED_LEGAL = ("LICENSE", "NOTICE", "THIRD_PARTY_NOTICES.md")
EPOCH = (1980, 1, 1, 0, 0, 0)
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def collect(root: Path, vendor: str) -> dict[str, bytes]:
    skill = root / "skill" / PROJECT
    if not (skill / "SKILL.md").is_file():
        raise ValueError("canonical SKILL.md is missing")
    files: dict[str, bytes] = {}
    for path in sorted(skill.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"symlink is not allowed: {path}")
        if not path.is_file():
            continue
        relative = path.relative_to(skill).as_posix()
        if vendor == "anthropic" and relative.startswith("agents/"):
            continue
        files[f"{PROJECT}/{relative}"] = path.read_bytes()
    for name in REQUIRED_LEGAL:
        source = root / name
        if not source.is_file():
            raise ValueError(f"required legal file is missing: {name}")
        files[f"{PROJECT}/{name}"] = source.read_bytes()
    return files


def write_zip(path: Path, files: dict[str, bytes], vendor: str, version: str) -> None:
    manifest = {
        "format": 1,
        "project": PROJECT,
        "vendor": vendor,
        "version": version,
        "files": {name: digest(data) for name, data in sorted(files.items())},
    }
    package = dict(files)
    package[f"{PROJECT}/MANIFEST.json"] = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in sorted(package.items()):
            pure = PurePosixPath(name)
            if pure.is_absolute() or ".." in pure.parts:
                raise ValueError(f"unsafe archive path: {name}")
            info = zipfile.ZipInfo(name, EPOCH)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            info.create_system = 3
            archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv or sys.argv[1:])
    root = args.root.resolve()
    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    if not SEMVER.fullmatch(version):
        raise SystemExit("VERSION must be numeric MAJOR.MINOR.PATCH")
    args.output.mkdir(parents=True, exist_ok=True)
    shared: dict[str, str] | None = None
    archives: list[Path] = []
    for vendor in ("openai", "anthropic"):
        files = collect(root, vendor)
        common = {name: digest(data) for name, data in files.items() if "/agents/" not in name}
        if shared is None:
            shared = common
        elif common != shared:
            raise SystemExit("shared skill files differ between vendor packages")
        archive = args.output / f"{PROJECT}-{vendor}-v{version}.zip"
        write_zip(archive, files, vendor, version)
        archives.append(archive)
    checksum = args.output / "SHA256SUMS"
    checksum.write_text("".join(f"{digest(path.read_bytes())}  {path.name}\n" for path in archives), encoding="utf-8", newline="\n")
    for path in archives + [checksum]:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
