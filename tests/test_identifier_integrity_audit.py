"""Tests for the deterministic EKTA identifier/reference inventory."""
from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

import yaml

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

    def test_pmcs_project_id_is_a_canonical_declaration(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root / "upds" / "pmcs" / "projects" / "project.yml"
            path.parent.mkdir(parents=True)
            path.write_text("project_id: EKTA-PRJ-PESA-SHEED-POWERHUB-0001\n", encoding="utf-8")
            report = MODULE.scan_repository(root, ["upds/pmcs/projects/project.yml"])
            self.assertIn("EKTA-PRJ-PESA-SHEED-POWERHUB-0001", report["declared_ids"])
            self.assertNotIn("EKTA-PRJ-PESA-SHEED-POWERHUB-0001", report["unresolved_references"])
    def test_markdown_id_table_rows_are_registered_references(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "evidence.md").write_text(
                "| Evidence ID | Description |\n|---|---|\n| EKTA-EVD-0001 | Legacy evidence |\n",
                encoding="utf-8",
            )
            report = MODULE.scan_repository(root, ["evidence.md"])
            self.assertIn("EKTA-EVD-0001", report["registered_ids"])

    def test_bold_metadata_id_with_trailing_fields_is_a_declaration(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "charter.md").write_text(
                "**ID:** EKTA-EID-DOC-0001 · **Revision:** 0.1.0\n",
                encoding="utf-8",
            )
            report = MODULE.scan_repository(root, ["charter.md"])
            self.assertIn("EKTA-EID-DOC-0001", report["declared_ids"])

    def test_atlas_id_is_a_canonical_declaration(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            registry = root / "registry" / "atlases.json"
            registry.parent.mkdir(parents=True)
            registry.write_text(
                '{"entries":[{"atlas_id":"EKTA-ATL-000001"}]}',
                encoding="utf-8",
            )
            report = MODULE.scan_repository(root, ["registry/atlases.json"])
            self.assertIn("EKTA-ATL-000001", report["declared_ids"])
            self.assertNotIn("EKTA-ATL-000001", report["unresolved_references"])

    def test_manifest_id_is_a_declaration(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "manifest.yml").write_text(
                'manifest_id: "EKTA-CONTINUITY-2026"\n',
                encoding="utf-8",
            )
            report = MODULE.scan_repository(root, ["manifest.yml"])
            self.assertIn("EKTA-CONTINUITY-2026", report["declared_ids"])
 
    def test_staged_record_colliding_with_canonical_id_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            canonical = root / "encyclopedia" / "concepts" / "hardware.md"
            staged = root / "staging" / "operating-system.md"
            canonical.parent.mkdir(parents=True)
            staged.parent.mkdir(parents=True)
            canonical.write_text(
                "---\nid: EKTA-CON-000008\n---\n# Hardware Knowledge Atlas\n",
                encoding="utf-8",
            )
            staged.write_text(
                "---\nid: EKTA-CON-000008\n---\n# Operating System\n",
                encoding="utf-8",
            )
            report = MODULE.scan_repository(
                root,
                ["encyclopedia/concepts/hardware.md", "staging/operating-system.md"],
            )
            self.assertEqual(
                report["duplicate_declarations"]["EKTA-CON-000008"],
                ["encyclopedia/concepts/hardware.md", "staging/operating-system.md"],
            )

    def test_source_id_mentions_are_references_not_duplicate_declarations(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "source.md").write_text(
                "---\nid: EKTA-SRC-000009\n---\n# Source record\n",
                encoding="utf-8",
            )
            (root / "workflow.md").write_text(
                "**Source ID:** EKTA-SRC-000009\n",
                encoding="utf-8",
            )
            report = MODULE.scan_repository(root, ["source.md", "workflow.md"])
            self.assertEqual(report["duplicate_declarations"], {})
            self.assertNotIn("EKTA-SRC-000009", report["unresolved_references"])

    def test_repository_integration_map_is_valid_yaml_and_has_one_jaf_area(self):
        path = ROOT / "docs" / "REPOSITORY_INTEGRATION_MAP.yml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        self.assertEqual(data["map_id"], "EKTA-REPOSITORY-INTEGRATION-MAP-0001")
        jaf_areas = [
            area for area in data["areas"]
            if area.get("id") == "jaryan-android-forge"
        ]
        self.assertEqual(len(jaf_areas), 1)


    def test_catalog_id_is_canonical_and_markdown_reference_is_not_duplicate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "execution-lab").mkdir()
            (root / "execution-lab" / "execution-capabilities.json").write_text(
                '{"catalog_id":"EKTA-EXEC-CATALOG-0001","entries":[]}', encoding="utf-8"
            )
            (root / "execution-lab" / "EXECUTABLE_KNOWLEDGE.md").write_text(
                "**Catalog reference:** EKTA-EXEC-CATALOG-0001\\n", encoding="utf-8"
            )
            report = MODULE.scan_repository(
                root,
                [
                    "execution-lab/execution-capabilities.json",
                    "execution-lab/EXECUTABLE_KNOWLEDGE.md",
                ],
            )
            self.assertIn("EKTA-EXEC-CATALOG-0001", report["declared_ids"])
            self.assertEqual(report["duplicate_declarations"], {})
            self.assertNotIn("EKTA-EXEC-CATALOG-0001", report["unresolved_references"])


    def test_artifact_id_labels_and_structured_fields_are_canonical(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "artifact.md").write_text(
                "**Artifact ID:** EKTA-CAEA-WASM-ART-001\\n", encoding="utf-8"
            )
            (root / "artifact.json").write_text(
                '{"artifact_id":"EKTA-CAEA-WASM-ART-002"}', encoding="utf-8"
            )
            report = MODULE.scan_repository(root, ["artifact.md", "artifact.json"])
            self.assertIn("EKTA-CAEA-WASM-ART-001", report["declared_ids"])
            self.assertIn("EKTA-CAEA-WASM-ART-002", report["declared_ids"])
            self.assertEqual(report["duplicate_declarations"], {})
            self.assertEqual(report["unresolved_references"], {})

    def test_asset_intelligence_registry_id_is_a_canonical_declaration(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root / "registry" / "asset-intelligence" / "registry.json"
            path.parent.mkdir(parents=True)
            path.write_text('{"registry_id":"EKTA-REG-EAIR-0001"}', encoding="utf-8")
            report = MODULE.scan_repository(root, ["registry/asset-intelligence/registry.json"])
            self.assertIn("EKTA-REG-EAIR-0001", report["declared_ids"])
            self.assertNotIn("EKTA-REG-EAIR-0001", report["unresolved_references"])


if __name__ == "__main__":
    unittest.main()
