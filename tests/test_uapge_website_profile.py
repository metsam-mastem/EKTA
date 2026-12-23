from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from ekta_runtime.uapge import generate_web, validate_brief


ROOT = Path(__file__).resolve().parents[1]
BRIEF_PATH = ROOT / "docs" / "UAPGE" / "examples" / "sheed-powerhub-brief.json"


class UAPGEWebsiteProfileTests(unittest.TestCase):
    def test_sheed_powerhub_brief_matches_canonical_uapge_schema(self):
        brief = json.loads(BRIEF_PATH.read_text(encoding="utf-8"))
        self.assertEqual(validate_brief(brief), [])

    def test_sheed_powerhub_profile_generates_web_and_pwa_scaffold(self):
        brief = json.loads(BRIEF_PATH.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "sheed-powerhub"
            files = generate_web(brief, output)
            self.assertIn("index.html", files)
            self.assertIn("manifest.webmanifest", files)
            self.assertIn("service-worker.js", files)
            html = (output / "index.html").read_text(encoding="utf-8")
            self.assertIn("SHEED PowerHub", html)
            self.assertIn('dir="rtl"', html)

    def test_sheed_powerhub_generation_does_not_overwrite_existing_output(self):
        brief = json.loads(BRIEF_PATH.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "existing"
            output.mkdir()
            marker = output / "preserve.txt"
            marker.write_text("preserve", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                generate_web(brief, output)
            self.assertEqual(marker.read_text(encoding="utf-8"), "preserve")


if __name__ == "__main__":
    unittest.main()
