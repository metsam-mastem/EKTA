"""Deterministic, read-only validation and gate evaluation for EKTA PMCS."""
from __future__ import annotations

from collections import Counter
from typing import Any, Iterable

import jsonschema

ALLOWED_EVIDENCE = {"PASS", "FAIL", "NOT RUN", "BLOCKED"}


def validate_projects(records: Iterable[dict[str, Any]], schema: dict[str, Any]) -> list[str]:
    """Validate PMCS project records and cross-record identity/dependency integrity."""
    materialized = list(records)
    errors: list[str] = []
    validator = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
    identifiers: list[str] = []
    by_id: dict[str, dict[str, Any]] = {}

    for index, record in enumerate(materialized):
        if not isinstance(record, dict):
            errors.append(f"project[{index}]: expected an object")
            continue
        for issue in sorted(validator.iter_errors(record), key=lambda err: list(err.path)):
            location = ".".join(str(part) for part in issue.path) or "project"
            errors.append(f"project[{index}] {location}: {issue.message}")
        project_id = record.get("project_id")
        if isinstance(project_id, str):
            identifiers.append(project_id)
            by_id[project_id] = record

    for project_id, count in Counter(identifiers).items():
        if count > 1:
            errors.append(f"duplicate project ID: {project_id} ({count} records)")

    for project_id, record in by_id.items():
        packages = record.get("work_packages", [])
        if not isinstance(packages, list):
            continue
        package_ids = [p.get("id") for p in packages if isinstance(p, dict) and isinstance(p.get("id"), str)]
        package_id_set = set(package_ids)
        for package_id, count in Counter(package_ids).items():
            if count > 1:
                errors.append(f"{project_id}: duplicate work package ID: {package_id} ({count} records)")
        for package in packages:
            if not isinstance(package, dict):
                continue
            dependencies = package.get("dependencies", [])
            if not isinstance(dependencies, list):
                continue
            for dependency in dependencies:
                if isinstance(dependency, str) and dependency not in package_id_set:
                    errors.append(f"{project_id}: work package {package.get('id')} references unknown dependency {dependency}")
        errors.extend(_dependency_cycle_errors(project_id, packages))
        for collection_name, id_label in (("milestones", "milestone"), ("acceptance_gates", "acceptance gate")):
            collection = record.get(collection_name, [])
            if not isinstance(collection, list):
                continue
            item_ids = [item.get("id") for item in collection if isinstance(item, dict) and isinstance(item.get("id"), str)]
            for item_id, count in Counter(item_ids).items():
                if count > 1:
                    errors.append(f"{project_id}: duplicate {id_label} ID: {item_id} ({count} records)")
    return errors


def _dependency_cycle_errors(project_id: str, packages: list[dict[str, Any]]) -> list[str]:
    graph = {
        p["id"]: p.get("dependencies", [])
        for p in packages
        if isinstance(p, dict)
        and isinstance(p.get("id"), str)
        and isinstance(p.get("dependencies", []), list)
    }
    visiting: set[str] = set()
    visited: set[str] = set()
    cycles: set[tuple[str, ...]] = set()

    def visit(node: str, trail: list[str]) -> None:
        if node in visiting:
            start = trail.index(node)
            cycles.add(tuple(trail[start:] + [node]))
            return
        if node in visited:
            return
        visiting.add(node)
        for dependency in graph.get(node, []):
            if dependency in graph:
                visit(dependency, trail + [dependency])
        visiting.remove(node)
        visited.add(node)

    for node in sorted(graph):
        visit(node, [node])
    return [f"{project_id}: dependency cycle detected: {' -> '.join(cycle)}" for cycle in sorted(cycles)]


def evaluate_gates(record: dict[str, Any]) -> dict[str, Any]:
    """Return non-compensatory gate outcomes; no aggregate score or implicit promotion."""
    results = []
    for gate in record.get("acceptance_gates", []):
        if not isinstance(gate, dict):
            continue
        status = gate.get("status", "NOT RUN")
        evidence = gate.get("evidence", [])
        if status == "PASS" and not evidence:
            status = "NOT RUN"
        if status == "PASS" and not any(item.get("status") == "PASS" for item in evidence if isinstance(item, dict)):
            status = "NOT RUN"
        results.append({"gate_id": gate.get("id"), "dimension": gate.get("dimension"), "required": gate.get("required", True), "status": status})
    required = [item for item in results if item["required"]]
    if any(item["status"] == "FAIL" for item in required):
        overall = "FAIL"
    elif any(item["status"] == "BLOCKED" for item in required):
        overall = "BLOCKED"
    elif any(item["status"] == "NOT RUN" for item in required):
        overall = "NOT RUN"
    else:
        overall = "PASS"
    return {"project_id": record.get("project_id"), "overall": overall, "gates": results}
