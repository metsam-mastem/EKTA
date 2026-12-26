from __future__ import annotations

import json
from pathlib import Path
import sqlite3

import pytest

from ekta_runtime.wbr_ledger import (
    WBRLedgerConflict,
    WBRLedgerIntegrityError,
    WBRLedgerNotFound,
    WBRRunLedger,
)


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "schemas" / "ppe" / "run-record.schema.json"


def make_record(run_id: str = "run-test-0001") -> dict:
    timestamp = "2026-12-23T00:00:00Z"
    return {
        "schema_version": "0.1.0",
        "run_id": run_id,
        "project_id": "EKTA",
        "objective": "Verify durable project run persistence",
        "state": "CREATED",
        "created_at": timestamp,
        "updated_at": timestamp,
        "source_revision": "a" * 40,
        "work_packages": [],
        "acceptance_criteria": [],
        "resource_budget": {"max_attempts": 3, "max_parallel_workers": 1},
        "event_sequence": 0,
    }


@pytest.fixture
def ledger(tmp_path: Path) -> WBRRunLedger:
    return WBRRunLedger(tmp_path / "private" / "runs.sqlite3", SCHEMA)


def test_create_run_persists_and_appends_creation_event(ledger: WBRRunLedger) -> None:
    created = ledger.create_run(make_record(), idempotency_key="submit-001", actor="test")
    loaded = ledger.get_run(created["run_id"])

    assert loaded["state"] == "CREATED"
    assert loaded["event_sequence"] == 1
    events = ledger.list_events(created["run_id"])
    assert [event["event_type"] for event in events] == ["RUN_CREATED"]
    assert events[0]["actor"] == "test"


def test_idempotent_submission_returns_existing_run(ledger: WBRRunLedger) -> None:
    first = ledger.create_run(make_record(), idempotency_key="same-request")
    second = ledger.create_run(make_record("run-test-0002"), idempotency_key="same-request")

    assert first["run_id"] == second["run_id"]
    assert ledger.get_run(first["run_id"])["event_sequence"] == 1


def test_idempotency_key_cannot_be_reused_for_different_request(ledger: WBRRunLedger) -> None:
    ledger.create_run(make_record(), idempotency_key="same-key")
    changed = make_record()
    changed["objective"] = "A different objective"

    with pytest.raises(WBRLedgerConflict, match="different request"):
        ledger.create_run(changed, idempotency_key="same-key")


def test_state_transition_is_checked_and_evented(ledger: WBRRunLedger) -> None:
    ledger.create_run(make_record())
    updated = ledger.transition_run(
        "run-test-0001", "INTAKE", event_type="INTAKE_STARTED",
        actor="operator", expected_state="CREATED",
    )

    assert updated["state"] == "INTAKE"
    assert updated["event_sequence"] == 2
    assert ledger.list_events("run-test-0001")[-1]["new_state"] == "INTAKE"


def test_illegal_transition_and_stale_expected_state_are_rejected(ledger: WBRRunLedger) -> None:
    ledger.create_run(make_record())

    with pytest.raises(WBRLedgerConflict, match="Illegal run transition"):
        ledger.transition_run(
            "run-test-0001", "COMPLETE", event_type="FORCE_COMPLETE", actor="test",
        )
    with pytest.raises(WBRLedgerConflict, match="Expected"):
        ledger.transition_run(
            "run-test-0001", "INTAKE", event_type="INTAKE_STARTED",
            actor="test", expected_state="RUNNING",
        )


def test_checkpoint_survives_new_ledger_instance_and_verifies_digest(
    tmp_path: Path,
) -> None:
    db_path = tmp_path / "private" / "runs.sqlite3"
    first_ledger = WBRRunLedger(db_path, SCHEMA)
    first_ledger.create_run(make_record())
    snapshot = {
        "run_id": "run-test-0001",
        "source_revision": "a" * 40,
        "completed_packages": [],
        "next_actions": ["resume intake"],
    }
    checkpoint = first_ledger.write_checkpoint("run-test-0001", snapshot)

    restarted = WBRRunLedger(db_path, SCHEMA)
    recovered = restarted.load_latest_checkpoint("run-test-0001")

    assert recovered["snapshot"] == snapshot
    assert recovered["digest_sha256"] == checkpoint["digest_sha256"]


def test_checkpoint_rejects_wrong_project_revision(ledger: WBRRunLedger) -> None:
    ledger.create_run(make_record())
    with pytest.raises(WBRLedgerConflict, match="source revision"):
        ledger.write_checkpoint(
            "run-test-0001",
            {"run_id": "run-test-0001", "source_revision": "b" * 40},
        )


def test_checkpoint_digest_mismatch_blocks_recovery(tmp_path: Path) -> None:
    db_path = tmp_path / "private" / "runs.sqlite3"
    ledger = WBRRunLedger(db_path, SCHEMA)
    ledger.create_run(make_record())
    ledger.write_checkpoint(
        "run-test-0001",
        {"run_id": "run-test-0001", "source_revision": "a" * 40, "next_actions": []},
    )
    with sqlite3.connect(db_path) as connection:
        connection.execute(
            "UPDATE ppe_run_checkpoints SET snapshot_json=? WHERE run_id=?",
            (json.dumps({"tampered": True}), "run-test-0001"),
        )

    with pytest.raises(WBRLedgerIntegrityError, match="digest"):
        ledger.load_latest_checkpoint("run-test-0001")


def test_missing_run_and_checkpoint_are_explicit(ledger: WBRRunLedger) -> None:
    with pytest.raises(WBRLedgerNotFound):
        ledger.get_run("missing-run")
    ledger.create_run(make_record())
    with pytest.raises(WBRLedgerNotFound):
        ledger.load_latest_checkpoint("run-test-0001")
