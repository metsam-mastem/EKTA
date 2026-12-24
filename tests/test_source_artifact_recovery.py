from __future__ import annotations

import hashlib
import json
import sys
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from source_artifact_recovery import (  # noqa: E402
    RecoveryError,
    existing_archives,
    extract_verified_archives,
    load_ledger,
    safe_zip_member,
)


def test_recovery_manifest_has_11_pinned_artifacts_and_exact_total():
    manifest = json.loads(
        (ROOT / "SOURCE/compute-atlas/acquisition-artifacts-2026-12-17.json").read_text(encoding="utf-8")
    )
    artifacts = manifest["artifacts"]
    assert len(artifacts) == 11
    assert sum(item["size_in_bytes"] for item in artifacts) == manifest["artifact_total_size_bytes"]
    assert manifest["acquisition_ledger"]["expected_repositories"] == 50
    assert manifest["acquisition_ledger"]["expected_source_bytes"] == 3369550719


@pytest.mark.parametrize("name", ["../escape.tar.gz", "/absolute.tar.gz", "a/../../escape", "a\\..\\escape"])
def test_zip_member_path_rejects_traversal(name):
    with pytest.raises(RecoveryError):
        safe_zip_member(name)


def test_zip_member_path_accepts_expected_repository_archive():
    assert str(safe_zip_member("SOURCE_ACQUISITION/repositories/project-abc.tar.gz")) == (
        "SOURCE_ACQUISITION/repositories/project-abc.tar.gz"
    )


def test_load_ledger_validates_expected_counts_and_writes_copy(tmp_path):
    payload = {
        "expected_repositories": 1,
        "valid_repositories": 1,
        "missing_ids": [],
        "rejected_entries": [],
        "total_source_bytes": 4,
        "repositories": [{
            "id": "sample",
            "repo": "example/sample",
            "archive": "repositories/sample-123.tar.gz",
            "archive_bytes": 4,
            "source_bytes": 4,
            "sha256": hashlib.sha256(b"data").hexdigest()
        }]
    }
    artifact_zip = tmp_path / "ledger.zip"
    ledger_bytes = json.dumps(payload).encode("utf-8")
    with zipfile.ZipFile(artifact_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("acquisition-ledger-2026-12-17.json", ledger_bytes)
    expected = {
        "expected_repositories": 1,
        "expected_valid_repositories": 1,
        "expected_source_bytes": 4,
        "ledger_json_bytes": len(ledger_bytes),
        "ledger_json_sha256": hashlib.sha256(ledger_bytes).hexdigest()
    }
    loaded = load_ledger(artifact_zip, expected, tmp_path / "metadata")
    assert loaded["valid_repositories"] == 1
    assert (tmp_path / "metadata/acquisition-ledger-2026-12-17.json").is_file()
    assert hashlib.sha256((tmp_path / "metadata/acquisition-ledger-2026-12-17.json").read_bytes()).hexdigest() == expected["ledger_json_sha256"]


def test_extract_verified_archives_promotes_only_hash_verified_archive(tmp_path):
    raw = b"sample archive payload"
    digest = hashlib.sha256(raw).hexdigest()
    artifact_zip = tmp_path / "batch.zip"
    with zipfile.ZipFile(artifact_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("SOURCE_ACQUISITION/repositories/sample-123.tar.gz", raw)
    ledger = {
        "sample-123.tar.gz": {
            "id": "sample",
            "repo": "example/sample",
            "archive": "repositories/sample-123.tar.gz",
            "archive_bytes": len(raw),
            "source_bytes": len(raw),
            "sha256": digest
        }
    }
    seen = {}
    recovered = extract_verified_archives(artifact_zip, ledger, tmp_path / "vault", seen)
    target = tmp_path / "vault/archives/sample/sample-123.tar.gz"
    assert target.read_bytes() == raw
    assert recovered[0]["sha256"] == digest
    assert len(seen) == 1


def test_extract_verified_archives_rejects_hash_mismatch(tmp_path):
    raw = b"tampered"
    artifact_zip = tmp_path / "bad.zip"
    with zipfile.ZipFile(artifact_zip, "w") as archive:
        archive.writestr("SOURCE_ACQUISITION/repositories/sample-123.tar.gz", raw)
    ledger = {
        "sample-123.tar.gz": {
            "id": "sample",
            "repo": "example/sample",
            "archive": "repositories/sample-123.tar.gz",
            "archive_bytes": len(raw),
            "source_bytes": len(raw),
            "sha256": "0" * 64
        }
    }
    with pytest.raises(RecoveryError):
        extract_verified_archives(artifact_zip, ledger, tmp_path / "vault", {})


@pytest.mark.parametrize(
    ("source_id", "archive_path"),
    [("..", "repositories/escape.tar.gz"), ("valid", "../../escape.tar.gz")],
)
def test_load_ledger_rejects_unsafe_archive_paths(tmp_path, source_id, archive_path):
    payload = {
        "expected_repositories": 1,
        "valid_repositories": 1,
        "missing_ids": [],
        "rejected_entries": [],
        "total_source_bytes": 4,
        "repositories": [{
            "id": source_id,
            "repo": "example/sample",
            "archive": archive_path,
            "archive_bytes": 4,
            "source_bytes": 4,
            "sha256": hashlib.sha256(b"data").hexdigest()
        }]
    }
    artifact_zip = tmp_path / "ledger-unsafe.zip"
    with zipfile.ZipFile(artifact_zip, "w") as archive:
        archive.writestr("acquisition-ledger-2026-12-17.json", json.dumps(payload))
    expected = {
        "expected_repositories": 1,
        "expected_valid_repositories": 1,
        "expected_source_bytes": 4
    }
    with pytest.raises(RecoveryError):
        load_ledger(artifact_zip, expected, tmp_path / "metadata-unsafe")


def test_existing_verified_archives_are_reused_without_overwrite(tmp_path):
    raw = b"sample archive payload"
    digest = hashlib.sha256(raw).hexdigest()
    target = tmp_path / "vault/archives/sample/sample-123.tar.gz"
    target.parent.mkdir(parents=True)
    target.write_bytes(raw)
    ledger = {
        "repositories": [{
            "id": "sample",
            "repo": "example/sample",
            "archive": "repositories/sample-123.tar.gz",
            "archive_bytes": len(raw),
            "source_bytes": len(raw),
            "sha256": digest
        }]
    }
    artifact_zip = tmp_path / "batch-resume.zip"
    with zipfile.ZipFile(artifact_zip, "w") as archive:
        archive.writestr("SOURCE_ACQUISITION/repositories/sample-123.tar.gz", raw)
    seen = existing_archives(tmp_path / "vault", ledger)
    recovered = extract_verified_archives(
        artifact_zip,
        {"sample-123.tar.gz": ledger["repositories"][0]},
        tmp_path / "vault",
        seen
    )
    assert recovered == []
    assert seen["sample-123.tar.gz"]["sha256"] == digest
    assert target.read_bytes() == raw


def test_existing_archive_digest_conflict_is_blocked(tmp_path):
    target = tmp_path / "vault/archives/sample/sample-123.tar.gz"
    target.parent.mkdir(parents=True)
    target.write_bytes(b"tampered")
    ledger = {
        "repositories": [{
            "id": "sample",
            "repo": "example/sample",
            "archive": "repositories/sample-123.tar.gz",
            "archive_bytes": 4,
            "source_bytes": 4,
            "sha256": hashlib.sha256(b"data").hexdigest()
        }]
    }
    with pytest.raises(RecoveryError):
        existing_archives(tmp_path / "vault", ledger)
