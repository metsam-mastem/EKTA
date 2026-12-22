import json
import tempfile
import unittest
from pathlib import Path

from ekta_runtime.game_project import validate_project

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "apps/gamefoundry/samples/canvas-starter"


class GameProjectValidationTests(unittest.TestCase):
    def test_canvas_sample_validates_without_execution(self):
        report = validate_project(SAMPLE)
        self.assertEqual(report["status"], "VALID")
        self.assertFalse(report["executed_project_code"])
        self.assertEqual(report["entry_point"], "index.html")

    def test_rejects_entry_point_path_escape(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "project"
            root.mkdir()
            outside = Path(tmp) / "outside.html"
            outside.write_text("<h1>outside</h1>", encoding="utf-8")
            manifest = {
                "schema_version": "1.0",
                "game_id": "test.escape",
                "engine": {"adapter_id": "browser-canvas"},
                "targets": ["web"],
                "entry_scene": "../outside.html",
            }
            (root / "game.project.json").write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "inside the project"):
                validate_project(root)

    def test_rejects_malformed_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "game.project.json").write_text("{broken", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "valid UTF-8 JSON"):
                validate_project(root)

    def test_rejects_non_string_target_and_adapter(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_text("ok", encoding="utf-8")
            manifest = {
                "schema_version": "1.0",
                "game_id": "test.invalid",
                "engine": {"adapter_id": 7},
                "targets": ["web", ""],
                "entry_point": "index.html",
            }
            (root / "game.project.json").write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "adapter_id"):
                validate_project(root)

    def test_rejects_missing_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "empty"
            project.mkdir()
            with self.assertRaisesRegex(ValueError, "Missing game.project.json"):
                validate_project(project)


if __name__ == "__main__":
    unittest.main()
