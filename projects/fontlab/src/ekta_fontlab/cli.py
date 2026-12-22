"""Offline-first FontLab CLI for inventory and source governance."""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from .acquisition import acquire_github_source
from .bundle import create_offline_bundle
from .engines import build_with_fontmake, run_fontbakery, run_fontforge
from .rendering import rasterize_text
from .shaping import shape_text
from .server import serve
from .text_audit import audit_text

FONT_EXTENSIONS = {".ttf", ".otf", ".woff", ".woff2", ".ttc", ".otc"}
LICENSE_STATES = {"UNREVIEWED", "VERIFIED_OPEN", "RESTRICTED", "PROPRIETARY", "UNKNOWN", "CONFLICT"}
SCHEMA = """
CREATE TABLE IF NOT EXISTS font_artifacts (
    path TEXT PRIMARY KEY, sha256 TEXT NOT NULL, size_bytes INTEGER NOT NULL,
    extension TEXT NOT NULL, detected_format TEXT, family TEXT, style TEXT,
    codepoint_count INTEGER, inspected_at TEXT NOT NULL,
    metadata_status TEXT, metadata_error TEXT, axes_json TEXT
);
"""


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def read_font_metadata(path: Path) -> dict[str, Any]:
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
                {"tag": a.axisTag, "min": a.minValue, "default": a.defaultValue, "max": a.maxValue}
                for a in font["fvar"].axes
            ]
        return result
    except Exception as exc:
        return {"metadata_status": "inspection-error", "metadata_error": str(exc)}
    finally:
        if font is not None:
            try:
                font.close()
            except Exception:
                pass


def inventory(root: Path, max_file_mb: int = 128) -> list[dict[str, Any]]:
    if not root.exists():
        raise FileNotFoundError(f"Path does not exist: {root}")
    if max_file_mb < 1:
        raise ValueError("max_file_mb must be at least 1")
    if root.is_file():
        candidates = [root] if root.suffix.lower() in FONT_EXTENSIONS else []
    elif root.is_dir():
        candidates = sorted(
            p for p in root.rglob("*")
            if not p.is_symlink() and p.is_file() and p.suffix.lower() in FONT_EXTENSIONS
        )
    else:
        raise OSError(f"Path is neither a regular file nor directory: {root}")
    records: list[dict[str, Any]] = []
    for path in candidates:
        try:
            if path.is_symlink():
                records.append({"path": str(path), "inspection_status": "symlink-skipped"})
                continue
            stat = path.stat()
            record: dict[str, Any] = {
                "path": str(path.resolve()), "filename": path.name,
                "extension": path.suffix.lower(), "size_bytes": stat.st_size,
                "sha256": sha256_file(path),
                "detected_format": path.suffix.lower().lstrip(".").upper(),
                "inspected_at": datetime.now(timezone.utc).isoformat(),
            }
            if stat.st_size > max_file_mb * 1024 * 1024:
                record["metadata_status"] = "size-limit-exceeded"
            else:
                record.update(read_font_metadata(path))
            records.append(record)
        except OSError as exc:
            records.append({"path": str(path), "inspection_status": "io-error", "error": str(exc)})
    return records


def initialize_database(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as con:
        con.executescript(SCHEMA)
        existing = {r[1] for r in con.execute("PRAGMA table_info(font_artifacts)")}
        for column, sql_type in {"metadata_status":"TEXT","metadata_error":"TEXT","axes_json":"TEXT"}.items():
            if column not in existing:
                con.execute(f"ALTER TABLE font_artifacts ADD COLUMN {column} {sql_type}")


def store_records(database: Path, records: list[dict[str, Any]]) -> None:
    initialize_database(database)
    with sqlite3.connect(database) as con:
        for r in records:
            if "sha256" not in r:
                continue
            con.execute(
                """INSERT INTO font_artifacts
                (path,sha256,size_bytes,extension,detected_format,family,style,codepoint_count,
                 inspected_at,metadata_status,metadata_error,axes_json)
                VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
                ON CONFLICT(path) DO UPDATE SET sha256=excluded.sha256,size_bytes=excluded.size_bytes,
                extension=excluded.extension,detected_format=excluded.detected_format,
                family=excluded.family,style=excluded.style,codepoint_count=excluded.codepoint_count,
                inspected_at=excluded.inspected_at,metadata_status=excluded.metadata_status,
                metadata_error=excluded.metadata_error,axes_json=excluded.axes_json""",
                (r["path"],r["sha256"],r["size_bytes"],r["extension"],r.get("detected_format"),
                 r.get("family"),r.get("style"),r.get("codepoint_count"),r["inspected_at"],
                 r.get("metadata_status"),r.get("metadata_error"),
                 json.dumps(r.get("axes", []), ensure_ascii=False)),
            )


def validate_source_manifest(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(data, dict):
        return {"valid": False, "source_count": 0, "pinned_count": 0,
                "verified_open_count": 0, "errors": ["manifest root must be an object"],
                "warnings": []}
    if data.get("schema_version") != 1:
        errors.append("schema_version must equal 1")
    sources = data.get("sources")
    if not isinstance(sources, list):
        errors.append("sources must be a list")
        sources = []
    seen: set[str] = set()
    for i, source in enumerate(sources):
        prefix = f"sources[{i}]"
        if not isinstance(source, dict):
            errors.append(f"{prefix} must be an object")
            continue
        sid = source.get("id")
        if not isinstance(sid, str) or not sid.strip():
            errors.append(f"{prefix}.id is required")
        elif sid in seen:
            errors.append(f"duplicate source id: {sid}")
        else:
            seen.add(sid)
        for key in ("name", "role"):
            if not isinstance(source.get(key), str) or not source[key].strip():
                errors.append(f"{prefix}.{key} is required")
        url = source.get("url")
        parsed = urlparse(url) if isinstance(url, str) else None
        if not parsed or parsed.scheme != "https" or not parsed.netloc:
            errors.append(f"{prefix}.url must be an absolute HTTPS URL")
        state = source.get("license_state")
        if not isinstance(state, str) or state not in LICENSE_STATES:
            errors.append(f"{prefix}.license_state is invalid")
        revision = source.get("pinned_revision")
        if not revision:
            warnings.append(f"{sid or prefix}: no immutable revision pinned")
        elif not isinstance(revision, str) or len(revision) != 40 or any(ch not in "0123456789abcdef" for ch in revision):
            errors.append(f"{sid or prefix}: pinned_revision must be a full lowercase 40-character commit SHA")
        evidence = source.get("license_evidence")
        if state == "VERIFIED_OPEN":
            parsed_evidence = urlparse(evidence) if isinstance(evidence, str) else None
            if not parsed_evidence or parsed_evidence.scheme != "https" or not parsed_evidence.netloc:
                errors.append(f"{sid or prefix}: verified-open requires an HTTPS license_evidence URL")
        elif evidence is not None and not isinstance(evidence, str):
            errors.append(f"{sid or prefix}: license_evidence must be a string or null")
        if state != "VERIFIED_OPEN":
            warnings.append(f"{sid or prefix}: license is not verified open")
    return {
        "valid": not errors, "source_count": len(sources),
        "pinned_count": sum(bool(s.get("pinned_revision")) for s in sources if isinstance(s, dict)),
        "verified_open_count": sum(s.get("license_state") == "VERIFIED_OPEN" for s in sources if isinstance(s, dict)),
        "errors": errors, "warnings": warnings,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ekta-fontlab")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor", help="Check local environment")
    db = sub.add_parser("init-db", help="Create or migrate SQLite index")
    db.add_argument("database", type=Path)
    scan = sub.add_parser("inventory", help="Inventory local font files")
    scan.add_argument("path", type=Path)
    scan.add_argument("--output", type=Path)
    scan.add_argument("--db", type=Path)
    scan.add_argument("--max-file-mb", type=int, default=128)
    build = sub.add_parser("build", help="Build a UFO or Designspace source with fontmake")
    build.add_argument("source", type=Path)
    build.add_argument("--output-dir", type=Path, required=True)
    build.add_argument("--format", choices=("ttf", "otf", "variable"), default="ttf")
    build.add_argument("--timeout", type=int, default=600)
    qa = sub.add_parser("qa", help="Run FontBakery checks on a local font")
    qa.add_argument("font", type=Path)
    qa.add_argument("--profile", choices=("universal", "googlefonts"), default="universal")
    qa.add_argument("--timeout", type=int, default=300)
    forge = sub.add_parser("fontforge", help="Convert a font using FontForge")
    forge.add_argument("source", type=Path)
    forge.add_argument("output", type=Path)
    forge.add_argument("--timeout", type=int, default=300)
    sources = sub.add_parser("sources", help="Validate source and license registry")
    sources_sub = sources.add_subparsers(dest="sources_command", required=True)
    validate = sources_sub.add_parser("validate")
    validate.add_argument("manifest", nargs="?", type=Path, default=Path("sources.lock.json"))
    fetch = sources_sub.add_parser("fetch", help="Download a pinned GitHub source archive with required SHA-256")
    fetch.add_argument("repository")
    fetch.add_argument("revision")
    fetch.add_argument("--sha256", required=True)
    fetch.add_argument("--destination", type=Path, required=True)
    fetch.add_argument("--timeout", type=int, default=60)
    shape = sub.add_parser("shape", help="Shape text with HarfBuzz")
    shape.add_argument("font", type=Path)
    shape.add_argument("text")
    shape.add_argument("--direction", choices=("ltr", "rtl", "ttb", "btt"))
    shape.add_argument("--script")
    shape.add_argument("--language")
    render = sub.add_parser("render", help="Rasterize text with FreeType")
    render.add_argument("font", type=Path)
    render.add_argument("text")
    render.add_argument("--pixel-size", type=int, default=32)
    web = sub.add_parser("serve", help="Start loopback-only local workbench")
    web.add_argument("root", type=Path)
    web.add_argument("--host", default="127.0.0.1")
    web.add_argument("--port", type=int, default=8765)
    bundle = sub.add_parser("bundle", help="Build a portable offline wheel bundle")
    bundle.add_argument("--project-dir", type=Path, default=Path.cwd())
    bundle.add_argument("--output", type=Path, required=True)
    bundle.add_argument("--timeout", type=int, default=1800)
    audit = sub.add_parser("text-audit", help="Inspect Unicode, script hints and bidi classes")
    audit.add_argument("text")
    audit.add_argument("--output", type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "doctor":
        try:
            import fontTools  # type: ignore
            version = getattr(fontTools, "__version__", "installed")
        except ImportError:
            version = None
        print(json.dumps({"python":sys.version.split()[0],"fonttools":version,
                          "offline_capable":True,"network_required":False}, indent=2))
        return 0
    if args.command == "init-db":
        initialize_database(args.database)
        print(f"Database initialized: {args.database}")
        return 0
    if args.command == "build":
        try:
            result = build_with_fontmake(args.source, args.output_dir, args.format, args.timeout)
        except (OSError, ValueError) as exc:
            print(json.dumps({"success":False,"error":str(exc)}, indent=2), file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["success"] else 2
    if args.command == "fontforge":
        try:
            result = run_fontforge(args.source, args.output, args.timeout)
        except (OSError, ValueError) as exc:
            print(json.dumps({"success":False,"error":str(exc)}, indent=2), file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["success"] else 2
    if args.command == "qa":
        try:
            result = run_fontbakery(args.font, args.profile, args.timeout)
        except (OSError, ValueError) as exc:
            print(json.dumps({"success":False,"error":str(exc)}, indent=2), file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["success"] else 2
    if args.command == "text-audit":
        try:
            result = audit_text(args.text)
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 2
        rendered = json.dumps(result, ensure_ascii=False, indent=2)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered + "\\n", encoding="utf-8")
        else:
            print(rendered)
        return 0
    if args.command == "bundle":
        try:
            result = create_offline_bundle(args.project_dir, args.output, args.timeout)
        except (OSError, ValueError, RuntimeError, TimeoutError) as exc:
            print(json.dumps({"success":False,"error":str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    if args.command == "serve":
        try:
            serve(args.root, args.host, args.port)
        except (OSError, ValueError) as exc:
            print(f"server error: {exc}", file=sys.stderr)
            return 2
        return 0
    if args.command == "shape":
        try:
            result = shape_text(args.font, args.text, direction=args.direction, script=args.script, language=args.language)
        except (OSError, ValueError, RuntimeError) as exc:
            print(json.dumps({"success":False,"error":str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    if args.command == "render":
        try:
            result = rasterize_text(args.font, args.text, pixel_size=args.pixel_size)
        except (OSError, ValueError, RuntimeError) as exc:
            print(json.dumps({"success":False,"error":str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    if args.command == "sources" and args.sources_command == "fetch":
        try:
            result = acquire_github_source(args.repository, args.revision, args.sha256, args.destination, args.timeout)
        except (OSError, ValueError) as exc:
            print(json.dumps({"success":False,"error":str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
            return 2
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    if args.command == "sources":
        try:
            result = validate_source_manifest(args.manifest)
        except (OSError, json.JSONDecodeError, UnicodeDecodeError) as exc:
            print(json.dumps({"valid":False,"errors":[str(exc)]}, indent=2), file=sys.stderr)
            return 2
        print(json.dumps(result, indent=2))
        return 0 if result["valid"] else 2
    if args.command == "inventory":
        try:
            records = inventory(args.path, args.max_file_mb)
        except (OSError, ValueError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        payload = {"schema_version":1,"generated_at":datetime.now(timezone.utc).isoformat(),
                   "root":str(args.path.resolve()),"count":len(records),"records":records}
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
