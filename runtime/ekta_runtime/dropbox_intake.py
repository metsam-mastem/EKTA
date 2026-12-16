"""Private, resumable Dropbox inventory intake for EKTA/VIA.

This module inventories metadata only. It never downloads file bytes, logs tokens,
or writes per-file inventory into the public EKTA repository.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import os
import re
import sqlite3
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


SCHEMA_VERSION = "0.1.0"
API_BASE = "https://api.dropboxapi.com/2"
DEFAULT_DB = Path.home() / ".local" / "share" / "ekta" / "dropbox-intake.sqlite3"
NAMESPACE_RE = re.compile(r"^ns:([0-9]+)//")


class DropboxAPIError(RuntimeError):
    """Sanitized Dropbox API error; never includes request headers or token."""


class DropboxAPI:
    def __init__(self, access_token: str, timeout: int = 45) -> None:
        if not access_token or not access_token.strip():
            raise ValueError("A Dropbox access token is required.")
        self._access_token = access_token
        self.timeout = timeout

    def _post(self, endpoint: str, payload: dict[str, Any]) -> dict[str, Any]:
        body = json.dumps(payload).encode("utf-8")
        request = urllib.request.Request(
            f"{API_BASE}/{endpoint}",
            data=body,
            headers={
                "Authorization": f"Bearer {self._access_token}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            # Do not expose response headers, request headers, or bearer credentials.
            raise DropboxAPIError(f"Dropbox API returned HTTP {exc.code} for {endpoint}.") from None
        except (urllib.error.URLError, TimeoutError) as exc:
            raise DropboxAPIError(f"Dropbox API transport failure for {endpoint}: {type(exc).__name__}.") from None
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise DropboxAPIError(f"Dropbox API returned an invalid response for {endpoint}.") from None

    def list_folder(self, path: str, recursive: bool, limit: int) -> dict[str, Any]:
        return self._post(
            "files/list_folder",
            {
                "path": path,
                "recursive": recursive,
                "include_deleted": False,
                "include_non_downloadable_files": True,
                "limit": limit,
            },
        )

    def list_folder_continue(self, cursor: str) -> dict[str, Any]:
        return self._post("files/list_folder/continue", {"cursor": cursor})


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def classify_object(entry: dict[str, Any]) -> str:
    if entry.get(".tag") != "file":
        return "unknown"
    name = str(entry.get("name") or "")
    ext = Path(name).suffix.lower().lstrip(".")
    if ext in {"jpg", "jpeg", "png", "gif", "webp", "bmp", "tif", "tiff", "heic", "avif", "svg"}:
        return "image"
    if ext in {"mp4", "mov", "m4v", "mkv", "avi", "webm", "3gp", "mpeg", "mpg"}:
        return "video"
    if ext in {"mp3", "wav", "m4a", "aac", "flac", "ogg", "opus", "wma"}:
        return "audio"
    if ext in {"pdf", "doc", "docx", "odt", "rtf", "txt", "md", "ppt", "pptx", "xls", "xlsx", "csv"}:
        return "document"
    if ext in {"py", "js", "ts", "tsx", "jsx", "java", "kt", "c", "h", "cpp", "rs", "go", "sh", "json", "yaml", "yml", "toml", "xml", "html", "css"}:
        return "code"
    if ext in {"gr", "brd", "pcb", "sch", "kicad_pcb", "kicad_sch", "step", "stp", "stl", "dxf", "dwg", "ger", "gbr"}:
        return "engineering"
    if ext in {"zip", "7z", "rar", "tar", "gz", "bz2", "xz"}:
        return "archive"
    if ext in {"parquet", "feather", "arrow", "sqlite", "db"}:
        return "dataset"
    return "other"


def normalize_entry(entry: dict[str, Any], discovered_at: str | None = None) -> dict[str, Any]:
    tag = entry.get(".tag", "unknown")
    file_id = entry.get("id")
    if not isinstance(file_id, str) or not file_id:
        # Some non-downloadable cloud objects may not expose a conventional file id.
        file_id = str(entry.get("path_lower") or entry.get("path_display") or entry.get("name") or "unknown")
    asset_digest = hashlib.sha256(f"dropbox\0{file_id}".encode("utf-8")).hexdigest()[:24]
    name = entry.get("name")
    path_display = entry.get("path_display")
    ext = Path(name).suffix.lower() if isinstance(name, str) else None
    size = entry.get("size", 0) if tag == "file" else 0
    namespace_match = NAMESPACE_RE.match(str(entry.get("path_lower") or ""))
    mime_type = mimetypes.guess_type(name)[0] if isinstance(name, str) else None
    return {
        "schema_version": SCHEMA_VERSION,
        "asset_id": f"dba_{asset_digest}",
        "source": {
            "provider": "dropbox",
            "file_id": file_id,
            "namespace_ref": namespace_match.group(1) if namespace_match else None,
            "path_display": path_display,
            "name": name,
            "revision": entry.get("rev"),
            "object_type": tag if tag in {"file", "folder", "mount"} else "unknown",
            "client_modified": entry.get("client_modified"),
            "server_modified": entry.get("server_modified"),
        },
        "object_type": classify_object(entry),
        "mime_type": mime_type,
        "extension": ext,
        "byte_size": max(0, int(size or 0)),
        "content_sha256": None,
        "integrity_status": "NOT_RUN",
        "privacy_class": "PERSONAL",
        "rights_status": "UNKNOWN",
        "permitted_purposes": ["METADATA"],
        "processing_status": "METADATA_CAPTURED",
        "extractors": [],
        "classification": {"review_status": "UNKNOWN"},
        "lineage": {"parent_asset_id": None, "derivative_refs": [], "source_group_id": None},
        "retention": {"decision": "RETAIN", "reason": "Inventory only; no extraction or deletion review performed."},
        "discovered_at": discovered_at or utc_now(),
        "updated_at": None,
    }


def open_store(path: Path) -> sqlite3.Connection:
    is_memory = str(path) == ":memory:"
    if not is_memory:
        if path.is_symlink():
            raise ValueError("The private SQLite database path must not be a symlink.")
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        # The default store lives in EKTA's dedicated private directory. Do not
        # chmod arbitrary caller-selected parents such as /tmp or a shared mount.
        if path == DEFAULT_DB:
            path.parent.chmod(0o700)
    db = sqlite3.connect(path)
    if not is_memory:
        path.chmod(0o600)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA foreign_keys=ON")
    db.execute(
        """CREATE TABLE IF NOT EXISTS objects (
            asset_id TEXT PRIMARY KEY,
            file_id TEXT NOT NULL,
            revision TEXT,
            record_json TEXT NOT NULL,
            seen_at TEXT NOT NULL
        )"""
    )
    db.execute(
        """CREATE TABLE IF NOT EXISTS scan_state (
            scan_key TEXT PRIMARY KEY,
            cursor TEXT,
            has_more INTEGER NOT NULL,
            pages INTEGER NOT NULL,
            entries INTEGER NOT NULL,
            started_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )"""
    )
    db.commit()
    if not is_memory:
        # Schema creation may be the first write that creates SQLite sidecars.
        for suffix in ("-wal", "-shm"):
            sidecar = Path(f"{path}{suffix}")
            if sidecar.exists():
                sidecar.chmod(0o600)
    return db


def inventory(
    api: DropboxAPI,
    db: sqlite3.Connection,
    path: str = "",
    recursive: bool = True,
    page_size: int = 200,
    max_pages: int | None = None,
    restart: bool = False,
) -> dict[str, Any]:
    scan_key = hashlib.sha256(f"{path}\0{int(recursive)}".encode()).hexdigest()
    if restart:
        with db:
            db.execute("DELETE FROM scan_state WHERE scan_key=?", (scan_key,))
    state = db.execute(
        "SELECT cursor, has_more, pages, entries FROM scan_state WHERE scan_key=?",
        (scan_key,),
    ).fetchone()
    if state:
        cursor, has_more, pages, total = state
        if not has_more:
            cursor = None
    else:
        cursor, has_more, pages, total = None, 1, 0, 0
        now = utc_now()
        db.execute(
            "INSERT INTO scan_state VALUES (?, NULL, 1, 0, 0, ?, ?)",
            (scan_key, now, now),
        )
        db.commit()

    processed_pages = 0
    while has_more and (max_pages is None or processed_pages < max_pages):
        result = api.list_folder(path, recursive, page_size) if cursor is None else api.list_folder_continue(cursor)
        entries = result.get("entries", [])
        next_cursor = result.get("cursor")
        more = bool(result.get("has_more"))
        now = utc_now()
        with db:
            for entry in entries:
                record = normalize_entry(entry, now)
                db.execute(
                    """INSERT INTO objects(asset_id,file_id,revision,record_json,seen_at)
                       VALUES(?,?,?,?,?)
                       ON CONFLICT(asset_id) DO UPDATE SET
                         file_id=excluded.file_id,
                         revision=excluded.revision,
                         record_json=excluded.record_json,
                         seen_at=excluded.seen_at""",
                    (
                        record["asset_id"],
                        record["source"]["file_id"],
                        record["source"]["revision"],
                        json.dumps(record, ensure_ascii=False, sort_keys=True),
                        now,
                    ),
                )
            pages += 1
            total += len(entries)
            db.execute(
                """UPDATE scan_state SET cursor=?, has_more=?, pages=?, entries=?, updated_at=?
                   WHERE scan_key=?""",
                (next_cursor, int(more), pages, total, now, scan_key),
            )
        cursor, has_more = next_cursor, int(more)
        processed_pages += 1
        if more and not cursor:
            raise DropboxAPIError("Dropbox indicated more pages but did not return a cursor.")

    distinct = db.execute("SELECT COUNT(*) FROM objects").fetchone()[0]
    return {
        "scan_key": scan_key,
        "pages_total": pages,
        "entries_seen_total": total,
        "unique_objects_in_store": distinct,
        "has_more": bool(has_more),
        "pages_this_run": processed_pages,
        "status": "PARTIAL" if has_more else "PASS",
    }


def export_jsonl(db: sqlite3.Connection, destination: Path) -> int:
    destination.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    temp = destination.with_suffix(destination.suffix + ".tmp")
    if temp.is_symlink():
        raise ValueError("The temporary JSONL export path must not be a symlink.")
    rows = db.execute("SELECT record_json FROM objects ORDER BY asset_id")
    count = 0
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(temp, flags, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            if hasattr(os, "fchmod"):
                os.fchmod(handle.fileno(), 0o600)
            for (record_json,) in rows:
                handle.write(record_json + "\n")
                count += 1
            handle.flush()
            os.fsync(handle.fileno())
    except Exception:
        temp.unlink(missing_ok=True)
        raise
    temp.replace(destination)
    return count


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Build a private, resumable Dropbox metadata inventory.")
    parser.add_argument("--path", default="", help="Dropbox root path; default is the account root.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help=f"Private SQLite store (default: {DEFAULT_DB}).")
    parser.add_argument("--export", type=Path, help="Optional private JSONL manifest export.")
    parser.add_argument("--page-size", type=int, default=200)
    parser.add_argument("--max-pages", type=int, help="Bound this run; a later run resumes from the saved cursor.")
    parser.add_argument("--non-recursive", action="store_true", help="List only immediate children.")
    parser.add_argument("--restart", action="store_true", help="Start a fresh snapshot instead of resuming the saved cursor.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not 1 <= args.page_size <= 2000:
        parser.error("--page-size must be between 1 and 2000.")
    if args.max_pages is not None and args.max_pages < 1:
        parser.error("--max-pages must be at least 1.")
    token = os.environ.get("DROPBOX_ACCESS_TOKEN")
    if not token:
        parser.error("Set DROPBOX_ACCESS_TOKEN in the local environment; never paste credentials into chat or commit them.")
    api = DropboxAPI(token)
    db = open_store(args.db)
    try:
        summary = inventory(
            api,
            db,
            path=args.path,
            recursive=not args.non_recursive,
            page_size=args.page_size,
            max_pages=args.max_pages,
            restart=args.restart,
        )
        if args.export:
            summary["exported_records"] = export_jsonl(db, args.export)
            summary["export_path"] = str(args.export)
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0 if summary["status"] == "PASS" else 2
    except DropboxAPIError as exc:
        print(json.dumps({"status": "BLOCKED", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 3
    finally:
        db.close()


if __name__ == "__main__":
    raise SystemExit(main())
