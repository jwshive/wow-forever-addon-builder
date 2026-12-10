# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "skill" / "wow-forever-addon-builder" / "scripts" / "validate_wow_forever_addon.py"
SPEC = importlib.util.spec_from_file_location("wow_forever_validator", MODULE_PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class ValidatorTests(unittest.TestCase):
    def test_valid_fixture_has_no_errors(self) -> None:
        root = ROOT / "tests" / "fixtures" / "valid-addon"
        diagnostics = MODULE.Validator(root, "99999").run()
        self.assertFalse([item for item in diagnostics if item.level == "error"])

    def test_invalid_fixture_reports_manifest_errors(self) -> None:
        root = ROOT / "tests" / "fixtures" / "invalid-addon"
        diagnostics = MODULE.Validator(root).run()
        codes = {item.code for item in diagnostics if item.level == "error"}
        self.assertTrue({"toc.interface", "toc.version", "toc.saved-variable", "toc.missing-file"} <= codes)

    def test_verified_interface_mismatch_is_an_error(self) -> None:
        root = ROOT / "tests" / "fixtures" / "valid-addon"
        diagnostics = MODULE.Validator(root, "12345").run()
        self.assertIn("toc.interface-mismatch", {item.code for item in diagnostics})


if __name__ == "__main__":
    unittest.main()
