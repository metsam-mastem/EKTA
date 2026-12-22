"""Governed agent/artifact factory and plan-only agent runtime for EKTA.

This module generates validated descriptors and plans agent work. It does not
load model providers, execute generated code, invoke tools, or grant permissions.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import yaml
from jsonschema import ValidationError, validate

from .plugin_orchestrator import PluginRegistryError, WorkflowPlanner


class AgentFactoryError(ValueError):
    """Raised when an agent registry, profile, or generated artifact is invalid."""


ARTIFACT_KINDS = {"agent", "bot", "script", "workflow"}
SLUG_RE = re.compile(r"^[a-z][a-z0-9-]{1,48}$")
CAPABILITIES = {
    "DISCOVER", "INSPECT", "VIEW", "IMPORT", "EXPORT", "EDIT", "BUILD",
    "SIMULATE", "TEST", "FLASH", "DEVICE_CONTROL", "MEASURE", "PUBLISH",
}


class AgentRegistry:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.registry_path = self.root / "orchestration" / "agents.yml"
        self.schema_path = self.root / "schemas" / "agent-profile.schema.json"

    def load(self) -> dict[str, dict[str, Any]]:
        try:
            raw = yaml.safe_load(self.registry_path.read_text(encoding="utf-8")) or {}
            schema = json.loads(self.schema_path.read_text(encoding="utf-8"))
        except (OSError, ValueError, yaml.YAMLError) as exc:
            raise AgentFactoryError("Agent registry or profile schema is missing/invalid") from exc
        entries = raw.get("agents")
        if not isinstance(entries, list):
            raise AgentFactoryError("Registry 'agents' must be a list")
        profiles: dict[str, dict[str, Any]] = {}
        for profile in entries:
            if not isinstance(profile, dict):
                raise AgentFactoryError("Every agent profile must be an object")
            try:
                validate(instance=profile, schema=schema)
            except ValidationError as exc:
                raise AgentFactoryError(f"Invalid agent profile: {exc.message}") from exc
            agent_id = profile["agent_id"]
            if agent_id in profiles:
                raise AgentFactoryError(f"Duplicate agent_id: {agent_id}")
            profiles[agent_id] = profile
        return profiles


class AgentFactory:
    """Create validated, non-executable descriptors for supported artifact types."""

    def __init__(self, root: Path):
        self.root = Path(root)
        self.registry = AgentRegistry(self.root)

    def generate(self, kind: str, name: str, purpose: str) -> dict[str, Any]:
        if kind not in ARTIFACT_KINDS:
            raise AgentFactoryError(f"Unsupported artifact kind: {kind}")
        slug = name.strip().lower().replace("_", "-").replace(" ", "-")
        if not SLUG_RE.fullmatch(slug):
            raise AgentFactoryError("Name must normalize to a 2-49 character lowercase slug")
        if not purpose.strip() or len(purpose.strip()) > 1000:
            raise AgentFactoryError("Purpose must contain 1-1000 characters")
        base = {
            "artifact_kind": kind,
            "artifact_id": f"ekta.{kind}.{slug}",
            "version": "0.1.0",
            "name": name.strip(),
            "purpose": purpose.strip(),
            "status": "proposed",
            "execution_enabled": False,
        }
        if kind == "agent":
            profile = {
                "agent_id": f"ekta.{slug}", "version": "0.1.0",
                "name": name.strip(), "role": slug.replace("-", "_"),
                "status": "proposed", "purpose": purpose.strip(),
                "autonomy_mode": "plan_only", "capabilities": ["DISCOVER", "INSPECT", "VIEW"],
                "plugin_dependencies": [], "input_contract": "schemas/agent-task.schema.json",
                "output_contract": "schemas/agent-task.schema.json",
                "approval_gates": ["external_side_effect", "canonical_write"],
                "max_steps": 10, "timeout_seconds": 120,
            }
            try:
                schema = json.loads((self.root / "schemas/agent-profile.schema.json").read_text(encoding="utf-8"))
                validate(instance=profile, schema=schema)
            except (OSError, ValueError, ValidationError) as exc:
                raise AgentFactoryError(f"Generated agent profile is invalid: {exc}") from exc
            base["profile"] = profile
        elif kind == "bot":
            base.update({"interface": "adapter_required", "message_contract": "schemas/agent-task.schema.json",
                         "identity_source": "external_adapter", "secret_storage": "external_secret_broker"})
        elif kind == "script":
            base.update({"language": "python", "entrypoint": "main", "execution_policy": "manual_review_required",
                         "source": 'def main(context):\n    """Implement a bounded operation after review."""\n    raise NotImplementedError\n'})
        else:
            base.update({"tasks": [], "planner": "ekta.plugin_orchestrator.WorkflowPlanner",
                         "authorization": "external_approval_required"})
        return base


class AgentRuntime:
    """Deterministic routing and planning only; never invokes agents or tools."""

    def __init__(self, root: Path):
        self.root = Path(root)
        self.registry = AgentRegistry(root)

    def plan(self, objective: str, requested_capabilities: list[str] | None = None,
             preferred_agent_id: str | None = None) -> dict[str, Any]:
        objective = objective.strip()
        requested = sorted(set(requested_capabilities or ["INSPECT"]))
        if not objective:
            raise AgentFactoryError("Task objective is required")
        unknown = set(requested) - CAPABILITIES
        if unknown:
            raise AgentFactoryError(f"Unknown capabilities: {sorted(unknown)}")
        profiles = self.registry.load()
        candidates = [
            p for p in profiles.values()
            if p["status"] in {"registered", "available"}
            and set(requested).issubset(set(p["capabilities"]))
        ]
        if preferred_agent_id:
            candidates = [p for p in candidates if p["agent_id"] == preferred_agent_id]
        candidates.sort(key=lambda p: p["agent_id"])
        if not candidates:
            return {"status": "BLOCKED", "execution_enabled": False, "agent_id": None,
                    "objective": objective, "requested_capabilities": requested,
                    "reason": "no_registered_agent_matches_requested_capabilities"}
        selected = candidates[0]
        return {
            "status": "PLANNED", "execution_enabled": False,
            "agent_id": selected["agent_id"], "agent_version": selected["version"],
            "objective": objective, "requested_capabilities": requested,
            "autonomy_mode": selected["autonomy_mode"],
            "approval_gates": list(selected["approval_gates"]),
            "notice": "Plan only. No model, tool, process, network or filesystem action was executed.",
        }
