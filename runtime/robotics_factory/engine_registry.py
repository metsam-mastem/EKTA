"""Read-only registry and plan-only coordinator for RIMF processing engines.

This module does not load model weights, call model APIs, execute adapters,
operate machinery, or modify canonical engineering records.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml
from jsonschema import ValidationError, validate


class RoboticsEngineError(ValueError):
    """Raised when an engine registry or processing plan is invalid."""


VALID_CAPABILITIES = {"INSPECT", "PLAN", "ANALYZE", "TEST", "SEARCH"}
SENSITIVE_CAPABILITIES = {"MACHINE_OPERATION", "ROBOT_MOTION", "DEVICE_FLASH", "PRODUCTION_CHANGE", "PUBLISH"}


class RoboticsEngineRegistry:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.registry_path = self.root / "orchestration" / "robotics_engines.yml"
        self.schema_path = self.root / "schemas" / "robotics-engine-manifest.schema.json"

    def load(self) -> dict[str, dict[str, Any]]:
        try:
            raw = yaml.safe_load(self.registry_path.read_text(encoding="utf-8")) or {}
            schema = json.loads(self.schema_path.read_text(encoding="utf-8"))
        except (OSError, yaml.YAMLError, ValueError) as exc:
            raise RoboticsEngineError("Engine registry or schema is missing/invalid") from exc
        if raw.get("registry_version") != "0.1.0" or not isinstance(raw.get("engines"), list):
            raise RoboticsEngineError("Unsupported registry version or missing engines list")
        engines: dict[str, dict[str, Any]] = {}
        for item in raw["engines"]:
            if not isinstance(item, dict):
                raise RoboticsEngineError("Each engine manifest must be an object")
            try:
                validate(instance=item, schema=schema)
            except ValidationError as exc:
                raise RoboticsEngineError(f"Invalid engine manifest: {exc.message}") from exc
            engine_id = item["engine_id"]
            if engine_id in engines:
                raise RoboticsEngineError(f"Duplicate engine_id: {engine_id}")
            if item["status"] in {"proposed", "research_only", "blocked", "deprecated"} and item["capabilities"]:
                # Declared capabilities describe intended scope, not executable grants.
                pass
            engines[engine_id] = item
        return engines


class RoboticsEnginePlanner:
    """Creates deterministic, non-executing plans with deny-by-default gates."""

    def __init__(self, engines: dict[str, dict[str, Any]]):
        self.engines = engines

    def plan(
        self,
        requests: list[dict[str, Any]],
        granted_capabilities: set[str] | None = None,
        approved_request_ids: set[str] | None = None,
    ) -> dict[str, Any]:
        granted = granted_capabilities or set()
        approved = approved_request_ids or set()
        seen: set[str] = set()
        planned = []
        for request in requests:
            if not isinstance(request, dict):
                raise RoboticsEngineError("Each request must be an object")
            request_id = str(request.get("request_id", "")).strip()
            engine_id = str(request.get("engine_id", "")).strip()
            capability = str(request.get("capability", "INSPECT")).strip()
            if not request_id or request_id in seen:
                raise RoboticsEngineError(f"Missing or duplicate request_id: {request_id!r}")
            seen.add(request_id)
            if capability not in VALID_CAPABILITIES | SENSITIVE_CAPABILITIES:
                raise RoboticsEngineError(f"Unknown capability: {capability}")
            engine = self.engines.get(engine_id)
            reasons = []
            if engine is None:
                reasons.append("engine_not_registered")
            else:
                if engine["status"] not in {"available", "reuse_existing"}:
                    reasons.append(f"engine_status_{engine['status']}")
                if capability not in engine["capabilities"]:
                    reasons.append("capability_not_declared")
                if capability not in granted:
                    reasons.append("capability_not_granted")
            if capability in SENSITIVE_CAPABILITIES and request_id not in approved:
                reasons.append("human_approval_required")
            planned.append({
                "request_id": request_id,
                "engine_id": engine_id,
                "capability": capability,
                "status": "PLANNED" if not reasons else "BLOCKED",
                "block_reasons": reasons,
                "outputs": list(engine["outputs"]) if engine else [],
            })
        return {
            "execution_enabled": False,
            "mode": "plan_only",
            "requests": planned,
            "summary": {
                "total": len(planned),
                "planned": sum(item["status"] == "PLANNED" for item in planned),
                "blocked": sum(item["status"] == "BLOCKED" for item in planned),
            },
            "notice": "No model, adapter, external process or physical device was executed.",
        }
