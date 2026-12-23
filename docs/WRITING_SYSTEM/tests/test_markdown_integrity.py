from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from markdown_integrity import heading_slugs, validate_file


class MarkdownIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def write(self, name: str, content: str) -> Path:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def test_detects_missing_local_file(self):
        source = self.write("README.md", "[missing](absent.md)\n")
        self.assertIn("M101", {f.rule for f in validate_file(source)})

    def test_accepts_existing_local_file(self):
        self.write("target.md", "# Target\n")
        source = self.write("README.md", "[target](target.md)\n")
        self.assertEqual(validate_file(source), [])

    def test_detects_missing_heading_fragment(self):
        self.write("target.md", "# Existing Heading\n")
        source = self.write("README.md", "[target](target.md#not-here)\n")
        self.assertIn("M102", {f.rule for f in validate_file(source)})

    def test_accepts_heading_fragment(self):
        self.write("target.md", "# Existing Heading\n")
        source = self.write("README.md", "[target](target.md#existing-heading)\n")
        self.assertEqual(validate_file(source), [])

    def test_ignores_external_links(self):
        source = self.write("README.md", "[external](https://example.com/a)\n")
        self.assertEqual(validate_file(source), [])

    def test_ignores_links_inside_fenced_code(self):
        source = self.write("README.md", "~~~md\n[missing](absent.md)\n~~~\n")
        self.assertEqual(validate_file(source), [])

    def test_ignores_inline_code(self):
        source = self.write("README.md", "Example: " + chr(96) + "[missing](absent.md)" + chr(96) + "\n")
        self.assertEqual(validate_file(source), [])

    def test_duplicate_heading_slugs_are_numbered(self):
        self.assertEqual(heading_slugs("# Repeat\n# Repeat\n"), {"repeat", "repeat-1"})


if __name__ == "__main__":
    unittest.main()
