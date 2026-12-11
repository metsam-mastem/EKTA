#!/usr/bin/env python3
"""Validate PMCS project records and print deterministic gate evaluations."""
from __future__ import annotations

import json
from pathlib import Path

import yaml

from pmcs_validation import evaluate_gates, validate_projects

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "pmcs-project.schema.json"
RECORDS_DIR = ROOT / "upds" / "pmcs" / "projects"


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    paths = sorted(RECORDS_DIR.glob("*.yml")) + sorted(RECORDS_DIR.glob("*.yaml"))
    records = []
    for path in paths:
        try:
            record = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            print(f"FAIL: {path.relative_to(ROOT)}: invalid YAML: {exc}")
            return 1
        if not isinstance(record, dict):
            print(f"FAIL: {path.relative_to(ROOT)}: expected YAML mapping")
            return 1
        records.append(record)
    if not records:
        print("FAIL: no PMCS project records found")
        return 1
    errors = validate_projects(records, schema)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    for record in records:
        result = evaluate_gates(record)
        print(f"{result['overall']}: {result['project_id']}")
        for gate in result["gates"]:
            print(f"  {gate['status']}: {gate['gate_id']} [{gate['dimension']}]")
    print(f"PASS: validated {len(records)} PMCS project record(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
