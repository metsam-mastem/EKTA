import json
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from tools.realityprobe.cli import aggregate, hash_file_bounded, load_claim, probe_filesystem


class RealityProbeTests(unittest.TestCase):
    def test_aggregate_verified_only_when_all_checks_pass(self):
        self.assertEqual(aggregate([{"status": "PASS"}, {"status": "PASS"}]), "VERIFIED")

    def test_aggregate_failed_check_contradicts_claim(self):
        self.assertEqual(aggregate([{"status": "PASS"}, {"status": "FAIL"}]), "CONTRADICTED")

    def test_aggregate_missing_check_is_not_verified(self):
        self.assertEqual(aggregate([{"status": "PASS"}, {"status": "NOT_RUN"}]), "PARTIAL")

    def test_empty_checks_are_unverified(self):
        self.assertEqual(aggregate([]), "UNVERIFIED")

    def test_manifest_rejects_unknown_probe(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "claim.json"
            p.write_text(json.dumps({
                "claim_id": "x", "subject": "s", "statement": "p", "scope": {},
                "acceptance_criteria": [{"criterion_id": "AC-1", "check_id": "shell.execute", "assertion": "run"}],
                "required_checks": ["shell.execute"]
            }), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_claim(p)

    def test_manifest_rejects_unmapped_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "claim.json"
            p.write_text(json.dumps({
                "claim_id": "x", "subject": "s", "statement": "p", "scope": {},
                "acceptance_criteria": [{"criterion_id": "AC-1", "check_id": "filesystem.root_exists", "assertion": "directory_exists"}],
                "required_checks": ["git.repository_state"]
            }), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_claim(p)

    def test_hash_file_bounded_hashes_exact_fit(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.bin"
            path.write_bytes(b"12345678")
            digest, hashed, status = hash_file_bounded(path, 8)
            self.assertEqual(status, "HASHED")
            self.assertEqual(hashed, 8)
            self.assertIsNotNone(digest)

    def test_hash_file_bounded_stops_at_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.bin"
            path.write_bytes(b"123456789")
            digest, hashed, status = hash_file_bounded(path, 8)
            self.assertEqual(status, "SKIPPED_TOTAL_BUDGET")
            self.assertEqual(hashed, 8)
            self.assertIsNone(digest)

    def test_hash_file_bounded_zero_budget_skips_nonempty_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.bin"
            path.write_bytes(b"x")
            digest, hashed, status = hash_file_bounded(path, 0)
            self.assertEqual(status, "SKIPPED_TOTAL_BUDGET")
            self.assertEqual(hashed, 0)
            self.assertIsNone(digest)

    def test_filesystem_probe_respects_aggregate_hash_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.bin").write_bytes(b"12345678")
            (root / "b.bin").write_bytes(b"abcdefgh")
            with patch("tools.realityprobe.cli.MAX_TOTAL_HASH_BYTES", 8):
                check, observations = probe_filesystem(root, "claim-budget")
            payload = observations[0]["payload"]
            self.assertEqual(payload["total_hashed_bytes"], 8)
            self.assertEqual(payload["max_total_hash_bytes"], 8)
            entries = {item["path"]: item for item in payload["entries"]}
            self.assertEqual(entries["a.bin"]["digest_status"], "HASHED")
            self.assertEqual(entries["b.bin"]["digest_status"], "SKIPPED_TOTAL_BUDGET")

    def test_filesystem_probe_collects_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "sample.txt").write_text("evidence", encoding="utf-8")
            check, observations = probe_filesystem(Path(tmp), "claim-1")
            self.assertEqual(check["status"], "PASS")
            self.assertEqual(len(observations), 1)
            self.assertTrue(observations[0]["sha256"])
            self.assertTrue(observations[0]["observation_id"].startswith("RP-OBS-"))


if __name__ == "__main__":
    unittest.main()
