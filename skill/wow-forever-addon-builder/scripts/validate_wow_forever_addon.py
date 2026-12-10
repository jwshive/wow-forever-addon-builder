#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Validate a World of Warcraft: Forever addon or mixed repository."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path, PurePosixPath
from typing import Iterable


SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
METADATA = re.compile(r"^##\s*([^:]+):\s*(.*?)\s*$")
SAVED_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
SECRET_PATTERNS = (
    re.compile(r"(?i)(api[_-]?key|token|password|secret)\s*[:=]\s*['\"][^'\"]{8,}"),
    re.compile(r"gh[opsu]_[A-Za-z0-9]{20,}"),
)
LOCAL_PATH_PATTERNS = (
    re.compile(r"(?i)\b[A-Z]:\\Users\\[^\\\s]+"),
    re.compile(r"/home/[^/\s]+"),
    re.compile(r"/Users/[^/\s]+"),
)


@dataclass(frozen=True)
class Diagnostic:
    level: str
    code: str
    message: str
    path: str | None = None


class Validator:
    def __init__(self, root: Path, expected_interface: str | None = None) -> None:
        self.root = root.resolve()
        self.expected_interface = expected_interface
        self.diagnostics: list[Diagnostic] = []

    def add(self, level: str, code: str, message: str, path: Path | None = None) -> None:
        relative = None
        if path is not None:
            try:
                relative = path.resolve().relative_to(self.root).as_posix()
            except ValueError:
                relative = str(path)
        self.diagnostics.append(Diagnostic(level, code, message, relative))

    def run(self) -> list[Diagnostic]:
        if not self.root.exists():
            self.add("error", "root.missing", "The supplied path does not exist.")
            return self.diagnostics
        self._check_tree_safety()
        toc_files = sorted(self.root.rglob("*.toc"))
        if not toc_files:
            self.add("error", "toc.missing", "No addon TOC manifest was found.")
            return self.diagnostics
        for toc in toc_files:
            self._check_toc(toc)
        self._check_lua(toc_files)
        return self.diagnostics

    def _check_tree_safety(self) -> None:
        for path in self.root.rglob("*"):
            if path.is_symlink():
                self.add("error", "tree.symlink", "Unexpected symlink; review it explicitly.", path)
                continue
            try:
                path.relative_to(self.root)
            except ValueError:
                self.add("error", "tree.escape", "Path escapes the validation root.", path)
            if path.is_file() and path.suffix.lower() in {".lua", ".xml", ".toc", ".md", ".yml", ".yaml", ".json"}:
                try:
                    text = path.read_text(encoding="utf-8", errors="strict")
                except UnicodeDecodeError:
                    self.add("warning", "text.encoding", "Text file is not valid UTF-8.", path)
                    continue
                for pattern in SECRET_PATTERNS:
                    if pattern.search(text):
                        self.add("error", "content.secret", "Possible credential or secret in source.", path)
                        break
                for pattern in LOCAL_PATH_PATTERNS:
                    if pattern.search(text):
                        self.add("warning", "content.local-path", "Machine-specific user path in source.", path)
                        break

    def _check_toc(self, toc: Path) -> None:
        try:
            lines = toc.read_text(encoding="utf-8-sig").splitlines()
        except UnicodeDecodeError:
            self.add("error", "toc.encoding", "TOC must be UTF-8 compatible.", toc)
            return

        metadata: dict[str, str] = {}
        files: list[str] = []
        for raw in lines:
            line = raw.strip()
            if not line or line.startswith("#") and not line.startswith("##"):
                continue
            match = METADATA.match(raw)
            if match:
                metadata[match.group(1).strip().lower()] = match.group(2).strip()
            elif not line.startswith("##"):
                files.append(line.replace("\\", "/"))

        interface = metadata.get("interface")
        if not interface or not interface.isdigit():
            self.add("error", "toc.interface", "TOC requires one numeric Interface value.", toc)
        elif self.expected_interface and interface != self.expected_interface:
            self.add("error", "toc.interface-mismatch", f"Interface {interface} does not match verified target {self.expected_interface}.", toc)

        version = metadata.get("version")
        if not version or not SEMVER.fullmatch(version):
            self.add("error", "toc.version", "TOC Version must be numeric MAJOR.MINOR.PATCH.", toc)

        title = metadata.get("title")
        if not title:
            self.add("warning", "toc.title", "TOC has no Title metadata.", toc)

        for field in ("savedvariables", "savedvariablespercharacter"):
            value = metadata.get(field)
            if value:
                for name in (part.strip() for part in value.split(",")):
                    if not SAVED_NAME.fullmatch(name):
                        self.add("error", "toc.saved-variable", f"Invalid SavedVariables name: {name!r}.", toc)

        icon = metadata.get("icontexture")
        if icon:
            self._require_relative_file(toc.parent, icon, toc, "toc.icon")

        if not files:
            self.add("warning", "toc.empty-load-order", "TOC has no runtime files.", toc)
        for entry in files:
            self._require_relative_file(toc.parent, entry, toc, "toc.missing-file")

    def _require_relative_file(self, base: Path, entry: str, toc: Path, code: str) -> None:
        normalized = entry.replace("\\", "/")
        pure = PurePosixPath(normalized)
        if pure.is_absolute() or ".." in pure.parts:
            self.add("error", "toc.unsafe-path", f"Unsafe manifest path: {entry!r}.", toc)
            return
        candidate = base.joinpath(*pure.parts)
        alternatives = [candidate]
        if not candidate.suffix:
            alternatives.extend(candidate.with_suffix(ext) for ext in (".tga", ".blp", ".png"))
        if not any(path.is_file() for path in alternatives):
            self.add("error", code, f"Referenced file does not exist: {entry!r}.", toc)

    def _check_lua(self, toc_files: Iterable[Path]) -> None:
        lua_files: set[Path] = set()
        for toc in toc_files:
            for raw in toc.read_text(encoding="utf-8-sig").splitlines():
                line = raw.strip().replace("\\", "/")
                if line.lower().endswith(".lua") and ".." not in PurePosixPath(line).parts:
                    lua_files.add(toc.parent.joinpath(*PurePosixPath(line).parts))
        luac = shutil.which("luac")
        if luac:
            for lua in sorted(lua_files):
                if lua.is_file():
                    result = subprocess.run([luac, "-p", str(lua)], capture_output=True, text=True)
                    if result.returncode:
                        self.add("error", "lua.parse", result.stderr.strip() or "Lua parser rejected file.", lua)
        elif lua_files:
            self.add("recommendation", "lua.parser-unavailable", "Install a target-compatible Lua parser to validate syntax.")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--expected-interface", help="Verified numeric Forever interface value")
    parser.add_argument("--json", action="store_true", dest="as_json")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    diagnostics = Validator(args.path, args.expected_interface).run()
    if args.as_json:
        print(json.dumps([asdict(item) for item in diagnostics], indent=2, sort_keys=True))
    else:
        if not diagnostics:
            print("OK: no diagnostics")
        for item in diagnostics:
            location = f" [{item.path}]" if item.path else ""
            print(f"{item.level.upper()} {item.code}{location}: {item.message}")
        totals = {level: sum(item.level == level for item in diagnostics) for level in ("error", "warning", "recommendation")}
        print(f"Summary: {totals['error']} error(s), {totals['warning']} warning(s), {totals['recommendation']} recommendation(s)")
    return 1 if any(item.level == "error" for item in diagnostics) else 0


if __name__ == "__main__":
    raise SystemExit(main())
