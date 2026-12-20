"""Explicit, checksum-gated and traversal-safe upstream source acquisition."""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import tarfile
import tempfile
import urllib.error
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any
from urllib.parse import urlparse

_REVISION = re.compile(r"^[0-9a-f]{40}$")
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_MAX_DOWNLOAD = 512 * 1024 * 1024
_MAX_UNPACKED = 1024 * 1024 * 1024
_MAX_MEMBERS = 100_000


def _digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def github_archive_url(repository_url: str, revision: str) -> str:
    parsed = urlparse(repository_url)
    parts = parsed.path.strip("/").split("/")
    if parsed.scheme != "https" or parsed.netloc.lower() != "github.com" or len(parts) != 2:
        raise ValueError("Only canonical https://github.com/OWNER/REPO sources are supported")
    owner, name = parts
    if name.endswith(".git"):
        name = name[:-4]
    if not owner or not name or not _REVISION.fullmatch(revision):
        raise ValueError("A full 40-character lowercase commit SHA is required")
    return f"https://codeload.github.com/{owner}/{name}/tar.gz/{revision}"


def _safe_target(root: Path, member_name: str) -> Path:
    posix = PurePosixPath(member_name)
    if posix.is_absolute() or any(part in {"..", ""} for part in posix.parts):
        raise ValueError(f"Unsafe archive member path: {member_name}")
    target = (root / Path(*posix.parts)).resolve()
    if target != root.resolve() and root.resolve() not in target.parents:
        raise ValueError(f"Archive member escapes extraction root: {member_name}")
    return target


def _extract_tar(archive: Path, target: Path) -> int:
    total = 0
    with tarfile.open(archive, "r:gz") as tf:
        members = tf.getmembers()
        if len(members) > _MAX_MEMBERS:
            raise ValueError("Archive contains too many entries")
        for member in members:
            _safe_target(target, member.name)
            if member.issym() or member.islnk() or member.isdev() or member.isfifo():
                raise ValueError(f"Links and special files are not allowed: {member.name}")
            if member.isfile():
                total += member.size
                if total > _MAX_UNPACKED:
                    raise ValueError("Archive exceeds the unpacked size limit")
        for member in members:
            destination = _safe_target(target, member.name)
            if member.isdir():
                destination.mkdir(parents=True, exist_ok=True)
            elif member.isfile():
                destination.parent.mkdir(parents=True, exist_ok=True)
                source = tf.extractfile(member)
                if source is None:
                    raise ValueError(f"Unable to read archive member: {member.name}")
                with source, destination.open("xb") as out:
                    shutil.copyfileobj(source, out)
    return len(members)


def _extract_zip(archive: Path, target: Path) -> int:
    total = 0
    with zipfile.ZipFile(archive) as zf:
        infos = zf.infolist()
        if len(infos) > _MAX_MEMBERS:
            raise ValueError("Archive contains too many entries")
        for info in infos:
            _safe_target(target, info.filename.rstrip("/"))
            mode = (info.external_attr >> 16) & 0xFFFF
            if mode and (mode & 0o170000) == 0o120000:
                raise ValueError(f"Symbolic links are not allowed: {info.filename}")
            total += info.file_size
            if total > _MAX_UNPACKED:
                raise ValueError("Archive exceeds the unpacked size limit")
        for info in infos:
            destination = _safe_target(target, info.filename.rstrip("/"))
            if info.is_dir():
                destination.mkdir(parents=True, exist_ok=True)
            else:
                destination.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(info) as source, destination.open("xb") as out:
                    shutil.copyfileobj(source, out)
    return len(infos)


def acquire_github_source(
    repository_url: str,
    revision: str,
    expected_sha256: str,
    destination: Path,
    timeout_seconds: int = 60,
    max_download_bytes: int = _MAX_DOWNLOAD,
) -> dict[str, Any]:
    """Download a pinned GitHub source archive; checksum is mandatory."""
    if not _SHA256.fullmatch(expected_sha256):
        raise ValueError("expected_sha256 must be a 64-character lowercase SHA-256 digest")
    if timeout_seconds < 1 or max_download_bytes < 1:
        raise ValueError("Timeout and download limit must be positive")
    archive_url = github_archive_url(repository_url, revision)
    destination = destination.expanduser().absolute()
    if destination.exists():
        raise FileExistsError(f"Destination already exists: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)

    request = urllib.request.Request(
        archive_url,
        headers={"User-Agent": "EKTA-FontLab/0.1", "Accept": "application/vnd.github+json"},
    )
    with tempfile.TemporaryDirectory(prefix="ekta-fontlab-") as temp:
        archive = Path(temp) / "source.tar.gz"
        digest = hashlib.sha256()
        size = 0
        try:
            with urllib.request.urlopen(request, timeout=timeout_seconds) as response, archive.open("wb") as out:
                while chunk := response.read(1024 * 1024):
                    size += len(chunk)
                    if size > max_download_bytes:
                        raise ValueError("Downloaded archive exceeds the configured size limit")
                    digest.update(chunk)
                    out.write(chunk)
        except urllib.error.URLError as exc:
            raise OSError(f"Source download failed: {exc}") from exc
        actual = digest.hexdigest()
        if actual != expected_sha256:
            raise ValueError(f"SHA-256 mismatch: expected {expected_sha256}, received {actual}")

        staging = Path(temp) / "extracted"
        staging.mkdir()
        count = _extract_tar(archive, staging)
        top = list(staging.iterdir())
        # GitHub tarballs contain one repository root. Preserve it as the destination.
        if len(top) == 1 and top[0].is_dir():
            shutil.move(str(top[0]), str(destination))
        else:
            shutil.move(str(staging), str(destination))
        return {
            "repository": repository_url,
            "revision": revision,
            "archive_url": archive_url,
            "sha256": actual,
            "download_bytes": size,
            "archive_entries": count,
            "destination": str(destination),
            "verified": True,
        }
