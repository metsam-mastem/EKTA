"""Regression test for the PowerBox P30 repository asset contract."""
from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class PowerBoxP30AssetTests(unittest.TestCase):
    def test_repository_assets_are_consistent(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "tools/powerbox_p30/validate_assets.py")],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("validation: PASS", result.stdout)
        self.assertIn("not hardware safety validation", result.stdout)


if __name__ == "__main__":
    unittest.main()
