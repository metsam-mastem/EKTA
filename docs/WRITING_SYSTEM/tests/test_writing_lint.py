from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from writing_lint import lint_text


class WritingLintTests(unittest.TestCase):
    def rules(self, text: str) -> set[str]:
        return {finding.rule for finding in lint_text(text)}

    def test_detects_arabic_yeh_in_persian_context(self):
        self.assertIn("W101", self.rules("این متن عربي است\n"))

    def test_detects_arabic_kaf_in_persian_context(self):
        self.assertIn("W102", self.rules("این كلمه فارسی است\n"))

    def test_ignores_fenced_code(self):
        self.assertNotIn("W101", self.rules("```text\nعربي\n```\n"))

    def test_ignores_inline_code(self):
        self.assertNotIn("W101", self.rules("فرمان `echo عربي` اجرا شد.\n"))

    def test_ignores_url_payload(self):
        self.assertNotIn("W101", self.rules("پیوند https://example.com/عربي در متن\n"))

    def test_detects_trailing_whitespace(self):
        self.assertIn("W001", self.rules("متن  \n"))

    def test_detects_repeated_spaces(self):
        self.assertIn("W103", self.rules("این  متن   آزمایشی است\n"))

    def test_does_not_mutate_source(self):
        source = "متن عربي\n"
        lint_text(source)
        self.assertEqual(source, "متن عربي\n")

    def test_clean_mixed_language_sentence(self):
        self.assertEqual(self.rules("برای اجرا از گزینه `--dry-run` استفاده کنید.\n"), set())

    def test_inline_code_mask_does_not_create_false_repeated_spaces(self):
        self.assertNotIn("W103", self.rules("متن `code` ادامه دارد.\n"))

    def test_url_mask_does_not_create_false_repeated_spaces(self):
        self.assertNotIn("W103", self.rules("متن https://example.com ادامه دارد.\n"))


if __name__ == "__main__":
    unittest.main()
