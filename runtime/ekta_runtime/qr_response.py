"""Offline-first QR-to-action response runtime.

This module accepts already-decoded text from a scanner adapter. It does not
open URLs, execute arbitrary commands, access the network, or decode camera
frames. Signed EKTA action envelopes are verified and routed to explicitly
registered local handlers.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import re
import secrets
import sqlite3
import threading
import time
from typing import Any, Callable
from urllib.parse import urlsplit

QR_RESPONSE_VERSION = "0.1.0"
_ACTION_ID = re.compile(r"^[a-z][a-z0-9]*(?:[._-][a-z0-9]+)*$")
_REQUIRED_FIELDS = {
    "version", "action_id", "issued_at", "expires_at", "nonce",
    "payload", "key_id", "signature",
}


class QRActionError(ValueError):
    """Raised when an action envelope cannot be validated safely."""


class SQLiteReplayStore:
    """Persistent, transactional nonce store; use a private local DB file."""

    def __init__(self, database: str = ":memory:") -> None:
        self._db = sqlite3.connect(database, check_same_thread=False)
        self._db.execute(
            """CREATE TABLE IF NOT EXISTS consumed_nonces (
                nonce TEXT PRIMARY KEY,
                expires_at INTEGER NOT NULL
            )"""
        )
        self._db.commit()
        self._lock = threading.Lock()

    def consume(self, nonce: str, expires_at: int, now: int) -> bool:
        """Atomically consume a nonce once; expired records may be pruned."""
        with self._lock:
            self._db.execute("BEGIN IMMEDIATE")
            try:
                self._db.execute(
                    "DELETE FROM consumed_nonces WHERE expires_at < ?", (now,)
                )
                cursor = self._db.execute(
                    "INSERT OR IGNORE INTO consumed_nonces(nonce, expires_at) VALUES (?, ?)",
                    (nonce, expires_at),
                )
                self._db.commit()
                return cursor.rowcount == 1
            except Exception:
                self._db.rollback()
                raise

    def close(self) -> None:
        with self._lock:
            self._db.close()


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise QRActionError("Duplicate JSON object key")
        result[key] = value
    return result


def _canonical_bytes(envelope: dict[str, Any]) -> bytes:
    try:
        return json.dumps(
            envelope, ensure_ascii=False, sort_keys=True,
            separators=(",", ":"), allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise QRActionError("Envelope contains non-canonical JSON values") from exc


def create_signed_envelope(
    action_id: str,
    payload: dict[str, Any],
    *,
    key_id: str,
    key: bytes,
    issued_at: int,
    expires_at: int,
    nonce: str | None = None,
) -> str:
    """Create a deterministic HMAC-SHA256 test/provisioning envelope."""
    if not _ACTION_ID.fullmatch(action_id):
        raise QRActionError("Invalid action_id")
    if not isinstance(payload, dict):
        raise QRActionError("payload must be an object")
    if not key_id or not isinstance(key, bytes) or len(key) < 32:
        raise QRActionError("key_id and a key of at least 32 bytes are required")
    envelope: dict[str, Any] = {
        "version": 1,
        "action_id": action_id,
        "issued_at": issued_at,
        "expires_at": expires_at,
        "nonce": nonce or secrets.token_urlsafe(18),
        "payload": payload,
        "key_id": key_id,
    }
    envelope["signature"] = hmac.new(
        key, _canonical_bytes(envelope), hashlib.sha256
    ).hexdigest()
    return json.dumps(envelope, ensure_ascii=False, separators=(",", ":"))


class FastResponseRuntime:
    """Validate and route signed QR actions without network access."""

    def __init__(
        self,
        *,
        keyring: dict[str, bytes],
        handlers: dict[str, Callable[[dict[str, Any]], Any]],
        replay_store: SQLiteReplayStore | None = None,
        max_payload_bytes: int = 4096,
        max_ttl_seconds: int = 300,
        clock_skew_seconds: int = 30,
    ) -> None:
        if not keyring or any(
            not isinstance(key, bytes) or len(key) < 32
            for key in keyring.values()
        ):
            raise ValueError("keyring must contain keys of at least 32 bytes")
        if max_payload_bytes < 128 or max_ttl_seconds < 1 or clock_skew_seconds < 0:
            raise ValueError("invalid runtime limits")
        self.keyring = dict(keyring)
        self.handlers = dict(handlers)
        self.replay_store = replay_store or SQLiteReplayStore()
        self.max_payload_bytes = max_payload_bytes
        self.max_ttl_seconds = max_ttl_seconds
        self.clock_skew_seconds = clock_skew_seconds

    def process(self, decoded_text: str, *, now: int | None = None) -> dict[str, Any]:
        """Process decoded QR text. External URLs are never fetched or opened."""
        if not isinstance(decoded_text, str) or not decoded_text:
            return {"status": "INVALID_INPUT"}
        try:
            raw = decoded_text.encode("utf-8")
        except UnicodeEncodeError:
            return {"status": "REJECTED", "reason": "INVALID_TEXT_ENCODING"}
        if len(raw) > self.max_payload_bytes:
            return {"status": "REJECTED", "reason": "PAYLOAD_TOO_LARGE"}

        if not decoded_text.lstrip().startswith("{"):
            return self._classify_non_action(decoded_text)

        try:
            envelope = json.loads(decoded_text, object_pairs_hook=_reject_duplicate_keys)
        except (json.JSONDecodeError, UnicodeError, QRActionError):
            return {"status": "REJECTED", "reason": "MALFORMED_JSON"}
        if not isinstance(envelope, dict) or set(envelope) != _REQUIRED_FIELDS:
            return {"status": "REJECTED", "reason": "INVALID_ENVELOPE_SHAPE"}

        action_id = envelope.get("action_id")
        if not isinstance(action_id, str) or not _ACTION_ID.fullmatch(action_id):
            return {"status": "REJECTED", "reason": "INVALID_ACTION_ID"}
        if isinstance(envelope.get("version"), bool) or envelope.get("version") != 1:
            return {"status": "REJECTED", "reason": "UNSUPPORTED_VERSION"}
        if not isinstance(envelope.get("payload"), dict):
            return {"status": "REJECTED", "reason": "INVALID_PAYLOAD"}
        for field in ("issued_at", "expires_at"):
            if isinstance(envelope.get(field), bool) or not isinstance(envelope.get(field), int):
                return {"status": "REJECTED", "reason": "INVALID_TIMESTAMP"}
        nonce = envelope.get("nonce")
        if not isinstance(nonce, str) or not (16 <= len(nonce) <= 128):
            return {"status": "REJECTED", "reason": "INVALID_NONCE"}

        key_id = envelope.get("key_id")
        key = self.keyring.get(key_id) if isinstance(key_id, str) else None
        if key is None:
            return {"status": "REJECTED", "reason": "UNKNOWN_KEY"}
        signature = envelope.get("signature")
        if not isinstance(signature, str) or not re.fullmatch(r"[0-9a-f]{64}", signature):
            return {"status": "REJECTED", "reason": "INVALID_SIGNATURE_FORMAT"}
        unsigned = dict(envelope)
        unsigned.pop("signature")
        try:
            expected = hmac.new(key, _canonical_bytes(unsigned), hashlib.sha256).hexdigest()
        except QRActionError:
            return {"status": "REJECTED", "reason": "NON_CANONICAL_PAYLOAD"}
        if not hmac.compare_digest(signature, expected):
            return {"status": "REJECTED", "reason": "SIGNATURE_MISMATCH"}

        current = int(time.time()) if now is None else now
        issued_at = envelope["issued_at"]
        expires_at = envelope["expires_at"]
        if issued_at > current + self.clock_skew_seconds:
            return {"status": "REJECTED", "reason": "ISSUED_IN_FUTURE"}
        if expires_at <= current:
            return {"status": "REJECTED", "reason": "EXPIRED"}
        if expires_at <= issued_at or expires_at - issued_at > self.max_ttl_seconds:
            return {"status": "REJECTED", "reason": "INVALID_TTL"}
        handler = self.handlers.get(action_id)
        if handler is None:
            return {"status": "REJECTED", "reason": "ACTION_NOT_REGISTERED"}

        try:
            first_use = self.replay_store.consume(nonce, expires_at, current)
        except sqlite3.Error:
            return {"status": "BLOCKED", "reason": "REPLAY_STORE_UNAVAILABLE"}
        if not first_use:
            return {"status": "REJECTED", "reason": "REPLAY_DETECTED"}

        try:
            result = handler(dict(envelope["payload"]))
        except Exception:
            return {"status": "ACTION_FAILED", "action_id": action_id}
        return {"status": "EXECUTED", "action_id": action_id, "result": result}

    @staticmethod
    def _classify_non_action(value: str) -> dict[str, Any]:
        try:
            parsed = urlsplit(value)
        except ValueError:
            return {"status": "REJECTED", "reason": "INVALID_URI"}
        if parsed.scheme.lower() in {"http", "https"} and parsed.hostname:
            return {
                "status": "REQUIRES_CONFIRMATION",
                "kind": "external_link",
                "host": parsed.hostname.lower(),
                "network_accessed": False,
            }
        return {"status": "REJECTED", "reason": "UNSUPPORTED_PAYLOAD"}
