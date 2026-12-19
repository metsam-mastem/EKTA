"""Small, offline-first font inventory CLI.

The core uses only the Python standard library. FontTools is an optional,
read-only metadata adapter. Font files are never installed or rewritten.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

FONT_EXTENSIONS = {".ttf", ".otf", ".woff", ".woff2", ".ttc", ".otc"}
SCHEMA = """
CREATE TABLE IF NOT EXISTS font_artifacts (
    path TEXT PRIMARY KEY,
    sha256 TEXT NOT NULL,
    size_bytes INTEGER NOT NULL,
    extension TEXT NOT NULL,
    detected_format TEXT,
    family TEXT,
    style TEXT,
    codepoint_count INTEGER,
    inspected_at TEXT NOT NULL,
    metadata_status TEXT,
    metadata_error TEXT,
    axes_json TEXT
);
"""


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    """Return a streaming SHA-256 digest without loading the file into memory."""
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def read_font_metadata(path: Path) -> dict[str, Any]:
    """Read basic name/cmap/variation metadata when FontTools is installed."""
    try:
        from fontTools.ttLib import TTFont  # type: ignore
    except ImportError:
        return {"metadata_status": "fonttools-unavailable"}

    font = None
    try:
        font = TTFont(str(path), lazy=True)
        names = font["name"].names if "name" in font else []

        def get_name(name_id: int) -> str | None:
            for record in names:
                if record.nameID == name_id:
                    try:
                        return record.toUnicode()
                    except Exception:
                        continue
            return None

        cmap = font.getBestCmap() or {}
        result: dict[str, Any] = {
            "metadata_status": "inspected",
            "family": get_name(1) or get_name(16),
            "style": get_name(2) or get_name(17),
            "codepoint_count": len(cmap),
        }
        if "fvar" in font:
            result["axes"] = [
                {
                    "tag": axis.axisTag,
                    "min": axis.minValue,
                    "default": axis.defaultValue,
                    "max": axis.maxValue,
                }
                for axis in font["fvar"].axes
            ]
        return result
    except Exception as exc:
        # Keep the scan alive; malformed or unsupported files are data, not fatal errors.
        return {"metadata_status": "inspection-error", "metadata_error": str(exc)}
    finally:
        if font is not None:
            try:
                font.close()
            except Exception:
                pass


def inventory(root: Path) -> list[dict[str, Any]]:
    """Inventory a file or directory recursively; do not follow network sources."""
    if not root.exists():
        raise FileNotFoundError(f"Path does not exist: {root}")

    if root.is_file():
        candidates = [root] if root.suffix.lower() in FONT_EXTENSIONS else []
    elif root.is_dir():
        candidates = sorted(
            path for path in root.rglob("*")
            if path.is_file() and path.suffix.lower() in FONT_EXTENSIONS
        )
    else:
        raise OSError(f"Path is neither a regular file nor directory: {root}")

    records: list[dict[str, Any]] = []
    for path in candidates:
        try:
            stat = path.stat()
            record: dict[str, Any] = {
                "path": str(path.resolve()),
                "filename": path.name,
                "extension": path.suffix.lower(),
                "size_bytes": stat.st_size,
                "sha256": sha256_file(path),
                "detected_format": path.suffix.lower().lstrip(".").upper(),
                "inspected_at": datetime.now(timezone.utc).isoformat(),
            }
            record.update(read_font_metadata(path))
            records.append(record)
        except OSError as exc:
            records.append({
                "path": str(path),
                "inspection_status": "io-error",
                "error": str(exc),
            })
    return records


def initialize_database(path: Path) -> None:
    """Create or safely extend the local SQLite projection."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as connection:
        connection.executescript(SCHEMA)
        existing = {
            row[1] for row in connection.execute("PRAGMA table_info(font_artifacts)")
        }
        migrations = {
            "metadata_status": "TEXT",
            "metadata_error": "TEXT",
            "axes_json": "TEXT",
        }
        for column, sql_type in migrations.items():
            if column not in existing:
                connection.execute(
                    f"ALTER TABLE font_artifacts ADD COLUMN {column} {sql_type}"
                )


def store_records(database: Path, records: list[dict[str, Any]]) -> None:
    initialize_database(database)
    with sqlite3.connect(database) as connection:
        for record in records:
            if "sha256" not in record:
                continue
            connection.execute(
                """INSERT INTO font_artifacts
                (path, sha256, size_bytes, extension, detected_format,
                 family, style, codepoint_count, inspected_at,
                 metadata_status, metadata_error, axes_json)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(path) DO UPDATE SET
                    sha256=excluded.sha256,
                    size_bytes=excluded.size_bytes,
                    extension=excluded.extension,
                    detected_format=excluded.detected_format,
                    family=excluded.family,
                    style=excluded.style,
                    codepoint_count=excluded.codepoint_count,
                    inspected_at=excluded.inspected_at,
                    metadata_status=excluded.metadata_status,
                    metadata_error=excluded.metadata_error,
                    axes_json=excluded.axes_json
                """,
                (
                    record["path"], record["sha256"], record["size_bytes"],
                    record["extension"], record.get("detected_format"),
                    record.get("family"), record.get("style"),
                    record.get("codepoint_count"), record["inspected_at"],
                    record.get("metadata_status"), record.get("metadata_error"),
                    json.dumps(record.get("axes", []), ensure_ascii=False),
                ),
            )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ekta-fontlab")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor", help="Check the local Python environment")

    init_db = sub.add_parser("init-db", help="Create or migrate the local SQLite index")
    init_db.add_argument("database", type=Path)

    scan = sub.add_parser("inventory", help="Inventory local font files")
    scan.add_argument("path", type=Path)
    scan.add_argument("--output", type=Path)
    scan.add_argument("--db", type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "doctor":
        try:
            import fontTools  # type: ignore
            fonttools_version = getattr(fontTools, "__version__", "installed")
        except ImportError:
            fonttools_version = None
        print(json.dumps({
            "python": sys.version.split()[0],
            "fonttools": fonttools_version,
            "offline_capable": True,
            "network_required": False,
        }, indent=2))
        return 0

    if args.command == "init-db":
        initialize_database(args.database)
        print(f"Database initialized: {args.database}")
        return 0

    if args.command == "inventory":
        try:
            records = inventory(args.path)
        except OSError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        payload = {
            "schema_version": 1,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "root": str(args.path.resolve()),
            "count": len(records),
            "records": records,
        }
        rendered = json.dumps(payload, ensure_ascii=False, indent=2)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered + "\n", encoding="utf-8")
        else:
            print(rendered)
        if args.db:
            store_records(args.db, records)
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
