import re
import shutil
import subprocess
import tempfile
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

    def test_inline_javascript_passes_node_syntax_check(self):
        if not shutil.which("node"):
            self.skipTest("Node.js is unavailable")
        match = re.search(r"<script>(.*?)</script>", self.source, re.DOTALL)
        self.assertIsNotNone(match)
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as script_file:
            script_file.write(match.group(1))
            script_file.flush()
            result = subprocess.run(
                ["node", "--check", script_file.name],
                capture_output=True,
                text=True,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_seed_is_integral_and_matches_the_reported_generator_seed(self):
        self.assertIn('step="1"', self.source)
        self.assertIn('Math.floor(Number(document.getElementById("seed").value)||1)', self.source)

    def test_png_export_uses_attached_anchor_and_revokes_object_url(self):
        self.assertIn("function downloadBlob(name,blob)", self.source)
        self.assertIn("document.body.appendChild(a)", self.source)
        self.assertIn('downloadBlob("ekta-caea-"+settings.seed+".png",blob)', self.source)
    def test_seeded_prng_repeatability_and_seed_divergence(self):
        start = self.source.index("function randomFactory(seed){")
        end = self.source.index("function readSettings()", start)
        factory_source = self.source[start:end]
        harness = factory_source + """
const sequence = (seed) => {
    const random = randomFactory(seed);
    return [random(), random(), random()];
};
if (JSON.stringify(sequence(42)) !== JSON.stringify(sequence(42))) process.exit(1);
if (JSON.stringify(sequence(42)) === JSON.stringify(sequence(43))) process.exit(2);
"""
        if not shutil.which("node"):
            self.skipTest("Node.js is unavailable")
        result = subprocess.run(
            ["node", "-e", harness],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
