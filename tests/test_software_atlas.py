import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_software_atlas", ROOT / "tools/validate_software_atlas.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class SoftwareAtlasValidationTests(unittest.TestCase):
    def test_seed_catalog_is_valid(self):
        import json
        data=json.loads((ROOT / "data/software-catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(MODULE.validate(data), [])

    def test_duplicate_identity_is_rejected(self):
        item={"software_id":"ESIA-SW-000001","name":"A","record_type":"application","discovery_status":"EXISTING","source_model":"open-source","domains":["test"],"primary_url":"https://example.org","evidence_state":"source-linked","last_reviewed":"2026-12-20"}
        data={"catalog_id":"EKTA-ESIA-CATALOG","entries":[item,item]}
        self.assertTrue(any("duplicate software_id" in e for e in MODULE.validate(data)))

    def test_non_https_source_is_rejected(self):
        item={"software_id":"ESIA-SW-000002","name":"B","record_type":"application","discovery_status":"EXISTING","source_model":"open-source","domains":["test"],"primary_url":"http://example.org","evidence_state":"source-linked","last_reviewed":"2026-12-20"}
        data={"catalog_id":"EKTA-ESIA-CATALOG","entries":[item]}
        self.assertTrue(any("HTTPS URL" in e for e in MODULE.validate(data)))

    def test_invalid_discovery_state_is_rejected(self):
        item={"software_id":"ESIA-SW-000003","name":"C","record_type":"application","discovery_status":"INSTALLED","source_model":"open-source","domains":["test"],"primary_url":"https://example.org","evidence_state":"source-linked","last_reviewed":"2026-12-20"}
        data={"catalog_id":"EKTA-ESIA-CATALOG","entries":[item]}
        self.assertTrue(any("discovery_status" in e for e in MODULE.validate(data)))

if __name__ == "__main__":
    unittest.main()
