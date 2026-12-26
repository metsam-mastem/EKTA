#!/usr/bin/env python3
"""Validate the curated ESIA Software Reengineering catalog using stdlib only."""
from __future__ import annotations
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = ROOT / "data/software-reengineering-catalog.json"
ID_RE = re.compile(r"^SRRA-[0-9]{6}$")
RECORD_TYPES = {"application","library","framework","runtime","platform","service","cli","ide","engine","extension"}
CASE_TYPES = {"REPORTED_MIGRATION","PROGRESSIVE_MIGRATION","ARCHITECTURAL_REDESIGN","INDEPENDENT_REIMPLEMENTATION","INDEPENDENT_ALTERNATIVE","INDEPENDENT_IMPLEMENTATION","UNVERIFIED_CLAIM"}
EVIDENCE = {"source-linked","metadata-checked","capability-reviewed","tested","field-validated","unknown"}
VERIFICATION = {"RESEARCHED","VERIFIED","UNVERIFIED","BLOCKED"}
LICENSE = {"NOT_REVIEWED","REVIEWED_COMPATIBLE","REVIEWED_INCOMPATIBLE","UNKNOWN"}
BENCHMARK = {"NOT_RUN","REPRODUCED","NOT_COMPARABLE","BLOCKED"}
EXECUTION = {"NOT_RUN","IMPLEMENTED","VALIDATED","BLOCKED"}

def validate(data: dict) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict) or data.get("catalog_id") != "EKTA-ESIA-SRRA-CATALOG":
        return ["catalog_id must be EKTA-ESIA-SRRA-CATALOG"]
    entries = data.get("entries")
    if not isinstance(entries, list):
        return ["entries must be an array"]
    seen: set[str] = set()
    for i, item in enumerate(entries):
        prefix = f"entries[{i}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        required = ("case_id","name","record_type","source_technology","target_technology","case_type","primary_url","repository_url","claim_boundary","evidence_state","verification_status","last_reviewed","license_status","benchmark_status","ekta_execution_status")
        for key in required:
            if key not in item:
                errors.append(f"{prefix} missing {key}")
        case_id = item.get("case_id")
        if not isinstance(case_id, str) or not ID_RE.fullmatch(case_id):
            errors.append(f"{prefix} invalid case_id")
        elif case_id in seen:
            errors.append(f"{prefix} duplicate case_id: {case_id}")
        else:
            seen.add(case_id)
        if item.get("record_type") not in RECORD_TYPES: errors.append(f"{prefix} invalid record_type")
        if item.get("case_type") not in CASE_TYPES: errors.append(f"{prefix} invalid case_type")
        if item.get("evidence_state") not in EVIDENCE: errors.append(f"{prefix} invalid evidence_state")
        if item.get("verification_status") not in VERIFICATION: errors.append(f"{prefix} invalid verification_status")
        if item.get("license_status") not in LICENSE: errors.append(f"{prefix} invalid license_status")
        if item.get("benchmark_status") not in BENCHMARK: errors.append(f"{prefix} invalid benchmark_status")
        if item.get("ekta_execution_status") not in EXECUTION: errors.append(f"{prefix} invalid ekta_execution_status")
        for key in ("primary_url","repository_url"):
            value = item.get(key, "")
            parsed = urlparse(value) if isinstance(value, str) else None
            if not parsed or parsed.scheme != "https" or not parsed.netloc:
                errors.append(f"{prefix} {key} must be an HTTPS URL")
        if not isinstance(item.get("claim_boundary"), str) or len(item.get("claim_boundary","").strip()) < 10:
            errors.append(f"{prefix} claim_boundary must contain at least 10 characters")
        try:
            date.fromisoformat(item.get("last_reviewed",""))
        except (TypeError, ValueError):
            errors.append(f"{prefix} invalid last_reviewed date")
        if item.get("verification_status") == "VERIFIED" and item.get("evidence_state") not in {"metadata-checked","capability-reviewed","tested","field-validated"}:
            errors.append(f"{prefix} VERIFIED requires stronger evidence_state")
        if item.get("case_type") == "UNVERIFIED_CLAIM" and item.get("verification_status") != "UNVERIFIED":
            errors.append(f"{prefix} UNVERIFIED_CLAIM must remain UNVERIFIED")
        if item.get("benchmark_status") == "REPRODUCED" and item.get("verification_status") not in {"VERIFIED"}:
            errors.append(f"{prefix} reproduced benchmark requires VERIFIED case")
        if item.get("ekta_execution_status") == "VALIDATED" and item.get("benchmark_status") == "NOT_RUN":
            errors.append(f"{prefix} VALIDATED execution cannot leave benchmark NOT_RUN")
    return errors

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    args = parser.parse_args(argv)
    try:
        data = json.loads(args.catalog.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    errors = validate(data)
    if errors:
        print("\n".join(f"FAIL: {error}" for error in errors))
        return 1
    print(f"PASS: {len(data['entries'])} reengineering records validated")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
