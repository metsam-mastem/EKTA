#!/usr/bin/env python3
"""Validate canonical EID JSON cases, schema, and cross-record references."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from ekta_runtime.eid import EIDDataError, EIDRepository  # noqa: E402


def main() -> int:
    try:
        repository = EIDRepository(ROOT)
    except EIDDataError as exc:
        print(f"FAIL: {exc}")
        return 1
    print(f"PASS: {len(repository.schema_registry)} EID JSON Schema files and {len(repository.cases)} canonical case(s) validated")
    print('PASS: component and package taxonomy registries validated')
    for case in repository.list_cases():
        print(f"  {case['case_id']}: {case['identity_status']} — {case['title']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
