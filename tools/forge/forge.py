#!/usr/bin/env python3
"""EKTA Forge v1: deterministic, read-only workstream planner.

This module never executes task commands or mutates the source registry.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

DEFAULT_REGISTRY = Path("config/project_control/forge-workstreams.json")
TASK_ID = re.compile(r"^[A-Z0-9][A-Z0-9._-]{2,63}$")
STATUSES = {"BACKLOG", "READY", "IN_PROGRESS", "BLOCKED", "DONE", "NOT_RUN"}
RISKS = {"LOW", "MEDIUM", "HIGH", "CRITICAL"}
EVIDENCE_STATUSES = {"PASS", "FAIL", "NOT_RUN", "BLOCKED"}
RISK_WEIGHT = {"LOW": 1.0, "MEDIUM": 0.95, "HIGH": 0.85, "CRITICAL": 0.70}
TOP_LEVEL_KEYS = {"schema_version", "project", "tasks"}
TASK_KEYS = {
    "task_id", "title", "objective", "workstream", "priority", "impact", "effort",
    "risk", "status", "depends_on", "acceptance_criteria", "owner_role",
    "safe_to_automate", "requires_human_approval", "next_action", "evidence",
}


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def validate_registry(data: Any) -> dict[str, dict[str, Any]]:
    _require(isinstance(data, dict), "registry root must be a JSON object")
    _require(set(data) == TOP_LEVEL_KEYS, "registry must contain exactly schema_version, project and tasks")
    _require(data.get("schema_version") == "1.0.0", "schema_version must be 1.0.0")
    _require(isinstance(data.get("project"), str) and data["project"].strip(), "project must be a non-empty string")
    tasks = data.get("tasks")
    _require(isinstance(tasks, list), "tasks must be an array")

    by_id: dict[str, dict[str, Any]] = {}
    for index, task in enumerate(tasks):
        prefix = f"tasks[{index}]"
        _require(isinstance(task, dict), f"{prefix} must be an object")
        _require(set(task) == TASK_KEYS, f"{prefix} has missing or unknown fields")
        task_id = task.get("task_id")
        _require(isinstance(task_id, str) and TASK_ID.fullmatch(task_id) is not None, f"{prefix}.task_id is invalid")
        _require(task_id not in by_id, f"duplicate task_id: {task_id}")
        for field in ("title", "objective", "workstream", "owner_role", "next_action"):
            _require(isinstance(task.get(field), str) and task[field].strip(), f"{task_id}.{field} must be non-empty")
        for field in ("priority", "impact"):
            value = task.get(field)
            _require(type(value) is int and 1 <= value <= 5, f"{task_id}.{field} must be an integer from 1 to 5")
        effort = task.get("effort")
        _require(type(effort) is int and 1 <= effort <= 8, f"{task_id}.effort must be an integer from 1 to 8")
        _require(isinstance(task.get("risk"), str) and task["risk"] in RISKS, f"{task_id}.risk is invalid")
        _require(isinstance(task.get("status"), str) and task["status"] in STATUSES, f"{task_id}.status is invalid")
        _require(type(task.get("safe_to_automate")) is bool, f"{task_id}.safe_to_automate must be boolean")
        _require(type(task.get("requires_human_approval")) is bool, f"{task_id}.requires_human_approval must be boolean")
        deps = task.get("depends_on")
        _require(isinstance(deps, list) and all(isinstance(x, str) for x in deps), f"{task_id}.depends_on must be a string array")
        _require(len(deps) == len(set(deps)), f"{task_id}.depends_on contains duplicates")
        _require(task_id not in deps, f"{task_id} cannot depend on itself")
        criteria = task.get("acceptance_criteria")
        _require(isinstance(criteria, list) and criteria and all(isinstance(x, str) and x.strip() for x in criteria),
                 f"{task_id}.acceptance_criteria must be a non-empty string array")
        evidence = task.get("evidence")
        _require(isinstance(evidence, list), f"{task_id}.evidence must be an array")
        for item in evidence:
            _require(isinstance(item, dict) and set(item) == {"kind", "status", "reference", "notes"},
                     f"{task_id}.evidence entries must contain kind, status, reference and notes")
            _require(isinstance(item["kind"], str) and item["kind"].strip(), f"{task_id}.evidence.kind is required")
            _require(isinstance(item["status"], str) and item["status"] in EVIDENCE_STATUSES, f"{task_id}.evidence.status is invalid")
            _require(isinstance(item["reference"], str) and isinstance(item["notes"], str),
                     f"{task_id}.evidence reference and notes must be strings")
        if task["status"] == "DONE":
            _require(bool(evidence) and all(e["status"] == "PASS" and e["reference"].strip() for e in evidence),
                     f"{task_id} cannot be DONE without referenced PASS evidence")
        by_id[task_id] = task

    for task_id, task in by_id.items():
        for dep in task["depends_on"]:
            _require(dep in by_id, f"{task_id} references unknown dependency {dep}")

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(task_id: str) -> None:
        if task_id in visiting:
            raise ValueError(f"dependency cycle detected at {task_id}")
        if task_id in visited:
            return
        visiting.add(task_id)
        for dep in sorted(by_id[task_id]["depends_on"]):
            visit(dep)
        visiting.remove(task_id)
        visited.add(task_id)

    for task_id in sorted(by_id):
        visit(task_id)
    return by_id


def load_registry(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in {path}: {exc}") from exc
    validate_registry(data)
    return data


def build_plan(data: dict[str, Any], limit: int = 5) -> dict[str, Any]:
    _require(type(limit) is int and 1 <= limit <= 100, "limit must be from 1 to 100")
    by_id = validate_registry(data)
    ready: list[dict[str, Any]] = []
    blocked: list[dict[str, Any]] = []
    active: list[dict[str, Any]] = []
    completed: list[dict[str, Any]] = []
    not_run: list[dict[str, Any]] = []

    for task_id in sorted(by_id):
        task = by_id[task_id]
        status = task["status"]
        pending_deps = sorted(dep for dep in task["depends_on"] if by_id[dep]["status"] != "DONE")
        if status == "DONE":
            completed.append({"task_id": task_id, "title": task["title"]})
        elif status == "IN_PROGRESS":
            active.append({"task_id": task_id, "title": task["title"], "pending_dependencies": pending_deps})
        elif status == "NOT_RUN":
            not_run.append({"task_id": task_id, "title": task["title"]})
        elif status == "BLOCKED" or pending_deps:
            reasons = []
            if status == "BLOCKED":
                reasons.append("task status is BLOCKED")
            if pending_deps:
                reasons.append("dependencies not DONE: " + ", ".join(pending_deps))
            blocked.append({"task_id": task_id, "title": task["title"], "reasons": reasons})
        elif status in {"BACKLOG", "READY"}:
            score = (task["priority"] * task["impact"] / task["effort"]) * RISK_WEIGHT[task["risk"]]
            ready.append({
                "task_id": task_id, "title": task["title"], "workstream": task["workstream"],
                "score": round(score, 3), "priority": task["priority"], "impact": task["impact"],
                "effort": task["effort"], "risk": task["risk"], "owner_role": task["owner_role"],
                "safe_to_automate": task["safe_to_automate"],
                "requires_human_approval": task["requires_human_approval"],
                "next_action": task["next_action"],
            })

    ready.sort(key=lambda x: (-x["score"], -x["priority"], -x["impact"], x["effort"], x["task_id"]))
    return {
        "planner": "EKTA Forge", "planner_version": "1.0.0", "project": data["project"],
        "summary": {
            "total": len(by_id), "ready": len(ready), "blocked": len(blocked),
            "in_progress": len(active), "done": len(completed), "not_run": len(not_run),
            "backlog_or_ready": len(ready),
        },
        "ready_queue": ready, "recommended_batch": ready[:limit],
        "blocked_tasks": blocked, "active_tasks": active,
        "completed_tasks": completed, "not_run_tasks": not_run,
        "execution_boundary": "PLAN_ONLY_NO_COMMANDS_OR_EXTERNAL_ACTIONS",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="EKTA Forge deterministic task planner")
    parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate", help="validate registry and dependency graph")
    plan = sub.add_parser("plan", help="build a prioritized execution plan")
    plan.add_argument("--limit", type=int, default=5)
    plan.add_argument("--output", type=Path, help="write derived plan JSON; never modifies registry")
    sub.add_parser("status", help="show task counts by state")
    args = parser.parse_args(argv)
    try:
        data = load_registry(args.registry)
        if args.command == "validate":
            result = {"valid": True, "project": data["project"], "task_count": len(data["tasks"])}
        else:
            result = build_plan(data, args.limit if args.command == "plan" else 100)
            if args.command == "status":
                result = {"project": result["project"], **result["summary"]}
        rendered = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        if args.command == "plan" and args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered, encoding="utf-8")
            print(json.dumps({"written": str(args.output), "ready": result["summary"]["ready"]}, ensure_ascii=False))
        else:
            sys.stdout.write(rendered)
        return 0
    except (OSError, ValueError) as exc:
        print(f"forge: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
