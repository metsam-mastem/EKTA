#!/usr/bin/env python3
"""Audit ZIP integrity and structural safety without extracting archive members."""
from __future__ import annotations

import argparse
import hashlib
import json
import stat
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any


def _is_symlink(info: zipfile.ZipInfo) -> bool:
    return stat.S_ISLNK(info.external_attr >> 16)


def audit_archive(path: str | Path, max_member_bytes: int = 50 * 1024 * 1024) -> dict[str, Any]:
    archive_path = Path(path)
    archive_hash = hashlib.sha256()
    with archive_path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            archive_hash.update(chunk)

    findings: list[dict[str, str]] = []
    members: list[dict[str, Any]] = []
    seen: set[str] = set()
    aggregate = hashlib.sha256()
    total_uncompressed = 0
    file_count = 0
    directory_count = 0
    duplicate_count = 0
    crc_failure: str | None = None

    with zipfile.ZipFile(archive_path) as zf:
        all_entries = zf.infolist()
        for info in all_entries:
            name = info.filename
            if name in seen:
                duplicate_count += 1
                findings.append({"severity": "high", "code": "DUPLICATE_MEMBER", "path": name})
            seen.add(name)

            normalized = PurePosixPath(name)
            if normalized.is_absolute() or ".." in normalized.parts or "\\" in name:
                findings.append({"severity": "critical", "code": "UNSAFE_PATH", "path": name})

            if info.is_dir():
                directory_count += 1
                continue

            file_count += 1
            total_uncompressed += info.file_size
            if _is_symlink(info):
                findings.append({"severity": "high", "code": "SYMLINK_MEMBER", "path": name})
            if info.file_size > max_member_bytes:
                findings.append({"severity": "medium", "code": "OVERSIZED_MEMBER", "path": name})

            digest = hashlib.sha256()
            try:
                with zf.open(info, "r") as member:
                    while True:
                        chunk = member.read(1024 * 1024)
                        if not chunk:
                            break
                        digest.update(chunk)
            except (OSError, RuntimeError, zipfile.BadZipFile, EOFError) as exc:
                crc_failure = name
                findings.append({"severity": "critical", "code": "MEMBER_READ_OR_CRC_FAILURE", "path": name, "detail": str(exc)})
                continue

            file_digest = digest.hexdigest()
            aggregate.update(name.encode("utf-8", "surrogatepass") + b"\0" + bytes.fromhex(file_digest))
            members.append({"path": name, "size": info.file_size, "sha256": file_digest})

        try:
            failed = zf.testzip()
            if failed:
                crc_failure = crc_failure or failed
                findings.append({"severity": "critical", "code": "CRC_FAILURE", "path": failed})
        except (OSError, RuntimeError, zipfile.BadZipFile, EOFError) as exc:
            findings.append({"severity": "critical", "code": "ZIP_TEST_FAILURE", "path": "", "detail": str(exc)})

    blocking = {"critical", "high"}
    return {
        "archive": str(archive_path),
        "archive_sha256": archive_hash.hexdigest(),
        "entry_count": len(all_entries),
        "file_count": file_count,
        "directory_count": directory_count,
        "duplicate_count": duplicate_count,
        "uncompressed_bytes": total_uncompressed,
        "ordered_content_digest": aggregate.hexdigest(),
        "crc_failure": crc_failure,
        "findings": findings,
        "members": members,
        "status": "PASS" if not any(f["severity"] in blocking for f in findings) else "FAIL",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--json", dest="json_path", type=Path, help="write full JSON report to this path")
    parser.add_argument("--max-member-mib", type=int, default=50)
    args = parser.parse_args()
    result = audit_archive(args.archive, max_member_bytes=args.max_member_mib * 1024 * 1024)
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    if args.json_path:
        args.json_path.write_text(rendered + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "members"}, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
