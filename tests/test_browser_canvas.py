import tempfile
import unittest
import zipfile
from pathlib import Path

from ekta_runtime.browser_canvas import inspect_project, package_project

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "apps/gamefoundry/samples/canvas-starter"


class BrowserCanvasAdapterTests(unittest.TestCase):
    def test_inspect_is_non_executing(self):
        report = inspect_project(SAMPLE)
        self.assertEqual(report["status"], "INSPECTED")
        self.assertFalse(report["execution_performed"])
        self.assertFalse(report["network_access_performed"])

    def test_packages_static_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "starter.zip"
            report = package_project(SAMPLE, output)
            self.assertEqual(report["status"], "PACKAGED")
            self.assertTrue(output.is_file())
            with zipfile.ZipFile(output) as archive:
                self.assertIn("index.html", archive.namelist())
                self.assertIn("game.project.json", archive.namelist())

    def test_rejects_output_inside_project(self):
        with self.assertRaisesRegex(ValueError, "outside the project"):
            package_project(SAMPLE, SAMPLE / "build.zip")


if __name__ == "__main__":
    unittest.main()
