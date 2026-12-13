from __future__ import annotations

import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

from ekta_runtime.source_tools_api import create_source_tools_router


class SourceToolsApiTests(unittest.TestCase):
    def make_client(self, root: Path, host: str = "127.0.0.1") -> TestClient:
        app = FastAPI()
        app.include_router(create_source_tools_router(root))
        return TestClient(app, client=(host, 12345))

    def test_local_zip_upload_and_inspection(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "fixture.zip"
            with zipfile.ZipFile(source, "w") as archive:
                archive.writestr("fixture/README.md", "# fixture")
                archive.writestr("fixture/LICENSE", "MIT")
            client = self.make_client(root)
            response = client.post(
                "/api/v1/source-tools/archives",
                content=source.read_bytes(),
                headers={"X-File-Name": "fixture.zip", "Content-Type": "application/zip"},
            )
            self.assertEqual(response.status_code, 201)
            payload = response.json()
            self.assertEqual(payload["file_count"], 2)
            self.assertFalse(payload["extraction_performed"])
            self.assertTrue((root / ".ekta" / "source-inbox" / "fixture.zip").is_file())
            inspected = client.post(
                "/api/v1/source-tools/inspect",
                json={"filename": "fixture.zip"},
            )
            self.assertEqual(inspected.status_code, 200)
            self.assertEqual(inspected.json()["sha256"], payload["sha256"])

    def test_archive_upload_rejects_bad_names_and_invalid_zip(self):
        with tempfile.TemporaryDirectory() as temp:
            client = self.make_client(Path(temp))
            bad_name = client.post(
                "/api/v1/source-tools/archives",
                content=b"not a zip",
                headers={"X-File-Name": "../bad.zip"},
            )
            self.assertEqual(bad_name.status_code, 400)
            invalid_zip = client.post(
                "/api/v1/source-tools/archives",
                content=b"not a zip",
                headers={"X-File-Name": "bad.zip"},
            )
            self.assertEqual(invalid_zip.status_code, 400)

    def test_repo_activity_and_curate_are_local(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "test@example.invalid"], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "EKTA Test"], check=True)
            (root / "sample.py").write_text("print('ok')\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "sample.py"], check=True)
            subprocess.run(["git", "-C", str(root), "commit", "-qm", "initial"], check=True)
            client = self.make_client(root)
            activity = client.get("/api/v1/source-tools/repo-activity?relative_path=.")
            self.assertEqual(activity.status_code, 200)
            self.assertFalse(activity.json()["remote_access"])
            curated = client.post(
                "/api/v1/source-tools/curate",
                json={"records": ["alpha beta", "alpha beta", "gamma delta"]},
            )
            self.assertEqual(curated.status_code, 200)
            self.assertEqual(curated.json()["output_count"], 2)

    def test_symlinked_source_inbox_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "root"
            outside = Path(temp) / "outside"
            root.mkdir()
            outside.mkdir()
            (root / ".ekta").symlink_to(outside, target_is_directory=True)
            client = self.make_client(root)
            response = client.post(
                "/api/v1/source-tools/archives",
                content=b"ignored",
                headers={"X-File-Name": "sample.zip"},
            )
            self.assertEqual(response.status_code, 400)
            self.assertEqual(list(outside.iterdir()), [])

    def test_repo_activity_rejects_parent_traversal(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            client = self.make_client(root)
            response = client.get("/api/v1/source-tools/repo-activity?relative_path=..")
            self.assertEqual(response.status_code, 400)

    def test_non_loopback_clients_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            client = self.make_client(Path(temp), host="10.0.0.8")
            response = client.get("/api/v1/source-tools/status")
            self.assertEqual(response.status_code, 403)


if __name__ == "__main__":
    unittest.main()
