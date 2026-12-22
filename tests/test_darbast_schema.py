"""Contract and semantic validation tests for DARBAST Context Frames."""
import json
import sys
import unittest
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from validate_darbast import validate_frame


class DarbastContextFrameSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(
            (ROOT / "schemas" / "darbast-context-frame.schema.json").read_text(encoding="utf-8")
        )
        cls.validator = jsonschema.Draft202012Validator(
            cls.schema, format_checker=jsonschema.FormatChecker()
        )
        cls.example = json.loads(
            (ROOT / "examples" / "darbast" / "context-frame.example.json").read_text(encoding="utf-8")
        )

    def test_schema_is_valid_draft_2020_12(self):
        jsonschema.Draft202012Validator.check_schema(self.schema)

    def test_reference_context_frame_example_is_valid(self):
        self.assertEqual(list(self.validator.iter_errors(self.example)), [])
        self.assertEqual(validate_frame(self.example), [])

    def test_unknown_lifecycle_status_is_rejected(self):
        candidate = dict(self.example)
        candidate["status"] = "COMPLETE"
        self.assertTrue(list(self.validator.iter_errors(candidate)))

    def test_duplicate_evidence_references_are_rejected(self):
        candidate = json.loads(json.dumps(self.example))
        candidate["evidence"]["evidence_refs"] = ["EKTA-EVT-000001", "EKTA-EVT-000001"]
        self.assertTrue(list(self.validator.iter_errors(candidate)))

    def test_reversed_validity_interval_is_rejected_semantically(self):
        candidate = json.loads(json.dumps(self.example))
        candidate["dimensions"]["temporal"]["valid_from"] = "2026-12-12T00:00:00Z"
        candidate["dimensions"]["temporal"]["valid_to"] = "2026-12-11T00:00:00Z"
        self.assertTrue(any("valid_to must be later than valid_from" in item for item in validate_frame(candidate)))

    def test_naive_record_timestamp_is_rejected_semantically(self):
        candidate = json.loads(json.dumps(self.example))
        candidate["dimensions"]["temporal"]["recorded_at"] = "2026-12-11T00:00:00"
        self.assertTrue(any("recorded_at must include a timezone offset" in item for item in validate_frame(candidate)))

    def test_unknown_values_are_not_silently_converted_to_verified(self):
        candidate = json.loads(json.dumps(self.example))
        candidate["dimensions"]["epistemic"] = {"state": "UNKNOWN", "evidence_refs": []}
        self.assertEqual(validate_frame(candidate), [])


if __name__ == "__main__":
    unittest.main()
