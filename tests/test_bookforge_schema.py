from __future__ import annotations

import json
import unittest
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "bookforge-project.schema.json"
EXAMPLE_PATH = ROOT / "examples" / "bookforge" / "book-project.example.json"


def load_schema() -> dict:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    jsonschema.Draft202012Validator.check_schema(schema)
    return schema


class BookforgeSchemaTests(unittest.TestCase):
    def test_schema_is_valid_draft_2020_12(self) -> None:
        schema = load_schema()
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(schema["title"], "EKTA BOOKFORGE Project Manifest")

    def test_example_manifest_is_valid(self) -> None:
        manifest = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))
        jsonschema.validate(
            manifest,
            load_schema(),
            format_checker=jsonschema.FormatChecker(),
        )

    def test_manifest_rejects_unregistered_fields(self) -> None:
        manifest = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))
        manifest["api_token"] = "must-not-be-stored"
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(manifest, load_schema())

    def test_manifest_rejects_unknown_publication_profile(self) -> None:
        manifest = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))
        manifest["publication_profiles"] = ["unsupported-format"]
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(manifest, load_schema())

    def test_manifest_requires_explicit_approval_for_external_publication(self) -> None:
        manifest = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))
        manifest["build_policy"]["external_publication"] = "automatic"
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(manifest, load_schema())


if __name__ == "__main__":
    unittest.main()
