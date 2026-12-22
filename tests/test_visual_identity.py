import json
import zipfile
from pathlib import Path

import pytest

from ekta_runtime.visual_identity import AIVIDError, ingest_zip


def _zip(path: Path, members: dict[str, bytes]) -> Path:
    with zipfile.ZipFile(path, "w") as archive:
        for name, data in members.items():
            archive.writestr(name, data)
    return path


def test_inventory_creates_stable_assets_groups_database_and_dossiers(tmp_path):
    archive = _zip(tmp_path / "input.zip", {
        "screens/Screenshot_001.png": b"\x89PNG\r\n\x1a\nfirst",
        "screens/Screenshot_002.png": b"\x89PNG\r\n\x1a\nsecond",
        "other/photo.jpg": b"\xff\xd8\xffthird",
        "notes.txt": b"not an image",
    })
    output = tmp_path / "out"
    result = ingest_zip(archive, output)
    assert result["asset_count"] == 3
    assert result["group_count"] == 2
    assert result["semantic_analysis_status"] == "NOT_RUN"
    manifest = json.loads((output / "manifest.json").read_text())
    assert len(manifest["assets"]) == 3
    assert (output / "index.sqlite").is_file()
    dossiers = list((output / "identities").glob("*.md"))
    assert len(dossiers) == 2
    assert "NOT_RUN" in dossiers[0].read_text()


def test_rejects_zip_slip_without_writing_outside_output(tmp_path):
    archive = _zip(tmp_path / "unsafe.zip", {"../escape.png": b"\x89PNG\r\n\x1a\nx"})
    with pytest.raises(AIVIDError):
        ingest_zip(archive, tmp_path / "out")
    assert not (tmp_path / "escape.png").exists()


def test_refuses_nonempty_output_directory_without_overwrite(tmp_path):
    archive = _zip(tmp_path / "input.zip", {"one.png": b"\x89PNG\r\n\x1a\nx"})
    output = tmp_path / "out"
    output.mkdir()
    (output / "keep.txt").write_text("preserve")
    with pytest.raises(AIVIDError):
        ingest_zip(archive, output)
    assert (output / "keep.txt").read_text() == "preserve"


def test_rejects_excessive_file_count(tmp_path):
    archive = _zip(tmp_path / "input.zip", {"a.png": b"\x89PNG\r\n\x1a\nx", "b.png": b"\x89PNG\r\n\x1a\ny"})
    with pytest.raises(AIVIDError):
        ingest_zip(archive, tmp_path / "out", max_files=1)


def test_duplicate_bytes_keep_distinct_source_occurrences_and_full_hash(tmp_path):
    payload = b"\x89PNG\r\n\x1a\nsame-image-bytes"
    archive = _zip(tmp_path / "dupes.zip", {"one.png": payload, "two.png": payload})
    output = tmp_path / "out"
    result = ingest_zip(archive, output)
    assert result["asset_count"] == 2
    assert len({asset["asset_id"] for asset in result["assets"]}) == 2
    assert {asset["sha256"] for asset in result["assets"]} == {
        __import__("hashlib").sha256(payload).hexdigest()
    }
    assert sum(asset["duplicate_of"] is not None for asset in result["assets"]) == 1
