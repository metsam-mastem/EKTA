from __future__ import annotations

import json
from pathlib import Path

from ekta_aeds import build_source_delivery, verify_delivery


def test_build_source_delivery_creates_verified_package(tmp_path: Path) -> None:
    source = tmp_path / "source"
    source.mkdir()
    (source / "README.md").write_text("# Sample\n", encoding="utf-8")
    (source / "src").mkdir()
    (source / "src" / "main.py").write_text("print('EKTA')\n", encoding="utf-8")
    output = tmp_path / "delivery"

    result = build_source_delivery(
        source=source,
        output=output,
        delivery_id="EKTA-AEDS-TEST-001",
        name="Sample source bundle",
        version="0.1.0",
        source_revision="abcdef0123456789",
        engine="gzip",
    )

    assert result["verified"] is True
    assert Path(result["archive"]).is_file()
    assert Path(result["manifest"]).is_file()
    report = verify_delivery(output, Path(result["manifest"]))
    assert report["verified"] is True
    manifest = json.loads(Path(result["manifest"]).read_text(encoding="utf-8"))
    assert manifest["artifact_class"] == "SOURCE"
    assert manifest["source"]["revision"] == "abcdef0123456789"
    assert len(manifest["artifacts"]) == 1


def test_build_source_delivery_refuses_nonempty_output(tmp_path: Path) -> None:
    source = tmp_path / "source"
    source.mkdir()
    (source / "README.md").write_text("# Sample\n", encoding="utf-8")
    output = tmp_path / "delivery"
    output.mkdir()
    sentinel = output / "keep.txt"
    sentinel.write_text("preserve", encoding="utf-8")

    try:
        build_source_delivery(
            source=source,
            output=output,
            delivery_id="EKTA-AEDS-TEST-002",
            name="Sample source bundle",
            version="0.1.0",
            source_revision="abcdef0123456789",
            engine="gzip",
        )
    except ValueError as exc:
        assert "empty" in str(exc).lower()
    else:
        raise AssertionError("non-empty output directory was accepted")

    assert sentinel.read_text(encoding="utf-8") == "preserve"


def test_verify_delivery_checks_inner_archive_integrity(tmp_path: Path) -> None:
    source = tmp_path / "source"
    source.mkdir()
    (source / "README.md").write_text("# Sample\n", encoding="utf-8")
    output = tmp_path / "delivery"
    result = build_source_delivery(
        source=source,
        output=output,
        delivery_id="EKTA-AEDS-TEST-003",
        name="Sample source bundle",
        version="0.1.0",
        source_revision="abcdef0123456789",
        engine="gzip",
    )

    archive = Path(result["archive"])
    archive.write_bytes(archive.read_bytes() + b"tamper")

    try:
        verify_delivery(output, Path(result["manifest"]))
    except (ValueError, OSError) as exc:
        assert "archive" in str(exc).lower() or "tar" in str(exc).lower() or "gzip" in str(exc).lower()
    else:
        raise AssertionError("tampered archive was accepted")
