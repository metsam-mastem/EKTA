import json
import unittest
from pathlib import Path

import jsonschema


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "power-supply-design.schema.json"


class PesaDesignSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        cls.validator = jsonschema.Draft202012Validator(
            cls.schema, format_checker=jsonschema.FormatChecker()
        )

    def valid_record(self):
        return {
            "record_version": "0.1.0",
            "project_key": "PESA-TRAINING-BUCK-001",
            "revision": "0.1.0",
            "status": "DRAFT",
            "requirements": {
                "input": {"type": "DC", "voltage_min_v": 9, "voltage_max_v": 15},
                "output": [{"rail": "5V", "voltage_v": 5, "current_continuous_a": 1}],
            },
            "topology": {"conversion": "DC-DC", "name": "buck"},
            "components": [],
            "evidence": [{"kind": "calculation", "status": "AVAILABLE"}],
        }

    def test_schema_is_valid_draft_2020_12(self):
        jsonschema.Draft202012Validator.check_schema(self.schema)

    def test_minimal_draft_design_record_is_valid(self):
        self.assertEqual(list(self.validator.iter_errors(self.valid_record())), [])

    def test_empty_evidence_is_rejected(self):
        record = self.valid_record()
        record["evidence"] = []
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_unrecognized_maturity_status_is_rejected(self):
        record = self.valid_record()
        record["status"] = "COMPLETE"
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_revision_must_be_semver_shaped(self):
        record = self.valid_record()
        record["revision"] = "rev-final"
        self.assertTrue(list(self.validator.iter_errors(record)))


if __name__ == "__main__":
    unittest.main()
