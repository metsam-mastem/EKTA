"""Tests for the deterministic EKTA identifier/reference inventory."""
from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "audit_identifier_integrity",
    ROOT / "tools" / "audit_identifier_integrity.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class IdentifierIntegrityAuditTests(unittest.TestCase):
    def test_duplicate_declarations_are_reported_across_record_formats(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "concept.md").write_text(
                "---\nid: EKTA-CON-000001\n---\n# Concept\n", encoding="utf-8"
            )
            (root / "registry.yml").write_text(
                "items:\n  - id: EKTA-CON-000001\n", encoding="utf-8"
            )
            report = MODULE.scan_repository(root, ["concept.md", "registry.yml"])
            self.assertEqual(
                report["duplicate_declarations"]["EKTA-CON-000001"],
                ["concept.md", "registry.yml"],
            )

    def test_structured_references_are_resolved_or_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "source.md").write_text(
                "---\nid: EKTA-SRC-000009\n---\n# Source\n", encoding="utf-8"
            )
            (root / "links.json").write_text(
                '{"source_id":"EKTA-SRC-000009","target_id":"EKTA-CON-999999"}',
                encoding="utf-8",
            )
            report = MODULE.scan_repository(root, ["source.md", "links.json"])
            self.assertNotIn("EKTA-SRC-000009", report["unresolved_references"])
            self.assertEqual(
                report["unresolved_references"]["EKTA-CON-999999"],
                ["links.json"],
            )

    def test_markdown_id_table_rows_are_definitions(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "evidence.md").write_text(
                "| ID | Description |\n|---|---|\n| EKTA-EVD-0001 | Legacy evidence |\n",
                encoding="utf-8",
            )
            report = MODULE.scan_repository(root, ["evidence.md"])
            self.assertIn("EKTA-EVD-0001", report["registered_ids"])


if __name__ == "__main__":
    unittest.main()
