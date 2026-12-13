"""Local-first CODE content metadata store; no publishing or provider calls."""
from __future__ import annotations

import json
import re
import sqlite3
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

ID_RE = re.compile(r"^CODE-CNT-[A-Z0-9][A-Z0-9-]{2,62}$")


class ContentOperationsError(ValueError):
    pass


class ContentNotFound(ContentOperationsError):
    pass


class ContentConflict(ContentOperationsError):
    pass


class ContentStore:
    def __init__(self, repository_root: Path):
        self.root = Path(repository_root).resolve()
        self.schema_path = self.root / "schemas" / "content-item.schema.json"
        if not self.root.is_dir() or self.schema_path.is_symlink() or not self.schema_path.is_file():
            raise ContentOperationsError("Repository root or content schema is missing/unsafe")
        schema = json.loads(self.schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        self.validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        self.db_path = self.root / ".ekta" / "content-operations" / "content.sqlite3"

    def _connect(self):
        base = self.root / ".ekta"
        folder = base / "content-operations"
        for path in (base, folder):
            if path.is_symlink():
                raise ContentOperationsError("Symlinked storage is not allowed")
            path.mkdir(mode=0o700, exist_ok=True)
            if not path.resolve().is_relative_to(self.root):
                raise ContentOperationsError("Storage path escapes repository root")
        if self.db_path.is_symlink():
            raise ContentOperationsError("Symlinked database is not allowed")
        db = sqlite3.connect(self.db_path, timeout=5, isolation_level=None)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA busy_timeout=5000")
        db.execute("""CREATE TABLE IF NOT EXISTS content_items (
            content_id TEXT PRIMARY KEY, revision INTEGER NOT NULL,
            payload TEXT NOT NULL, created_at TEXT NOT NULL, updated_at TEXT NOT NULL
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS content_revisions (
            content_id TEXT NOT NULL, revision INTEGER NOT NULL,
            payload TEXT NOT NULL, recorded_at TEXT NOT NULL,
            PRIMARY KEY(content_id, revision)
        )""")
        return db

    @staticmethod
    def _now():
        return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")

    def _validate(self, item: dict[str, Any]):
        if not isinstance(item, dict):
            raise ContentOperationsError("Content item must be an object")
        errors = sorted(self.validator.iter_errors(item), key=lambda e: tuple(map(str, e.absolute_path)))
        if errors:
            raise ContentOperationsError("; ".join(
                f"{'/'.join(map(str, e.absolute_path)) or '$'}: {e.message}" for e in errors
            ))
        if not ID_RE.fullmatch(item["content_id"]):
            raise ContentOperationsError("Invalid content_id")

    def create(self, item: dict[str, Any]):
        if not isinstance(item, dict):
            raise ContentOperationsError("Content item must be an object")
        candidate = deepcopy(item)
        now = self._now()
        candidate.setdefault("schema_version", "0.1.0")
        candidate["revision"] = 1
        candidate.setdefault("created_at", now)
        candidate.setdefault("updated_at", now)
        self._validate(candidate)
        encoded = json.dumps(candidate, ensure_ascii=False, sort_keys=True)
        db = self._connect()
        try:
            db.execute("BEGIN IMMEDIATE")
            try:
                db.execute("INSERT INTO content_items VALUES (?,1,?,?,?)",
                           (candidate["content_id"], encoded, candidate["created_at"], candidate["updated_at"]))
            except sqlite3.IntegrityError as exc:
                raise ContentConflict("Content item already exists") from exc
            db.execute("INSERT INTO content_revisions VALUES (?,1,?,?)",
                       (candidate["content_id"], encoded, now))
            db.commit()
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()
        return {"revision": 1, "item": candidate}

    def get(self, content_id: str):
        self._check_id(content_id)
        db = self._connect()
        try:
            row = db.execute("SELECT revision,payload FROM content_items WHERE content_id=?", (content_id,)).fetchone()
        finally:
            db.close()
        if row is None:
            raise ContentNotFound("Content item not found")
        return {"revision": row["revision"], "item": json.loads(row["payload"])}

    def list(self, limit: int = 50, offset: int = 0):
        db = self._connect()
        try:
            rows = db.execute("SELECT payload FROM content_items ORDER BY updated_at DESC LIMIT ? OFFSET ?",
                              (limit, offset)).fetchall()
        finally:
            db.close()
        items = [json.loads(row["payload"]) for row in rows]
        return {"items": items, "count": len(items), "limit": limit, "offset": offset}

    def update(self, content_id: str, changes: dict[str, Any], expected_revision: int):
        self._check_id(content_id)
        if not isinstance(expected_revision, int) or isinstance(expected_revision, bool) or expected_revision < 1:
            raise ContentOperationsError("expected_revision must be a positive integer")
        if not isinstance(changes, dict) or {"content_id", "created_at", "revision"} & set(changes):
            raise ContentOperationsError("Changes must be an object; identity and revision fields are immutable")
        db = self._connect()
        try:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT revision,payload FROM content_items WHERE content_id=?", (content_id,)).fetchone()
            if row is None:
                raise ContentNotFound("Content item not found")
            if row["revision"] != expected_revision:
                raise ContentConflict(f"Revision conflict: current revision is {row['revision']}")
            candidate = json.loads(row["payload"])
            candidate.update(deepcopy(changes))
            candidate["revision"] = expected_revision + 1
            candidate["updated_at"] = self._now()
            self._validate(candidate)
            encoded = json.dumps(candidate, ensure_ascii=False, sort_keys=True)
            db.execute("UPDATE content_items SET revision=?,payload=?,updated_at=? WHERE content_id=?",
                       (candidate["revision"], encoded, candidate["updated_at"], content_id))
            db.execute("INSERT INTO content_revisions VALUES (?,?,?,?)",
                       (content_id, candidate["revision"], encoded, candidate["updated_at"]))
            db.commit()
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()
        return {"revision": candidate["revision"], "item": candidate}

    def get_revisions(self, content_id: str):
        self._check_id(content_id)
        db = self._connect()
        try:
            exists = db.execute(
                "SELECT 1 FROM content_items WHERE content_id=?", (content_id,)
            ).fetchone()
            if exists is None:
                raise ContentNotFound("Content item not found")
            rows = db.execute(
                "SELECT revision,payload,recorded_at FROM content_revisions "
                "WHERE content_id=? ORDER BY revision ASC", (content_id,)
            ).fetchall()
        finally:
            db.close()
        return {
            "content_id": content_id,
            "revisions": [
                {"revision": row["revision"], "item": json.loads(row["payload"]),
                 "recorded_at": row["recorded_at"]}
                for row in rows
            ],
        }

    @staticmethod
    def _check_id(content_id: str):
        if not isinstance(content_id, str) or not ID_RE.fullmatch(content_id):
            raise ContentOperationsError("Invalid content_id")
