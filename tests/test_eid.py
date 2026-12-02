import json
import sys
import unittest
from pathlib import Path

import jsonschema
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from ekta_runtime.api import app
from ekta_runtime.eid import EIDRepository


class EIDRepositoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.eid = EIDRepository(ROOT)

    def test_component_and_package_taxonomies_are_consistent(self):
        self.assertEqual(self.eid.validate_taxonomies(), [])
        self.assertGreaterEqual(len(self.eid.component_taxonomy["classes"]), 60)
        self.assertGreaterEqual(len(self.eid.package_taxonomy["families"]), 20)

    def test_all_eid_record_schemas_are_valid(self):
        self.assertGreaterEqual(len(self.eid.schema_registry), 5)
        for schema in self.eid.schema_registry.values():
            jsonschema.Draft202012Validator.check_schema(schema)

    def test_component_schema_blocks_unsubstantiated_verified_identity(self):
        schema = self.eid.schema_registry["eid-component.schema"]
        validator = jsonschema.Draft202012Validator(schema)
        record = {
            "component_id": "EID-COMP-0001",
            "identity_status": "VERIFIED",
            "manufacturer": {"name": "Example"},
            "device_class_id": "mosfet",
            "sources": [],
            "claims": [],
        }
        self.assertTrue(list(validator.iter_errors(record)))

    def test_case_schema_is_valid(self):
        jsonschema.Draft202012Validator.check_schema(self.eid.schema)

    def test_pilot_case_is_loaded_and_ambiguous(self):
        cases = self.eid.list_cases()
        self.assertTrue(any(item["case_id"] == "EID-CASE-0001" for item in cases))
        case = self.eid.get_case("EID-CASE-0001")
        self.assertEqual(case["decision"]["identity_status"], "AMBIGUOUS")
        self.assertIsNone(case["decision"].get("exact_mpn"))

    def test_case_references_resolve(self):
        errors = self.eid.validate_case(self.eid.get_case("EID-CASE-0001"))
        self.assertEqual(errors, [])

    def test_case_search_finds_marking_and_historical_candidate(self):
        self.assertTrue(any(item["case_id"] == "EID-CASE-0001" for item in self.eid.list_cases(query="7N60C")))
        self.assertTrue(any(item["case_id"] == "EID-CASE-0001" for item in self.eid.list_cases(query="IXGP7N60C")))

    def test_malformed_collection_returns_validation_errors_without_crashing(self):
        case = self.eid.get_case("EID-CASE-0001")
        case["evidence"] = "not-a-list"
        errors = self.eid.validate_case(case)
        self.assertTrue(any("evidence" in item for item in errors))

    def test_unknown_case_returns_none(self):
        self.assertIsNone(self.eid.get_case("EID-CASE-9999"))

    def test_duplicate_evidence_ids_are_rejected(self):
        case = self.eid.get_case("EID-CASE-0001")
        case["evidence"].append(dict(case["evidence"][0]))
        errors = self.eid.validate_case(case)
        self.assertTrue(any("duplicate evidence_id" in item for item in errors))

    def test_marking_character_assessment_must_match_transcription(self):
        case = self.eid.get_case("EID-CASE-0001")
        case["markings"][0]["character_assessments"][0]["observed"] = "8"
        errors = self.eid.validate_case(case)
        self.assertTrue(any("character assessment conflicts" in item for item in errors))

    def test_dangling_claim_source_is_rejected(self):
        case = self.eid.get_case("EID-CASE-0001")
        case["claims"].append({
            "claim_id": "EID-CLM-9999",
            "text": "unsupported",
            "status": "SOURCE_STATED",
            "source_ids": ["EID-SRC-9999"],
        })
        errors = self.eid.validate_case(case)
        self.assertTrue(any("unknown source_id" in item for item in errors))

    def test_verified_identity_requires_exact_part_and_datasheet_source(self):
        case = self.eid.get_case("EID-CASE-0001")
        case["decision"]["identity_status"] = "VERIFIED"
        errors = self.eid.validate_case(case)
        self.assertTrue(any("VERIFIED requires exact_mpn" in item for item in errors))
        self.assertTrue(any("VERIFIED requires datasheet_source_id" in item for item in errors))

    def test_verified_identity_accepts_complete_primary_source_record(self):
        case = self.eid.get_case("EID-CASE-0001")
        case["sources"].append({
            "source_id": "EID-SRC-9999",
            "issuer": "Example Semiconductor",
            "title": "Example device datasheet",
            "url": "https://example.com/device.pdf",
            "source_type": "MANUFACTURER",
        })
        case["candidates"].append({
            "candidate_id": "EID-CAND-9999",
            "manufacturer": "Example Semiconductor",
            "mpn": "EXAMPLE-123",
            "status": "VERIFIED",
        })
        case["decision"].update({
            "identity_status": "VERIFIED",
            "manufacturer": "Example Semiconductor",
            "exact_mpn": "EXAMPLE-123",
            "package": "Example package",
            "datasheet_source_id": "EID-SRC-9999",
        })
        self.assertEqual(self.eid.validate_case(case), [])

    def test_candidate_marking_match_does_not_verify_identity(self):
        case = self.eid.get_case("EID-CASE-0001")
        case["decision"]["identity_status"] = "AMBIGUOUS"
        case["candidates"][0]["status"] = "HIGH_CONFIDENCE"
        self.assertEqual(self.eid.validate_case(case), [])
        self.assertEqual(case["decision"]["identity_status"], "AMBIGUOUS")


class EIDApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_eid_workbench_page_is_served(self):
        response = self.client.get("/eid")
        self.assertEqual(response.status_code, 200)
        self.assertIn('lang="fa" dir="rtl"', response.text)
        self.assertIn('id="case-list"', response.text)
        self.assertIn("/api/v1/eid/cases", response.text)

    def test_eid_taxonomy_endpoint(self):
        response = self.client.get("/api/v1/eid/taxonomy")
        self.assertEqual(response.status_code, 200)
        self.assertIn("igbt", [item["id"] for item in response.json()["component_classes"]["classes"]])
        self.assertIn("to-220", [item["id"] for item in response.json()["package_families"]["families"]])

    def test_eid_case_list_endpoint(self):
        response = self.client.get("/api/v1/eid/cases")
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(response.json()["count"], 1)

    def test_eid_case_detail_endpoint(self):
        response = self.client.get("/api/v1/eid/cases/EID-CASE-0001")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["case_id"], "EID-CASE-0001")

    def test_eid_case_query_and_status_filters(self):
        query = self.client.get("/api/v1/eid/cases", params={"q": "7N60C"})
        self.assertEqual(query.status_code, 200)
        self.assertEqual(query.json()["count"], 1)
        filtered = self.client.get("/api/v1/eid/cases", params={"status": "CLOSED"})
        self.assertEqual(filtered.status_code, 200)
        self.assertEqual(filtered.json()["count"], 0)

    def test_unknown_eid_case_returns_404(self):
        response = self.client.get("/api/v1/eid/cases/EID-CASE-9999")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
