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


if __name__ == "__main__":
    unittest.main()
