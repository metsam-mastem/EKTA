import json
import unittest
from pathlib import Path
import sys

TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))
from validate_source_discovery_catalog import validate  # noqa: E402

CATALOG = Path(__file__).resolve().parents[1] / "data" / "source-discovery-catalog.json"


class SourceDiscoveryCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(CATALOG.read_text(encoding="utf-8"))

    def test_seed_catalog_is_structurally_valid(self):
        self.assertEqual(validate(self.data), [])

    def test_duplicate_seed_key_is_rejected(self):
        data = json.loads(json.dumps(self.data))
        data["sources"].append(json.loads(json.dumps(data["sources"][0])))
        self.assertTrue(any("duplicate seed_key" in e for e in validate(data)))

    def test_non_https_url_is_rejected(self):
        data = json.loads(json.dumps(self.data))
        data["sources"][0]["url"] = "http://example.org"
        self.assertTrue(any("absolute HTTPS" in e for e in validate(data)))

    def test_unknown_uka_field_is_rejected(self):
        data = json.loads(json.dumps(self.data))
        data["sources"][0]["coverage"].append("UKA-99")
        self.assertTrue(any("unknown UKA fields" in e for e in validate(data)))

    def test_unknown_access_class_is_rejected(self):
        data = json.loads(json.dumps(self.data))
        data["sources"][0]["access_class"] = "CLASSIFIED"
        self.assertTrue(any("invalid access_class" in e for e in validate(data)))

    def test_missing_source_key_is_rejected(self):
        data = json.loads(json.dumps(self.data))
        del data["sources"][0]["publisher"]
        self.assertTrue(any("missing keys" in e for e in validate(data)))


if __name__ == "__main__":
    unittest.main()
