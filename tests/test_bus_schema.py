import json
import unittest
from pathlib import Path

import jsonschema


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "bus-interface.schema.json"
EXAMPLE_PATH = ROOT / "examples" / "bus-interface-record.example.json"


class BusInterfaceSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        jsonschema.Draft202012Validator.check_schema(cls.schema)
        cls.validator = jsonschema.Draft202012Validator(
            cls.schema, format_checker=jsonschema.FormatChecker()
        )

    def test_example_record_is_valid(self):
        record = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))
        self.assertEqual(list(self.validator.iter_errors(record)), [])

    def test_empty_endpoints_are_rejected(self):
        record = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))
        record["endpoints"] = []
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_unknown_top_level_fields_are_rejected(self):
        record = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))
        record["electrical_guess"] = "connector looks compatible"
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_non_uri_provenance_is_rejected(self):
        record = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))
        record["provenance"][0]["uri"] = "http://[invalid"
        self.assertTrue(list(self.validator.iter_errors(record)))


if __name__ == "__main__":
    unittest.main()
