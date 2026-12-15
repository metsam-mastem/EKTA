"""Contract tests for the private VIA Dropbox intake manifest schema."""

import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


SCHEMA_PATH = (
    Path(__file__).resolve().parents[1]
    / "projects"
    / "vision-intelligence-agent"
    / "ingestion"
    / "dropbox"
    / "schemas"
    / "dropbox-source-object.schema.json"
)


class DropboxIntakeSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(
            cls.schema, format_checker=FormatChecker()
        )

    def valid_record(self):
        return {
            "schema_version": "0.1.0",
            "asset_id": "dba_0123456789abcdef01234567",
            "source": {
                "provider": "dropbox",
                "file_id": "id:AbCd-_12",
                "namespace_ref": None,
                "path_display": "/private/example.jpg",
                "object_type": "file",
                "client_modified": None,
                "server_modified": None,
            },
            "object_type": "image",
            "byte_size": 1024,
            "privacy_class": "PERSONAL",
            "rights_status": "UNKNOWN",
            "processing_status": "DISCOVERED",
            "discovered_at": "2026-12-15T17:00:00Z",
        }

    def test_schema_is_valid_draft_2020_12(self):
        Draft202012Validator.check_schema(self.schema)

    def test_minimal_private_image_record_is_valid(self):
        self.assertEqual(list(self.validator.iter_errors(self.valid_record())), [])

    def test_invalid_asset_id_is_rejected(self):
        record = self.valid_record()
        record["asset_id"] = "dropbox-123"
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_invalid_sha256_is_rejected(self):
        record = self.valid_record()
        record["content_sha256"] = "not-a-hash"
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_unregistered_processing_state_is_rejected(self):
        record = self.valid_record()
        record["processing_status"] = "DONE"
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_unexpected_private_field_is_rejected(self):
        record = self.valid_record()
        record["personal_access_token"] = "must-never-be-stored"
        self.assertTrue(list(self.validator.iter_errors(record)))


if __name__ == "__main__":
    unittest.main()
