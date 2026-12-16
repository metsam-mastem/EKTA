"""Read-only API projection of the canonical EKTA Forge task registry."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from fastapi import APIRouter, HTTPException, Query


def create_forge_router(root: Path) -> APIRouter:
    repository_root = Path(root)
    router = APIRouter(prefix="/api/v1/forge", tags=["forge"])

    def load_plan(limit: int):
        registry_path = repository_root / "config" / "project_control" / "forge-workstreams.json"
        if registry_path.is_symlink() or not registry_path.is_file():
            raise HTTPException(status_code=503, detail="Forge task registry is unavailable")
        root_text = str(repository_root.resolve())
        if root_text not in sys.path:
            sys.path.insert(0, root_text)
        try:
            from tools.forge.forge import build_plan, load_registry
            data = load_registry(registry_path)
            return data, build_plan(data, limit=limit)
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            raise HTTPException(status_code=503, detail=f"Forge registry validation failed: {exc}") from exc

    @router.get("/plan")
    def forge_plan(limit: int = Query(default=20, ge=1, le=100)) -> dict:
        _, plan = load_plan(limit)
        return {
            **plan,
            "read_only": True,
            "execution_enabled": False,
            "source": "config/project_control/forge-workstreams.json",
        }

    @router.get("/tasks/{task_id}")
    def forge_task(task_id: str) -> dict:
        data, _ = load_plan(1)
        task = next((item for item in data["tasks"] if item["task_id"] == task_id), None)
        if task is None:
            raise HTTPException(status_code=404, detail="Forge task not found")
        return {"task": task, "read_only": True, "execution_enabled": False}

    return router
