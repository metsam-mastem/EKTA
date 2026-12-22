"""Local-first ZIP image inventory and visual-identity dossier compiler."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
import stat
import sys
import zipfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any

SCHEMA_VERSION = "1.0.0"
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".tif", ".tiff", ".avif", ".heic"}
MAX_FILES_DEFAULT = 10_000
MAX_BYTES_DEFAULT = 2 * 1024 * 1024 * 1024
MAX_RATIO_DEFAULT = 200.0


class AIVIDError(ValueError):
    """Raised when an input archive violates AIVID intake constraints."""


def _file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _natural_sort_key(value: str) -> str:
    return re.sub(r"\d+", lambda match: match.group().zfill(12), value.casefold())


def _normalized_sequence_stem(path: str) -> str:
    stem = PurePosixPath(path).stem.lower()
    stem = re.sub(r"[\s._-]+", " ", stem).strip()
    stem = re.sub(r"\s+(?:\(\d+\)|copy\s*\d+|part\s*\d+|frame\s*\d+)$", "", stem)
    stem = re.sub(r"\s+\d{1,4}$", "", stem)
    return stem or PurePosixPath(path).stem.lower()


def _safe_member(info: zipfile.ZipInfo) -> str:
    raw = info.filename.replace("\\", "/")
    path = PurePosixPath(raw)
    mode = (info.external_attr >> 16) & 0xFFFF
    if path.is_absolute() or raw.startswith("/") or re.match(r"^[A-Za-z]:", raw) or "\x00" in raw or any(part in {"..", ""} for part in path.parts):
        raise AIVIDError(f"Unsafe archive path: {info.filename}")
    if stat.S_ISLNK(mode):
        raise AIVIDError(f"Symlink archive member is not allowed: {info.filename}")
    if info.flag_bits & 0x1:
        raise AIVIDError(f"Encrypted archive member is not supported: {info.filename}")
    return path.as_posix()


def _image_mime(name: str, header: bytes) -> str | None:
    ext = PurePosixPath(name).suffix.lower()
    signatures = [
        (b"\x89PNG\r\n\x1a\n", "image/png"),
        (b"\xff\xd8\xff", "image/jpeg"),
        (b"GIF87a", "image/gif"),
        (b"GIF89a", "image/gif"),
        (b"BM", "image/bmp"),
        (b"II*\x00", "image/tiff"),
        (b"MM\x00*", "image/tiff"),
    ]
    for signature, mime in signatures:
        if header.startswith(signature):
            return mime
    if header.startswith(b"RIFF") and header[8:12] == b"WEBP":
        return "image/webp"
    if ext in IMAGE_EXTENSIONS:
        return "application/octet-stream; image-extension-unverified"
    return None


def _identity_markdown(group: dict[str, Any], assets: list[dict[str, Any]]) -> str:
    lines = [
        f"# {group['group_id']} — {group['title']}", "",
        "> وضعیت: شناسنامه ساختاری؛ تحلیل معنایی تصویر هنوز اجرا نشده است.", "",
        "## هویت مجموعه",
        f"- شناسه مجموعه: {group['group_id']}",
        f"- تعداد دارایی: {len(assets)}",
        f"- روش تشخیص ارتباط: {group['relation_method']}",
        f"- اطمینان ارتباط: {group['relation_confidence']}",
        "- وضعیت تحلیل بصری: NOT_RUN",
        "",
        "## توصیف ساختاری",
        "این مجموعه شامل دارایی‌های تصویری فهرست‌شده است. متن داخل تصویر، اشیاء، روابط مفهومی و نتیجه‌گیری‌ها تا زمان اجرای OCR/VLM و بازبینی انسانی ثبت نشده‌اند.",
        "",
        "## توالی دارایی‌ها",
        "| ترتیب | شناسه دارایی | نام منبع | نوع | حجم (بایت) | SHA-256 |",
        "|---:|---|---|---|---:|---|",
    ]
    for index, asset in enumerate(assets, 1):
        lines.append(
            f"| {index} | {asset['asset_id']} | {asset['archive_member']} | "
            f"{asset['mime']} | {asset['byte_size']} | {asset['sha256']} |"
        )
    lines += [
        "", "## دانش استخراج‌شده",
        "- OCR: NOT_RUN",
        "- شرح بصری / VLM: NOT_RUN",
        "- اشیاء و نواحی: NOT_RUN",
        "- رویداد و ترتیب زمانی: NOT_RUN",
        "- مفاهیم و برچسب‌های معنایی: NOT_RUN",
        "", "## محدودیت و قابلیت بازسازی",
        "این نسخه هویت فایل، منشأ، تمامیت بایت‌ها و دسته‌بندی ساختاری را حفظ می‌کند. بدون OCR/VLM و بازبینی، جایگزین محتوایی تصویر نیست.",
        "", "## منشأ و تمامیت",
        f"- بسته ورودی: {group['source_archive']}",
        "- هش هر فایل در جدول بالا ثبت شده است.",
        "- فایل اصلی تغییر نکرده و در خروجی کپی نشده است.",
        "", "## بازبینی",
        "- وضعیت: REVIEW_REQUIRED",
        "- تأیید گروه‌بندی: PENDING",
        "- تأیید محتوای معنایی: PENDING",
        "",
    ]
    return "\n".join(lines)


def _init_db(path: Path) -> None:
    with sqlite3.connect(path) as db:
        db.executescript("""
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS assets (
          asset_id TEXT PRIMARY KEY, sha256 TEXT NOT NULL, archive_member TEXT NOT NULL,
          byte_size INTEGER NOT NULL, mime TEXT NOT NULL, extension TEXT NOT NULL,
          group_id TEXT NOT NULL, duplicate_of TEXT, analysis_status TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_assets_group ON assets(group_id);
        CREATE INDEX IF NOT EXISTS idx_assets_hash ON assets(sha256);
        CREATE TABLE IF NOT EXISTS groups (
          group_id TEXT PRIMARY KEY, title TEXT NOT NULL, relation_method TEXT NOT NULL,
          relation_confidence TEXT NOT NULL, asset_count INTEGER NOT NULL
        );
        """)
        db.commit()


def ingest_zip(
    archive_path: str | Path,
    output_dir: str | Path,
    *,
    max_files: int = MAX_FILES_DEFAULT,
    max_uncompressed_bytes: int = MAX_BYTES_DEFAULT,
    max_compression_ratio: float = MAX_RATIO_DEFAULT,
) -> dict[str, Any]:
    source = Path(archive_path)
    output = Path(output_dir)
    if not source.is_file() or source.suffix.lower() != ".zip":
        raise AIVIDError("Input must be an existing .zip file.")
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()):
        raise AIVIDError("Output directory must be empty; existing data is preserved.")
    archive_hash = _file_sha256(source)
    assets: list[dict[str, Any]] = []
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    total_size = 0

    try:
        with zipfile.ZipFile(source) as archive:
            members = [item for item in archive.infolist() if not item.is_dir()]
            if len(members) > max_files:
                raise AIVIDError(f"Archive contains {len(members)} files; limit is {max_files}.")
            for info in members:
                member = _safe_member(info)
                total_size += info.file_size
                if total_size > max_uncompressed_bytes:
                    raise AIVIDError("Archive exceeds the uncompressed byte limit.")
                if info.file_size and info.compress_size == 0:
                    raise AIVIDError(f"Invalid compressed size: {member}")
                if info.compress_size and info.file_size / info.compress_size > max_compression_ratio:
                    raise AIVIDError(f"Compression ratio exceeds limit: {member}")
                with archive.open(info) as stream:
                    header = stream.read(32)
                    mime = _image_mime(member, header)
                    if mime is None:
                        continue
                    digest = hashlib.sha256()
                    digest.update(header)
                    size = len(header)
                    while True:
                        chunk = stream.read(1024 * 1024)
                        if not chunk:
                            break
                        size += len(chunk)
                        digest.update(chunk)
                    if size != info.file_size:
                        raise AIVIDError(f"Size mismatch while reading: {member}")
                sha = digest.hexdigest()
                asset = {
                    "asset_id": f"AIVID-IMG-{sha[:16]}-{hashlib.sha256((member + ':' + str(info.header_offset)).encode('utf-8')).hexdigest()[:8]}",
                    "sha256": sha,
                    "archive_member": member,
                    "byte_size": size,
                    "mime": mime,
                    "extension": PurePosixPath(member).suffix.lower(),
                    "analysis_status": "NOT_RUN",
                    "duplicate_of": None,
                }
                assets.append(asset)
                parent = PurePosixPath(member).parent.as_posix()
                grouped[f"{parent}/{_normalized_sequence_stem(member)}"].append(asset)
    except zipfile.BadZipFile as exc:
        raise AIVIDError("Input is not a valid ZIP archive.") from exc

    if not assets:
        raise AIVIDError("No image files were found in the ZIP archive.")

    groups: list[dict[str, Any]] = []
    for key, items in sorted(grouped.items()):
        items.sort(key=lambda item: _natural_sort_key(item["archive_member"]))
        group_id = "AIVID-GRP-" + hashlib.sha256(key.encode("utf-8")).hexdigest()[:12]
        group = {
            "group_id": group_id,
            "title": PurePosixPath(key).name.replace("-", " ").replace("_", " ").title(),
            "relation_method": "normalized_filename_sequence" if len(items) > 1 else "singleton_default",
            "relation_confidence": "MEDIUM" if len(items) > 1 else "HIGH",
            "asset_count": len(items),
            "source_archive": source.name,
        }
        groups.append(group)
        for asset in items:
            asset["group_id"] = group_id
    first_by_hash: dict[str, str] = {}
    for asset in sorted(assets, key=lambda item: item["archive_member"].casefold()):
        previous_id = first_by_hash.get(asset["sha256"])
        if previous_id:
            asset["duplicate_of"] = previous_id
        else:
            first_by_hash[asset["sha256"]] = asset["asset_id"]

    manifest = {
        "schema_version": SCHEMA_VERSION,
        "system": "AIVID",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "source_archive": source.name,
        "source_archive_sha256": archive_hash,
        "inventory_status": "PASS",
        "semantic_analysis_status": "NOT_RUN",
        "asset_count": len(assets),
        "group_count": len(groups),
        "assets": sorted(assets, key=lambda item: item["archive_member"].casefold()),
        "groups": groups,
        "limitations": [
            "Grouping is heuristic and requires review.",
            "OCR/VLM semantic analysis was not executed.",
            "Private source media must remain outside public Git.",
        ],
    }
    (output / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "identities").mkdir()
    for group in groups:
        group_assets = [item for item in manifest["assets"] if item["group_id"] == group["group_id"]]
        (output / "identities" / f"{group['group_id']}.md").write_text(
            _identity_markdown(group, group_assets), encoding="utf-8"
        )
    _init_db(output / "index.sqlite")
    with sqlite3.connect(output / "index.sqlite") as db:
        for group in groups:
            db.execute("INSERT INTO groups VALUES (?, ?, ?, ?, ?)", (
                group["group_id"], group["title"], group["relation_method"],
                group["relation_confidence"], group["asset_count"],
            ))
        for asset in manifest["assets"]:
            db.execute("INSERT INTO assets VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", (
                asset["asset_id"], asset["sha256"], asset["archive_member"],
                asset["byte_size"], asset["mime"], asset["extension"],
                asset["group_id"], asset["duplicate_of"], asset["analysis_status"],
            ))
        db.commit()
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build local AIVID inventory and identity dossiers from ZIP.")
    parser.add_argument("archive", help="Input ZIP archive")
    parser.add_argument("--output", default="aivid-output", help="New or empty output directory")
    parser.add_argument("--max-files", type=int, default=MAX_FILES_DEFAULT)
    parser.add_argument("--max-bytes", type=int, default=MAX_BYTES_DEFAULT)
    args = parser.parse_args(argv)
    try:
        result = ingest_zip(args.archive, args.output, max_files=args.max_files, max_uncompressed_bytes=args.max_bytes)
    except (AIVIDError, OSError, zipfile.BadZipFile) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps({
        "status": "PASS",
        "asset_count": result["asset_count"],
        "group_count": result["group_count"],
        "output": str(Path(args.output)),
        "semantic_analysis_status": result["semantic_analysis_status"],
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
