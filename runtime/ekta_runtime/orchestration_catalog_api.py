"""Read-only API projections for EKTA's canonical plugin and agent registries."""
from __future__ import annotations

from pathlib import Path

from fastapi import APIRouter, HTTPException, Query

from .agent_factory import AgentFactoryError, AgentRegistry
from .plugin_orchestrator import PluginRegistry, PluginRegistryError


def create_orchestration_catalog_router(root: Path) -> APIRouter:
    project_root = Path(root).resolve()
    router = APIRouter(prefix="/api/v1/orchestration", tags=["orchestration-catalog"])
    plugins = PluginRegistry(project_root)
    agents = AgentRegistry(project_root)

    @router.get("/plugins")
    def list_plugins(
        status: str | None = Query(default=None, max_length=32),
        capability: str | None = Query(default=None, max_length=32),
    ) -> dict:
        try:
            records = plugins.load()
        except (PluginRegistryError, OSError, ValueError) as exc:
            raise HTTPException(status_code=503, detail="EKTA plugin registry is unavailable or invalid") from exc
        items = [dict(value) for _, value in sorted(records.items())]
        if status:
            items = [item for item in items if item.get("status") == status]
        if capability:
            items = [item for item in items if capability in item.get("capabilities", [])]
        return {
            "registry": "orchestration/plugins.yml",
            "mode": "read_only",
            "execution_enabled": False,
            "count": len(items),
            "items": items,
        }

    @router.get("/plugins/{plugin_id}")
    def get_plugin(plugin_id: str) -> dict:
        try:
            item = plugins.load().get(plugin_id)
        except (PluginRegistryError, OSError, ValueError) as exc:
            raise HTTPException(status_code=503, detail="EKTA plugin registry is unavailable or invalid") from exc
        if item is None:
            raise HTTPException(status_code=404, detail="Plugin not found")
        return {"registry": "orchestration/plugins.yml", "mode": "read_only", "execution_enabled": False, "item": item}

    @router.get("/agents")
    def list_agents(
        status: str | None = Query(default=None, max_length=32),
        capability: str | None = Query(default=None, max_length=32),
    ) -> dict:
        try:
            records = agents.load()
        except (AgentFactoryError, OSError, ValueError) as exc:
            raise HTTPException(status_code=503, detail="EKTA agent registry is unavailable or invalid") from exc
        items = [dict(value) for _, value in sorted(records.items())]
        if status:
            items = [item for item in items if item.get("status") == status]
        if capability:
            items = [item for item in items if capability in item.get("capabilities", [])]
        return {
            "registry": "orchestration/agents.yml",
            "mode": "read_only",
            "execution_enabled": False,
            "count": len(items),
            "items": items,
        }

    @router.get("/agents/{agent_id}")
    def get_agent(agent_id: str) -> dict:
        try:
            item = agents.load().get(agent_id)
        except (AgentFactoryError, OSError, ValueError) as exc:
            raise HTTPException(status_code=503, detail="EKTA agent registry is unavailable or invalid") from exc
        if item is None:
            raise HTTPException(status_code=404, detail="Agent not found")
        return {"registry": "orchestration/agents.yml", "mode": "read_only", "execution_enabled": False, "item": item}

    return router
