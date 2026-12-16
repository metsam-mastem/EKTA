from __future__ import annotations

import hashlib
from pathlib import Path
import tempfile
import unittest

from ganjoor.acquire import (
    GanjoorAcquisitionError,
    SnapshotStore,
    acquire_snapshot,
    build_rights_ledger,
    source_url,
)


COMMIT = "0a5a4da0d1b57e635750e869a347506bf093a602"


class GanjoorAcquireTests(unittest.TestCase):
    def test_rights_ledger_preserves_attribution_and_does_not_infer_permission(self):
        ledger = build_rights_ledger(
            [{
                "Key": "sample-corpus",
                "License": "MIT",
                "Authors": "Author One",
                "Url": "https://example.invalid/source",
            }],
            COMMIT,
        )
        self.assertEqual(ledger[0]["source_key"], f"ganjoor/ganjoor-data@{COMMIT}")
        self.assertIsNone(ledger[0]["redistribution_allowed"])
        self.assertEqual(ledger[1]["license"], "MIT")
        self.assertEqual(ledger[1]["attribution"], "Author One")
        self.assertEqual(ledger[1]["rights_status"], "rights_unverified")

    def test_rights_ledger_rejects_duplicate_source_keys(self):
        with self.assertRaisesRegex(GanjoorAcquisitionError, "INVALID_OR_DUPLICATE_SOURCE_KEY"):
            build_rights_ledger([{"Key": "same"}, {"Key": "same"}], COMMIT)

    def test_source_url_requires_pinned_commit_and_safe_relative_path(self):
        self.assertEqual(
            source_url(COMMIT, "manifest.json"),
            f"https://raw.githubusercontent.com/ganjoor/ganjoor-data/{COMMIT}/manifest.json",
        )
        with self.assertRaisesRegex(GanjoorAcquisitionError, "INVALID_SOURCE_COMMIT"):
            source_url("main", "manifest.json")
        with self.assertRaisesRegex(GanjoorAcquisitionError, "UNSAFE_SOURCE_PATH"):
            source_url(COMMIT, "../private.json")

    def test_snapshot_store_writes_sha256_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as temp:
            store = SnapshotStore(Path(temp), COMMIT)
            first = store.write("poets/hafez/poet.json", b'{"Id":2}', "https://example.invalid/source")
            second = store.write("poets/hafez/poet.json", b'{"Id":2}', "https://example.invalid/source")
            self.assertEqual(first["sha256"], hashlib.sha256(b'{"Id":2}').hexdigest())
            self.assertEqual(first, second)
            self.assertEqual((Path(temp) / COMMIT / "poets/hafez/poet.json").read_bytes(), b'{"Id":2}')

    def test_snapshot_store_rejects_mutation_of_existing_snapshot_artifact(self):
        with tempfile.TemporaryDirectory() as temp:
            store = SnapshotStore(Path(temp), COMMIT)
            store.write("manifest.json", b'{"SchemaVersion":4}', "source")
            with self.assertRaisesRegex(GanjoorAcquisitionError, "IMMUTABLE_SNAPSHOT_CONFLICT"):
                store.write("manifest.json", b'{"SchemaVersion":5}', "source")

    def test_snapshot_store_rejects_symlink_parent(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            store = SnapshotStore(root, COMMIT)
            outside = root / "outside"
            outside.mkdir()
            (store.snapshot_root / "linked").symlink_to(outside, target_is_directory=True)
            with self.assertRaisesRegex(GanjoorAcquisitionError, "SYMLINK_PATH_REJECTED"):
                store.write("linked/payload.json", b"{}", "source")

    def test_local_only_rights_gate_blocks_before_any_network_request(self):
        calls = []
        def fake_fetch(url):
            calls.append(url)
            return b"{}"
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaisesRegex(GanjoorAcquisitionError, "RIGHTS_GATE_BLOCKED"):
                acquire_snapshot(COMMIT, Path(temp), local_only=False, fetch_bytes=fake_fetch)
        self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
