"""Contract tests for the UEIL architecture baseline and machine-readable catalogs."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
UEIL = ROOT / "docs" / "UNIVERSAL_ENGINEERING_LAB"


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


class UEILContractTests(unittest.TestCase):
    def test_device_schema_is_valid_draft_2020_12(self):
        schema = load_json(ROOT / "schemas" / "ueil-device.schema.json")
        jsonschema.Draft202012Validator.check_schema(schema)
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")

    def test_capability_schema_is_valid_draft_2020_12(self):
        schema = load_json(ROOT / "schemas" / "ueil-capability.schema.json")
        jsonschema.Draft202012Validator.check_schema(schema)
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")

    def test_capability_catalog_matches_schema(self):
        schema = load_json(ROOT / "schemas" / "ueil-capability.schema.json")
        catalog = load_json(ROOT / "catalogs" / "ueil" / "capabilities.json")
        jsonschema.Draft202012Validator(schema).validate(catalog)

    def test_device_descriptor_accepts_a_well_formed_non_hazardous_node(self):
        schema = load_json(ROOT / "schemas" / "ueil-device.schema.json")
        device = {
            "schema_version": "0.1.0",
            "device_id": "lab.edge.devboard-01",
            "device_class": "embedded_board",
            "identity": {"manufacturer": "Example", "model": "Development Board"},
            "adapter": {"adapter_id": "serial.readonly", "version": "0.1.0"},
            "lifecycle_status": "IDENTIFIED",
            "capabilities": ["device.discover"],
            "trust_boundary": "LOCAL_ONLY",
            "safety_class": "LOW_RISK"
        }
        jsonschema.Draft202012Validator(schema).validate(device)

    def test_device_schema_rejects_unknown_top_level_fields(self):
        schema = load_json(ROOT / "schemas" / "ueil-device.schema.json")
        device = {
            "schema_version": "0.1.0",
            "device_id": "lab.edge.devboard-01",
            "device_class": "embedded_board",
            "identity": {"manufacturer": "Example", "model": "Development Board"},
            "adapter": {"adapter_id": "serial.readonly", "version": "0.1.0"},
            "lifecycle_status": "IDENTIFIED",
            "capabilities": ["device.discover"],
            "trust_boundary": "LOCAL_ONLY",
            "unreviewed_permission": "actuate"
        }
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.Draft202012Validator(schema).validate(device)

    def test_physical_actuation_capabilities_remain_blocked(self):
        catalog = load_json(ROOT / "catalogs" / "ueil" / "capabilities.json")
        physical = [
            item for item in catalog["capabilities"]
            if item["risk_class"] in {"R4_PHYSICAL_HAZARD", "R5_SAFETY_CRITICAL"}
        ]
        self.assertTrue(physical)
        self.assertTrue(all(
            item["implementation_status"] == "BLOCKED_PENDING_SAFETY_CASE"
            for item in physical
        ))

    def test_cloud_is_disabled_by_default_in_all_profiles(self):
        profiles = load_json(ROOT / "catalogs" / "ueil" / "deployment-profiles.json")
        self.assertTrue(profiles["profiles"])
        self.assertTrue(all(not item["cloud_enabled_by_default"] for item in profiles["profiles"]))
        self.assertTrue(all(item["device_actuation_default"] == "DENY" for item in profiles["profiles"]))

    def test_readme_internal_links_resolve(self):
        readme = UEIL / "README.md"
        text = readme.read_text(encoding="utf-8")
        links = re.findall(r"\[[^\]]+\]\(([^)]+)\)", text)
        for link in links:
            if link.startswith(("http://", "https://", "#")):
                continue
            target = (readme.parent / link.split("#", 1)[0]).resolve()
            self.assertTrue(target.exists(), f"Broken UEIL link: {link}")


if __name__ == "__main__":
    unittest.main()
