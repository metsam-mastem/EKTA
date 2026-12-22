"""Regression tests for the AI Systems Engineering Atlas catalog validator."""
from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from validate_ai_system_atlas import validate_catalog_data  # noqa: E402


class AISystemsAtlasTests(unittest.TestCase):
    def test_repository_catalog_and_assets_validate(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "validate_ai_system_atlas.py")],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("validation: PASS", result.stdout)

    def test_rejects_duplicate_component_ids_and_unknown_relation_endpoints(self):
        catalog = {
            "components": [{"id": "model"}, {"id": "model"}],
            "relationships": [{"source": "model", "predicate": "calls", "target": "missing"}],
        }
        errors = validate_catalog_data(catalog, set())
        self.assertTrue(any("duplicate component IDs" in error for error in errors))
        self.assertTrue(any("unknown relationship target" in error for error in errors))

    def test_rejects_unknown_source_references(self):
        catalog = {
            "components": [{"id": "model", "source_ids": ["NOT-REGISTERED"]}],
            "relationships": [],
        }
        errors = validate_catalog_data(catalog, set())
        self.assertTrue(any("unknown source ID" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
