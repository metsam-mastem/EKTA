from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from terminology_lint import load_registry, scan_file


class TerminologyLintTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.registry = self.root / "terms.json"
        self.registry.write_text('{"schema_version":1,"entries":[{"canonical":"RTL","aliases":["Right-to-Left"]}]}', encoding="utf-8")
        self.entries = load_registry(self.registry)

    def tearDown(self):
        self.temp.cleanup()

    def write(self, content):
        path = self.root / "sample.md"
        path.write_text(content, encoding="utf-8")
        return path

    def test_detects_alias(self):
        path = self.write("Use Right-to-Left for direction.\n")
        self.assertEqual(len(scan_file(path, self.entries)), 1)

    def test_is_case_insensitive(self):
        path = self.write("Use right-to-left for direction.\n")
        self.assertEqual(len(scan_file(path, self.entries)), 1)

    def test_ignores_canonical_term(self):
        path = self.write("Use RTL for direction.\n")
        self.assertEqual(scan_file(path, self.entries), [])

    def test_ignores_alias_inside_fenced_code(self):
        path = self.write("~~~text\nRight-to-Left\n~~~\n")
        self.assertEqual(scan_file(path, self.entries), [])

    def test_ignores_alias_inside_inline_code(self):
        tick = chr(96)
        path = self.write("Example " + tick + "Right-to-Left" + tick + " remains literal.\n")
        self.assertEqual(scan_file(path, self.entries), [])

    def test_ignores_url_payload(self):
        path = self.write("https://example.com/Right-to-Left\n")
        self.assertEqual(scan_file(path, self.entries), [])

    def test_rejects_duplicate_aliases(self):
        self.registry.write_text('{"schema_version":1,"entries":[{"canonical":"A","aliases":["Same"]},{"canonical":"B","aliases":["same"]}]}', encoding="utf-8")
        with self.assertRaises(ValueError):
            load_registry(self.registry)


if __name__ == "__main__":
    unittest.main()
