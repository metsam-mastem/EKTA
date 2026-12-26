from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "apps/gamefoundry/samples/canvas-starter"


class BrowserCanvasSampleTests(unittest.TestCase):
    def test_project_manifest_has_web_target_and_original_rights_record(self):
        manifest = json.loads((SAMPLE / "game.project.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["engine"]["adapter_id"], "browser-canvas")
        self.assertIn("web", manifest["targets"])
        self.assertTrue(manifest["rights_record"])

    def test_sample_is_self_contained_and_has_interaction_controls(self):
        html = (SAMPLE / "index.html").read_text(encoding="utf-8")
        self.assertIn('getContext("2d")', html)
        self.assertIn('addEventListener("keydown"', html)
        self.assertIn('pointermove', html)
        self.assertIn('Start / Restart', html)
        self.assertNotIn("https://", html)
        self.assertNotIn("http://", html)


if __name__ == "__main__":
    unittest.main()
