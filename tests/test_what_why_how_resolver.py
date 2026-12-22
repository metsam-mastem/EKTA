import json
import tempfile
import unittest
from pathlib import Path

from tools.what_why_how.resolve_authority import resolve_authority


class TypedAuthorityResolverTests(unittest.TestCase):
    def _root(self):
        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name)
        (root / "SOURCE/registry").mkdir(parents=True)
        (root / "docs/APP_ATLAS/catalog").mkdir(parents=True)
        (root / "SOURCE/registry/catalog.json").write_text(json.dumps({
            "resources": [{"id": "src-1", "name": "Source One"}]
        }), encoding="utf-8")
        (root / "docs/APP_ATLAS/catalog/evidence.jsonl").write_text(
            '{"evidence_id":"ev-1","claim":"Claim"}\\n', encoding="utf-8")
        (root / "docs/APP_ATLAS/catalog/repository-resources.jsonl").write_text(
            '{"resource_id":"repo-1","evidence_ids":["ev-1"]}\\n', encoding="utf-8")
        return tmp, root

    def test_resolves_json_authority_with_revision_and_digest(self):
        tmp, root = self._root()
        self.addCleanup(tmp.cleanup)
        result = resolve_authority(root, "source", "src-1", "abc123")
        self.assertEqual(result["status"], "RESOLVED")
        self.assertEqual(result["source_revision"], "abc123")
        self.assertEqual(result["record"]["name"], "Source One")
        self.assertEqual(result["provenance"]["locator"], {"json_pointer": "/resources/0"})
        self.assertEqual(len(result["provenance"]["content_sha256"]), 64)
        self.assertFalse(result["canonical_write_performed"])

    def test_resolves_jsonl_with_exact_line_locator(self):
        tmp, root = self._root()
        self.addCleanup(tmp.cleanup)
        result = resolve_authority(root, "evidence", "ev-1")
        self.assertEqual(result["status"], "RESOLVED")
        self.assertEqual(result["provenance"]["locator"], {"line": 1})

    def test_missing_id_is_not_found(self):
        tmp, root = self._root()
        self.addCleanup(tmp.cleanup)
        result = resolve_authority(root, "evidence", "missing")
        self.assertEqual(result["status"], "NOT_FOUND")
        self.assertNotIn("record", result)

    def test_duplicate_id_is_ambiguous_not_first_match(self):
        tmp, root = self._root()
        self.addCleanup(tmp.cleanup)
        path = root / "docs/APP_ATLAS/catalog/evidence.jsonl"
        path.write_text(
            '{"evidence_id":"ev-1"}\\n{"evidence_id":"ev-1"}\\n',
            encoding="utf-8")
        result = resolve_authority(root, "evidence", "ev-1")
        self.assertEqual(result["status"], "AMBIGUOUS")
        self.assertEqual(result["match_count"], 2)
        self.assertEqual(len(result["candidate_locators"]), 2)


if __name__ == "__main__":
    unittest.main()
