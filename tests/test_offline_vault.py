import io, json, sys, tarfile, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.offline_vault import VaultError, backup_vault, import_artifact, init_vault, list_artifacts, restore_vault, verify_vault


class OfflineVaultTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.vault = self.base / "vault"
        init_vault(self.vault)
        self.source = self.base / "source"
        self.source.mkdir()
        (self.source / "hello.txt").write_text("EKTA offline vault\n", encoding="utf-8")
        (self.source / "nested").mkdir()
        (self.source / "nested" / "data.bin").write_bytes(b"\x00\x01\x02\x03")

    def tearDown(self):
        self.temp.cleanup()

    def import_one(self):
        return import_artifact(self.vault, self.source, kind="source_archive", provider="local",
                               source_ref="manual-fixture-001", revision="fixture-r1", license_id="UNKNOWN")

    def test_init_and_import_create_content_addressed_record(self):
        record = self.import_one()
        self.assertTrue(record["artifact_id"].startswith("sha256:"))
        self.assertEqual(record["lifecycle"], "VERIFIED_LOCAL_ONLY")
        self.assertEqual(record["license"]["review_status"], "REVIEW_REQUIRED")
        self.assertEqual(record["license"]["distribution"], "LOCAL_ONLY")
        self.assertEqual(len(list_artifacts(self.vault)), 1)
        self.assertEqual(verify_vault(self.vault), [])

    def test_duplicate_import_is_idempotent_and_does_not_overwrite(self):
        first, second = self.import_one(), self.import_one()
        self.assertEqual(first["artifact_id"], second["artifact_id"])
        self.assertEqual(len(list_artifacts(self.vault)), 1)

    def test_symlink_in_source_is_rejected(self):
        (self.source / "link.txt").symlink_to(self.source / "hello.txt")
        with self.assertRaisesRegex(VaultError, "Symlink"):
            self.import_one()

    def test_tampered_object_fails_verification(self):
        record = self.import_one()
        (self.vault / "objects" / record["object_hash"] / "hello.txt").write_text("tampered", encoding="utf-8")
        self.assertTrue(any("Object tree" in item for item in verify_vault(self.vault)))

    def test_backup_restore_round_trip(self):
        record = self.import_one()
        archive = self.base / "vault-backup.tar"
        result = backup_vault(self.vault, archive)
        self.assertEqual(result["vault_id"], json.loads((self.vault / "vault.json").read_text())["vault_id"])
        restored = self.base / "restored-vault"
        restored_result = restore_vault(archive, restored)
        self.assertEqual(restored_result["artifacts"], 1)
        self.assertEqual(verify_vault(restored), [])
        payload = restored / "objects" / record["object_hash"] / "hello.txt"
        self.assertEqual(payload.read_text(encoding="utf-8"), "EKTA offline vault\n")

    def test_backup_refuses_output_inside_vault(self):
        with self.assertRaisesRegex(VaultError, "outside the vault"):
            backup_vault(self.vault, self.vault / "backup.tar")

    def test_import_rejects_source_above_byte_limit(self):
        with self.assertRaisesRegex(VaultError, "byte limit"):
            import_artifact(self.vault, self.source, kind="source_archive", provider="local",
                            source_ref="too-large", max_bytes=2)

    def test_restore_refuses_existing_target(self):
        archive = self.base / "vault-backup.tar"
        backup_vault(self.vault, archive)
        target = self.base / "already-there"
        target.mkdir()
        with self.assertRaises(FileExistsError):
            restore_vault(archive, target)

    def test_restore_rejects_path_traversal_archive_member(self):
        malicious = self.base / "malicious.tar"
        manifest = {"schema_version": "1.0.0", "vault_id": "not-a-real-vault", "total_bytes": 3,
                    "files": [{"path": "../outside.txt", "size": 3, "sha256": "0" * 64}]}
        with tarfile.open(malicious, "w") as archive:
            encoded = json.dumps(manifest).encode()
            info = tarfile.TarInfo("__EKTA_BACKUP__.json")
            info.size = len(encoded)
            archive.addfile(info, io.BytesIO(encoded))
            info = tarfile.TarInfo("../outside.txt")
            data = b"bad"
            info.size = len(data)
            archive.addfile(info, io.BytesIO(data))
        target = self.base / "unsafe-restore"
        with self.assertRaisesRegex(VaultError, "Unsafe or duplicate backup file path"):
            restore_vault(malicious, target)
        self.assertFalse(target.exists())

    def test_conflicting_record_is_never_overwritten(self):
        record = self.import_one()
        path = self.vault / "records" / (record["artifact_id"][7:] + ".json")
        altered = json.loads(path.read_text(encoding="utf-8"))
        altered["license"]["review_status"] = "RESTRICTED"
        path.write_text(json.dumps(altered), encoding="utf-8")
        before = path.read_bytes()
        with self.assertRaises(FileExistsError):
            self.import_one()
        self.assertEqual(path.read_bytes(), before)


    def test_source_locator_rejects_credentials_and_query_strings(self):
        with self.assertRaisesRegex(ValueError, "credentials"):
            import_artifact(self.vault, self.source, kind="source_archive", provider="remote",
                            source_ref="https://user:pass@example.invalid/path?token=secret")

    def test_staging_orphans_fail_closed_verification_and_backup(self):
        (self.vault / "staging" / "abandoned-partial").mkdir()
        self.assertTrue(any("Incomplete staging" in item for item in verify_vault(self.vault)))
        with self.assertRaisesRegex(VaultError, "verification failed"):
            backup_vault(self.vault, self.base / "should-not-exist.tar")

    def test_license_state_cannot_be_falsely_promoted(self):
        record = self.import_one()
        path = self.vault / "records" / (record["artifact_id"][7:] + ".json")
        altered = json.loads(path.read_text(encoding="utf-8"))
        altered["license"]["review_status"] = "REVIEWED"
        path.write_text(json.dumps(altered), encoding="utf-8")
        self.assertTrue(any("license state is immutable" in item for item in verify_vault(self.vault)))


    def test_unexpected_vault_root_file_fails_verification(self):
        (self.vault / "untracked.txt").write_text("untracked", encoding="utf-8")
        self.assertTrue(any("Unexpected vault root entry" in item for item in verify_vault(self.vault)))

    def test_lifecycle_cannot_be_promoted_by_editing_record(self):
        record = self.import_one()
        path = self.vault / "records" / (record["artifact_id"][7:] + ".json")
        altered = json.loads(path.read_text(encoding="utf-8"))
        altered["lifecycle"] = "REDISTRIBUTION_APPROVED"
        path.write_text(json.dumps(altered), encoding="utf-8")
        self.assertTrue(any("lifecycle state" in item for item in verify_vault(self.vault)))


if __name__ == "__main__":
    unittest.main()
