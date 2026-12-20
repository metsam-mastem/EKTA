"""Shared capability registry, context, workspace, run and artifact services for EKTA."""
from __future__ import annotations

import json
import re
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{2,100}$")


def utcnow() -> str:
    return datetime.now(timezone.utc).isoformat()


class CapabilityFabric:
    """Local-first control plane. SQLite stores metadata; files store artifact bytes."""

    def __init__(self, root: Path, handlers: dict[str, Callable[[dict[str, Any]], Any]] | None = None):
        self.root = root.resolve()
        self.state = self.root / ".ekta" / "fabric"
        self.artifacts = self.state / "artifacts"
        self.temp = self.state / "tmp"
        self.contexts = self.state / "contexts"
        self.workspaces = self.state / "workspaces"
        self.db = self.state / "fabric.sqlite3"
        self.handlers = handlers or {}
        for folder in (self.artifacts, self.temp, self.contexts, self.workspaces):
            folder.mkdir(parents=True, exist_ok=True)
        self._init_db()
        self._load_seed_registry()

    def _connect(self):
        con = sqlite3.connect(self.db)
        con.row_factory = sqlite3.Row
        return con

    def _init_db(self):
        with self._connect() as con:
            con.executescript("""
            CREATE TABLE IF NOT EXISTS capabilities(id TEXT PRIMARY KEY, record TEXT NOT NULL, updated_at TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS contexts(id TEXT PRIMARY KEY, capability_id TEXT, payload TEXT NOT NULL, created_at TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS workspaces(id TEXT PRIMARY KEY, capability_id TEXT, path TEXT NOT NULL, created_at TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY, capability_id TEXT NOT NULL, status TEXT NOT NULL, input TEXT NOT NULL, output TEXT, error TEXT, started_at TEXT NOT NULL, finished_at TEXT);
            CREATE TABLE IF NOT EXISTS artifacts(id TEXT PRIMARY KEY, capability_id TEXT, run_id TEXT, name TEXT NOT NULL, path TEXT NOT NULL, media_type TEXT NOT NULL, size INTEGER NOT NULL, created_at TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY AUTOINCREMENT, kind TEXT NOT NULL, subject_id TEXT, payload TEXT NOT NULL, created_at TEXT NOT NULL);
            """)

    def _load_seed_registry(self):
        path = self.root / "registry" / "capabilities.json"
        if not path.is_file():
            return
        data = json.loads(path.read_text(encoding="utf-8"))
        for record in data.get("records", []):
            self.register(record)

    def register(self, record: dict[str, Any]) -> dict[str, Any]:
        capability_id = str(record.get("id", ""))
        if not ID_RE.fullmatch(capability_id):
            raise ValueError("Invalid capability id")
        now = utcnow()
        with self._connect() as con:
            con.execute("INSERT INTO capabilities VALUES(?,?,?) ON CONFLICT(id) DO UPDATE SET record=excluded.record, updated_at=excluded.updated_at",
                        (capability_id, json.dumps(record, ensure_ascii=False), now))
            con.execute("INSERT INTO events(kind,subject_id,payload,created_at) VALUES(?,?,?,?)",
                        ("capability.registered", capability_id, json.dumps({"name": record.get("name")}), now))
        return record

    def list_capabilities(self) -> list[dict[str, Any]]:
        with self._connect() as con:
            return [json.loads(row["record"]) for row in con.execute("SELECT record FROM capabilities ORDER BY id")]

    def get_capability(self, capability_id: str) -> dict[str, Any] | None:
        with self._connect() as con:
            row = con.execute("SELECT record FROM capabilities WHERE id=?", (capability_id,)).fetchone()
        return json.loads(row["record"]) if row else None

    def save_context(self, capability_id: str | None, payload: dict[str, Any]) -> dict[str, Any]:
        context_id = "ctx-" + uuid.uuid4().hex
        now = utcnow()
        with self._connect() as con:
            con.execute("INSERT INTO contexts VALUES(?,?,?,?)", (context_id, capability_id, json.dumps(payload, ensure_ascii=False), now))
        return {"id": context_id, "capability_id": capability_id, "created_at": now}

    def list_contexts(self, capability_id: str | None = None) -> list[dict[str, Any]]:
        query, args = "SELECT * FROM contexts", ()
        if capability_id:
            query, args = query + " WHERE capability_id=?", (capability_id,)
        with self._connect() as con:
            return [dict(row) | {"payload": json.loads(row["payload"])} for row in con.execute(query + " ORDER BY created_at DESC", args)]

    def write_temp(self, name: str, content: str) -> dict[str, Any]:
        safe_name = Path(name).name
        if not safe_name or safe_name != name or len(content.encode("utf-8")) > 10 * 1024 * 1024:
            raise ValueError("Invalid temporary filename or payload exceeds 10 MiB")
        temp_id = "tmp-" + uuid.uuid4().hex
        target = self.temp / temp_id / safe_name
        target.parent.mkdir(parents=True)
        target.write_text(content, encoding="utf-8")
        return {"id": temp_id, "name": safe_name, "path": str(target.relative_to(self.root)), "size": target.stat().st_size, "created_at": utcnow(), "retention": "ephemeral; cleanup policy pending"}

    def create_workspace(self, capability_id: str | None, label: str) -> dict[str, Any]:
        if not label.strip() or len(label) > 100:
            raise ValueError("Workspace label must contain 1–100 characters")
        workspace_id = "ws-" + uuid.uuid4().hex[:16]
        path = self.workspaces / workspace_id
        path.mkdir()
        now = utcnow()
        with self._connect() as con:
            con.execute("INSERT INTO workspaces VALUES(?,?,?,?)", (workspace_id, capability_id, str(path), now))
        return {"id": workspace_id, "capability_id": capability_id, "path": str(path.relative_to(self.root)), "created_at": now}

    def write_artifact(self, capability_id: str | None, name: str, content: str, run_id: str | None = None, media_type: str = "text/plain") -> dict[str, Any]:
        safe_name = Path(name).name
        if not safe_name or safe_name != name or len(content.encode("utf-8")) > 10 * 1024 * 1024:
            raise ValueError("Invalid artifact name or artifact exceeds 10 MiB")
        artifact_id = "art-" + uuid.uuid4().hex
        target = self.artifacts / artifact_id / safe_name
        target.parent.mkdir(parents=True)
        target.write_text(content, encoding="utf-8")
        now = utcnow()
        with self._connect() as con:
            con.execute("INSERT INTO artifacts VALUES(?,?,?,?,?,?,?,?)",
                        (artifact_id, capability_id, run_id, safe_name, str(target), media_type, target.stat().st_size, now))
        return {"id": artifact_id, "capability_id": capability_id, "run_id": run_id, "name": safe_name,
                "path": str(target.relative_to(self.root)), "media_type": media_type, "size": target.stat().st_size, "created_at": now}

    def list_artifacts(self, capability_id: str | None = None) -> list[dict[str, Any]]:
        query, args = "SELECT * FROM artifacts", ()
        if capability_id:
            query, args = query + " WHERE capability_id=?", (capability_id,)
        with self._connect() as con:
            return [dict(row) | {"path": str(Path(row["path"]).relative_to(self.root))} for row in con.execute(query + " ORDER BY created_at DESC", args)]

    def run(self, capability_id: str, payload: dict[str, Any]) -> dict[str, Any]:
        record = self.get_capability(capability_id)
        if not record or record.get("status") in {"disabled", "retired"}:
            raise ValueError("Capability is missing or not runnable")
        run_id, now = "run-" + uuid.uuid4().hex, utcnow()
        with self._connect() as con:
            con.execute("INSERT INTO runs(id,capability_id,status,input,started_at) VALUES(?,?,?,?,?)",
                        (run_id, capability_id, "queued", json.dumps(payload, ensure_ascii=False), now))
        handler = self.handlers.get(capability_id)
        if handler is None:
            result = {"status": "registered_not_executable", "message": "No trusted runtime adapter is bound to this capability yet."}
            status = "blocked"
        else:
            try:
                result = handler(payload)
                status = "succeeded"
            except Exception as exc:  # adapter boundary
                result, status = {"type": type(exc).__name__}, "failed"
        finished = utcnow()
        with self._connect() as con:
            con.execute("UPDATE runs SET status=?,output=?,error=?,finished_at=? WHERE id=?",
                        (status, json.dumps(result, ensure_ascii=False, default=str), None if status != "failed" else "adapter_error", finished, run_id))
        return {"id": run_id, "capability_id": capability_id, "status": status, "result": result, "started_at": now, "finished_at": finished}


class ContextInput(BaseModel):
    capability_id: str | None = None
    payload: dict[str, Any] = Field(default_factory=dict)


class TempInput(BaseModel):
    name: str
    content: str


class WorkspaceInput(BaseModel):
    capability_id: str | None = None
    label: str = "Workspace"


class ArtifactInput(BaseModel):
    capability_id: str | None = None
    name: str
    content: str
    run_id: str | None = None
    media_type: str = "text/plain"


class RunInput(BaseModel):
    payload: dict[str, Any] = Field(default_factory=dict)


def create_capability_router(fabric: CapabilityFabric) -> APIRouter:
    router = APIRouter(prefix="/api/v1/fabric", tags=["capability-fabric"])

    @router.get("/capabilities")
    def capabilities():
        return {"items": fabric.list_capabilities(), "count": len(fabric.list_capabilities())}

    @router.get("/capabilities/{capability_id}")
    def capability(capability_id: str):
        item = fabric.get_capability(capability_id)
        if item is None:
            raise HTTPException(404, "Capability not found")
        return item

    @router.post("/contexts")
    def context(body: ContextInput):
        return fabric.save_context(body.capability_id, body.payload)

    @router.get("/contexts")
    def contexts(capability_id: str | None = None):
        items = fabric.list_contexts(capability_id)
        return {"items": items, "count": len(items)}

    @router.post("/temp")
    def temp(body: TempInput):
        try:
            return fabric.write_temp(body.name, body.content)
        except ValueError as exc:
            raise HTTPException(400, str(exc)) from exc

    @router.post("/workspaces")
    def workspace(body: WorkspaceInput):
        try:
            return fabric.create_workspace(body.capability_id, body.label)
        except ValueError as exc:
            raise HTTPException(400, str(exc)) from exc

    @router.post("/artifacts")
    def artifact(body: ArtifactInput):
        try:
            return fabric.write_artifact(body.capability_id, body.name, body.content, body.run_id, body.media_type)
        except ValueError as exc:
            raise HTTPException(400, str(exc)) from exc

    @router.get("/artifacts")
    def artifacts(capability_id: str | None = None):
        items = fabric.list_artifacts(capability_id)
        return {"items": items, "count": len(items)}

    @router.post("/capabilities/{capability_id}/run")
    def run(capability_id: str, body: RunInput):
        try:
            return fabric.run(capability_id, body.payload)
        except ValueError as exc:
            raise HTTPException(400, str(exc)) from exc

    return router
