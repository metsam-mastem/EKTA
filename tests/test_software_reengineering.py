import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_software_reengineering", ROOT / "tools/validate_software_reengineering.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class SoftwareReengineeringCatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "data/software-reengineering-catalog.json").read_text(encoding="utf-8"))

    def test_seed_catalog_is_valid(self):
        self.assertEqual(MODULE.validate(self.data), [])

    def test_duplicate_case_id_is_rejected(self):
        data = copy.deepcopy(self.data)
        data["entries"].append(copy.deepcopy(data["entries"][0]))
        self.assertTrue(any("duplicate case_id" in error for error in MODULE.validate(data)))

    def test_http_source_is_rejected(self):
        data = copy.deepcopy(self.data)
        data["entries"][0]["primary_url"] = "http://example.org"
        self.assertTrue(any("HTTPS URL" in error for error in MODULE.validate(data)))

    def test_unverified_laravel_rewrite_cannot_be_promoted(self):
        data = copy.deepcopy(self.data)
        laravel = next(item for item in data["entries"] if item["case_type"] == "UNVERIFIED_CLAIM")
        laravel["verification_status"] = "VERIFIED"
        self.assertTrue(any("must remain UNVERIFIED" in error for error in MODULE.validate(data)))

    def test_reproduced_benchmark_requires_verified_case(self):
        data = copy.deepcopy(self.data)
        data["entries"][0]["benchmark_status"] = "REPRODUCED"
        self.assertTrue(any("requires VERIFIED case" in error for error in MODULE.validate(data)))

    def test_verified_case_requires_stronger_evidence(self):
        data = copy.deepcopy(self.data)
        data["entries"][0]["verification_status"] = "VERIFIED"
        self.assertTrue(any("requires stronger evidence_state" in error for error in MODULE.validate(data)))

if __name__ == "__main__":
    unittest.main()
