import json
import unittest
from pathlib import Path
from tools.validate_what_why_how_case import validate_case

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples/what-why-how/ekta-platform.case.json"


class WhatWhyHowCaseTests(unittest.TestCase):
    def test_example_case_is_valid(self):
        value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        self.assertEqual(validate_case(value), [])

    def test_missing_stage_field_is_rejected(self):
        value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        del value["proof"]["acceptance_criteria"]
        self.assertTrue(any("proof.acceptance_criteria" in item for item in validate_case(value)))

    def test_unknown_root_field_is_rejected(self):
        value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        value["canonical_id"] = "EKTA-CON-000001"
        self.assertTrue(any("unknown root fields" in item for item in validate_case(value)))

    def test_invalid_status_is_rejected(self):
        value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        value["status"] = "VERIFIED"
        self.assertTrue(any("status" in item for item in validate_case(value)))

    def test_valid_authority_reference_is_accepted(self):
        value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        value["authority_references"] = [{
            "reference_id": "ref-1", "record_type": "evidence",
            "canonical_id": "EV-1", "purpose": "Supports the claim", "relation": "supports"
        }]
        self.assertEqual(validate_case(value), [])

    def test_duplicate_reference_ids_are_rejected(self):
        value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        ref = {"reference_id": "ref-1", "record_type": "source",
               "canonical_id": "SRC-1", "purpose": "Context", "relation": "context"}
        value["authority_references"] = [ref, dict(ref)]
        self.assertTrue(any("reference_id is duplicated" in item for item in validate_case(value)))

    def test_invalid_reference_type_is_rejected(self):
        value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        value["authority_references"] = [{
            "reference_id": "ref-1", "record_type": "unknown",
            "canonical_id": "X-1", "purpose": "Context", "relation": "context"
        }]
        self.assertTrue(any("record_type is unsupported" in item for item in validate_case(value)))

    def test_structured_claim_and_linked_reference_are_accepted(self):
        value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        value["proof"]["claim_records"] = [{"claim_id": "CL-1", "statement": "A testable claim."}]
        value["authority_references"] = [{
            "reference_id": "ref-1", "record_type": "evidence", "canonical_id": "EV-1",
            "purpose": "Evidence", "relation": "supports", "claim_id": "CL-1"
        }]
        self.assertEqual(validate_case(value), [])

    def test_reference_to_unknown_claim_is_rejected(self):
        value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        value["authority_references"] = [{
            "reference_id": "ref-1", "record_type": "evidence", "canonical_id": "EV-1",
            "purpose": "Evidence", "relation": "supports", "claim_id": "MISSING"
        }]
        self.assertTrue(any("does not match" in item for item in validate_case(value)))

    def test_duplicate_claim_ids_are_rejected(self):
        value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        value["proof"]["claim_records"] = [
            {"claim_id": "CL-1", "statement": "First."},
            {"claim_id": "CL-1", "statement": "Second."}
        ]
        self.assertTrue(any("claim_id is duplicated" in item for item in validate_case(value)))


if __name__ == "__main__":
    unittest.main()
