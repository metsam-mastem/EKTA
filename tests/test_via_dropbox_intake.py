import json
import sqlite3
import stat
import tempfile
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from ekta_runtime.dropbox_intake import inventory, normalize_entry, export_jsonl, open_store


SCHEMA_PATH = (
    Path(__file__).resolve().parents[1]
    / "projects"
    / "vision-intelligence-agent"
    / "ingestion"
    / "dropbox"
    / "schemas"
    / "dropbox-source-object.schema.json"
)


class FakeDropboxAPI:
    def __init__(self):
        self.first_calls = 0
        self.continue_calls = 0

    def list_folder(self, path, recursive, limit):
        self.first_calls += 1
        return {
            "entries": [{
                ".tag": "file",
                "id": "id:image-001",
                "name": "photo.jpg",
                "path_display": "/Camera Uploads/photo.jpg",
                "path_lower": "/camera uploads/photo.jpg",
                "size": 1234,
                "rev": "rev-a",
                "client_modified": "2026-12-15T10:00:00Z",
                "server_modified": "2026-12-15T10:01:00Z",
            }],
            "cursor": "cursor-page-2",
            "has_more": True,
        }

    def list_folder_continue(self, cursor):
        self.continue_calls += 1
        self.assert_cursor = cursor
        return {
            "entries": [{
                ".tag": "file",
                "id": "id:video-002",
                "name": "clip.mp4",
                "path_display": "/Camera Uploads/clip.mp4",
                "path_lower": "/camera uploads/clip.mp4",
                "size": 9876,
                "rev": "rev-b",
            }],
            "cursor": "cursor-complete",
            "has_more": False,
        }


class DropboxIntakeWorkerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(
            cls.schema, format_checker=FormatChecker()
        )

    def test_normalized_image_record_matches_manifest_schema(self):
        record = normalize_entry({
            ".tag": "file",
            "id": "id:image-001",
            "name": "photo.jpg",
            "path_display": "/Camera Uploads/photo.jpg",
            "path_lower": "/camera uploads/photo.jpg",
            "size": 1234,
            "rev": "rev-a",
        }, "2026-12-15T10:00:00Z")
        self.assertEqual(list(self.validator.iter_errors(record)), [])
        self.assertEqual(record["object_type"], "image")
        self.assertEqual(record["processing_status"], "METADATA_CAPTURED")
        self.assertEqual(record["retention"]["decision"], "RETAIN")

    def test_folder_is_inventory_object_not_knowledge_claim(self):
        record = normalize_entry({
            ".tag": "folder",
            "id": "id:folder-001",
            "name": "Camera Uploads",
            "path_display": "/Camera Uploads",
            "path_lower": "/camera uploads",
        }, "2026-12-15T10:00:00Z")
        self.assertEqual(list(self.validator.iter_errors(record)), [])
        self.assertEqual(record["object_type"], "unknown")
        self.assertEqual(record["source"]["object_type"], "folder")
        self.assertEqual(record["byte_size"], 0)

    def test_inventory_resumes_from_saved_cursor_without_repeating_first_page(self):
        api = FakeDropboxAPI()
        db = open_store(Path(":memory:"))
        first = inventory(api, db, max_pages=1)
        self.assertEqual(first["status"], "PARTIAL")
        self.assertEqual(first["unique_objects_in_store"], 1)

        second = inventory(api, db)
        self.assertEqual(second["status"], "PASS")
        self.assertEqual(second["unique_objects_in_store"], 2)
        self.assertEqual(api.first_calls, 1)
        self.assertEqual(api.continue_calls, 1)
        self.assertEqual(api.assert_cursor, "cursor-page-2")

    def test_private_store_and_export_permissions(self):
        with tempfile.TemporaryDirectory() as directory:
            db_path = Path(directory) / "private" / "inventory.sqlite3"
            db = open_store(db_path)
            try:
                self.assertEqual(stat.S_IMODE(db_path.stat().st_mode), 0o600)
                output = Path(directory) / "manifest.jsonl"
                export_jsonl(db, output)
                self.assertEqual(stat.S_IMODE(output.stat().st_mode), 0o600)
            finally:
                db.close()

    def test_database_symlink_is_rejected_without_touching_target(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "target.sqlite3"
            target.write_text("sentinel", encoding="utf-8")
            link = Path(directory) / "private.sqlite3"
            link.symlink_to(target)
            with self.assertRaises(ValueError):
                open_store(link)
            self.assertEqual(target.read_text(encoding="utf-8"), "sentinel")

    def test_export_temp_symlink_is_rejected_without_touching_target(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "target.jsonl"
            target.write_text("sentinel", encoding="utf-8")
            output = Path(directory) / "manifest.jsonl"
            temp = output.with_suffix(output.suffix + ".tmp")
            temp.symlink_to(target)
            db = open_store(Path(":memory:"))
            try:
                with self.assertRaises(ValueError):
                    export_jsonl(db, output)
                self.assertEqual(target.read_text(encoding="utf-8"), "sentinel")
            finally:
                db.close()

    def test_manifest_export_is_jsonl_and_private_path_is_not_normalized_away(self):
        api = FakeDropboxAPI()
        db = open_store(Path(":memory:"))
        inventory(api, db)
        output = Path(self._testMethodName + ".jsonl")
        try:
            count = export_jsonl(db, output)
            self.assertEqual(count, 2)
            records = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()]
            self.assertIn("/Camera Uploads/photo.jpg", [record["source"]["path_display"] for record in records])
        finally:
            output.unlink(missing_ok=True)
            db.close()


if __name__ == "__main__":
    unittest.main()
