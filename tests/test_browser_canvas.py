import hashlib
import shutil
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

    def test_packaging_is_byte_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "first.zip"
            second = Path(tmp) / "second.zip"
            first_report = package_project(SAMPLE, first)
            second_report = package_project(SAMPLE, second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            self.assertEqual(first_report["content_sha256"], second_report["content_sha256"])
            self.assertEqual(first_report["archive_sha256"], second_report["archive_sha256"])
            self.assertEqual(first_report["archive_sha256"], hashlib.sha256(first.read_bytes()).hexdigest())
            expected = hashlib.sha256()
            for item in sorted(SAMPLE.rglob("*")):
                if item.is_file() and not item.is_symlink():
                    expected.update(item.relative_to(SAMPLE).as_posix().encode("utf-8") + b"\\0" + item.read_bytes())
            self.assertEqual(first_report["content_sha256"], expected.hexdigest())
            self.assertEqual(first_report["file_count"], second_report["file_count"])

    def test_rejects_output_inside_project(self):
        with self.assertRaisesRegex(ValueError, "outside the project"):
            package_project(SAMPLE, SAMPLE / "build.zip")

    def test_rejects_symlink_in_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "project"
            shutil.copytree(SAMPLE, root)
            outside = Path(tmp) / "outside.txt"
            outside.write_text("not part of the project", encoding="utf-8")
            link = root / "linked.txt"
            try:
                link.symlink_to(outside)
            except (OSError, NotImplementedError):
                self.skipTest("Symlinks are not supported in this environment")
            with self.assertRaisesRegex(ValueError, "Symlinks are not allowed"):
                package_project(root, Path(tmp) / "project.zip")


if __name__ == "__main__":
    unittest.main()
