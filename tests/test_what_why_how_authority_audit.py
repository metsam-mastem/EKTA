import json
import tempfile
import unittest
from pathlib import Path

from tools.what_why_how.audit_existing_authorities import audit_existing_authorities


class ExistingAuthorityAuditTests(unittest.TestCase):
    def _fixture(self, root: Path):
        for relative in (
            "SOURCE/registry", "config/delivery",
            "docs/APP_ATLAS/catalog",
        ):
            (root / relative).mkdir(parents=True, exist_ok=True)
        (root / "SOURCE/registry/catalog.json").write_text(json.dumps({
            "resources": [{"id": "source-a"}, {"id": "source-b"}]
        }), encoding="utf-8")
        (root / "SOURCE/registry/resource-registry.snapshot.json").write_text(
            json.dumps({"summary": {"record_count": 2}}), encoding="utf-8")
        (root / "config/delivery/delivery-registry.json").write_text(json.dumps({
            "profiles": [{"id": "source-portable"}],
            "artifact_classes": [{"id": "SOURCE"}],
        }), encoding="utf-8")
        (root / "docs/APP_ATLAS/catalog/evidence.jsonl").write_text(
            '{"evidence_id":"ev-1"}\n{"evidence_id":"ev-2"}\n', encoding="utf-8")
        (root / "docs/APP_ATLAS/catalog/repository-resources.jsonl").write_text(
            '{"resource_id":"repo-1","evidence_ids":["ev-1","ev-2"]}\n',
            encoding="utf-8")

    def test_valid_existing_authorities_pass_and_remain_read_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            before = (root / "SOURCE/registry/catalog.json").read_bytes()
            report = audit_existing_authorities(root, "abc123")
            self.assertEqual(report["summary"]["status"], "PASS")
            self.assertEqual(report["summary"]["passed"], 6)
            self.assertFalse(report["canonical_write_performed"])
            self.assertEqual(before, (root / "SOURCE/registry/catalog.json").read_bytes())

    def test_unresolved_evidence_reference_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            target = root / "docs/APP_ATLAS/catalog/repository-resources.jsonl"
            target.write_text(
                '{"resource_id":"repo-1","evidence_ids":["missing"]}\n',
                encoding="utf-8")
            report = audit_existing_authorities(root)
            self.assertEqual(report["summary"]["status"], "REVIEW_REQUIRED")
            self.assertEqual(report["findings"]["unresolved_evidence_references"][0]["evidence_id"], "missing")

    def test_duplicate_ids_are_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            target = root / "docs/APP_ATLAS/catalog/evidence.jsonl"
            target.write_text('{"evidence_id":"ev-1"}\n{"evidence_id":"ev-1"}\n', encoding="utf-8")
            report = audit_existing_authorities(root)
            self.assertIn("ev-1", report["findings"]["duplicate_evidence_ids"])


if __name__ == "__main__":
    unittest.main()
