from __future__ import annotations

import json
import pathlib
import unittest

from jsonschema import Draft202012Validator, FormatChecker

ROOT = pathlib.Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "config/repository-intelligence/external-adapter-registry.json"
SCHEMA = ROOT / "schemas/repository-intelligence/external-adapter-registry.schema.json"


class ExternalAdapterRegistrySchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
        cls.schema = json.loads(SCHEMA.read_text(encoding="utf-8"))

    def test_schema_is_valid(self):
        Draft202012Validator.check_schema(self.schema)

    def test_registry_matches_schema(self):
        validator = Draft202012Validator(self.schema, format_checker=FormatChecker())
        errors = sorted(validator.iter_errors(self.registry), key=lambda error: list(error.path))
        self.assertEqual(
            [error.message for error in errors],
            [],
            msg="; ".join(
                f"{'/'.join(map(str, error.path))}: {error.message}"
                for error in errors
            ),
        )

    def test_adapter_and_package_ids_are_unique(self):
        ids = [item["id"] for item in self.registry["adapters"]]
        ids.extend(item["id"] for item in self.registry["python_packages"])
        self.assertEqual(len(ids), len(set(ids)))

    def test_commercial_and_mutation_gates_are_explicit(self):
        adapters = {item["id"]: item for item in self.registry["adapters"]}
        self.assertEqual(
            adapters["rka.gitnexus"]["license_status"],
            "COMMERCIAL_USE_BLOCKED_PENDING_SEPARATE_LICENSE",
        )
        self.assertIn("delete_project", adapters["rka.codebase-memory-mcp"]["mutating_tools"])
        self.assertEqual(adapters["rka.chrome-devtools-mcp"]["license"], "BSD-3-Clause")


if __name__ == "__main__":
    unittest.main()
