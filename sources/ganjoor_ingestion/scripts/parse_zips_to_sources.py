#!/usr/bin/env python3
"""Safely extract acquired Ganjoor ZIPs and build a source/hash audit catalog."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import stat
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
ZIP_DIR = ROOT / "ganjoor_direct_zips"
MANIFEST = ZIP_DIR / "download_manifest.json"
OUT = ROOT / "sources"
REPOS, DATA, AUDIT = OUT / "repos", OUT / "data", OUT / "audit"
SKIP = {".git", "__MACOSX", "node_modules", ".vs", ".idea", "bin", "obj"}
DATA_EXT = {
    ".json", ".jsonl", ".ndjson", ".csv", ".tsv", ".xml", ".yaml", ".yml",
    ".sql", ".sqlite", ".sqlite3", ".s3db", ".db", ".parquet",
}
CHUNK_SIZE = 1024 * 1024
DEFAULT_MAX_MEMBER_BYTES = 1024 * 1024 * 1024
DEFAULT_MAX_ARCHIVE_BYTES = 8 * 1024 * 1024 * 1024


def digest_stream(stream) -> tuple[str, int]:
    digest, size = hashlib.sha256(), 0
    for chunk in iter(lambda: stream.read(CHUNK_SIZE), b""):
        digest.update(chunk)
        size += len(chunk)
    return digest.hexdigest(), size


def digest_file(path: Path) -> str:
    with path.open("rb") as stream:
        return digest_stream(stream)[0]


def safe_relative_member(name: str) -> PurePosixPath:
    if not isinstance(name, str) or not name or "\x00" in name:
        raise ValueError("UNSAFE_ARCHIVE_PATH: empty path or NUL")
    normalized = name.replace("\\\\", "/")
    if normalized.startswith("/"):
        raise ValueError("UNSAFE_ARCHIVE_PATH: absolute path")
    raw_parts = normalized.split("/")
    if any(part in ("", ".", "..") for part in raw_parts):
        raise ValueError("UNSAFE_ARCHIVE_PATH: traversal or empty segment")
    path = PurePosixPath(normalized)
    parts = path.parts
    if ":" in parts[0]:
        raise ValueError("UNSAFE_ARCHIVE_PATH: drive-qualified path")
    return path


def archive_root_prefix(infos: list[zipfile.ZipInfo]) -> str | None:
    roots = set()
    for info in infos:
        if info.is_dir():
            continue
        path = safe_relative_member(info.filename)
        roots.add(path.parts[0])
    if len(roots) == 1:
        return next(iter(roots))
    if not roots:
        return None
    raise ValueError("INVALID_ARCHIVE_LAYOUT: expected one top-level directory")


def relative_member(name: str, root_prefix: str | None) -> PurePosixPath:
    path = safe_relative_member(name)
    parts = path.parts
    if root_prefix is not None:
        if parts[0] != root_prefix:
            raise ValueError("INVALID_ARCHIVE_ROOT")
        parts = parts[1:]
    if not parts:
        raise ValueError("INVALID_ARCHIVE_PATH: root entry is not a file")
    return PurePosixPath(*parts)


def safe_destination(base: Path, relative: PurePosixPath) -> Path:
    base.mkdir(parents=True, exist_ok=True)
    root = base.resolve()
    target = root.joinpath(*relative.parts)
    cursor = root
    for part in relative.parts[:-1]:
        cursor = cursor / part
        if cursor.is_symlink():
            raise ValueError("SYMLINK_PARENT_REJECTED")
    if target.is_symlink():
        raise ValueError("SYMLINK_TARGET_REJECTED")
    try:
        target.resolve(strict=False).relative_to(root)
    except ValueError as exc:
        raise ValueError("PATH_ESCAPE_REJECTED") from exc
    return target


def is_data_file(path: PurePosixPath) -> bool:
    return path.suffix.lower() in DATA_EXT


def atomic_write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def load_archives() -> list[tuple[str, Path, dict]]:
    if not MANIFEST.is_file():
        raise FileNotFoundError(f"DOWNLOAD_MANIFEST_NOT_FOUND: {MANIFEST}")
    raw = json.loads(MANIFEST.read_text(encoding="utf-8"))
    entries = raw.get("archives", []) if isinstance(raw, dict) else raw
    archives = []
    for entry in entries:
        if entry.get("status") not in ("downloaded", "verified_existing"):
            continue
        full_name = entry.get("full_name")
        zip_file = entry.get("zip_file")
        if not full_name or not zip_file:
            continue
        archive_path = Path(zip_file)
        if not archive_path.is_absolute():
            archive_path = (ROOT / archive_path).resolve()
        if archive_path.is_file():
            archives.append((full_name.replace("/", "__"), archive_path, entry))
    return archives


def extract_archive(
    slug: str,
    archive_path: Path,
    max_member_bytes: int,
    max_archive_bytes: int,
    seen_hashes: dict[str, str],
) -> dict:
    repo_dir = REPOS / slug
    extracted = data_count = skipped = errors_count = 0
    errors: list[str] = []
    data_records: list[dict] = []
    total_uncompressed = 0

    try:
        with zipfile.ZipFile(archive_path) as archive:
            infos = archive.infolist()
            root_prefix = archive_root_prefix(infos)
            for info in infos:
                if info.is_dir():
                    continue
                try:
                    mode = (info.external_attr >> 16) & 0xFFFF
                    if stat.S_ISLNK(mode):
                        raise ValueError("SYMLINK_ENTRY_REJECTED")
                    if info.flag_bits & 0x1:
                        raise ValueError("ENCRYPTED_ENTRY_UNSUPPORTED")
                    if info.file_size < 0 or info.file_size > max_member_bytes:
                        raise ValueError("MEMBER_SIZE_LIMIT_EXCEEDED")
                    total_uncompressed += info.file_size
                    if total_uncompressed > max_archive_bytes:
                        raise ValueError("ARCHIVE_EXPANSION_LIMIT_EXCEEDED")

                    relative = relative_member(info.filename, root_prefix)
                    if any(part in SKIP for part in relative.parts):
                        skipped += 1
                        continue
                    destination = safe_destination(repo_dir, relative)
                    destination.parent.mkdir(parents=True, exist_ok=True)

                    incoming_hash = hashlib.sha256()
                    incoming_size = 0
                    if destination.exists():
                        with archive.open(info) as source:
                            incoming_hash, incoming_size = digest_stream(source)
                        if incoming_size != info.file_size or destination.stat().st_size != incoming_size:
                            raise ValueError(f"EXISTING_FILE_SIZE_CONFLICT: {relative}")
                        if digest_file(destination) != incoming_hash:
                            raise ValueError(f"EXISTING_FILE_HASH_CONFLICT: {relative}")
                        status = "already_present_identical"
                    else:
                        temporary = destination.with_name(destination.name + ".part")
                        try:
                            with archive.open(info) as source, temporary.open("xb") as target:
                                digest, size = digest_stream_copy(source, target, max_member_bytes)
                            if size != info.file_size:
                                raise ValueError(f"MEMBER_SIZE_MISMATCH: {relative}")
                            os.replace(temporary, destination)
                            incoming_hash = digest
                            incoming_size = size
                        finally:
                            temporary.unlink(missing_ok=True)
                        status = "extracted"

                    extracted += 1
                    if is_data_file(relative):
                        data_target = safe_destination(DATA / slug, relative)
                        data_target.parent.mkdir(parents=True, exist_ok=True)
                        if data_target.exists():
                            if data_target.stat().st_size != destination.stat().st_size:
                                raise ValueError(f"DATA_MIRROR_SIZE_CONFLICT: {relative}")
                            if digest_file(data_target) != digest_file(destination):
                                raise ValueError(f"DATA_MIRROR_HASH_CONFLICT: {relative}")
                        else:
                            temporary_data = data_target.with_name(data_target.name + ".part")
                            try:
                                shutil.copyfile(destination, temporary_data)
                                if digest_file(temporary_data) != digest_file(destination):
                                    raise ValueError(f"DATA_MIRROR_COPY_VERIFY_FAILED: {relative}")
                                os.replace(temporary_data, data_target)
                            finally:
                                temporary_data.unlink(missing_ok=True)
                        file_hash = digest_file(data_target)
                        duplicate_of = seen_hashes.get(file_hash)
                        if duplicate_of is None:
                            seen_hashes[file_hash] = str(data_target)
                        data_records.append({
                            "repo": slug, "path": str(data_target),
                            "sha256": file_hash, "size_bytes": data_target.stat().st_size,
                            "duplicate_of": duplicate_of,
                            "hash_is_unique": duplicate_of is None,
                        })
                        data_count += 1
                except Exception as exc:
                    errors_count += 1
                    errors.append(f"{info.filename}: {type(exc).__name__}: {exc}")
    except (zipfile.BadZipFile, OSError, ValueError) as exc:
        errors_count += 1
        errors.append(f"ARCHIVE_ERROR: {type(exc).__name__}: {exc}")

    return {
        "repo_slug": slug, "zip_file": str(archive_path),
        "archive_sha256": digest_file(archive_path),
        "extracted_count": extracted, "data_files_count": data_count,
        "skipped_count": skipped, "error_count": errors_count,
        "errors": errors, "data_files": data_records,
    }


def digest_stream_copy(source, target, limit: int) -> tuple[str, int]:
    digest, size = hashlib.sha256(), 0
    while True:
        chunk = source.read(CHUNK_SIZE)
        if not chunk:
            break
        size += len(chunk)
        if size > limit:
            raise ValueError("MEMBER_SIZE_LIMIT_EXCEEDED_DURING_READ")
        target.write(chunk)
        digest.update(chunk)
    target.flush()
    os.fsync(target.fileno())
    return digest.hexdigest(), size


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-member-mib", type=int, default=1024)
    parser.add_argument("--max-archive-mib", type=int, default=8192)
    args = parser.parse_args(argv)
    if args.max_member_mib <= 0 or args.max_archive_mib <= 0:
        parser.error("size limits must be positive")

    for directory in (REPOS, DATA, AUDIT):
        directory.mkdir(parents=True, exist_ok=True)
    archives = load_archives()
    seen_hashes: dict[str, str] = {}
    reports = []
    total_extracted = total_data = total_errors = 0
    for index, (slug, archive_path, entry) in enumerate(archives, 1):
        print(f"[{index}/{len(archives)}] Extracting {entry.get('full_name', slug)}", flush=True)
        report = extract_archive(
            slug, archive_path,
            args.max_member_mib * 1024 * 1024,
            args.max_archive_mib * 1024 * 1024,
            seen_hashes,
        )
        reports.append(report)
        total_extracted += report["extracted_count"]
        total_data += report["data_files_count"]
        total_errors += report["error_count"]

    data_files = [item for report in reports for item in report["data_files"]]
    summary = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "archives_processed": len(reports),
            "total_extracted_files": total_extracted,
            "total_data_files": total_data,
            "unique_data_hashes": len(seen_hashes),
            "duplicate_data_files": sum(not item["hash_is_unique"] for item in data_files),
            "error_count": total_errors,
        },
        "repositories": [
            {key: value for key, value in report.items() if key != "data_files"}
            for report in reports
        ],
        "data_files": data_files,
    }
    atomic_write_json(AUDIT / "catalog_report.json", summary)
    lines = [
        "# Ganjoor extracted-source catalog", "",
        f"- Archives processed: {len(reports)}",
        f"- Extracted files: {total_extracted}",
        f"- Data files: {total_data}",
        f"- Errors: {total_errors}", "",
        "| Repository | Extracted | Data | Errors |",
        "|---|---:|---:|---:|",
    ]
    lines.extend(
        f"| {r['repo_slug']} | {r['extracted_count']} | {r['data_files_count']} | {r['error_count']} |"
        for r in reports
    )
    (OUT / "CATALOG.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary["summary"], ensure_ascii=False, indent=2))
    return 1 if total_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
