import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_engineering_toolchain", ROOT / "tools/validate_engineering_toolchain.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class EngineeringToolchainCatalogTests(unittest.TestCase):
    def test_seed_catalog_is_valid(self):
        data=json.loads((ROOT / "data/engineering-toolchain-catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(MODULE.validate(data), [])

    def test_duplicate_tool_identity_is_rejected(self):
        item={"tool_id":"ETK-0001","name":"A","domain":"cad","primary_url":"https://example.org","deployment_modes":["cli"],"discovery_status":"DISCOVERED","license_state":"NOT_REVIEWED","integration_state":"NOT_IMPLEMENTED","evidence_state":"SOURCE_LINKED","permission_class":"P1"}
        self.assertTrue(any("duplicate tool_id" in e for e in MODULE.validate({"catalog_id":"EKTA-ENGINEERING-TOOLCHAIN","entries":[item,item]})))

    def test_http_source_is_rejected(self):
        item={"tool_id":"ETK-0002","name":"B","domain":"cad","primary_url":"http://example.org","deployment_modes":["cli"],"discovery_status":"DISCOVERED","license_state":"NOT_REVIEWED","integration_state":"NOT_IMPLEMENTED","evidence_state":"SOURCE_LINKED","permission_class":"P1"}
        self.assertTrue(any("must be HTTPS" in e for e in MODULE.validate({"catalog_id":"EKTA-ENGINEERING-TOOLCHAIN","entries":[item]})))

    def test_unknown_permission_class_is_rejected(self):
        item={"tool_id":"ETK-0003","name":"C","domain":"cad","primary_url":"https://example.org","deployment_modes":["cli"],"discovery_status":"DISCOVERED","license_state":"NOT_REVIEWED","integration_state":"NOT_IMPLEMENTED","evidence_state":"SOURCE_LINKED","permission_class":"ROOT"}
        self.assertTrue(any("permission_class" in e for e in MODULE.validate({"catalog_id":"EKTA-ENGINEERING-TOOLCHAIN","entries":[item]})))

if __name__ == "__main__":
    unittest.main()
