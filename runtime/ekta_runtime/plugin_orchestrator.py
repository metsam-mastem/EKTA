"""Safe declarative plugin registry and workflow DAG planner for EKTA.

This module plans plugin workflows only. It never imports plugin code, spawns
processes, accesses devices, writes project files, or grants capabilities.
"""
from __future__ import annotations

from collections import defaultdict
import json
from pathlib import Path
from typing import Any

import yaml
from jsonschema import ValidationError, validate


class PluginRegistryError(ValueError):
    """Raised when a plugin registry or workflow is invalid."""


VALID_CAPABILITIES = {
    "DISCOVER", "INSPECT", "VIEW", "IMPORT", "EXPORT", "EDIT", "BUILD",
    "SIMULATE", "TEST", "FLASH", "DEVICE_CONTROL", "MEASURE", "PUBLISH",
}


class PluginRegistry:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.path = self.root / "orchestration" / "plugins.yml"
        self.schema_path = self.root / "schemas" / "plugin-manifest.schema.json"
        self._plugins: dict[str, dict[str, Any]] | None = None

    def load(self) -> dict[str, dict[str, Any]]:
        if not self.path.is_file():
            raise PluginRegistryError("Plugin registry file is missing")
        try:
            raw = yaml.safe_load(self.path.read_text(encoding="utf-8")) or {}
        except (OSError, yaml.YAMLError) as exc:
            raise PluginRegistryError("Plugin registry is not valid YAML") from exc
        entries = raw.get("plugins")
        if not isinstance(entries, list):
            raise PluginRegistryError("Registry 'plugins' must be a list")
        try:
            schema = json.loads(self.schema_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise PluginRegistryError("Plugin manifest schema is missing or invalid") from exc
        plugins: dict[str, dict[str, Any]] = {}
        for item in entries:
            if not isinstance(item, dict):
                raise PluginRegistryError("Each plugin manifest must be an object")
            try:
                validate(instance=item, schema=schema)
            except ValidationError as exc:
                raise PluginRegistryError(f"Invalid plugin manifest: {exc.message}") from exc
            plugin_id = str(item.get("plugin_id", "")).strip()
            if not plugin_id or plugin_id in plugins:
                raise PluginRegistryError(f"Missing or duplicate plugin_id: {plugin_id!r}")
            if item.get("status") not in {"research_only", "registered", "available", "disabled", "blocked", "deprecated"}:
                raise PluginRegistryError(f"Invalid status for {plugin_id}")
            caps = item.get("capabilities", [])
            if not isinstance(caps, list) or not set(caps).issubset(VALID_CAPABILITIES):
                raise PluginRegistryError(f"Invalid capabilities for {plugin_id}")
            if item.get("execution_mode") not in {
                "metadata_only", "in_process_trusted", "subprocess_sandbox",
                "container", "remote_worker", "manual_handoff",
            }:
                raise PluginRegistryError(f"Invalid execution_mode for {plugin_id}")
            if not isinstance(item.get("permissions", []), list):
                raise PluginRegistryError(f"Invalid permissions for {plugin_id}")
            plugins[plugin_id] = item
        for plugin_id, item in plugins.items():
            missing = set(item.get("dependencies", [])) - set(plugins)
            if missing:
                raise PluginRegistryError(f"{plugin_id} has unknown dependencies: {sorted(missing)}")
        visiting: set[str] = set()
        visited: set[str] = set()

        def visit(plugin_id: str) -> None:
            if plugin_id in visiting:
                raise PluginRegistryError("Plugin dependency graph contains a cycle")
            if plugin_id in visited:
                return
            visiting.add(plugin_id)
            for dependency in plugins[plugin_id].get("dependencies", []):
                visit(dependency)
            visiting.remove(plugin_id)
            visited.add(plugin_id)

        for plugin_id in sorted(plugins):
            visit(plugin_id)
        self._plugins = plugins
        return {key: dict(value) for key, value in plugins.items()}

    @property
    def plugins(self) -> dict[str, dict[str, Any]]:
        return self.load() if self._plugins is None else {k: dict(v) for k, v in self._plugins.items()}


class WorkflowPlanner:
    """Validates task dependencies and creates deterministic parallel waves."""

    def __init__(self, plugins: dict[str, dict[str, Any]]):
        self.plugins = plugins

    def plan(
        self,
        tasks: list[dict[str, Any]],
        granted_capabilities: set[str] | None = None,
        approved_task_ids: set[str] | None = None,
    ) -> dict[str, Any]:
        granted = granted_capabilities or set()
        approved = approved_task_ids or set()
        by_id: dict[str, dict[str, Any]] = {}
        for task in tasks:
            if not isinstance(task, dict):
                raise PluginRegistryError("Each workflow task must be an object")
            task_id = str(task.get("task_id", "")).strip()
            if not task_id or task_id in by_id:
                raise PluginRegistryError(f"Missing or duplicate task_id: {task_id!r}")
            by_id[task_id] = task

        indegree = {task_id: 0 for task_id in by_id}
        dependents: dict[str, list[str]] = defaultdict(list)
        for task_id, task in by_id.items():
            deps = task.get("depends_on", [])
            if not isinstance(deps, list):
                raise PluginRegistryError(f"depends_on must be a list: {task_id}")
            if len(deps) != len(set(deps)):
                raise PluginRegistryError(f"Duplicate dependency in task {task_id}")
            for dep in deps:
                if dep not in by_id:
                    raise PluginRegistryError(f"Unknown dependency {dep!r} for {task_id}")
                indegree[task_id] += 1
                dependents[dep].append(task_id)

        ready = sorted(task_id for task_id, degree in indegree.items() if degree == 0)
        waves: list[list[str]] = []
        ordered: list[str] = []
        while ready:
            wave = ready
            waves.append(wave)
            ordered.extend(wave)
            next_ready: list[str] = []
            for task_id in wave:
                for child in dependents[task_id]:
                    indegree[child] -= 1
                    if indegree[child] == 0:
                        next_ready.append(child)
            ready = sorted(next_ready)
        if len(ordered) != len(by_id):
            raise PluginRegistryError("Workflow dependency graph contains a cycle")

        task_results = []
        for task_id in ordered:
            task = by_id[task_id]
            plugin_id = str(task.get("plugin_id", ""))
            capability = str(task.get("capability", "INSPECT"))
            if capability not in VALID_CAPABILITIES:
                raise PluginRegistryError(f"Unknown capability {capability!r} for task {task_id}")
            plugin = self.plugins.get(plugin_id)
            reasons = []
            if plugin is None:
                reasons.append("plugin_not_registered")
            else:
                if plugin.get("status") != "available":
                    reasons.append(f"plugin_status_{plugin.get('status')}")
                if capability not in plugin.get("capabilities", []):
                    reasons.append("capability_not_declared")
                if capability not in granted:
                    reasons.append("capability_not_granted")
                if capability in {"EDIT", "FLASH", "DEVICE_CONTROL", "PUBLISH"} and task_id not in approved:
                    reasons.append("human_approval_required")
            task_results.append({
                "task_id": task_id,
                "plugin_id": plugin_id,
                "capability": capability,
                "status": "PLANNED" if not reasons else "BLOCKED",
                "block_reasons": reasons,
                "depends_on": list(task.get("depends_on", [])),
            })

        return {
            "execution_enabled": False,
            "mode": "plan_only",
            "waves": waves,
            "task_order": ordered,
            "tasks": task_results,
            "summary": {
                "total": len(task_results),
                "planned": sum(item["status"] == "PLANNED" for item in task_results),
                "blocked": sum(item["status"] == "BLOCKED" for item in task_results),
            },
            "notice": "Planning only: no plugin code or external process was executed.",
        }
