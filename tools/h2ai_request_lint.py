#!/usr/bin/env python3
"""Validate an H2AI request envelope and identify execution authorization blockers.

This tool validates request structure and policy metadata only. It does not
authorize actions, call tools, execute workflows, or prove artifact correctness.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

CLASSES = {
    "QUESTION", "EXPLORATION", "IDEATION", "RESEARCH", "DECISION", "DESIGN",
    "BUILD", "INTEGRATION", "OPERATIONS", "AUDIT", "CREATIVE", "COMMERCIAL", "LEARNING"
}
DESTINATIONS = {"D0", "D1", "D2", "D3", "D4", "D5", "D6"}
AUTHORITY = {"A0", "A1", "A2", "A3", "A4", "A5", "A6"}
HIGH_IMPACT = {
    "MERGE", "PUBLISH", "DEPLOY", "PAYMENT", "DELETE", "DEVICE_CONTROL",
    "FLASH", "ACCOUNT_CHANGE", "EXTERNAL_SEND", "SECRET_ACCESS"
}
BUILD_CLASSES = {"DESIGN", "BUILD", "INTEGRATION", "OPERATIONS", "AUDIT", "COMMERCIAL"}


def _is_text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def lint_request(data: Any) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    blockers: list[str] = []

    if not isinstance(data, dict):
        return {
            "lint_status": "FAIL",
            "ready_for_planning": False,
            "ready_for_execution": False,
            "errors": ["request must be a JSON object"],
            "warnings": [],
            "blockers": [],
        }

    if data.get("schema_version") != "0.1.0":
        errors.append("schema_version must equal 0.1.0")

    request_id = data.get("request_id")
    if not isinstance(request_id, str) or not re.fullmatch(r"h2ai_[A-Za-z0-9_-]{8,64}", request_id):
        errors.append("request_id must match h2ai_ followed by 8-64 letters, digits, underscores or hyphens")

    if not _is_text(data.get("objective")) or len(data.get("objective", "")) < 3:
        errors.append("objective must contain at least 3 non-whitespace characters")

    origin = data.get("origin")
    if not isinstance(origin, dict) or origin.get("kind") not in {
        "natural_language", "conversation", "repository", "file", "url",
        "connected_app", "device", "multimodal"
    }:
        errors.append("origin.kind is missing or unsupported")

    intent = data.get("intent")
    primary_class = intent.get("primary_class") if isinstance(intent, dict) else None
    if primary_class not in CLASSES:
        errors.append("intent.primary_class is missing or unsupported")

    destination = data.get("destination")
    destination_level = destination.get("level") if isinstance(destination, dict) else None
    deliverables = destination.get("deliverables") if isinstance(destination, dict) else None
    if destination_level not in DESTINATIONS:
        errors.append("destination.level is missing or unsupported")
    if not isinstance(deliverables, list) or not deliverables or not all(_is_text(x) for x in deliverables):
        errors.append("destination.deliverables must be a non-empty array of non-empty strings")

    scope = data.get("scope")
    if not isinstance(scope, dict):
        errors.append("scope must be an object")
        scope = {}
    if not isinstance(scope.get("must"), list):
        errors.append("scope.must must be an array")
    elif not scope["must"]:
        warnings.append("scope.must is empty; verify that the destination does not require bounded work")
    if not isinstance(scope.get("out_of_scope"), list):
        errors.append("scope.out_of_scope must be an array")

    criteria = data.get("acceptance_criteria", [])
    if not isinstance(criteria, list) or not all(_is_text(x) for x in criteria):
        errors.append("acceptance_criteria must be an array of non-empty strings")
    elif destination_level in {"D2", "D3", "D4", "D5", "D6"} and not criteria:
        errors.append("acceptance_criteria is required for destinations D2-D6")

    authority = data.get("authority")
    if not isinstance(authority, dict):
        errors.append("authority must be an object")
        authority = {}
    if authority.get("max_level") not in AUTHORITY:
        errors.append("authority.max_level is missing or unsupported")

    requested = authority.get("requested_actions", [])
    approvals = authority.get("approvals", [])
    if not isinstance(requested, list) or not all(_is_text(x) for x in requested):
        errors.append("authority.requested_actions must be an array of non-empty strings")
        requested = []
    if not isinstance(approvals, list) or not all(isinstance(x, dict) for x in approvals):
        errors.append("authority.approvals must be an array of approval objects")
        approvals = []

    target = ""
    if isinstance(destination, dict):
        target = destination.get("target_reference") or destination.get("target_system") or ""

    for action in requested:
        normalized = action.upper()
        if normalized in HIGH_IMPACT:
            matching = any(
                item.get("action", "").upper() == normalized
                and item.get("target") == target
                and item.get("status") == "approved"
                and _is_text(item.get("reference"))
                for item in approvals
            )
            if not matching:
                blockers.append(
                    f"{normalized} requires a matching target-bound approval reference for target '{target or 'UNSPECIFIED'}'"
                )
            else:
                blockers.append(
                    f"{normalized} approval reference is recorded but external policy verification is not integrated; execution remains blocked"
                )

    if destination_level in {"D4", "D5", "D6"} and isinstance(destination, dict) and not _is_text(destination.get("target_system", "")):
        warnings.append("destination.target_system is not specified; the delivery target may need resolution")

    objective = data.get("objective", "")
    scope_text = " ".join(
        [objective] + (scope.get("must", []) if isinstance(scope.get("must"), list) else [])
    ).lower()
    broad_terms = ("universal", "everything", "all domains", "entire ecosystem", "تمام", "همه")
    if any(term in scope_text for term in broad_terms) and not _is_text(scope.get("phase_boundary", "")):
        warnings.append("broad scope detected without phase_boundary; define a first vertical slice")

    if primary_class in BUILD_CLASSES and destination_level in {"D2", "D3", "D4", "D5", "D6"} and not criteria:
        if "acceptance_criteria is required for destinations D2-D6" not in errors:
            errors.append("build-oriented work requires explicit acceptance criteria")

    ready_for_planning = not errors
    ready_for_execution = ready_for_planning and not blockers
    lint_status = "FAIL" if errors else ("BLOCKED" if blockers else "PASS")

    return {
        "lint_status": lint_status,
        "ready_for_planning": ready_for_planning,
        "ready_for_execution": ready_for_execution,
        "errors": errors,
        "warnings": warnings,
        "blockers": blockers,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", nargs="?", help="Path to a JSON request envelope; defaults to stdin")
    parser.add_argument("--strict-warnings", action="store_true", help="Return non-zero when warnings exist")
    args = parser.parse_args()

    try:
        raw = Path(args.request).read_text(encoding="utf-8") if args.request else sys.stdin.read()
        result = lint_request(json.loads(raw))
    except (OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"lint_status": "FAIL", "error": str(exc)}, ensure_ascii=False, indent=2))
        return 2

    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result["lint_status"] == "FAIL":
        return 1
    if result["lint_status"] == "BLOCKED":
        return 3
    if args.strict_warnings and result["warnings"]:
        return 4
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
