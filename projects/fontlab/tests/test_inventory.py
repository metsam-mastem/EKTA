from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path

from ekta_fontlab.cli import (
    inventory, initialize_database, main, read_font_metadata, store_records,
)


def test_inventory_hashes_font_like_file(tmp_path: Path) -> None:
    sample = tmp_path / "sample.ttf"
    sample.write_bytes(b"not-a-real-font")
    records = inventory(tmp_path)
    assert len(records) == 1
    assert records[0]["filename"] == "sample.ttf"
    assert records[0]["sha256"] == hashlib.sha256(b"not-a-real-font").hexdigest()


def test_extension_matching_is_case_insensitive(tmp_path: Path) -> None:
    (tmp_path / "upper.TTF").write_bytes(b"fixture")
    (tmp_path / "ignore.txt").write_text("not a font")
    assert [r["filename"] for r in inventory(tmp_path)] == ["upper.TTF"]


def test_empty_directory_returns_empty_list(tmp_path: Path) -> None:
    assert inventory(tmp_path) == []


def test_single_font_file_path_is_supported(tmp_path: Path) -> None:
    sample = tmp_path / "one.otf"
    sample.write_bytes(b"fixture")
    assert len(inventory(sample)) == 1


def test_missing_path_raises_clear_error(tmp_path: Path) -> None:
    try:
        inventory(tmp_path / "missing")
    except FileNotFoundError as exc:
        assert "Path does not exist" in str(exc)
    else:
        raise AssertionError("Expected FileNotFoundError")


def test_metadata_parser_handles_invalid_font_without_crashing(tmp_path: Path) -> None:
    sample = tmp_path / "broken.ttf"
    sample.write_bytes(b"not a font")
    result = read_font_metadata(sample)
    assert result["metadata_status"] in {"inspection-error", "fonttools-unavailable"}


def test_database_initialization_and_upsert(tmp_path: Path) -> None:
    sample = tmp_path / "sample.otf"
    sample.write_bytes(b"fixture")
    records = inventory(tmp_path)
    database = tmp_path / "index.sqlite3"
    initialize_database(database)
    store_records(database, records)
    store_records(database, records)
    with sqlite3.connect(database) as connection:
        count = connection.execute(
            "SELECT COUNT(*) FROM font_artifacts"
        ).fetchone()[0]
        columns = {row[1] for row in connection.execute(
            "PRAGMA table_info(font_artifacts)"
        )}
    assert count == 1
    assert {"metadata_status", "metadata_error", "axes_json"} <= columns


def test_cli_doctor_emits_json(capsys) -> None:
    assert main(["doctor"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["offline_capable"] is True
    assert payload["network_required"] is False


def test_cli_missing_path_returns_two(capsys, tmp_path: Path) -> None:
    assert main(["inventory", str(tmp_path / "missing")]) == 2
    assert "Path does not exist" in capsys.readouterr().err
