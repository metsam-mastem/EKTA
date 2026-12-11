"""Local-first, revision-locked project metadata storage for Creative Studio.

This service stores metadata only. It never imports media, invokes models, starts
workers, calls providers, or publishes artifacts.
"""
from __future__ import annotations

import json
import re
import sqlite3
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator


PROJECT_ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{2,79}$")


class CreativeProjectError(ValueError):
    """Base error for Creative Studio project persistence."""


class CreativeProjectNotFound(CreativeProjectError):
    """Raised when a requested project does not exist."""


class CreativeProjectConflict(CreativeProjectError):
    """Raised when a project revision does not match the caller's expectation."""


class CreativeProjectStore:
    """SQLite-backed project store with transactional optimistic concurrency."""

    def __init__(self, repository_root: Path):
        self.root = Path(repository_root).resolve()
        self.state_dir = self.root / ".ekta" / "creative-studio"
        self.database_path = self.state_dir / "projects.sqlite3"
        self.schema_path = self.root / "schemas" / "creative-studio-project.schema.json"
        if not self.root.is_dir():
            raise CreativeProjectError("Repository root must be an existing directory")
        if not self.schema_path.is_file() or self.schema_path.is_symlink():
            raise CreativeProjectError("Creative project schema is missing or unsafe")
        self._schema = json.loads(self.schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(self._schema)
        self._validator = Draft202012Validator(
            self._schema, format_checker=Draft202012Validator.FORMAT_CHECKER
        )

    def _ensure_storage(self) -> None:
        current = self.root
        for part in (".ekta", "creative-studio"):
            current = current / part
            if current.is_symlink():
                raise CreativeProjectError("Symlinked storage directories are not allowed")
            current.mkdir(mode=0o700, exist_ok=True)
            if not current.resolve().is_relative_to(self.root):
                raise CreativeProjectError("Storage path escapes repository root")
        if self.database_path.is_symlink():
            raise CreativeProjectError("Symlinked project database is not allowed")

    def _connect(self) -> sqlite3.Connection:
        self._ensure_storage()
        connection = sqlite3.connect(
            self.database_path, timeout=5.0, isolation_level=None
        )
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA busy_timeout = 5000")
        connection.execute(
            """CREATE TABLE IF NOT EXISTS creative_projects (
                project_id TEXT PRIMARY KEY,
                revision INTEGER NOT NULL CHECK (revision >= 1),
                payload_json TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )"""
        )
        return connection

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")

    def _validate(self, project: dict[str, Any]) -> None:
        if not isinstance(project, dict):
            raise CreativeProjectError("Project must be a JSON object")
        errors = sorted(
            self._validator.iter_errors(project),
            key=lambda error: tuple(str(part) for part in error.absolute_path),
        )
        if errors:
            details = "; ".join(
                f"{'/'.join(map(str, error.absolute_path)) or '$'}: {error.message}"
                for error in errors
            )
            raise CreativeProjectError(details)
        if not PROJECT_ID_RE.fullmatch(project["project_id"]):
            raise CreativeProjectError("Invalid project_id")

    def create(self, project: dict[str, Any]) -> dict[str, Any]:
        candidate = deepcopy(project)
        self._validate(candidate)
        now = self._now()
        candidate.setdefault("updated_at", now)
        self._validate(candidate)
        payload = json.dumps(candidate, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        connection = self._connect()
        try:
            connection.execute("BEGIN IMMEDIATE")
            try:
                connection.execute(
                    """INSERT INTO creative_projects
                       (project_id, revision, payload_json, created_at, updated_at)
                       VALUES (?, 1, ?, ?, ?)""",
                    (candidate["project_id"], payload, candidate["created_at"], candidate["updated_at"]),
                )
            except sqlite3.IntegrityError as exc:
                raise CreativeProjectConflict(
                    f"Project already exists: {candidate['project_id']}"
                ) from exc
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()
        return {"revision": 1, "project": candidate}

    def get(self, project_id: str) -> dict[str, Any]:
        self._validate_project_id(project_id)
        connection = self._connect()
        try:
            row = connection.execute(
                "SELECT revision, payload_json FROM creative_projects WHERE project_id = ?",
                (project_id,),
            ).fetchone()
        finally:
            connection.close()
        if row is None:
            raise CreativeProjectNotFound(f"Project not found: {project_id}")
        return {"revision": row["revision"], "project": json.loads(row["payload_json"])}

    def update(
        self,
        project_id: str,
        changes: dict[str, Any],
        *,
        expected_revision: int,
    ) -> dict[str, Any]:
        self._validate_project_id(project_id)
        if not isinstance(expected_revision, int) or isinstance(expected_revision, bool) or expected_revision < 1:
            raise CreativeProjectError("expected_revision must be a positive integer")
        if not isinstance(changes, dict):
            raise CreativeProjectError("Project changes must be a JSON object")
        if "project_id" in changes and changes["project_id"] != project_id:
            raise CreativeProjectError("project_id is immutable")
        if "created_at" in changes:
            raise CreativeProjectError("created_at is immutable")
        connection = self._connect()
        try:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT revision, payload_json FROM creative_projects WHERE project_id = ?",
                (project_id,),
            ).fetchone()
            if row is None:
                raise CreativeProjectNotFound(f"Project not found: {project_id}")
            if row["revision"] != expected_revision:
                raise CreativeProjectConflict(
                    f"Revision conflict: expected {expected_revision}, current {row['revision']}"
                )
            candidate = json.loads(row["payload_json"])
            candidate.update(deepcopy(changes))
            candidate["project_id"] = project_id
            candidate["created_at"] = json.loads(row["payload_json"])["created_at"]
            candidate["updated_at"] = self._now()
            self._validate(candidate)
            next_revision = row["revision"] + 1
            payload = json.dumps(candidate, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            connection.execute(
                """UPDATE creative_projects
                   SET revision = ?, payload_json = ?, updated_at = ?
                   WHERE project_id = ? AND revision = ?""",
                (next_revision, payload, candidate["updated_at"], project_id, expected_revision),
            )
            if connection.total_changes != 1:
                raise CreativeProjectConflict("Concurrent project update detected")
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()
        return {"revision": next_revision, "project": candidate}

    @staticmethod
    def _validate_project_id(project_id: str) -> None:
        if not isinstance(project_id, str) or not PROJECT_ID_RE.fullmatch(project_id):
            raise CreativeProjectError("Invalid project_id")
