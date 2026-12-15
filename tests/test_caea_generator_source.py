import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "docs" / "CREATIVE_ARTS_ATLAS" / "workbench-prototype" / "index.html"


class CAEAGeneratorSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = HTML.read_text(encoding="utf-8")

    def test_prototype_is_single_file_and_contains_no_remote_dependencies(self):
        self.assertIn("<!doctype html>", self.source.lower())
        self.assertNotRegex(self.source, r"<script[^>]+src=")
        self.assertNotRegex(self.source, r"<link[^>]+href=[\"']https?://")
        self.assertNotRegex(self.source, r"https?://")

    def test_seeded_generation_and_export_controls_exist(self):
        self.assertIn("function randomFactory(seed)", self.source)
        self.assertIn("function build()", self.source)
        self.assertIn("function svgText()", self.source)
        self.assertIn('id="exportPng"', self.source)
        self.assertIn('id="exportSvg"', self.source)
        self.assertIn('id="copyParams"', self.source)

    def test_accessible_controls_and_persian_document_metadata_exist(self):
        self.assertIn('<html lang="fa" dir="rtl">', self.source)
        self.assertRegex(self.source, r'<label for="seed">')
        self.assertRegex(self.source, r'<canvas[^>]+aria-label=')
        self.assertIn('aria-live="polite"', self.source)

    def test_no_remote_persistence_or_network_api(self):
        for forbidden in ("localStorage", "sessionStorage", "XMLHttpRequest", "fetch(", "WebSocket"):
            with self.subTest(api=forbidden):
                self.assertNotIn(forbidden, self.source)

    def test_svg_is_generated_from_numeric_geometry_not_user_html(self):
        self.assertIn("points.join", self.source)
        self.assertIn("toFixed(2)", self.source)
        self.assertNotIn("innerHTML", self.source)


if __name__ == "__main__":
    unittest.main()
