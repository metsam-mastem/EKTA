"""Contract tests for the JARYAN Android Forge local foundation."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT / "runtime"))

from ekta_runtime.android_forge import (
    create_project,
    doctor,
    list_engines,
    validate_manifest,
)


def valid_manifest() -> dict:
    return {
        "schema_version": "1.0",
        "project_id": "JAF-DEMO-001",
        "name": "Demo App",
        "package_id": "org.example.demo",
        "version": "0.1.0",
        "engine": {"id": "android-native", "adapter_api": "1.0"},
        "scope": "personal",
        "created_at": "2026-12-09T12:00:00Z",
    }


class AndroidForgeManifestTests(unittest.TestCase):
    def test_valid_manifest_passes_schema_validation(self):
        errors = validate_manifest(valid_manifest(), ROOT / "schemas" / "android-forge-project.schema.json")
        self.assertEqual(errors, [])

    def test_invalid_package_identifier_is_rejected(self):
        manifest = valid_manifest()
        manifest["package_id"] = "Not A Package"
        errors = validate_manifest(manifest, ROOT / "schemas" / "android-forge-project.schema.json")
        self.assertTrue(any("package_id" in error for error in errors))

    def test_secret_fields_are_rejected(self):
        manifest = valid_manifest()
        manifest["token"] = "must-not-be-accepted"
        errors = validate_manifest(manifest, ROOT / "schemas" / "android-forge-project.schema.json")
        self.assertTrue(errors)


class AndroidForgeProjectTests(unittest.TestCase):
    def test_project_init_creates_manifest_and_readme(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / "DemoApp"
            result = create_project(valid_manifest(), destination, ROOT / "schemas" / "android-forge-project.schema.json")
            self.assertEqual(result["status"], "created")
            self.assertTrue((destination / "forge.project.json").is_file())
            self.assertTrue((destination / "README.md").is_file())
            saved = json.loads((destination / "forge.project.json").read_text(encoding="utf-8"))
            self.assertEqual(saved["project_id"], "JAF-DEMO-001")

    def test_project_init_never_overwrites_existing_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / "Existing"
            destination.mkdir()
            sentinel = destination / "keep.txt"
            sentinel.write_text("preserve", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                create_project(valid_manifest(), destination, ROOT / "schemas" / "android-forge-project.schema.json")
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "preserve")

    def test_project_init_rejects_path_escape(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "workspace"
            root.mkdir()
            outside = Path(temp) / "outside"
            with self.assertRaises(ValueError):
                create_project(valid_manifest(), outside, ROOT / "schemas" / "android-forge-project.schema.json", workspace_root=root)


class AndroidForgeEngineTests(unittest.TestCase):
    def test_engine_registry_is_multi_engine_and_reports_unimplemented_adapters(self):
        engines = list_engines()
        ids = {item["id"] for item in engines}
        self.assertEqual(ids, {"android-native", "flutter", "react-native-expo", "capacitor"})
        native = next(item for item in engines if item["id"] == "android-native")
        self.assertEqual(native["implementation_status"], "SCAFFOLD_ONLY")

    def test_doctor_returns_structured_environment_report(self):
        report = doctor()
        self.assertIn("host", report)
        self.assertIn("tools", report)
        self.assertIn("android-sdk", report["tools"])
        self.assertIn("java", report["tools"])


if __name__ == "__main__":
    unittest.main()
