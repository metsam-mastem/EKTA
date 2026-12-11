import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "engineering-assurance.schema.json"


def valid_assessment():
    return {
        "assessment_id": "EKTA-ASR-000001",
        "subject_id": "EKTA-CON-000001",
        "subject_type": "knowledge_record",
        "intended_use": "Evaluate one bounded EKTA knowledge record for reuse.",
        "scope": "One canonical concept revision and its cited evidence.",
        "assessment_date": "2026-12-11",
        "review_status": "VERIFIED",
        "authority_class": "IMPLEMENTATION",
        "dimensions": [{
            "dimension": "source_integrity",
            "score": 3,
            "status": "ASSESSED",
            "rationale": "The inspected source revision and checksum are recorded.",
            "evidence_ids": ["EKTA-EVT-000001"]
        }],
        "evidence_ids": ["EKTA-EVT-000001"],
        "limitations": ["Assessment applies only to the inspected revision."],
        "review": {
            "reviewer": "Automated schema fixture",
            "review_date": "2026-12-11",
            "review_type": "AUTOMATED"
        }
    }


class EngineeringAssuranceSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema, format_checker=Draft202012Validator.FORMAT_CHECKER)

    def test_valid_bounded_assessment_passes(self):
        self.assertEqual(list(self.validator.iter_errors(valid_assessment())), [])

    def test_verified_assessment_requires_evidence(self):
        item = valid_assessment()
        item["evidence_ids"] = []
        self.assertTrue(list(self.validator.iter_errors(item)))

    def test_not_assessed_dimension_cannot_claim_a_score(self):
        item = valid_assessment()
        item["dimensions"][0]["status"] = "NOT_ASSESSED"
        item["dimensions"][0]["score"] = None
        self.assertIsNone(item["dimensions"][0].get("score"))
        self.assertEqual(list(self.validator.iter_errors(item)), [])
        item["dimensions"][0]["score"] = 2
        self.assertTrue(list(self.validator.iter_errors(item)))

    def test_assessed_dimension_requires_integer_score(self):
        item = valid_assessment()
        item["dimensions"][0]["score"] = None
        self.assertTrue(list(self.validator.iter_errors(item)))

    def test_aggregate_score_is_not_allowed(self):
        item = valid_assessment()
        item["aggregate_score"] = 4
        self.assertTrue(list(self.validator.iter_errors(item)))


if __name__ == "__main__":
    unittest.main()
