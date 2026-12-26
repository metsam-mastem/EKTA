import json
import tempfile
import unittest
from pathlib import Path

from tools.avatar_engineering.prompt_compiler import (
    InputError, compile_prompt, plan_subtitles, resolve_profile, validate_brief
)


class AvatarPromptCompilerTests(unittest.TestCase):
    def test_prompt_output_is_plan_only_and_deterministic(self):
        brief = {"subject": "A copper-haired fictional inventor", "style": "cyberpunk",
                 "use": "profile_picture", "mood": "confident", "background": "city_night",
                 "colors": "obsidian, copper", "variations": 3}
        first = compile_prompt(brief)
        second = compile_prompt(brief)
        self.assertEqual(first, second)
        self.assertEqual(first["aspect_ratio"], "1:1")
        self.assertEqual(len(first["variants"]), 3)
        self.assertFalse(first["execution"]["performed"])
        self.assertEqual(first["execution"]["mode"], "PLAN_ONLY")

    def test_prompt_defaults(self):
        result = validate_brief({"subject": "fictional character"})
        self.assertEqual(result["variations"], 4)
        self.assertEqual(result["style"], "professional_headshot")

    def test_invalid_style_rejected(self):
        with self.assertRaises(InputError):
            compile_prompt({"subject": "subject", "style": "not-a-style"})

    def test_variation_bounds_rejected(self):
        for value in (0, 7, True, 2.5):
            with self.subTest(value=value), self.assertRaises(InputError):
                validate_brief({"subject": "subject", "variations": value})

    def test_subject_required_and_limited(self):
        with self.assertRaises(InputError):
            validate_brief({"subject": "  "})
        with self.assertRaises(InputError):
            validate_brief({"subject": "x" * 2001})

    def test_profile_resolver(self):
        profile = resolve_profile("square-master")
        self.assertEqual(profile["width"], 1024)
        self.assertEqual(profile["height"], 1024)
        with self.assertRaises(InputError):
            resolve_profile("not-found")

    def test_subtitle_output_contains_srt_and_vtt(self):
        result = plan_subtitles("This is a deterministic subtitle planning test.", words_per_minute=120)
        self.assertGreaterEqual(len(result["cues"]), 1)
        self.assertIn("-->", result["srt"])
        self.assertTrue(result["vtt"].startswith("WEBVTT"))
        self.assertEqual(result["timing_basis"], "ESTIMATED_FROM_WORD_COUNT")

    def test_subtitle_limits(self):
        with self.assertRaises(InputError):
            plan_subtitles("hello", words_per_minute=20)
        with self.assertRaises(InputError):
            plan_subtitles("hello", max_chars=5)


if __name__ == "__main__":
    unittest.main()
