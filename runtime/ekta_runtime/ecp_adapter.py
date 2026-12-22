"""Fail-closed projection from ECP intake envelopes to canonical Agent Tasks.

This adapter creates a typed task envelope only. It does not authorize or execute
capabilities, validate approvals, call tools, or mutate repository state.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker


class ECPProjectionError(ValueError):
    """Raised when an ECP request cannot be safely projected to an Agent Task."""


STATUS_TO_AGENT_TASK = {
    "PLANNED": "PLANNED",
    "AWAITING_APPROVAL": "PROPOSED",
    "RUNNING": "RUNNING",
    "PASS": "PASS",
    "FAIL": "FAIL",
    "NOT RUN": "NOT_RUN",
    "BLOCKED": "BLOCKED",
}


def _load_schema(path: Path) -> dict[str, Any]:
    try:
        schema = json.loads(path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        return schema
    except Exception as exc:
        raise ECPProjectionError(f"Unable to load valid schema at {path}: {exc}") from exc


def _validation_errors(instance: Any, schema: dict[str, Any]) -> list[str]:
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return [
        f"{'/'.join(str(part) for part in error.absolute_path) or '$'}: {error.message}"
        for error in sorted(validator.iter_errors(instance), key=lambda item: "/".join(str(part) for part in item.absolute_path))
    ]


def project_request(
    request: dict[str, Any],
    *,
    ecp_reference: str,
    capability_map: dict[str, str],
    root: Path | None = None,
) -> dict[str, Any]:
    """Project a validated ECP request into the existing Agent Task contract.

    Every allowed action requires an explicit reviewed mapping to a canonical
    Agent Task capability. The full ECP request is retained as a linked input so
    risk, denied actions, scope and commercial metadata are not silently lost.
    """
    repository_root = Path(root) if root is not None else Path(__file__).resolve().parents[2]
    ecp_schema_path = (
        repository_root / "docs" / "HUMAN_AI_COLLABORATION" / "ECP_2.0" / "REQUEST_CONTRACT.schema.json"
    )
    agent_schema_path = repository_root / "schemas" / "agent-task.schema.json"
    ecp_schema = _load_schema(ecp_schema_path)
    agent_schema = _load_schema(agent_schema_path)

    request_errors = _validation_errors(request, ecp_schema)
    if request_errors:
        raise ECPProjectionError("Invalid ECP request: " + "; ".join(request_errors))

    if not isinstance(ecp_reference, str) or not ecp_reference.strip():
        raise ECPProjectionError("A durable, non-empty ECP request reference is required")
    if not isinstance(capability_map, dict):
        raise ECPProjectionError("capability_map must be an explicit mapping")

    allowed_actions = request.get("allowed_actions", [])
    unmapped = sorted(set(allowed_actions) - set(capability_map))
    if unmapped:
        raise ECPProjectionError(
            "Fail-closed capability mapping; unmapped ECP actions: " + ", ".join(unmapped)
        )

    requested_capabilities: list[str] = []
    for action in allowed_actions:
        capability = capability_map[action]
        if not isinstance(capability, str) or not capability:
            raise ECPProjectionError(f"Invalid capability mapping for action: {action}")
        if capability not in agent_schema.get("properties", {}).get("requested_capabilities", {}).get("items", {}).get("enum", []):
            raise ECPProjectionError(f"Mapping for {action} targets an unsupported Agent Task capability: {capability}")
        if capability not in requested_capabilities:
            requested_capabilities.append(capability)

    approval_refs = request.get("approval_refs", [])
    if len(approval_refs) > 1:
        raise ECPProjectionError(
            "Canonical Agent Task supports one approval_id; multiple ECP approval_refs cannot be collapsed"
        )

    status = request.get("status", "AWAITING_APPROVAL")
    try:
        projected_status = STATUS_TO_AGENT_TASK[status]
    except KeyError as exc:
        raise ECPProjectionError(f"Unsupported ECP status: {status}") from exc

    inputs: list[dict[str, str]] = [
        {"kind": "ecp_request", "reference": ecp_reference.strip()}
    ]
    for reference in request.get("context_refs", []):
        inputs.append({"kind": "context_ref", "reference": reference})

    repository = request.get("repository")
    if isinstance(repository, dict) and repository.get("full_name"):
        revision_ref = repository["full_name"]
        if repository.get("branch"):
            revision_ref += "@" + repository["branch"]
        if repository.get("base_sha"):
            revision_ref += "#" + repository["base_sha"]
        inputs.append({"kind": "repository_revision", "reference": revision_ref})

    evidence = [
        {
            "kind": "linked_reference",
            "status": "NOT_RUN",
            "reference": reference,
            "details": "Evidence reference carried from ECP; independent verification has not been performed by this projection.",
        }
        for reference in request.get("evidence_refs", [])
    ]

    task: dict[str, Any] = {
        "task_id": request.get("task_id") or request["request_id"],
        "objective": request["objective"],
        "status": projected_status,
        "requested_capabilities": requested_capabilities,
        "inputs": inputs,
        "acceptance_criteria": request["acceptance_criteria"],
        "evidence": evidence,
    }
    if request.get("dependencies"):
        task["depends_on"] = request["dependencies"]
    if approval_refs:
        task["approval_id"] = approval_refs[0]

    task_errors = _validation_errors(task, agent_schema)
    if task_errors:
        raise ECPProjectionError("Projected Agent Task is invalid: " + "; ".join(task_errors))

    return task
