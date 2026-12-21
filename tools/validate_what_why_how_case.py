"""Validate an EKTA What-Why-How working-case JSON file using stdlib only."""
from __future__ import annotations

import json
import sys
from pathlib import Path

SECTIONS = {
    "what": ("definition", "problem", "not_definition", "users", "inputs_outputs"),
    "why": ("need", "value", "alternatives", "costs", "assumptions"),
    "how": ("architecture", "components", "flow", "dependencies", "failure_modes"),
    "proof": ("claims", "acceptance_criteria", "tests", "evidence", "limitations"),
    "delivery": ("artifacts", "owner", "milestone", "handover", "maintenance"),
}
STATUSES = {"DRAFT", "IN_REVIEW", "ACCEPTED", "REJECTED", "ARCHIVED"}


def validate_case(value: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(value, dict):
        return ["root must be a JSON object"]
    for key in ("case_id", "title", "version", "created_at", "updated_at"):
        if not isinstance(value.get(key), str) or not value[key].strip():
            errors.append(f"{key} must be a non-empty string")
    if value.get("status") not in STATUSES:
        errors.append("status must be one of " + ", ".join(sorted(STATUSES)))
    version = value.get("version")
    if isinstance(version, str):
        parts = version.split(".")
        if len(parts) != 3 or any(not part.isdigit() for part in parts):
            errors.append("version must use MAJOR.MINOR.PATCH")
    for section, fields in SECTIONS.items():
        record = value.get(section)
        if not isinstance(record, dict):
            errors.append(f"{section} must be an object")
            continue
        for field in fields:
            if not isinstance(record.get(field), str):
                errors.append(f"{section}.{field} must be a string")
    unknown = set(value) - {
        "case_id", "title", "version", "status", "created_at", "updated_at", *SECTIONS
    }
    if unknown:
        errors.append("unknown root fields: " + ", ".join(sorted(unknown)))
    return errors


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 1:
        print("Usage: python tools/validate_what_why_how_case.py <case.json>")
        return 2
    path = Path(args[0])
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}")
        return 1
    errors = validate_case(value)
    if errors:
        print("FAIL:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"OK: working case {value['case_id']} ({value['version']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
