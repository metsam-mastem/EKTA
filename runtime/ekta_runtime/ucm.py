"""Local-first UCM v0.1 reference runtime.

The first slice is deliberately deterministic: it preserves raw bytes, creates
source-linked records, indexes text with SQLite FTS5, and never auto-deletes
source or canonical records.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import os
import sqlite3
import stat
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

UCM_VERSION = "0.1.0"
_NAMESPACE = uuid.UUID("9b0a7f64-1c4d-4c8f-aad9-3e6e5f1c0c31")


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def _private_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
    if path.is_symlink():
        raise ValueError(f"refusing symlink directory: {path}")
    try:
        path.chmod(0o700)
    except OSError:
        pass


def _write_private(path: Path, payload: bytes) -> None:
    _private_dir(path.parent)
    if path.is_symlink():
        raise ValueError(f"refusing symlink target: {path}")
    temporary = path.with_name(path.name + ".tmp")
    if temporary.is_symlink():
        raise ValueError(f"refusing symlink temporary file: {temporary}")
    fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
        path.chmod(0o600)
    finally:
        if temporary.exists():
            temporary.unlink()


def open_store(path: Path) -> sqlite3.Connection:
    path = Path(path)
    if str(path) != ":memory:":
        _private_dir(path.parent)
        if path.is_symlink():
            raise ValueError(f"refusing symlink database: {path}")
    db = sqlite3.connect(str(path))
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    db.execute("PRAGMA journal_mode=WAL")
    db.executescript("""
        CREATE TABLE IF NOT EXISTS sources (
            source_id TEXT PRIMARY KEY,
            source_uri TEXT NOT NULL,
            digest TEXT NOT NULL,
            media_type TEXT NOT NULL,
            byte_size INTEGER NOT NULL,
            raw_path TEXT NOT NULL,
            acquired_at TEXT NOT NULL,
            UNIQUE(source_uri, digest)
        );
        CREATE TABLE IF NOT EXISTS memories (
            memory_id TEXT PRIMARY KEY,
            source_id TEXT NOT NULL REFERENCES sources(source_id),
            record_json TEXT NOT NULL,
            created_at TEXT NOT NULL,
            UNIQUE(source_id)
        );
        CREATE TABLE IF NOT EXISTS cache_entries (
            cache_key TEXT PRIMARY KEY,
            value_json TEXT NOT NULL,
            created_at TEXT NOT NULL,
            expires_at TEXT
        );
        CREATE TABLE IF NOT EXISTS cleanup_audit (
            audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT NOT NULL,
            target TEXT NOT NULL,
            decision TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE VIRTUAL TABLE IF NOT EXISTS memory_fts USING fts5(
            memory_id UNINDEXED, canonical_name, body, tokenize='unicode61'
        );
    """)
    db.commit()
    if str(path) != ":memory:" and path.exists():
        try:
            path.chmod(0o600)
        except OSError:
            pass
    return db


def _decode_text(data: bytes, media_type: str) -> str | None:
    if media_type.startswith("text/") or media_type in {
        "application/json", "application/yaml", "application/xml"
    }:
        try:
            return data.decode("utf-8-sig")
        except UnicodeDecodeError:
            return data.decode("utf-8", errors="replace")
    return None


def ingest_bytes(
    db: sqlite3.Connection,
    raw_root: Path,
    data: bytes,
    source_uri: str,
    media_type: str | None = None,
    memory_class: str = "working",
    schema_path: Path | None = None,
    scope: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Preserve bytes and idempotently create one source-linked memory record."""
    if not isinstance(data, bytes):
        raise TypeError("data must be bytes")
    if not source_uri or not isinstance(source_uri, str):
        raise ValueError("source_uri is required")
    if scope is None:
        scope = {"visibility": "unscoped"}
    elif not isinstance(scope, dict):
        raise ValueError("scope must be an object")
    else:
        scope = dict(scope)
    allowed_scope_keys = {"visibility", "project_id", "tenant_id"}
    if set(scope) - allowed_scope_keys:
        raise ValueError("scope contains unsupported fields")
    visibility = scope.get("visibility", "unscoped")
    if visibility not in {"project", "global", "unscoped"}:
        raise ValueError("scope.visibility must be project, global, or unscoped")
    project_scope = scope.get("project_id")
    if visibility == "project" and (
        not isinstance(project_scope, str) or not project_scope.strip()
    ):
        raise ValueError("project scope requires a non-empty project_id")
    if visibility != "project" and project_scope is not None:
        raise ValueError("project_id is only valid for project visibility")
    tenant_scope = scope.get("tenant_id")
    if tenant_scope is not None and (
        not isinstance(tenant_scope, str) or not tenant_scope.strip()
    ):
        raise ValueError("tenant_id must be a non-empty string when supplied")
    digest = hashlib.sha256(data).hexdigest()
    media_type = media_type or mimetypes.guess_type(source_uri)[0] or "application/octet-stream"
    raw_path = Path(raw_root) / digest[:2] / digest
    _write_private(raw_path, data)
    now = _utc_now()
    source_key = hashlib.sha256(f"{source_uri}\0{digest}".encode("utf-8")).hexdigest()
    source_id = f"urn:ekta:ucm:source:{uuid.uuid5(_NAMESPACE, source_key)}"
    memory_id = f"urn:ekta:ucm:memory:{uuid.uuid5(_NAMESPACE, source_key)}"
    text_content = _decode_text(data, media_type)

    db.execute(
        """INSERT OR IGNORE INTO sources
        (source_id, source_uri, digest, media_type, byte_size, raw_path, acquired_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (source_id, source_uri, digest, media_type, len(data), str(raw_path), now),
    )
    existing = db.execute(
        "SELECT record_json FROM memories WHERE source_id=?", (source_id,)
    ).fetchone()
    if existing:
        db.commit()
        return {"status": "UNCHANGED", "source_id": source_id,
                "memory_id": memory_id, "digest": digest,
                "record": json.loads(existing["record_json"])}

    record: dict[str, Any] = {
        "ucm_version": UCM_VERSION,
        "id": memory_id,
        "record_type": "memory",
        "memory_class": memory_class,
        "domain_refs": [],
        "identity": {
            "canonical_name": Path(source_uri).name or source_uri,
            "aliases": [],
            "identity_status": "unresolved",
        },
        "content": {
            "media_type": media_type,
            "language": [],
            "text": text_content,
            "payload_ref": str(raw_path),
            "attributes": {"byte_size": len(data)},
        },
        "temporal": {"occurred_at": None, "recorded_at": now,
                     "valid_from": None, "valid_until": None},
        "provenance": {"source_ids": [source_id], "transformation_ids": []},
        "relations": [],
        "epistemics": {"status": "reported", "confidence": None, "evidence_ids": []},
        "integrity": {"algorithm": "sha256", "digest": digest},
        "lifecycle": {"status": "active", "supersedes": []},
        "extensions": {"ekta": {
            "ingestion_mode": "deterministic-v0.1",
            "scope": scope,
        }},
    }
    if schema_path is not None:
        from jsonschema import Draft202012Validator, FormatChecker
        schema = json.loads(Path(schema_path).read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        errors = sorted(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(record),
                        key=lambda error: list(error.absolute_path))
        if errors:
            details = "; ".join(f"{list(error.absolute_path)}: {error.message}" for error in errors)
            raise ValueError(f"UCM schema validation failed: {details}")
    encoded = json.dumps(record, ensure_ascii=False, sort_keys=True)
    with db:
        db.execute(
            "INSERT INTO memories(memory_id, source_id, record_json, created_at) VALUES (?, ?, ?, ?)",
            (memory_id, source_id, encoded, now),
        )
        if text_content is not None:
            db.execute(
                "INSERT INTO memory_fts(memory_id, canonical_name, body) VALUES (?, ?, ?)",
                (memory_id, record["identity"]["canonical_name"], text_content),
            )
    return {"status": "INGESTED", "source_id": source_id,
            "memory_id": memory_id, "digest": digest, "record": record}


def search_memory(db: sqlite3.Connection, query: str, limit: int = 20) -> list[dict[str, Any]]:
    if not query.strip():
        return []
    rows = db.execute(
        """SELECT m.record_json FROM memory_fts f
        JOIN memories m ON m.memory_id=f.memory_id
        WHERE memory_fts MATCH ? LIMIT ?""",
        (query, max(1, min(int(limit), 100))),
    ).fetchall()
    return [json.loads(row["record_json"]) for row in rows]


def cleanup_plan(db: sqlite3.Connection, now: str | None = None) -> dict[str, Any]:
    """Return a dry-run plan. Never deletes sources or canonical memories."""
    now = now or _utc_now()
    expired = db.execute(
        "SELECT cache_key, expires_at FROM cache_entries WHERE expires_at IS NOT NULL AND expires_at <= ? ORDER BY cache_key",
        (now,),
    ).fetchall()
    return {
        "mode": "DRY_RUN",
        "expired_cache_candidates": [
            {"cache_key": row["cache_key"], "expires_at": row["expires_at"]}
            for row in expired
        ],
        "source_deletions": 0,
        "memory_deletions": 0,
        "requires_explicit_approval": True,
    }


def cache_set(db: sqlite3.Connection, cache_key: str, value: Any, ttl_seconds: int | None = None) -> None:
    """Store derived/cache data. Cache entries are never canonical knowledge."""
    if not cache_key:
        raise ValueError("cache_key is required")
    if ttl_seconds is not None and ttl_seconds < 0:
        raise ValueError("ttl_seconds must be non-negative or None")
    now = datetime.now(timezone.utc)
    created = now.isoformat(timespec="seconds").replace("+00:00", "Z")
    expires = (now + timedelta(seconds=ttl_seconds)).isoformat(timespec="seconds").replace("+00:00", "Z") if ttl_seconds is not None else None
    with db:
        db.execute("""INSERT INTO cache_entries(cache_key,value_json,created_at,expires_at)
            VALUES(?,?,?,?) ON CONFLICT(cache_key) DO UPDATE SET
            value_json=excluded.value_json, created_at=excluded.created_at,
            expires_at=excluded.expires_at""",
            (cache_key, json.dumps(value, ensure_ascii=False, sort_keys=True), created, expires))


def cache_get(db: sqlite3.Connection, cache_key: str, now: str | None = None) -> Any:
    """Return a cache value only while valid; expired values behave as misses."""
    now = now or _utc_now()
    row = db.execute("SELECT value_json, expires_at FROM cache_entries WHERE cache_key=?", (cache_key,)).fetchone()
    if row is None or (row["expires_at"] is not None and row["expires_at"] <= now):
        return None
    return json.loads(row["value_json"])


def apply_cache_cleanup(db: sqlite3.Connection, approved: bool = False, now: str | None = None) -> dict[str, Any]:
    """Delete expired cache rows only, and only after explicit approval."""
    plan = cleanup_plan(db, now)
    if not approved:
        return {**plan, "status": "APPROVAL_REQUIRED", "deleted_cache_entries": 0}
    timestamp = now or _utc_now()
    keys = [item["cache_key"] for item in plan["expired_cache_candidates"]]
    with db:
        for key in keys:
            db.execute("DELETE FROM cache_entries WHERE cache_key=?", (key,))
            db.execute("INSERT INTO cleanup_audit(action,target,decision,created_at) VALUES(?,?,?,?)",
                       ("EXPIRE_CACHE", key, "APPROVED", timestamp))
    return {**plan, "status": "APPLIED", "deleted_cache_entries": len(keys)}

def export_jsonl(db: sqlite3.Connection, output: Path) -> int:
    rows = db.execute("SELECT record_json FROM memories ORDER BY memory_id").fetchall()
    payload = b"".join((row["record_json"] + "\n").encode("utf-8") for row in rows)
    _write_private(Path(output), payload)
    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(prog="ekta-ucm", description="EKTA Universal Canonical Memory")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    sub = parser.add_subparsers(dest="command", required=True)
    ingest = sub.add_parser("ingest", help="ingest a local text or JSON file")
    ingest.add_argument("file", type=Path)
    ingest.add_argument("--source-uri")
    ingest.add_argument("--memory-class", default="working")
    search = sub.add_parser("search", help="search local full-text memory")
    search.add_argument("query")
    context = sub.add_parser("context", help="build an auditable project-scoped context package")
    context.add_argument("query")
    context.add_argument("--project-id", required=True)
    context.add_argument("--tenant-id")
    context.add_argument("--include-global", action="store_true")
    context.add_argument("--max-records", type=int, default=20)
    context.add_argument("--max-chars", type=int, default=12000)
    cleanup = sub.add_parser("cleanup-plan", help="show a non-destructive cleanup plan")
    export = sub.add_parser("export", help="export canonical records as JSONL")
    export.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    data_root = args.root / "data" / "ucm"
    db = open_store(data_root / "ucm.sqlite3")
    try:
        if args.command == "ingest":
            result = ingest_bytes(db, data_root / "raw", args.file.read_bytes(),
                                  args.source_uri or args.file.resolve().as_uri(),
                                  memory_class=args.memory_class,
                                  schema_path=args.root / "schemas" / "ucm" / "memory-record.schema.json")
            print(json.dumps({k: v for k, v in result.items() if k != "record"},
                             ensure_ascii=False, indent=2))
        elif args.command == "search":
            print(json.dumps(search_memory(db, args.query), ensure_ascii=False, indent=2))
        elif args.command == "context":
            from .ucm_context import build_context
            result = build_context(
                db, args.query, project_id=args.project_id,
                tenant_id=args.tenant_id, include_global=args.include_global,
                max_records=args.max_records, max_chars=args.max_chars,
            )
            print(json.dumps(result, ensure_ascii=False, indent=2))
        elif args.command == "cleanup-plan":
            print(json.dumps(cleanup_plan(db), ensure_ascii=False, indent=2))
        elif args.command == "export":
            print(json.dumps({"exported_records": export_jsonl(db, args.output)}))
    finally:
        db.close()


if __name__ == "__main__":
    main()
