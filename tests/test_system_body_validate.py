import copy
import json
import unittest
from pathlib import Path

from tools.system_body_validate import validate_body


EXAMPLE = Path(__file__).parents[1] / "examples/system-bodies/knowledge-file-system/body.json"


class SystemBodyValidatorTests(unittest.TestCase):
    def setUp(self):
        self.body = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def test_example_manifest_is_structurally_valid(self):
        self.assertEqual(validate_body(self.body), [])

    def test_missing_required_root_field_is_reported(self):
        body = copy.deepcopy(self.body)
        del body["boundary"]
        self.assertTrue(any("missing required field 'boundary'" in e for e in validate_body(body)))

    def test_duplicate_organ_id_is_reported(self):
        body = copy.deepcopy(self.body)
        body["organs"][1]["id"] = body["organs"][0]["id"]
        self.assertTrue(any("duplicate organ identifier" in e for e in validate_body(body)))

    def test_unknown_connection_endpoint_is_reported(self):
        body = copy.deepcopy(self.body)
        body["connections"][0]["to"] = "missing-organ"
        self.assertTrue(any("unknown organ 'missing-organ'" in e for e in validate_body(body)))

    def test_unknown_status_is_reported(self):
        body = copy.deepcopy(self.body)
        body["organs"][0]["status"] = "production-ready"
        self.assertTrue(any("unsupported status" in e for e in validate_body(body)))

    def test_non_object_root_is_reported(self):
        self.assertTrue(validate_body([]))


if __name__ == "__main__":
    unittest.main()
