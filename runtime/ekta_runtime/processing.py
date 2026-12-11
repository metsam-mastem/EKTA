"""Validated processing-engine catalog and deterministic pipeline planner.

This module plans work only. It never imports engine implementations, executes
plugins, starts workers, accesses devices, writes canonical records, or grants
permissions.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator, SchemaError, ValidationError


class ProcessingEngineError(ValueError):
    """Raised when an engine catalog or pipeline contract is invalid."""


class ProcessingEngineRegistry:
    """Load a versioned engine catalog as a read-only capability projection."""

    def __init__(self, root: Path):
        self.root = Path(root).resolve()
        self.schema_path = self.root / "schemas" / "processing-engine.schema.json"
        self.catalog_path = self.root / "orchestration" / "processing-engines.yml"
        self._engines = self._load()

    def _load(self) -> dict[str, dict[str, Any]]:
        try:
            schema = json.loads(self.schema_path.read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(schema)
            catalog = yaml.safe_load(self.catalog_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError, yaml.YAMLError, SchemaError) as exc:
            raise ProcessingEngineError("Processing engine schema or catalog is unavailable or invalid") from exc
        if not isinstance(catalog, dict) or catalog.get("catalog_version") != "0.1.0":
            raise ProcessingEngineError("Unsupported processing engine catalog")
        entries = catalog.get("engines")
        if not isinstance(entries, list):
            raise ProcessingEngineError("Processing engine catalog must contain an engines list")
        validator = Draft202012Validator(schema)
        engines: dict[str, dict[str, Any]] = {}
        for entry in entries:
            if not isinstance(entry, dict):
                raise ProcessingEngineError("Each processing engine entry must be an object")
            errors = sorted(validator.iter_errors(entry), key=lambda error: list(error.path))
            if errors:
                raise ProcessingEngineError(f"Invalid engine manifest: {errors[0].message}")
            engine_id = entry["engine_id"]
            if engine_id in engines:
                raise ProcessingEngineError(f"Duplicate processing engine ID: {engine_id}")
            engines[engine_id] = entry
        for engine in engines.values():
            unknown = set(engine.get("dependencies", [])) - engines.keys()
            if unknown:
                raise ProcessingEngineError(f"Unknown engine dependencies for {engine['engine_id']}: {sorted(unknown)}")
        return engines

    def list_engines(self, domain: str | None = None, maturity: str | None = None) -> list[dict[str, Any]]:
        """Return stable, detached engine records with optional exact filters."""
        records = []
        for engine_id in sorted(self._engines):
            item = self._engines[engine_id]
            if domain and domain not in item["domains"]:
                continue
            if maturity and maturity != item["maturity"]:
                continue
            records.append(json.loads(json.dumps(item)))
        return records

    def get_engine(self, engine_id: str) -> dict[str, Any]:
        try:
            return json.loads(json.dumps(self._engines[engine_id]))
        except KeyError:
            raise ProcessingEngineError(f"Unknown processing engine: {engine_id}") from None


def plan_pipeline(workflow: dict[str, Any], registry: ProcessingEngineRegistry | None = None) -> dict[str, Any]:
    """Validate a pipeline DAG and return a deterministic plan; never execute it."""
    if not isinstance(workflow, dict):
        raise ProcessingEngineError("Pipeline definition must be an object")
    pipeline_id = workflow.get("pipeline_id")
    if not isinstance(pipeline_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9._-]{1,95}", pipeline_id):
        raise ProcessingEngineError("Pipeline ID is missing or invalid")
    raw_steps = workflow.get("steps")
    if not isinstance(raw_steps, list) or not raw_steps:
        raise ProcessingEngineError("Pipeline must contain at least one step")

    engine_registry = registry or ProcessingEngineRegistry(Path(__file__).resolve().parents[2])
    steps: dict[str, dict[str, Any]] = {}
    for step in raw_steps:
        if not isinstance(step, dict):
            raise ProcessingEngineError("Each pipeline step must be an object")
        step_id = step.get("step_id")
        engine_id = step.get("engine_id")
        dependencies = step.get("depends_on", [])
        if not isinstance(step_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,63}", step_id):
            raise ProcessingEngineError("Pipeline step ID is missing or invalid")
        if step_id in steps:
            raise ProcessingEngineError(f"Duplicate pipeline step: {step_id}")
        if not isinstance(dependencies, list) or any(not isinstance(value, str) for value in dependencies):
            raise ProcessingEngineError(f"Invalid dependencies for step: {step_id}")
        engine_registry.get_engine(engine_id)
        steps[step_id] = {"step_id": step_id, "engine_id": engine_id, "depends_on": sorted(set(dependencies))}

    for step_id, step in steps.items():
        missing = set(step["depends_on"]) - steps.keys()
        if missing:
            raise ProcessingEngineError(f"Unknown step dependencies for {step_id}: {sorted(missing)}")
        if step_id in step["depends_on"]:
            raise ProcessingEngineError(f"Pipeline step cannot depend on itself: {step_id}")

    indegree = {step_id: len(step["depends_on"]) for step_id, step in steps.items()}
    dependents: dict[str, list[str]] = {step_id: [] for step_id in steps}
    for step_id, step in steps.items():
        for dependency in step["depends_on"]:
            dependents[dependency].append(step_id)
    ready = sorted(step_id for step_id, degree in indegree.items() if degree == 0)
    ordered: list[dict[str, Any]] = []
    while ready:
        current = ready.pop(0)
        ordered.append(steps[current])
        for dependent in sorted(dependents[current]):
            indegree[dependent] -= 1
            if indegree[dependent] == 0:
                ready.append(dependent)
                ready.sort()
    if len(ordered) != len(steps):
        raise ProcessingEngineError("Pipeline dependency graph contains a cycle")

    canonical = {"pipeline_id": pipeline_id, "steps": ordered}
    plan_digest = hashlib.sha256(
        json.dumps(canonical, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    return {
        **canonical,
        "plan_id": f"EKTA-PLAN-{plan_digest[:16].upper()}",
        "plan_digest": plan_digest,
        "execution_mode": "plan_only",
        "execution_authorized": False,
        "side_effects": False,
        "step_count": len(ordered),
    }
