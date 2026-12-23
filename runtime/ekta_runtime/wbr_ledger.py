"""Durable, append-only run ledger for EKTA Workbench Runner / PPE.

This module persists project-run aggregate state. It does not execute tasks,
schedule workers, invoke models, or grant capabilities. Workflow planning remains
owned by Plugin Orchestration; bounded task execution remains owned by WBR.
"""
from __future__ import annotations

from contextlib import closing, contextmanager
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sqlite3
from typing import Any, Iterator

from jsonschema import FormatChecker, ValidationError, validate


class WBRLedgerError(ValueError):
    """Base error for invalid ledger operations."""


class WBRLedgerNotFound(WBRLedgerError):
    """Raised when a requested run or checkpoint does not exist."""


class WBRLedgerConflict(WBRLedgerError):
    """Raised when a state transition or idempotency operation conflicts."""


class WBRLedgerIntegrityError(WBRLedgerError):
    """Raised when persisted checkpoint bytes do not match their digest."""


RUN_TRANSITIONS: dict[str, set[str]] = {
    "CREATED": {"INTAKE", "CANCELLED"},
    "INTAKE": {"BASELINING", "BLOCKED", "CANCELLED"},
    "BASELINING": {"PLANNING", "BLOCKED", "CANCELLED"},
    "PLANNING": {"AWAITING_APPROVAL", "READY", "BLOCKED", "CANCELLED"},
    "AWAITING_APPROVAL": {"READY", "BLOCKED", "CANCELLED"},
    "READY": {"RUNNING", "PAUSED_LIMIT", "CANCELLED"},
    "RUNNING": {"VERIFYING", "PAUSED", "PAUSED_LIMIT", "BLOCKED", "FAILED"},
    "VERIFYING": {"RUNNING", "PACKAGING", "BLOCKED", "FAILED"},
    "PACKAGING": {"RELEASE_REVIEW", "BLOCKED"},
    "RELEASE_REVIEW": {"COMPLETE", "BLOCKED", "READY"},
    "PAUSED": {"READY", "CANCELLED"},
    "PAUSED_LIMIT": {"READY", "CANCELLED"},
    "BLOCKED": {"READY", "CANCELLED"},
    "FAILED": {"READY", "CANCELLED"},
    "COMPLETE": set(),
    "CANCELLED": set(),
}


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


def _canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def _sha256(payload: str) -> str:
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class WBRRunLedger:
    """SQLite persistence for PPE run aggregates, events and verified checkpoints.

    The caller supplies a private/local database path and the repository's
    canonical PPE run-record schema. The database must not be committed to Git.
    """

    SCHEMA_VERSION = 1

    def __init__(self, db_path: Path, schema_path: Path):
        self.db_path = Path(db_path)
        self.schema_path = Path(schema_path)
        if self.db_path.exists() and self.db_path.is_symlink():
            raise WBRLedgerError("Ledger database path must not be a symlink")
        if not self.schema_path.is_file():
            raise WBRLedgerError("Canonical PPE run-record schema is missing")
        try:
            self.schema = json.loads(self.schema_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise WBRLedgerError("Canonical PPE run-record schema is invalid") from exc
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_path, timeout=10, isolation_level=None)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("PRAGMA busy_timeout = 10000")
        return connection

    @contextmanager
    def _transaction(self) -> Iterator[sqlite3.Connection]:
        connection = self._connect()
        try:
            connection.execute("BEGIN IMMEDIATE")
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def initialize(self) -> None:
        """Create the additive v1 ledger tables; reject unknown DB versions."""
        with closing(self._connect()) as connection:
            version = int(connection.execute("PRAGMA user_version").fetchone()[0])
            if version not in {0, self.SCHEMA_VERSION}:
                raise WBRLedgerError(f"Unsupported ledger schema version: {version}")
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS ppe_runs (
                    run_id TEXT PRIMARY KEY,
                    project_id TEXT NOT NULL,
                    state TEXT NOT NULL,
                    source_revision TEXT NOT NULL,
                    record_json TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    event_sequence INTEGER NOT NULL CHECK(event_sequence >= 0)
                );
                CREATE TABLE IF NOT EXISTS ppe_run_events (
                    run_id TEXT NOT NULL REFERENCES ppe_runs(run_id),
                    sequence INTEGER NOT NULL CHECK(sequence > 0),
                    event_id TEXT NOT NULL UNIQUE,
                    event_type TEXT NOT NULL,
                    occurred_at TEXT NOT NULL,
                    actor TEXT NOT NULL,
                    prior_state TEXT,
                    new_state TEXT,
                    payload_json TEXT NOT NULL,
                    PRIMARY KEY(run_id, sequence)
                );
                CREATE TABLE IF NOT EXISTS ppe_run_checkpoints (
                    run_id TEXT NOT NULL REFERENCES ppe_runs(run_id),
                    sequence INTEGER NOT NULL CHECK(sequence > 0),
                    created_at TEXT NOT NULL,
                    digest_sha256 TEXT NOT NULL,
                    snapshot_json TEXT NOT NULL,
                    PRIMARY KEY(run_id, sequence)
                );
                CREATE TABLE IF NOT EXISTS ppe_idempotency (
                    idempotency_key TEXT PRIMARY KEY,
                    request_digest TEXT NOT NULL,
                    run_id TEXT NOT NULL REFERENCES ppe_runs(run_id),
                    created_at TEXT NOT NULL
                );
                """
            )
            connection.execute(f"PRAGMA user_version = {self.SCHEMA_VERSION}")

    def _validate_record(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise WBRLedgerError("Run record must be a JSON object")
        normalized = json.loads(_canonical_json(record))
        try:
            validate(instance=normalized, schema=self.schema, format_checker=FormatChecker())
        except ValidationError as exc:
            raise WBRLedgerError(f"Run record violates the canonical schema: {exc.message}") from exc
        return normalized

    def _append_event(
        self,
        connection: sqlite3.Connection,
        record: dict[str, Any],
        event_type: str,
        actor: str,
        payload: dict[str, Any],
        prior_state: str | None,
        new_state: str | None,
    ) -> dict[str, Any]:
        sequence = int(record["event_sequence"]) + 1
        event = {
            "run_id": record["run_id"],
            "sequence": sequence,
            "event_id": f"{record['run_id']}:{sequence}",
            "event_type": event_type,
            "occurred_at": _utc_now(),
            "actor": actor,
            "prior_state": prior_state,
            "new_state": new_state,
            "payload": payload,
        }
        connection.execute(
            """INSERT INTO ppe_run_events
               (run_id, sequence, event_id, event_type, occurred_at, actor,
                prior_state, new_state, payload_json)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                event["run_id"], sequence, event["event_id"], event_type,
                event["occurred_at"], actor, prior_state, new_state,
                _canonical_json(payload),
            ),
        )
        record["event_sequence"] = sequence
        record["updated_at"] = event["occurred_at"]
        connection.execute(
            """UPDATE ppe_runs SET state=?, record_json=?, updated_at=?, event_sequence=?
               WHERE run_id=?""",
            (
                record["state"], _canonical_json(record), record["updated_at"],
                sequence, record["run_id"],
            ),
        )
        return event

    def create_run(
        self,
        record: dict[str, Any],
        *,
        idempotency_key: str | None = None,
        actor: str = "system",
    ) -> dict[str, Any]:
        """Create a validated run; an identical idempotent retry returns its run."""
        normalized = self._validate_record(record)
        if normalized["state"] != "CREATED":
            raise WBRLedgerError("New runs must start in CREATED state")
        normalized["event_sequence"] = 0
        request_identity = dict(normalized)
        request_identity.pop("created_at", None)
        request_identity.pop("updated_at", None)
        request_identity.pop("event_sequence", None)
        request_identity.pop("run_id", None)
        request_digest = _sha256(_canonical_json(request_identity))
        with self._transaction() as connection:
            if idempotency_key:
                existing = connection.execute(
                    "SELECT request_digest, run_id FROM ppe_idempotency WHERE idempotency_key=?",
                    (idempotency_key,),
                ).fetchone()
                if existing:
                    if existing["request_digest"] != request_digest:
                        raise WBRLedgerConflict("Idempotency key was already used for a different request")
                    return self._get_run(connection, existing["run_id"])
            try:
                connection.execute(
                    """INSERT INTO ppe_runs
                       (run_id, project_id, state, source_revision, record_json,
                        created_at, updated_at, event_sequence)
                       VALUES (?, ?, ?, ?, ?, ?, ?, 0)""",
                    (
                        normalized["run_id"], normalized["project_id"], normalized["state"],
                        normalized["source_revision"], _canonical_json(normalized),
                        normalized["created_at"], normalized["updated_at"],
                    ),
                )
            except sqlite3.IntegrityError as exc:
                raise WBRLedgerConflict("Run ID already exists") from exc
            self._append_event(
                connection, normalized, "RUN_CREATED", actor,
                {"source_revision": normalized["source_revision"]}, None, "CREATED",
            )
            if idempotency_key:
                connection.execute(
                    "INSERT INTO ppe_idempotency VALUES (?, ?, ?, ?)",
                    (idempotency_key, request_digest, normalized["run_id"], _utc_now()),
                )
            return normalized

    def _get_run(self, connection: sqlite3.Connection, run_id: str) -> dict[str, Any]:
        row = connection.execute("SELECT record_json FROM ppe_runs WHERE run_id=?", (run_id,)).fetchone()
        if row is None:
            raise WBRLedgerNotFound(f"Run not found: {run_id}")
        return json.loads(row["record_json"])

    def get_run(self, run_id: str) -> dict[str, Any]:
        with self._connect() as connection:
            return self._get_run(connection, run_id)

    def transition_run(
        self,
        run_id: str,
        new_state: str,
        *,
        event_type: str,
        actor: str,
        payload: dict[str, Any] | None = None,
        expected_state: str | None = None,
    ) -> dict[str, Any]:
        """Apply one legal state transition with optimistic-state protection."""
        with self._transaction() as connection:
            record = self._get_run(connection, run_id)
            prior = record["state"]
            if expected_state is not None and prior != expected_state:
                raise WBRLedgerConflict(f"Expected {expected_state}, found {prior}")
            if new_state not in RUN_TRANSITIONS.get(prior, set()):
                raise WBRLedgerConflict(f"Illegal run transition: {prior} -> {new_state}")
            record["state"] = new_state
            self._append_event(
                connection, record, event_type, actor, payload or {}, prior, new_state,
            )
            return record

    def append_event(
        self,
        run_id: str,
        event_type: str,
        *,
        actor: str,
        payload: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Append a non-state-changing event without mutating prior event records."""
        with self._transaction() as connection:
            record = self._get_run(connection, run_id)
            return self._append_event(
                connection, record, event_type, actor, payload or {},
                record["state"], record["state"],
            )

    def list_events(self, run_id: str) -> list[dict[str, Any]]:
        with self._connect() as connection:
            self._get_run(connection, run_id)
            rows = connection.execute(
                """SELECT sequence, event_id, event_type, occurred_at, actor,
                          prior_state, new_state, payload_json
                   FROM ppe_run_events WHERE run_id=? ORDER BY sequence""",
                (run_id,),
            ).fetchall()
            return [
                {
                    "sequence": row["sequence"], "event_id": row["event_id"],
                    "event_type": row["event_type"], "occurred_at": row["occurred_at"],
                    "actor": row["actor"], "prior_state": row["prior_state"],
                    "new_state": row["new_state"], "payload": json.loads(row["payload_json"]),
                }
                for row in rows
            ]

    def write_checkpoint(self, run_id: str, snapshot: dict[str, Any]) -> dict[str, Any]:
        """Persist a revision-bound checkpoint and return its content digest."""
        if not isinstance(snapshot, dict):
            raise WBRLedgerError("Checkpoint snapshot must be a JSON object")
        normalized_snapshot = json.loads(_canonical_json(snapshot))
        with self._transaction() as connection:
            record = self._get_run(connection, run_id)
            if normalized_snapshot.get("run_id") != run_id:
                raise WBRLedgerConflict("Checkpoint run_id does not match")
            if normalized_snapshot.get("source_revision") != record["source_revision"]:
                raise WBRLedgerConflict("Checkpoint source revision does not match the run")
            sequence = record["event_sequence"] + 1
            payload = _canonical_json(normalized_snapshot)
            digest = _sha256(payload)
            created_at = _utc_now()
            connection.execute(
                """INSERT INTO ppe_run_checkpoints
                   (run_id, sequence, created_at, digest_sha256, snapshot_json)
                   VALUES (?, ?, ?, ?, ?)""",
                (run_id, sequence, created_at, digest, payload),
            )
            self._append_event(
                connection, record, "CHECKPOINT_WRITTEN", "system",
                {"checkpoint_sequence": sequence, "digest_sha256": digest},
                record["state"], record["state"],
            )
            return {
                "run_id": run_id, "sequence": sequence,
                "created_at": created_at, "digest_sha256": digest,
            }

    def load_latest_checkpoint(self, run_id: str) -> dict[str, Any]:
        """Load and verify the latest checkpoint before a resume operation."""
        with self._connect() as connection:
            self._get_run(connection, run_id)
            row = connection.execute(
                """SELECT sequence, created_at, digest_sha256, snapshot_json
                   FROM ppe_run_checkpoints WHERE run_id=?
                   ORDER BY sequence DESC LIMIT 1""",
                (run_id,),
            ).fetchone()
            if row is None:
                raise WBRLedgerNotFound(f"No checkpoint exists for run: {run_id}")
            actual = _sha256(row["snapshot_json"])
            if actual != row["digest_sha256"]:
                raise WBRLedgerIntegrityError("Checkpoint digest verification failed")
            return {
                "run_id": run_id, "sequence": row["sequence"],
                "created_at": row["created_at"], "digest_sha256": actual,
                "snapshot": json.loads(row["snapshot_json"]),
            }
