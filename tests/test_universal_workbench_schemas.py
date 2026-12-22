import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "schemas"


class UniversalWorkbenchSchemaTests(unittest.TestCase):
    def load_schema(self, name):
        schema = json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        return schema

    def test_all_new_contract_schemas_are_valid_draft_2020_12(self):
        for name in (
            "workspace-manifest.schema.json",
            "domain-profile.schema.json",
            "toolbox.schema.json",
            "tool-invocation.schema.json",
            "tool-result.schema.json",
        ):
            with self.subTest(schema=name):
                self.load_schema(name)

    def test_capability_vocabulary_matches_canonical_plugin_manifest(self):
        canonical = self.load_schema("plugin-manifest.schema.json")
        expected = canonical["properties"]["capabilities"]["items"]["enum"]
        for name in (
            "workspace-manifest.schema.json",
            "domain-profile.schema.json",
            "toolbox.schema.json",
            "tool-invocation.schema.json",
        ):
            schema = self.load_schema(name)
            actual = self.find_capability_enums(schema)
            with self.subTest(schema=name):
                self.assertTrue(actual)
                self.assertTrue(all(values == expected for values in actual))

    def find_capability_enums(self, node):
        found = []
        if isinstance(node, dict):
            for key in ("capability", "requested_capability"):
                if key in node and isinstance(node.get(key), dict) and "enum" in node[key]:
                    found.append(node[key]["enum"])
            if "capability_ceiling" in node and isinstance(node.get("capability_ceiling"), dict):
                items = node["capability_ceiling"].get("items", {})
                if "enum" in items:
                    found.append(items["enum"])
            for value in node.values():
                found.extend(self.find_capability_enums(value))
        elif isinstance(node, list):
            for value in node:
                found.extend(self.find_capability_enums(value))
        return found

    def test_valid_workspace_profile_and_toolbox_fixtures(self):
        fixtures = {
            "workspace-manifest.schema.json": {
                "schema_version": "1.0.0", "workspace_id": "electronics.lab.avr",
                "name": "AVR Lab", "workspace_class": "lab", "lifecycle_state": "configured",
                "profile_ref": "electronics.embedded@0.1.0",
                "toolbox_refs": ["electronics.avr@0.1.0"],
                "capability_requests": [{"capability": "INSPECT", "reason": "Read project metadata"}],
            },
            "domain-profile.schema.json": {
                "schema_version": "1.0.0", "profile_id": "electronics.embedded",
                "version": "0.1.0", "name": "Embedded Electronics",
                "status": "proposed", "workspace_class": "lab",
                "toolbox_refs": ["electronics.avr@0.1.0"],
                "capability_ceiling": ["INSPECT", "BUILD", "TEST"],
            },
            "toolbox.schema.json": {
                "schema_version": "1.0.0", "toolbox_id": "electronics.avr",
                "version": "0.1.0", "name": "AVR Development",
                "status": "draft", "entries": [
                    {"plugin_id": "arduino.cli.adapter", "requirement": "optional",
                     "capability_ceiling": ["INSPECT", "BUILD", "TEST"]}
                ],
            },
        }
        for name, fixture in fixtures.items():
            with self.subTest(schema=name):
                Draft202012Validator(self.load_schema(name)).validate(fixture)

    def test_workspace_cannot_embed_authority_grants_or_auto_execution(self):
        schema = self.load_schema("workspace-manifest.schema.json")
        base = {
            "schema_version": "1.0.0", "workspace_id": "software.project.one",
            "name": "Project", "workspace_class": "project", "lifecycle_state": "active",
            "profile_ref": "software.general@1.0.0", "toolbox_refs": [],
        }
        for forbidden_field, forbidden_value in (
            ("granted_capabilities", ["PUBLISH"]),
            ("auto_execute_on_restore", True),
        ):
            fixture = {**base, forbidden_field: forbidden_value}
            with self.subTest(field=forbidden_field):
                errors = list(Draft202012Validator(schema).iter_errors(fixture))
                self.assertTrue(errors)
                self.assertTrue(any(error.validator == "additionalProperties" for error in errors))

    def test_invocation_and_result_envelopes_validate(self):
        invocation = {
            "schema_version": "1.0.0", "invocation_id": "invoke-00000001",
            "workspace_id": "software.project.one", "task_id": "build",
            "adapter_ref": {"plugin_id": "ekta.build.adapter", "version": "1.2.0"},
            "requested_capability": "BUILD", "inputs": {"target": "tests"},
            "timeout_seconds": 300,
        }
        result = {
            "schema_version": "1.0.0", "invocation_id": "invoke-00000001",
            "status": "NOT RUN",
            "adapter_ref": {"plugin_id": "ekta.build.adapter", "version": "1.2.0"},
            "outputs": [], "side_effects": [], "evidence_refs": [],
        }
        Draft202012Validator(self.load_schema("tool-invocation.schema.json")).validate(invocation)
        Draft202012Validator(self.load_schema("tool-result.schema.json")).validate(result)

    def test_invocation_rejects_unknown_capability_and_result_requires_evidence_fields(self):
        invocation = {
            "schema_version": "1.0.0", "invocation_id": "invoke-00000002",
            "workspace_id": "software.project.one", "task_id": "publish",
            "adapter_ref": {"plugin_id": "ekta.publish.adapter", "version": "1.0.0"},
            "requested_capability": "ROOT", "inputs": {}, "timeout_seconds": 60,
        }
        errors = list(Draft202012Validator(self.load_schema("tool-invocation.schema.json")).iter_errors(invocation))
        self.assertTrue(errors)
        invalid_result = {"schema_version": "1.0.0", "invocation_id": "invoke-00000002", "status": "PASS"}
        self.assertTrue(list(Draft202012Validator(self.load_schema("tool-result.schema.json")).iter_errors(invalid_result)))


if __name__ == "__main__":
    unittest.main()
