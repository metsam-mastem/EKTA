from __future__ import annotations

import json
import pathlib
import unittest

from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data/repository-intelligence/awesome-rea-native-analysis.jsonl"
MANIFEST = ROOT / "data/repository-intelligence/awesome-rea-native-analysis.manifest.json"
SCHEMA = ROOT / "schemas/repository-intelligence/awesome-rea-native-analysis-record.schema.json"


class AwesomeReaNativeAnalysisCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        cls.schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        cls.rows = [
            json.loads(line)
            for line in DATA.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]

    def test_record_schema(self):
        validator = Draft202012Validator(self.schema)
        errors = [error for row in self.rows for error in validator.iter_errors(row)]
        self.assertEqual(errors, [])

    def test_manifest_count_matches_dataset(self):
        self.assertEqual(len(self.rows), self.manifest["parsed_line_count"])
        self.assertEqual(len(self.rows), 838)
        self.assertEqual(
            len({row["repository_url"].lower() for row in self.rows}),
            self.manifest["unique_repository_count"],
        )

    def test_all_records_remain_unreviewed(self):
        self.assertTrue(all(row["review_status"] == "DISCOVERED_NOT_REVIEWED" for row in self.rows))
        self.assertTrue(all(
            row["license_status"] == "INDIVIDUAL_REPOSITORY_LICENSE_NOT_REVIEWED"
            for row in self.rows
        ))

    def test_source_revision_is_pinned(self):
        self.assertEqual(
            self.manifest["source_revision"],
            "f333d7b65e425d5db485f702613c515c5abfa3f4",
        )


if __name__ == "__main__":
    unittest.main()
