import importlib.util
import json
from pathlib import Path

MODULE = Path(__file__).parents[1] / "tools" / "delivery" / "ekta_delivery.py"
SPEC = importlib.util.spec_from_file_location("ekta_delivery", MODULE)
delivery = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(delivery)


def test_manifest_round_trip(tmp_path: Path):
    root = tmp_path / "dist"
    root.mkdir()
    (root / "app.bin").write_bytes(b"EKTA delivery")
    nested = root / "docs"
    nested.mkdir()
    (nested / "README.md").write_text("handover\n", encoding="utf-8")
    manifest = delivery.create_manifest(root, tmp_path / "delivery.json",
        "EKTA-TEST-001", "Test package", "SOURCE", "0.1.0", "abcdef0123456",
        "source-portable", "any", "any", "UNKNOWN", "UNKNOWN")
    path = tmp_path / "delivery.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    result = delivery.verify_manifest(root, path)
    assert result["verified"] is True
    assert result["files"] == 2


def test_detects_tampering(tmp_path: Path):
    root = tmp_path / "dist"
    root.mkdir()
    item = root / "a.txt"
    item.write_text("before", encoding="utf-8")
    manifest = delivery.create_manifest(root, tmp_path / "delivery.json",
        "EKTA-TEST-002", "Tamper test", "DATA", "0.1.0", "abcdef0123456",
        "source-portable", "any", "any", "UNKNOWN", "UNKNOWN")
    path = tmp_path / "delivery.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    item.write_text("after!", encoding="utf-8")
    try:
        delivery.verify_manifest(root, path)
    except ValueError as exc:
        assert "SHA-256 mismatch" in str(exc)
    else:
        raise AssertionError("tampering was not detected")


def test_rejects_symlink(tmp_path: Path):
    root = tmp_path / "dist"
    root.mkdir()
    target = tmp_path / "outside.txt"
    target.write_text("private", encoding="utf-8")
    (root / "link.txt").symlink_to(target)
    try:
        delivery.create_manifest(root, tmp_path / "delivery.json",
            "EKTA-TEST-003", "Symlink test", "SOURCE", "0.1.0", "abcdef0123456",
            "source-portable", "any", "any", "UNKNOWN", "UNKNOWN")
    except ValueError as exc:
        assert "symlink" in str(exc)
    else:
        raise AssertionError("symlink was accepted")



def test_rejects_unlisted_file(tmp_path: Path):
    root = tmp_path / "dist"
    root.mkdir()
    (root / "listed.txt").write_text("listed", encoding="utf-8")
    manifest = delivery.create_manifest(root, tmp_path / "delivery.json",
        "EKTA-TEST-004", "Inventory test", "SOURCE", "0.1.0", "abcdef0123456",
        "source-portable", "any", "any", "UNKNOWN", "UNKNOWN")
    path = tmp_path / "delivery.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    (root / "unlisted.txt").write_text("extra", encoding="utf-8")
    try:
        delivery.verify_manifest(root, path)
    except ValueError as exc:
        assert "unlisted" in str(exc)
    else:
        raise AssertionError("unlisted file was accepted")


def test_rejects_symlink_during_verification(tmp_path: Path):
    root = tmp_path / "dist"
    root.mkdir()
    outside = tmp_path / "outside.txt"
    outside.write_text("external", encoding="utf-8")
    (root / "payload.txt").write_text("placeholder", encoding="utf-8")
    manifest = delivery.create_manifest(root, tmp_path / "delivery.json",
        "EKTA-TEST-005", "Symlink verify", "SOURCE", "0.1.0", "abcdef0123456",
        "source-portable", "any", "any", "UNKNOWN", "UNKNOWN")
    path = tmp_path / "delivery.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    (root / "payload.txt").unlink()
    (root / "payload.txt").symlink_to(outside)
    try:
        delivery.verify_manifest(root, path)
    except ValueError as exc:
        assert "symlink" in str(exc)
    else:
        raise AssertionError("symlink was accepted during verification")
