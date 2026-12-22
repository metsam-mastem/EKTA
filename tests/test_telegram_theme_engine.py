import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "tools" / "telegram_theme" / "build_package.py"
SPEC = importlib.util.spec_from_file_location("ttcpe_builder", MODULE_PATH)
builder = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(builder)


class ThemeEngineTests(unittest.TestCase):
    def sample(self):
        return json.loads((MODULE_PATH.parent / "examples" / "githaaa-industrial.json").read_text(encoding="utf-8"))

    def test_sample_manifest_validates(self):
        self.assertEqual(builder.validate_manifest(self.sample())["schema_version"], 1)

    def test_rejects_invalid_hex(self):
        data = self.sample()
        data["colors"]["amber"] = "orange"
        with self.assertRaises(builder.ManifestError):
            builder.validate_manifest(data)

    def test_rejects_unknown_color_token(self):
        data = self.sample()
        data["theme_keys"]["windowBackgroundWhite"] = "missing"
        with self.assertRaises(builder.ManifestError):
            builder.validate_manifest(data)

    def test_theme_render_is_sorted_and_uses_hex(self):
        output = builder.render_theme(self.sample())
        self.assertIn("windowBackgroundWhite=#101519", output)
        self.assertLess(output.index("actionBarDefault="), output.index("windowBackgroundWhite="))

    def test_package_contains_expected_artifacts_and_hashes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "input.json"
            manifest.write_text(json.dumps(self.sample()), encoding="utf-8")
            output = root / "out"
            archive = builder.build(manifest, output)
            self.assertTrue(archive.is_file())
            expected_theme_file = builder.safe_stem(self.sample()['theme_name']) + ".attheme"
            self.assertTrue((output / "theme" / expected_theme_file).is_file())
            self.assertTrue((output / "channel" / "post.md").is_file())
            self.assertTrue((output / "preview" / "index.html").is_file())
            meta = json.loads((output / "package-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(len(meta["files"]), 3)
            for item in meta["files"]:
                self.assertEqual(item["sha256"], builder.sha256(output / item["path"]))

    def test_refuses_nonempty_output_without_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "input.json"
            manifest.write_text(json.dumps(self.sample()), encoding="utf-8")
            output = root / "out"
            output.mkdir()
            (output / "keep.txt").write_text("preserve", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                builder.build(manifest, output)


    def test_build_is_byte_for_byte_reproducible(self):
        import hashlib
        import os
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "input.json"
            manifest.write_text(json.dumps(self.sample()), encoding="utf-8")
            first = root / "first"
            second = root / "second"
            with patch.dict(os.environ, {"SOURCE_DATE_EPOCH": "1735689600"}):
                archive_one = builder.build(manifest, first)
                archive_two = builder.build(manifest, second)
            digest_one = hashlib.sha256(archive_one.read_bytes()).hexdigest()
            digest_two = hashlib.sha256(archive_two.read_bytes()).hexdigest()
            self.assertEqual(digest_one, digest_two)
            meta_one = json.loads((first / "package-manifest.json").read_text(encoding="utf-8"))
            meta_two = json.loads((second / "package-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(meta_one["generated_at_utc"], "2025-01-01T00:00:00+00:00")
            self.assertEqual(meta_one, meta_two)

    def test_rejects_source_date_epoch_before_zip_minimum(self):
        import os
        from unittest.mock import patch

        with patch.dict(os.environ, {"SOURCE_DATE_EPOCH": "0"}):
            with self.assertRaises(ValueError):
                builder.reproducible_timestamp()

    def test_rejects_non_integer_source_date_epoch(self):
        import os
        from unittest.mock import patch

        with patch.dict(os.environ, {"SOURCE_DATE_EPOCH": "invalid"}):
            with self.assertRaises(ValueError):
                builder.reproducible_timestamp()


if __name__ == "__main__":
    unittest.main()
