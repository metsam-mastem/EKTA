import unittest

from writing_lint import lint_text

class WritingLintTests(unittest.TestCase):
    def test_detects_arabic_yeh_in_persian_text(self):
        findings = lint_text("این متن عربي است\n")
        self.assertIn("W101", {f.rule for f in findings})

    def test_ignores_code_fence(self):
        findings = lint_text("```text\nعربي\n```\n")
        self.assertNotIn("W101", {f.rule for f in findings})

    def test_ignores_inline_code(self):
        findings = lint_text("فرمان `echo عربي` اجرا شد.\n")
        self.assertNotIn("W101", {f.rule for f in findings})

    def test_detects_trailing_space(self):
        findings = lint_text("متن  \n")
        self.assertIn("W001", {f.rule for f in findings})

    def test_does_not_mutate_source(self):
        source = "متن عربي\n"
        lint_text(source)
        self.assertEqual(source, "متن عربي\n")

if __name__ == "__main__":
    unittest.main()
