# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "scripts" / "build_distributions.py"
VERIFIER = ROOT / "scripts" / "verify_distribution.py"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class DistributionTests(unittest.TestCase):
    def build(self, output: Path) -> list[Path]:
        subprocess.run([sys.executable, str(BUILDER), "--root", str(ROOT), "--output", str(output)], check=True)
        archives = sorted(output.glob("*.zip"))
        self.assertEqual(2, len(archives))
        subprocess.run([sys.executable, str(VERIFIER), *(str(path) for path in archives)], check=True)
        return archives

    def test_build_is_deterministic(self) -> None:
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            first_archives = self.build(Path(first))
            second_archives = self.build(Path(second))
            self.assertEqual(
                {path.name: sha256(path) for path in first_archives},
                {path.name: sha256(path) for path in second_archives},
            )

    def test_shared_files_match(self) -> None:
        with tempfile.TemporaryDirectory() as output:
            archives = self.build(Path(output))
            manifests = {}
            for archive in archives:
                with zipfile.ZipFile(archive) as package:
                    manifest = json.loads(package.read("wow-forever-addon-builder/MANIFEST.json"))
                    manifests[manifest["vendor"]] = {
                        name: value for name, value in manifest["files"].items() if "/agents/" not in name
                    }
            self.assertEqual(manifests["openai"], manifests["anthropic"])


if __name__ == "__main__":
    unittest.main()
