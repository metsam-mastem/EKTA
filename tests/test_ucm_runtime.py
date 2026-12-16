import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from ekta_runtime.ucm import (apply_cache_cleanup, cache_get, cache_set, cleanup_plan, ingest_bytes, open_store, search_memory)


class UCMRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.db = open_store(self.root / "private" / "ucm.sqlite3")
        self.raw = self.root / "raw"

    def tearDown(self):
        self.db.close()
        self.temp.cleanup()

    def test_ingest_preserves_source_and_emits_canonical_record(self):
        payload = b"# Field note\nMemory becomes knowledge when provenance is preserved."
        schema = Path(__file__).resolve().parents[1] / "schemas" / "ucm" / "memory-record.schema.json"
        result = ingest_bytes(self.db, self.raw, payload, "file:///notes/field-note.md", "text/markdown", schema_path=schema)
        self.assertEqual(result["status"], "INGESTED")
        self.assertEqual(Path(result["record"]["content"]["payload_ref"]).read_bytes(), payload)
        self.assertEqual(result["record"]["integrity"]["digest"], hashlib.sha256(payload).hexdigest())
        self.assertEqual(result["record"]["provenance"]["source_ids"], [result["source_id"]])

    def test_repeat_ingestion_is_idempotent(self):
        payload = b"same bytes"
        first = ingest_bytes(self.db, self.raw, payload, "file:///same.txt", "text/plain")
        second = ingest_bytes(self.db, self.raw, payload, "file:///same.txt", "text/plain")
        self.assertEqual(first["memory_id"], second["memory_id"])
        self.assertEqual(second["status"], "UNCHANGED")
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM memories").fetchone()[0], 1)

    def test_same_bytes_from_distinct_sources_keep_distinct_provenance(self):
        payload = b"shared content"
        a = ingest_bytes(self.db, self.raw, payload, "file:///a.txt", "text/plain")
        b = ingest_bytes(self.db, self.raw, payload, "file:///b.txt", "text/plain")
        self.assertNotEqual(a["source_id"], b["source_id"])
        self.assertEqual(a["digest"], b["digest"])
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM sources").fetchone()[0], 2)

    def test_full_text_search_returns_source_linked_record(self):
        ingest_bytes(self.db, self.raw, b"Canonical memory search token", "file:///search.txt", "text/plain")
        results = search_memory(self.db, "Canonical")
        self.assertEqual(len(results), 1)
        self.assertTrue(results[0]["provenance"]["source_ids"])

    def test_cleanup_is_dry_run_and_never_deletes_canonical_data(self):
        ingest_bytes(self.db, self.raw, b"keep me", "file:///keep.txt", "text/plain")
        self.db.execute(
            "INSERT INTO cache_entries(cache_key,value_json,created_at,expires_at) VALUES(?,?,?,?)",
            ("stale", json.dumps({"x": 1}), "2020-01-01T00:00:00Z", "2020-01-02T00:00:00Z"),
        )
        self.db.commit()
        plan = cleanup_plan(self.db, "2026-12-16T00:00:00Z")
        self.assertEqual(len(plan["expired_cache_candidates"]), 1)
        self.assertEqual(plan["source_deletions"], 0)
        self.assertEqual(plan["memory_deletions"], 0)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM memories").fetchone()[0], 1)

    def test_cache_ttl_and_approval_gated_cleanup(self):
        cache_set(self.db, "short-lived", {"answer": 42}, ttl_seconds=0)
        self.assertIsNone(cache_get(self.db, "short-lived", "2999-01-01T00:00:00Z"))
        plan = apply_cache_cleanup(self.db, approved=False, now="2999-01-01T00:00:00Z")
        self.assertEqual(plan["status"], "APPROVAL_REQUIRED")
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM cache_entries").fetchone()[0], 1)
        applied = apply_cache_cleanup(self.db, approved=True, now="2999-01-01T00:00:00Z")
        self.assertEqual(applied["deleted_cache_entries"], 1)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM cleanup_audit").fetchone()[0], 1)

    def test_binary_payload_is_preserved_without_fake_text_extraction(self):
        payload = b"\x00\x01\xff\x10"
        result = ingest_bytes(self.db, self.raw, payload, "file:///asset.bin")
        self.assertIsNone(result["record"]["content"]["text"])
        self.assertEqual(Path(result["record"]["content"]["payload_ref"]).read_bytes(), payload)


if __name__ == "__main__":
    unittest.main()
