"""Validate CRX JSON contracts and deterministic planner fixtures."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from ekta_runtime.jaryan_crx import build_recovery_plan  # noqa: E402


def load_json(path: Path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def main() -> int:
    request_schema = load_json(ROOT / "schemas/jaryan-crx-request.schema.json")
    plan_schema = load_json(ROOT / "schemas/jaryan-crx-plan.schema.json")
    Draft202012Validator.check_schema(request_schema)
    Draft202012Validator.check_schema(plan_schema)
    fixture = {
        "request_id": "crx-validation-fixture",
        "capability": "DOCUMENT_EXPORT",
        "required_permissions": ["filesystem.write"],
        "platform": "linux",
        "offline_required": True,
        "candidates": [{
            "adapter_id": "python.reportlab.local",
            "status": "available",
            "trusted": True,
            "capabilities": ["DOCUMENT_EXPORT"],
            "permissions": ["filesystem.write"],
            "platforms": ["linux"],
            "offline": True,
            "execution_mode": "local_process",
            "priority": 10
        }]
    }
    Draft202012Validator(request_schema).validate(fixture)
    plan = build_recovery_plan(fixture)
    Draft202012Validator(plan_schema).validate(plan)
    if plan["status"] != "resolved" or plan["execution_started"] is not False:
        raise SystemExit("CRX plan validation failed")
    print(json.dumps({"status":"PASS","selected_adapter_id":plan["selected_adapter_id"],"execution_started":False},indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
