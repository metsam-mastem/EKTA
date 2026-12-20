#!/usr/bin/env python3
"""Validate the EKTA Software Intelligence Atlas seed catalog (stdlib only)."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data/software-catalog.json"
ID_RE = re.compile(r"^ESIA-SW-[0-9]{6}$")
RECORD_TYPES = {"application","library","framework","runtime","platform","service","cli","ide","engine","extension"}
DISCOVERY = {"EXISTING","EMERGING","PROPOSED","UNVERIFIED"}
SOURCE_MODELS = {"open-source","source-available","proprietary","hosted-service","mixed","unknown"}
EVIDENCE = {"source-linked","metadata-checked","capability-reviewed","tested","field-validated","unknown"}
DEPLOYMENT = {"local","self-hosted","cloud","hybrid","browser","mobile","desktop","cli"}

def validate(data: dict) -> list[str]:
    errors: list[str] = []
    if data.get("catalog_id") != "EKTA-ESIA-CATALOG":
        errors.append("catalog_id must be EKTA-ESIA-CATALOG")
    if not isinstance(data.get("entries"), list):
        return errors + ["entries must be an array"]
    seen: set[str] = set()
    for i, item in enumerate(data["entries"]):
        p = f"entries[{i}]"
        if not isinstance(item, dict):
            errors.append(f"{p} must be an object")
            continue
        for key in ("software_id","name","record_type","discovery_status","source_model","domains","primary_url","evidence_state","last_reviewed"):
            if key not in item:
                errors.append(f"{p}.{key} is required")
        sid = item.get("software_id")
        if not isinstance(sid,str) or not ID_RE.fullmatch(sid):
            errors.append(f"{p}.software_id has invalid format")
        elif sid in seen:
            errors.append(f"duplicate software_id: {sid}")
        else:
            seen.add(sid)
        if item.get("record_type") not in RECORD_TYPES:
            errors.append(f"{p}.record_type is invalid")
        if item.get("discovery_status") not in DISCOVERY:
            errors.append(f"{p}.discovery_status is invalid")
        if item.get("source_model") not in SOURCE_MODELS:
            errors.append(f"{p}.source_model is invalid")
        if item.get("evidence_state") not in EVIDENCE:
            errors.append(f"{p}.evidence_state is invalid")
        if not isinstance(item.get("domains"),list) or not item.get("domains"):
            errors.append(f"{p}.domains must be a non-empty array")
        for field in ("primary_url","repository_url"):
            value=item.get(field)
            if value is not None:
                parsed=urlparse(value)
                if parsed.scheme not in {"https"} or not parsed.netloc:
                    errors.append(f"{p}.{field} must be an HTTPS URL")
        modes=item.get("deployment_modes",[])
        if not isinstance(modes,list) or any(x not in DEPLOYMENT for x in modes):
            errors.append(f"{p}.deployment_modes contains an invalid value")
        if not isinstance(item.get("last_reviewed"),str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}",item.get("last_reviewed","")):
            errors.append(f"{p}.last_reviewed must use YYYY-MM-DD")
    return errors

def main() -> int:
    try:
        data=json.loads(CATALOG.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"FAIL: cannot parse catalog: {exc}")
        return 1
    errors=validate(data)
    if errors:
        print("\n".join(f"FAIL: {e}" for e in errors))
        return 1
    print(f"PASS: {len(data['entries'])} catalog records; IDs unique; required fields, enums and HTTPS URLs valid.")
    print("NOTE: structural validation does not verify upstream availability, license, feature claims or runtime behavior.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
