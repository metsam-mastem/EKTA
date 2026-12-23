from __future__ import annotations

import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from document_governance import validate_registry


class DocumentGovernanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "docs").mkdir()
        (self.root / "docs" / "a.md").write_text("# A\n", encoding="utf-8")
        (self.root / "docs" / "policy.md").write_text("# Policy\n", encoding="utf-8")
        self.registry = self.root / "registry.json"
        self.record = {"id":"EKTA-DOC-A","path":"docs/a.md","owner":"maintainer","status":"PROPOSED","version":"0.1.0","created_at":"2026-01-01","reviewed_at":None,"review_interval_days":180,"validation":{"status":"NOT_RUN","commit_sha":None},"successor":None}
        self.data = {"schema_version":1,"policy_reference":"docs/policy.md","status_vocabulary":["DRAFT","PROPOSED","APPROVED","IMPLEMENTED","VALIDATED","SUPERSEDED","BLOCKED","RESEARCHED"],"documents":[self.record]}

    def tearDown(self):
        self.temp.cleanup()

    def run_check(self, today=date(2026, 2, 1)):
        self.registry.write_text(json.dumps(self.data), encoding="utf-8")
        return validate_registry(self.registry, self.root, today)

    def test_valid_record_passes(self):
        errors, warnings = self.run_check()
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("has not been reviewed", warnings[0])

    def test_missing_document_fails(self):
        self.data["documents"][0]["path"] = "docs/missing.md"
        errors, _ = self.run_check()
        self.assertTrue(any("does not exist" in e for e in errors))

    def test_duplicate_ids_fail(self):
        self.data["documents"].append(dict(self.record))
        errors, _ = self.run_check()
        self.assertTrue(any("duplicate document id" in e for e in errors))

    def test_duplicate_paths_fail(self):
        self.data["documents"].append(dict(self.record, id="EKTA-DOC-B"))
        errors, _ = self.run_check()
        self.assertTrue(any("duplicate document path" in e for e in errors))

    def test_path_escape_fails(self):
        self.data["documents"][0]["path"] = "../outside.md"
        errors, _ = self.run_check()
        self.assertTrue(any("escapes repository root" in e for e in errors))

    def test_unknown_status_fails(self):
        self.data["documents"][0]["status"] = "DONE"
        errors, _ = self.run_check()
        self.assertTrue(any("status is not" in e for e in errors))

    def test_validated_requires_pass_and_sha(self):
        self.data["documents"][0]["status"] = "VALIDATED"
        errors, _ = self.run_check()
        self.assertTrue(any("requires PASS" in e for e in errors))

    def test_validated_with_evidence_passes(self):
        self.data["documents"][0]["status"] = "VALIDATED"
        self.data["documents"][0]["validation"] = {"status":"PASS","commit_sha":"a"*40}
        errors, _ = self.run_check()
        self.assertEqual(errors, [])

    def test_superseded_requires_successor(self):
        self.data["documents"][0]["status"] = "SUPERSEDED"
        errors, _ = self.run_check()
        self.assertTrue(any("requires successor" in e for e in errors))

    def test_overdue_review_is_warning(self):
        self.data["documents"][0]["reviewed_at"] = "2026-01-01"
        errors, warnings = self.run_check(date(2026, 9, 1))
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)

    def test_review_before_creation_fails(self):
        self.data["documents"][0]["reviewed_at"] = "2025-12-31"
        errors, _ = self.run_check()
        self.assertTrue(any("cannot precede" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
