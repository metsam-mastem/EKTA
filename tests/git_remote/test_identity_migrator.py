from __future__ import annotations

import importlib.util
import subprocess
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[2] / "tools" / "git-remote" / "identity_migrator.py"
SPEC = importlib.util.spec_from_file_location("ekta_identity_migrator", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


def make_repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    (root / "README.md").write_text(
        "Clone https://github.com/metsam-mastem/EKTA.git\n"
        "Legacy label EKTA remains unchanged.\n",
        encoding="utf-8"
    )
    subprocess.run(["git", "-C", str(root), "add", "README.md"], check=True)
    subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=Test", "-c", "user.email=test@example.com", "commit", "-qm", "initial"],
        check=True
    )
    return root


def test_identity_migration_dry_run_does_not_modify_files(tmp_path):
    root = make_repo(tmp_path)
    before = (root / "README.md").read_text(encoding="utf-8")
    matches = MODULE.scan(root, "metsam-mastem/EKTA", "metsam-mastem/HEXA")
    assert len(matches) == 1
    assert matches[0]["occurrences"] == 1
    assert (root / "README.md").read_text(encoding="utf-8") == before


def test_identity_migration_apply_rewrites_repository_reference_only(tmp_path, capsys):
    root = make_repo(tmp_path)
    result = MODULE.main([
        "--root", str(root),
        "--old-owner", "metsam-mastem",
        "--old-name", "EKTA",
        "--new-owner", "metsam-mastem",
        "--new-name", "HEXA",
        "--apply"
    ])
    assert result == 0
    output = capsys.readouterr().out
    assert '"status": "APPLIED"' in output
    text = (root / "README.md").read_text(encoding="utf-8")
    assert "github.com/metsam-mastem/HEXA.git" in text
    assert "Legacy label EKTA remains unchanged." in text


def test_identity_migration_blocks_dirty_worktree_by_default(tmp_path):
    root = make_repo(tmp_path)
    (root / "README.md").write_text("uncommitted", encoding="utf-8")
    result = MODULE.main(["--root", str(root), "--apply"])
    assert result == 2


def test_identity_migration_skips_binary_files(tmp_path):
    root = make_repo(tmp_path)
    binary = root / "payload.bin"
    binary.write_bytes(b"\x00metsam-mastem/EKTA\x00")
    subprocess.run(["git", "-C", str(root), "add", "payload.bin"], check=True)
    subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=Test", "-c", "user.email=test@example.com", "commit", "-qm", "binary"],
        check=True
    )
    matches = MODULE.scan(root, "metsam-mastem/EKTA", "metsam-mastem/HEXA")
    assert [item["path"] for item in matches] == ["README.md"]


def test_identity_migration_can_exclude_historical_migration_record(tmp_path):
    root = make_repo(tmp_path)
    matches = MODULE.scan(
        root,
        "metsam-mastem/EKTA",
        "metsam-mastem/HEXA",
        {"README.md"}
    )
    assert matches == []



def test_identity_migration_can_exclude_historical_directory_prefix(tmp_path):
    root = make_repo(tmp_path)
    historical = root / "governance/change-manifests/2026/12"
    historical.mkdir(parents=True)
    record = historical / "TASK-20261224-OLD-001.yml"
    record.write_text("evidence: https://github.com/metsam-mastem/EKTA/pull/1\n", encoding="utf-8")
    subprocess.run(["git", "-C", str(root), "add", "governance"], check=True)
    subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=Test", "-c", "user.email=test@example.com", "commit", "-qm", "historical record"],
        check=True
    )
    matches = MODULE.scan(
        root,
        "metsam-mastem/EKTA",
        "metsam-mastem/HEXA",
        set(),
        {"governance/change-manifests/"}
    )
    assert [item["path"] for item in matches] == ["README.md"]
    assert "metsam-mastem/EKTA" in record.read_text(encoding="utf-8")
