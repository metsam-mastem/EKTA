from pathlib import Path

from ekta_fontlab.cli import inventory, initialize_database, store_records


def test_inventory_hashes_font_like_file(tmp_path: Path) -> None:
    sample = tmp_path / "sample.ttf"
    sample.write_bytes(b"not-a-real-font")
    records = inventory(tmp_path)
    assert len(records) == 1
    assert records[0]["filename"] == "sample.ttf"
    assert len(records[0]["sha256"]) == 64


def test_database_initialization_and_upsert(tmp_path: Path) -> None:
    sample = tmp_path / "sample.otf"
    sample.write_bytes(b"fixture")
    records = inventory(tmp_path)
    database = tmp_path / "index.sqlite3"
    initialize_database(database)
    store_records(database, records)
    store_records(database, records)
    import sqlite3
    with sqlite3.connect(database) as connection:
        count = connection.execute(
            "SELECT COUNT(*) FROM font_artifacts"
        ).fetchone()[0]
    assert count == 1
