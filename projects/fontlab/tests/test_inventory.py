from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path

from ekta_fontlab.cli import inventory, initialize_database, main, store_records, validate_source_manifest


def test_inventory_hashes_font_like_file(tmp_path: Path) -> None:
    sample = tmp_path / "sample.ttf"
    sample.write_bytes(b"not-a-real-font")
    records = inventory(tmp_path)
    assert len(records) == 1
    assert records[0]["sha256"] == hashlib.sha256(b"not-a-real-font").hexdigest()


def test_extension_matching_is_case_insensitive(tmp_path: Path) -> None:
    (tmp_path / "upper.TTF").write_bytes(b"fixture")
    (tmp_path / "ignore.txt").write_text("not a font")
    assert [r["filename"] for r in inventory(tmp_path)] == ["upper.TTF"]


def test_empty_directory_and_single_file(tmp_path: Path) -> None:
    assert inventory(tmp_path) == []
    sample = tmp_path / "one.otf"
    sample.write_bytes(b"fixture")
    assert len(inventory(sample)) == 1


def test_missing_path_and_invalid_limit(tmp_path: Path) -> None:
    try:
        inventory(tmp_path / "missing")
    except FileNotFoundError:
        pass
    else:
        raise AssertionError("Expected FileNotFoundError")
    try:
        inventory(tmp_path, 0)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")


def test_metadata_parser_handles_invalid_font(tmp_path: Path) -> None:
    sample = tmp_path / "broken.ttf"
    sample.write_bytes(b"not a font")
    from ekta_fontlab.cli import read_font_metadata
    assert read_font_metadata(sample)["metadata_status"] in {"inspection-error", "fonttools-unavailable"}


def test_large_file_is_hashed_but_metadata_is_skipped(tmp_path: Path) -> None:
    sample = tmp_path / "large.ttf"
    sample.write_bytes(b"x" * (1024 * 1024 + 1))
    record = inventory(sample, max_file_mb=1)[0]
    assert record["metadata_status"] == "size-limit-exceeded"
    assert record["sha256"] == hashlib.sha256(sample.read_bytes()).hexdigest()


def test_database_upsert_persists_metadata_columns(tmp_path: Path) -> None:
    sample = tmp_path / "sample.otf"
    sample.write_bytes(b"fixture")
    records = inventory(tmp_path)
    database = tmp_path / "index.sqlite3"
    initialize_database(database)
    store_records(database, records)
    store_records(database, records)
    with sqlite3.connect(database) as con:
        assert con.execute("SELECT COUNT(*) FROM font_artifacts").fetchone()[0] == 1
        columns = {r[1] for r in con.execute("PRAGMA table_info(font_artifacts)")}
    assert {"metadata_status", "metadata_error", "axes_json"} <= columns


def test_source_manifest_valid_and_warns_on_unpinned(tmp_path: Path) -> None:
    manifest = tmp_path / "sources.json"
    manifest.write_text(json.dumps({"schema_version":1,"sources":[{
        "id":"S1","name":"Demo","url":"https://example.org/repo","role":"test",
        "pinned_revision":None,"license_state":"UNREVIEWED","license_evidence":None
    }]}), encoding="utf-8")
    result = validate_source_manifest(manifest)
    assert result["valid"] is True
    assert result["warnings"]


def test_source_manifest_rejects_duplicate_and_unproven_license(tmp_path: Path) -> None:
    manifest = tmp_path / "sources.json"
    source = {"id":"S1","name":"Demo","url":"https://example.org","role":"test",
              "pinned_revision":"abc","license_state":"VERIFIED_OPEN","license_evidence":None}
    manifest.write_text(json.dumps({"schema_version":1,"sources":[source,source]}), encoding="utf-8")
    result = validate_source_manifest(manifest)
    assert result["valid"] is False
    assert any("duplicate" in e for e in result["errors"])
    assert any("license_evidence" in e for e in result["errors"])


def test_source_manifest_rejects_non_object_root_and_invalid_state_type(tmp_path: Path) -> None:
    manifest = tmp_path / "sources.json"
    manifest.write_text("[]", encoding="utf-8")
    assert validate_source_manifest(manifest)["valid"] is False
    manifest.write_text(json.dumps({"schema_version":1,"sources":[{
        "id":"S1","name":"Demo","url":"https://example.org","role":"test",
        "license_state":["VERIFIED_OPEN"]
    }]}), encoding="utf-8")
    result = validate_source_manifest(manifest)
    assert result["valid"] is False
    assert any("license_state" in error for error in result["errors"])


def test_cli_doctor_emits_json(capsys) -> None:
    assert main(["doctor"]) == 0
    assert json.loads(capsys.readouterr().out)["offline_capable"] is True


def test_cli_sources_validate(capsys, tmp_path: Path) -> None:
    manifest = tmp_path / "sources.json"
    manifest.write_text('{"schema_version":1,"sources":[]}', encoding="utf-8")
    assert main(["sources","validate",str(manifest)]) == 0
    assert json.loads(capsys.readouterr().out)["valid"] is True

def test_source_manifest_requires_full_commit_sha_and_https_license_evidence(tmp_path: Path) -> None:
    manifest = tmp_path / "sources.json"
    source = {
        "id": "S1", "name": "Demo", "url": "https://example.org/repo", "role": "test",
        "pinned_revision": "abc", "license_state": "VERIFIED_OPEN",
        "license_evidence": "file:///tmp/LICENSE"
    }
    manifest.write_text(json.dumps({"schema_version": 1, "sources": [source]}), encoding="utf-8")
    result = validate_source_manifest(manifest)
    assert result["valid"] is False
    assert any("40-character" in error for error in result["errors"])
    assert any("HTTPS license_evidence" in error for error in result["errors"])
