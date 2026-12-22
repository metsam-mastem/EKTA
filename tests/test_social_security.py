import os
import tempfile
import time
import unittest
from pathlib import Path

from ekta_runtime.security import ApprovalLedger, ApprovalRejected, SecretVault, SecurityError


class SecretVaultTests(unittest.TestCase):
    def test_round_trip_and_delete_secret(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "credentials.vault"
            vault = SecretVault.create(path, "correct horse battery staple")
            vault.set_secret("telegram.bot_token", "123456:private-token")
            self.assertEqual(vault.get_secret("telegram.bot_token"), "123456:private-token")
            raw = path.read_text(encoding="utf-8")
            self.assertNotIn("123456:private-token", raw)
            reopened = SecretVault.unlock(path, "correct horse battery staple")
            self.assertEqual(reopened.get_secret("telegram.bot_token"), "123456:private-token")
            self.assertEqual(vault.list_secret_names(), ["telegram.bot_token"])
            vault.delete_secret("telegram.bot_token")
            with self.assertRaises(KeyError):
                vault.get_secret("telegram.bot_token")

    def test_locked_vault_releases_secret_references_and_rejects_access(self):
        with tempfile.TemporaryDirectory() as directory:
            vault = SecretVault.create(Path(directory) / "credentials.vault", "valid passphrase")
            vault.set_secret("telegram.bot_token", "private-token")
            vault.lock()
            with self.assertRaises(SecurityError):
                vault.get_secret("telegram.bot_token")
            with self.assertRaises(SecurityError):
                vault.set_secret("new-secret", "value")

    def test_wrong_passphrase_does_not_unlock_vault(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "credentials.vault"
            SecretVault.create(path, "correct passphrase")
            with self.assertRaises(ApprovalRejected):
                SecretVault.unlock(path, "wrong passphrase")

    def test_vault_rejects_empty_passphrase_and_missing_secret(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "credentials.vault"
            with self.assertRaises(ValueError):
                SecretVault.create(path, "")
            vault = SecretVault.create(path, "valid passphrase")
            with self.assertRaises(KeyError):
                vault.get_secret("missing")


class ApprovalLedgerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.ledger = ApprovalLedger(Path(self.temp.name) / "approvals.sqlite3")
        self.binding = {
            "provider": "telegram",
            "account_id": "bot-fingerprint-123",
            "operation": "sendMessage",
            "resource": "chat:987",
            "payload": {"chat_id": 987, "text": "approved text"},
            "requester": "local-operator",
        }

    def tearDown(self):
        self.ledger.close()
        self.temp.cleanup()

    def test_grant_is_bound_to_exact_operation_and_consumed_once(self):
        token = self.ledger.issue(**self.binding, ttl_seconds=120)
        self.ledger.consume(token, **self.binding)
        with self.assertRaises(ApprovalRejected):
            self.ledger.consume(token, **self.binding)

    def test_grant_cannot_be_reused_for_changed_payload_or_target(self):
        token = self.ledger.issue(**self.binding, ttl_seconds=120)
        altered = dict(self.binding, resource="chat:988")
        with self.assertRaises(ApprovalRejected):
            self.ledger.consume(token, **altered)
        self.ledger.consume(token, **self.binding)

    def test_expired_grant_is_rejected(self):
        token = self.ledger.issue(**self.binding, ttl_seconds=1)
        time.sleep(1.05)
        with self.assertRaises(ApprovalRejected):
            self.ledger.consume(token, **self.binding)

    def test_invalid_ttl_is_rejected(self):
        with self.assertRaises(ValueError):
            self.ledger.issue(**self.binding, ttl_seconds=0)


if __name__ == "__main__":
    unittest.main()
