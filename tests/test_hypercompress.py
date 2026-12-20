import importlib.util
import json
import tarfile
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "tools" / "ekta_hypercompress.py"
SPEC = importlib.util.spec_from_file_location("ekta_hypercompress", MODULE_PATH)
hc = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(hc)


def test_round_trip_and_integrity(tmp_path: Path) -> None:
    source = tmp_path / "source"
    source.mkdir()
    (source / "main.rs").write_text("fn main() { println!(\"EKTA\"); }\n", encoding="utf-8")
    nested = source / "docs"
    nested.mkdir()
    (nested / "guide.md").write_text("# Guide\n", encoding="utf-8")
    package = tmp_path / "bundle.ekpak"
    restored = tmp_path / "restored"

    hc.compress(source, package, "gzip")
    assert hc.verify(package)["verified"] is True
    assert hc.inspect(package)["files"] == 2
    result = hc.safe_extract(package, restored)

    assert result["extracted"] is True
    assert (restored / "main.rs").read_text(encoding="utf-8") == (source / "main.rs").read_text(encoding="utf-8")
    assert (restored / "docs" / "guide.md").read_text(encoding="utf-8") == "# Guide\n"


def test_rejects_non_empty_destination(tmp_path: Path) -> None:
    source = tmp_path / "source"
    source.mkdir()
    (source / "a.txt").write_text("a", encoding="utf-8")
    package = tmp_path / "bundle.ekpak"
    hc.compress(source, package, "gzip")
    destination = tmp_path / "destination"
    destination.mkdir()
    (destination / "keep.txt").write_text("keep", encoding="utf-8")

    try:
        hc.safe_extract(package, destination)
    except ValueError as exc:
        assert "absent or empty" in str(exc)
    else:
        raise AssertionError("non-empty destination was accepted")


def test_verify_detects_corrupt_member(tmp_path: Path) -> None:
    source = tmp_path / "source"
    source.mkdir()
    (source / "a.txt").write_text("original", encoding="utf-8")
    package = tmp_path / "bundle.ekpak"
    hc.compress(source, package, "gzip")

    # Rebuild a structurally valid archive with content that no longer matches the manifest.
    altered = tmp_path / "altered.ekpak"
    with tarfile.open(package, "r:gz") as src, tarfile.open(altered, "w:gz") as dst:
        for member in src.getmembers():
            stream = src.extractfile(member) if member.isfile() else None
            if member.name == "a.txt":
                import io
                payload = b"tampered"
                info = tarfile.TarInfo(member.name)
                info.size = len(payload)
                dst.addfile(info, io.BytesIO(payload))
            elif stream is not None:
                dst.addfile(member, stream)
            else:
                dst.addfile(member)

    try:
        hc.verify(altered)
    except ValueError as exc:
        assert "SHA-256 mismatch" in str(exc)
    else:
        raise AssertionError("corrupt member was accepted")
