"""Encrypted local secret storage and durable, single-use operation approvals."""
from __future__ import annotations

import hashlib
import json
import os
import secrets
import sqlite3
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Mapping


class SecurityError(RuntimeError):
    """Base security-layer error."""


class ApprovalRejected(SecurityError):
    """An approval token is invalid, expired, consumed or incorrectly scoped."""


class SecretVault:
    """AES-256-GCM encrypted JSON vault; the passphrase is never persisted."""

    FORMAT_VERSION = 1
    _AAD = b"EKTA-ESPC-SECRET-VAULT-v1"

    def __init__(self, path: str | Path, key: bytes, secrets_map: dict[str, str]):
        self.path = Path(path)
        self._key = key
        self._secrets = secrets_map
        self._locked = False

    @staticmethod
    def _crypto():
        try:
            from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        except ImportError as exc:
            raise SecurityError(
                "Install the security extra: python -m pip install -e '.[security]'"
            ) from exc
        return AESGCM

    @classmethod
    def _derive_key(cls, passphrase: str, salt: bytes) -> bytes:
        if not isinstance(passphrase, str) or len(passphrase) < 12:
            raise ValueError("Passphrase must contain at least 12 characters")
        return hashlib.scrypt(
            passphrase.encode("utf-8"), salt=salt, n=2**14, r=8, p=1, dklen=32
        )

    @classmethod
    def create(cls, path: str | Path, passphrase: str) -> "SecretVault":
        target = Path(path)
        if target.exists():
            raise FileExistsError(target)
        target.parent.mkdir(parents=True, exist_ok=True)
        salt = secrets.token_bytes(16)
        key = cls._derive_key(passphrase, salt)
        vault = cls(target, key, {})
        vault._save(salt=salt)
        return vault

    @classmethod
    def unlock(cls, path: str | Path, passphrase: str) -> "SecretVault":
        target = Path(path)
        try:
            envelope = json.loads(target.read_text(encoding="utf-8"))
            if envelope.get("version") != cls.FORMAT_VERSION:
                raise SecurityError("Unsupported vault format")
            salt = bytes.fromhex(envelope["salt"])
            nonce = bytes.fromhex(envelope["nonce"])
            ciphertext = bytes.fromhex(envelope["ciphertext"])
            key = cls._derive_key(passphrase, salt)
            plaintext = cls._crypto()(key).decrypt(nonce, ciphertext, cls._AAD)
            values = json.loads(plaintext.decode("utf-8"))
            if not isinstance(values, dict) or not all(
                isinstance(k, str) and isinstance(v, str) for k, v in values.items()
            ):
                raise SecurityError("Vault payload has an invalid structure")
            return cls(target, key, values)
        except SecurityError:
            raise
        except Exception as exc:
            raise ApprovalRejected("Unable to unlock vault; passphrase or vault data is invalid") from None

    def _ensure_unlocked(self) -> None:
        if self._locked:
            raise SecurityError("Vault is locked")

    def lock(self) -> None:
        self._secrets.clear()
        self._key = b"\x00" * len(self._key)
        self._locked = True

    close = lock

    def _save(self, *, salt: bytes | None = None) -> None:
        self._ensure_unlocked()
        current_salt = salt
        if current_salt is None:
            envelope = json.loads(self.path.read_text(encoding="utf-8"))
            current_salt = bytes.fromhex(envelope["salt"])
        nonce = secrets.token_bytes(12)
        plaintext = json.dumps(
            self._secrets, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False
        ).encode("utf-8")
        ciphertext = self._crypto()(self._key).encrypt(nonce, plaintext, self._AAD)
        envelope = {
            "version": self.FORMAT_VERSION,
            "kdf": "scrypt-n16384-r8-p1",
            "cipher": "AES-256-GCM",
            "salt": current_salt.hex(),
            "nonce": nonce.hex(),
            "ciphertext": ciphertext.hex(),
        }
        fd, temp_name = tempfile.mkstemp(
            prefix=self.path.name + ".", suffix=".tmp", dir=self.path.parent
        )
        temp = Path(temp_name)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                json.dump(envelope, stream, separators=(",", ":"))
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temp, self.path)
            try:
                os.chmod(self.path, 0o600)
                dir_fd = os.open(self.path.parent, os.O_RDONLY)
                try:
                    os.fsync(dir_fd)
                finally:
                    os.close(dir_fd)
            except OSError:
                pass
        finally:
            if temp.exists():
                temp.unlink()

    def set_secrets(self, values: Mapping[str, str]) -> None:
        self._ensure_unlocked()
        if not isinstance(values, Mapping) or not values:
            raise ValueError("At least one secret is required")
        if not all(
            isinstance(name, str) and name.strip() and isinstance(value, str) and value
            for name, value in values.items()
        ):
            raise ValueError("Secret names and values must be non-empty strings")
        previous = dict(self._secrets)
        self._secrets.update(values)
        try:
            self._save()
        except Exception:
            self._secrets = previous
            raise

    def set_secret(self, name: str, value: str) -> None:
        self.set_secrets({name: value})

    def get_secret(self, name: str) -> str:
        self._ensure_unlocked()
        if name not in self._secrets:
            raise KeyError(name)
        return self._secrets[name]

    def delete_secret(self, name: str) -> None:
        self._ensure_unlocked()
        if name not in self._secrets:
            raise KeyError(name)
        del self._secrets[name]
        self._save()

    def list_secret_names(self) -> list[str]:
        self._ensure_unlocked()
        return sorted(self._secrets)


class ApprovalLedger:
    """SQLite ledger for short-lived, payload-bound, one-time approval grants."""

    MAX_TTL_SECONDS = 900

    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.path, os.O_CREAT | os.O_RDWR, 0o600)
        os.close(fd)
        try:
            os.chmod(self.path, 0o600)
        except OSError:
            pass
        with self._connect() as db:
            db.executescript(
                """
                CREATE TABLE IF NOT EXISTS approvals (
                    token_hash TEXT PRIMARY KEY,
                    provider TEXT NOT NULL,
                    account_id TEXT NOT NULL,
                    operation TEXT NOT NULL,
                    resource TEXT NOT NULL,
                    payload_hash TEXT NOT NULL,
                    requester TEXT NOT NULL,
                    issued_at REAL NOT NULL,
                    expires_at REAL NOT NULL,
                    consumed_at REAL
                );
                CREATE TABLE IF NOT EXISTS approval_audit (
                    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    token_hash TEXT NOT NULL,
                    event TEXT NOT NULL,
                    event_at REAL NOT NULL,
                    requester TEXT NOT NULL
                );
                """
            )
        try:
            os.chmod(self.path, 0o600)
        except OSError:
            pass

    @contextmanager
    def _connect(self):
        db = sqlite3.connect(self.path, timeout=10, isolation_level=None)
        db.row_factory = sqlite3.Row
        try:
            yield db
        finally:
            db.close()

    @staticmethod
    def payload_digest(payload: Mapping[str, Any]) -> str:
        canonical = json.dumps(
            payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False
        ).encode("utf-8")
        return hashlib.sha256(canonical).hexdigest()

    @staticmethod
    def _required(value: str, field: str) -> str:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} must be a non-empty string")
        return value.strip()

    def issue(
        self, *, provider: str, account_id: str, operation: str, resource: str,
        payload: Mapping[str, Any], requester: str, ttl_seconds: int = 120
    ) -> str:
        if not isinstance(ttl_seconds, int) or not 1 <= ttl_seconds <= self.MAX_TTL_SECONDS:
            raise ValueError(f"ttl_seconds must be 1..{self.MAX_TTL_SECONDS}")
        provider = self._required(provider, "provider")
        account_id = self._required(account_id, "account_id")
        operation = self._required(operation, "operation")
        resource = self._required(resource, "resource")
        requester = self._required(requester, "requester")
        token = secrets.token_urlsafe(32)
        token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
        now = time.time()
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            try:
                db.execute(
                    """INSERT INTO approvals
                    (token_hash,provider,account_id,operation,resource,payload_hash,requester,issued_at,expires_at)
                    VALUES (?,?,?,?,?,?,?,?,?)""",
                    (token_hash, provider, account_id, operation, resource,
                     self.payload_digest(payload), requester, now, now + ttl_seconds),
                )
                db.execute(
                    "INSERT INTO approval_audit(token_hash,event,event_at,requester) VALUES(?,?,?,?)",
                    (token_hash, "issued", now, requester),
                )
                db.execute("COMMIT")
            except Exception:
                db.execute("ROLLBACK")
                raise
        return token

    def consume(
        self, token: str, *, provider: str, account_id: str, operation: str,
        resource: str, payload: Mapping[str, Any], requester: str
    ) -> None:
        if not isinstance(token, str) or not token:
            raise ApprovalRejected("A valid approval token is required")
        token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
        now = time.time()
        expected = (
            self._required(provider, "provider"),
            self._required(account_id, "account_id"),
            self._required(operation, "operation"),
            self._required(resource, "resource"),
            self.payload_digest(payload),
            self._required(requester, "requester"),
        )
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute(
                "SELECT * FROM approvals WHERE token_hash=?", (token_hash,)
            ).fetchone()
            if row is None or row["consumed_at"] is not None or row["expires_at"] < now:
                db.execute("ROLLBACK")
                raise ApprovalRejected("Approval is invalid, expired or already consumed")
            actual = (
                row["provider"], row["account_id"], row["operation"], row["resource"],
                row["payload_hash"], row["requester"],
            )
            if actual != expected:
                db.execute("ROLLBACK")
                raise ApprovalRejected("Approval does not match the requested operation")
            updated = db.execute(
                "UPDATE approvals SET consumed_at=? WHERE token_hash=? AND consumed_at IS NULL AND expires_at>=?",
                (now, token_hash, now),
            ).rowcount
            if updated != 1:
                db.execute("ROLLBACK")
                raise ApprovalRejected("Approval was already consumed or expired")
            db.execute(
                "INSERT INTO approval_audit(token_hash,event,event_at,requester) VALUES(?,?,?,?)",
                (token_hash, "consumed", now, requester),
            )
            db.execute("COMMIT")

    def close(self) -> None:
        """Compatibility no-op: connections are scoped to each operation."""
        return None
