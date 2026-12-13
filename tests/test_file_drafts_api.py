import sys
import tempfile
import unittest
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from ekta_runtime.file_drafts_api import create_file_drafts_router


class LocalFileDraftApiTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "sample.py").write_text("value = 1\n", encoding="utf-8")
        (self.root / "README.md").write_text("# Test\n", encoding="utf-8")
        (self.root / ".env").write_text("TOKEN=do-not-read\n", encoding="utf-8")
        (self.root / ".git").mkdir()
        (self.root / ".git" / "config").write_text("[core]\n", encoding="utf-8")
        app = FastAPI()
        app.include_router(create_file_drafts_router(self.root))
        self.client = TestClient(app, client=("127.0.0.1", 12345))

    def tearDown(self):
        self.temp.cleanup()

    def test_open_returns_source_hash_without_mutating_file(self):
        response = self.client.post("/api/v1/file-editor/open", json={"path": "sample.py"})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["content"], "value = 1\n")
        self.assertEqual(len(data["sha256"]), 64)
        self.assertFalse(data["canonical_write"])
        self.assertEqual((self.root / "sample.py").read_text(encoding="utf-8"), "value = 1\n")

    def test_draft_is_staged_and_diff_is_available(self):
        opened = self.client.post("/api/v1/file-editor/open", json={"path": "sample.py"}).json()
        response = self.client.post("/api/v1/file-editor/drafts", json={
            "path": "sample.py",
            "base_sha256": opened["sha256"],
            "content": "value = 2\n",
        })
        self.assertEqual(response.status_code, 201)
        draft_id = response.json()["draft_id"]
        self.assertFalse(response.json()["canonical_write"])
        self.assertEqual((self.root / "sample.py").read_text(encoding="utf-8"), "value = 1\n")
        detail = self.client.get(f"/api/v1/file-editor/drafts/{draft_id}")
        self.assertEqual(detail.status_code, 200)
        self.assertTrue(detail.json()["source_is_unchanged"])
        self.assertIn("-value = 1", detail.json()["unified_diff"])
        self.assertIn("+value = 2", detail.json()["unified_diff"])

    def test_stale_source_is_rejected(self):
        opened = self.client.post("/api/v1/file-editor/open", json={"path": "sample.py"}).json()
        (self.root / "sample.py").write_text("value = 3\n", encoding="utf-8")
        response = self.client.post("/api/v1/file-editor/drafts", json={
            "path": "sample.py",
            "base_sha256": opened["sha256"],
            "content": "value = 2\n",
        })
        self.assertEqual(response.status_code, 409)

    def test_protected_and_unsupported_paths_are_rejected(self):
        for path, expected in (("../outside.py", 400), (".env", 403), (".git/config", 403), ("image.png", 415)):
            with self.subTest(path=path):
                response = self.client.post("/api/v1/file-editor/open", json={"path": path})
                self.assertEqual(response.status_code, expected)

    def test_symlink_source_is_rejected(self):
        outside = self.root.parent / (self.root.name + "-outside.py")
        outside.write_text("secret = True\n", encoding="utf-8")
        try:
            (self.root / "linked.py").symlink_to(outside)
            response = self.client.post("/api/v1/file-editor/open", json={"path": "linked.py"})
            self.assertEqual(response.status_code, 400)
        finally:
            outside.unlink(missing_ok=True)

    def test_draft_listing_does_not_expose_content(self):
        opened = self.client.post("/api/v1/file-editor/open", json={"path": "README.md"}).json()
        self.client.post("/api/v1/file-editor/drafts", json={
            "path": "README.md", "base_sha256": opened["sha256"], "content": "# Changed\n"
        })
        data = self.client.get("/api/v1/file-editor/drafts").json()
        self.assertEqual(data["count"], 1)
        self.assertNotIn("content", data["items"][0])


if __name__ == "__main__":
    unittest.main()
