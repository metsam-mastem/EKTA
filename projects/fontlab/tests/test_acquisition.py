from __future__ import annotations

import hashlib
import io
import tarfile
import zipfile
from pathlib import Path

import pytest

from ekta_fontlab.acquisition import (
    _extract_tar,
    _extract_zip,
    acquire_github_source,
    github_archive_url,
)


def test_github_archive_url_requires_full_commit_sha():
    revision = "a" * 40
    assert github_archive_url("https://github.com/fonttools/fonttools", revision).endswith(revision)
    with pytest.raises(ValueError):
        github_archive_url("https://example.com/fonttools/fonttools", revision)
    with pytest.raises(ValueError):
        github_archive_url("https://github.com/fonttools/fonttools", "main")


def test_tar_extraction_rejects_path_traversal(tmp_path):
    archive = tmp_path / "bad.tar.gz"
    with tarfile.open(archive, "w:gz") as tf:
        info = tarfile.TarInfo("../outside.txt")
        data = b"bad"
        info.size = len(data)
        tf.addfile(info, io.BytesIO(data))
    with pytest.raises(ValueError, match="Unsafe"):
        _extract_tar(archive, tmp_path / "out")


def test_tar_extraction_rejects_symlink(tmp_path):
    archive = tmp_path / "link.tar.gz"
    with tarfile.open(archive, "w:gz") as tf:
        info = tarfile.TarInfo("root/link")
        info.type = tarfile.SYMTYPE
        info.linkname = "../../outside"
        tf.addfile(info)
    with pytest.raises(ValueError, match="Links"):
        _extract_tar(archive, tmp_path / "out")


def test_zip_extraction_rejects_path_traversal(tmp_path):
    archive = tmp_path / "bad.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("../outside.txt", "bad")
    with pytest.raises(ValueError, match="Unsafe"):
        _extract_zip(archive, tmp_path / "out")


def test_zip_extraction_rejects_symlink(tmp_path):
    archive = tmp_path / "link.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        info = zipfile.ZipInfo("root/link")
        info.create_system = 3
        info.external_attr = (0o120777 << 16)
        zf.writestr(info, "../../outside")
    with pytest.raises(ValueError, match="Symbolic"):
        _extract_zip(archive, tmp_path / "out")


def test_acquisition_requires_checksum_and_nonexisting_destination(tmp_path):
    with pytest.raises(ValueError, match="SHA-256"):
        acquire_github_source("https://github.com/a/b", "a" * 40, "bad", tmp_path / "out")
    target = tmp_path / "exists"
    target.mkdir()
    with pytest.raises(FileExistsError):
        acquire_github_source("https://github.com/a/b", "a" * 40, "0" * 64, target)


def test_acquisition_verifies_download_digest_before_extracting(tmp_path, monkeypatch):
    payload = io.BytesIO()
    with tarfile.open(fileobj=payload, mode="w:gz") as tf:
        data = b"fixture"
        info = tarfile.TarInfo("repo-abc/README.txt")
        info.size = len(data)
        tf.addfile(info, io.BytesIO(data))
    raw = payload.getvalue()
    class Response(io.BytesIO):
        def __enter__(self): return self
        def __exit__(self, *args): self.close()
    monkeypatch.setattr("ekta_fontlab.acquisition.urllib.request.urlopen", lambda *a, **k: Response(raw))
    dest = tmp_path / "checkout"
    result = acquire_github_source(
        "https://github.com/example/repo", "a" * 40,
        hashlib.sha256(raw).hexdigest(), dest,
    )
    assert result["verified"] is True
    assert (dest / "README.txt").read_bytes() == b"fixture"
