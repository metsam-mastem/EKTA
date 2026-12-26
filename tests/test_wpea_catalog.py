import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs/WORDPRESS_ENGINEERING_ATLAS"

class WpeaCatalogTests(unittest.TestCase):
    def test_source_catalog_has_unique_ids_and_https_urls(self):
        data = json.loads((DOCS / "sources.json").read_text(encoding="utf-8"))
        ids = [item["id"] for item in data["sources"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(ids), 10)
        for item in data["sources"]:
            self.assertTrue(item["url"].startswith("https://"), item["id"])
            self.assertIn("status", item)

    def test_download_script_is_allow_listed_and_non_extracting(self):
        script = (ROOT / "tools/wpea/download_official_assets.py").read_text(encoding="utf-8")
        self.assertIn("ALLOWED =", script)
        self.assertNotIn("extractall(", script)
        self.assertIn("publisher_checksum_verified", script)

if __name__ == "__main__":
    unittest.main()
