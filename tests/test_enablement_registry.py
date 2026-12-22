from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import yaml

from tools.validate_enablement import validate_registry

SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "required": ["schema_version", "registry_id", "baseline_revision", "components"],
    "properties": {
        "schema_version": {"const": "1.0.0"},
        "registry_id": {"const": "YEE-REG-0001"},
        "baseline_revision": {"type": "string", "pattern": "^[0-9a-f]{40}$"},
        "components": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["id", "name", "capability", "status", "owner", "canonical_paths", "authority", "summary"],
                "properties": {
                    "id": {"type": "string", "pattern": "^YEE-CAP-[0-9]{3}$"},
                    "name": {"type": "string"},
                    "capability": {"type": "string"},
                    "status": {"enum": ["PROPOSED", "PARTIAL", "IMPLEMENTED", "VERIFIED", "ACCEPTED", "RELEASED", "BLOCKED", "NOT_RUN", "DEPRECATED", "SUPERSEDED"]},
                    "owner": {"type": "string"},
                    "canonical_paths": {"type": "array", "items": {"type": "string"}},
                    "authority": {"type": "string"},
                    "summary": {"type": "string"},
                    "evidence": {"type": "array", "items": {"type": "object", "required": ["revision", "path", "claim"], "properties": {"revision": {"type": "string"}, "path": {"type": "string"}, "claim": {"type": "string"}}}},
                },
            },
        },
    },
}


def write_fixture(root: Path, components: list[dict]) -> None:
    (root / "schemas").mkdir(parents=True)
    (root / "enablement").mkdir()
    (root / "docs").mkdir()
    (root / "schemas" / "engineering-enablement-registry.schema.json").write_text(json.dumps(SCHEMA), encoding="utf-8")
    (root / "docs" / "architecture.md").write_text("# Fixture\n", encoding="utf-8")
    payload = {"schema_version": "1.0.0", "registry_id": "YEE-REG-0001", "baseline_revision": "a" * 40, "components": components}
    (root / "enablement" / "registry.yml").write_text(yaml.safe_dump(payload, sort_keys=False), encoding="utf-8")


def component(component_id: str = "YEE-CAP-001") -> dict:
    return {
        "id": component_id,
        "name": "Example capability",
        "capability": "A test capability with a bounded scope.",
        "status": "PROPOSED",
        "owner": "Example owner",
        "canonical_paths": ["docs/architecture.md"],
        "authority": "YEKSOO",
        "summary": "A proposed fixture capability used to validate registry behavior.",
    }


class EnablementRegistryTests(unittest.TestCase):
    def test_valid_registry_and_existing_paths_pass(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_fixture(root, [component()])
            self.assertEqual(validate_registry(root), [])

    def test_duplicate_capability_ids_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_fixture(root, [component(), component()])
            self.assertTrue(any("duplicate capability ID" in item for item in validate_registry(root)))

    def test_missing_canonical_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            item = component()
            item["canonical_paths"] = ["docs/missing.md"]
            write_fixture(root, [item])
            self.assertTrue(any("file not found" in item for item in validate_registry(root)))

    def test_path_escape_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            item = component()
            item["canonical_paths"] = ["../outside.md"]
            write_fixture(root, [item])
            self.assertTrue(any("escapes repository root" in item for item in validate_registry(root)))

    def test_partial_status_requires_revision_bound_evidence(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            item = component()
            item["status"] = "PARTIAL"
            write_fixture(root, [item])
            self.assertTrue(any("requires revision-bound evidence" in item for item in validate_registry(root)))


if __name__ == "__main__":
    unittest.main()
