from pathlib import Path
import json
import unittest
from unittest.mock import patch

from ekta_runtime.gamefoundry import REGISTRY, discover, load_registry


class GameFoundryRegistryTests(unittest.TestCase):
    def test_registry_is_valid_and_ids_are_unique(self):
        data = load_registry()
        ids = [item["id"] for item in data["engines"]]
        self.assertGreaterEqual(len(ids), 20)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(data["policy"]["auto_execute"] is False)

    def test_catalog_includes_core_engines_and_tools(self):
        ids = {item["id"] for item in load_registry()["engines"]}
        for required in ("godot", "phaser", "bevy", "defold", "unreal",
                         "unity", "babylonjs", "threejs", "blender", "sgdk"):
            self.assertIn(required, ids)

    def test_discovery_only_checks_path_and_never_runs_binaries(self):
        data = load_registry()
        with patch("ekta_runtime.gamefoundry.shutil.which", side_effect=lambda name: "/usr/bin/" + name if name == "godot" else None) as which:
            rows = discover(data)
        godot = next(row for row in rows if row["id"] == "godot")
        self.assertEqual(godot["status"], "DETECTED")
        self.assertEqual(godot["found_executables"], ["godot"])
        self.assertTrue(which.called)
        self.assertTrue(all(row["status"] in ("DETECTED", "NOT_INSTALLED") for row in rows))

    def test_duplicate_ids_are_rejected(self):
        data = load_registry()
        data["engines"].append(dict(data["engines"][0]))
        with self.assertRaisesRegex(ValueError, "Duplicate engine id"):
            # validate through a temporary registry file
            import tempfile
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / "registry.json"
                path.write_text(json.dumps(data), encoding="utf-8")
                load_registry(path)


if __name__ == "__main__":
    unittest.main()
