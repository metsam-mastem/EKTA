from __future__ import annotations

import json
import unittest
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
PACK_SCHEMA_PATH = ROOT / "schemas" / "uapge-pack.schema.json"
PROJECT_SCHEMA_PATH = ROOT / "schemas" / "uapge-project.schema.json"


def load_schema(path: Path) -> dict:
    schema = json.loads(path.read_text(encoding="utf-8"))
    jsonschema.Draft202012Validator.check_schema(schema)
    return schema


def valid_pack() -> dict:
    return {
        "schema_version": "1.0",
        "pack_id": "org.ekta.uapge.web-html",
        "name": "Static Web Pack",
        "version": "0.1.0",
        "pack_type": "application-template",
        "platforms": ["web"],
        "architectures": ["any"],
        "input_kinds": ["html-project"],
        "output_kinds": ["web-html", "pwa", "zip-bundle"],
        "payload_root": "payload/",
        "provenance": {"source_type": "original"},
        "security": {
            "executable_hooks": False,
            "network_access": False,
            "requires_approval": True,
        },
    }


def valid_project() -> dict:
    return {
        "schema_version": "1.0",
        "project_id": "UAPGE-DEMO-001",
        "name": "Demo Application",
        "version": "0.1.0",
        "source": {"kind": "directory", "path": "examples/demo"},
        "targets": ["web-html", "pwa", "zip-bundle"],
        "policy": {
            "network_access": False,
            "execute_project_scripts": False,
            "overwrite_existing": False,
            "signing": "disabled",
            "install": "disabled",
            "publish": "disabled",
        },
    }


class UAPGESchemaTests(unittest.TestCase):
    def test_schemas_are_valid_draft_2020_12_contracts(self) -> None:
        for path in (PACK_SCHEMA_PATH, PROJECT_SCHEMA_PATH):
            with self.subTest(schema=path.name):
                schema = load_schema(path)
                self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
                self.assertTrue(schema["title"])

    def test_valid_pack_manifest_is_accepted(self) -> None:
        jsonschema.validate(valid_pack(), load_schema(PACK_SCHEMA_PATH))

    def test_pack_manifest_rejects_executable_hooks(self) -> None:
        manifest = valid_pack()
        manifest["security"]["executable_hooks"] = True
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(manifest, load_schema(PACK_SCHEMA_PATH))

    def test_pack_manifest_rejects_parent_directory_payload_path(self) -> None:
        manifest = valid_pack()
        manifest["payload_root"] = "../outside"
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(manifest, load_schema(PACK_SCHEMA_PATH))

    def test_valid_project_manifest_is_accepted(self) -> None:
        jsonschema.validate(valid_project(), load_schema(PROJECT_SCHEMA_PATH))

    def test_project_manifest_rejects_network_and_script_execution(self) -> None:
        manifest = valid_project()
        manifest["policy"]["network_access"] = True
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(manifest, load_schema(PROJECT_SCHEMA_PATH))

        manifest = valid_project()
        manifest["policy"]["execute_project_scripts"] = True
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(manifest, load_schema(PROJECT_SCHEMA_PATH))

    def test_project_manifest_rejects_secret_fields(self) -> None:
        manifest = valid_project()
        manifest["token"] = "must-not-be-stored"
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(manifest, load_schema(PROJECT_SCHEMA_PATH))


if __name__ == "__main__":
    unittest.main()
