#!/usr/bin/env python3
"""Validate the additive EKTA engineering toolchain discovery catalog (stdlib only)."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data/engineering-toolchain-catalog.json"
ID_RE = re.compile(r"^ETK-[0-9]{4}$")
DOMAINS = {"cad","cad-scripted","cad-parametric","drafting-2d","eda-pcb","3d-modeling","mesh-processing","metrology-point-cloud","point-cloud-processing","photogrammetry","meshing","cae-prepost","fem-solver","multiphysics","cfd","cnc-control","pcb-cam","additive-manufacturing","compiler-toolchain","build-system","debugging","system-tracing","containers","authorized-network-discovery","protocol-analysis","authorized-web-testing","binary-reverse-engineering","firmware-analysis","memory-forensics","digital-forensics"}
MODES = {"desktop","cli","library","container","vm","browser","mobile","server"}

def validate(data: dict) -> list[str]:
    errors=[]
    if data.get("catalog_id") != "EKTA-ENGINEERING-TOOLCHAIN":
        errors.append("catalog_id must be EKTA-ENGINEERING-TOOLCHAIN")
    entries=data.get("entries")
    if not isinstance(entries,list):
        return errors+["entries must be an array"]
    seen=set()
    for i,item in enumerate(entries):
        p=f"entries[{i}]"
        if not isinstance(item,dict):
            errors.append(f"{p} must be an object"); continue
        for key in ("tool_id","name","domain","primary_url","deployment_modes","discovery_status","license_state","integration_state","evidence_state","permission_class"):
            if key not in item: errors.append(f"{p}.{key} is required")
        tid=item.get("tool_id")
        if not isinstance(tid,str) or not ID_RE.fullmatch(tid): errors.append(f"{p}.tool_id is invalid")
        elif tid in seen: errors.append(f"duplicate tool_id: {tid}")
        else: seen.add(tid)
        if item.get("domain") not in DOMAINS: errors.append(f"{p}.domain is invalid")
        for field in ("primary_url","repository_url"):
            value=item.get(field)
            if value is not None:
                parsed=urlparse(value)
                if parsed.scheme not in {"https"} or not parsed.netloc: errors.append(f"{p}.{field} must be HTTPS")
        modes=item.get("deployment_modes")
        if not isinstance(modes,list) or not modes or any(x not in MODES for x in modes): errors.append(f"{p}.deployment_modes is invalid")
        if item.get("discovery_status") not in {"DISCOVERED","RESEARCHED","VERIFIED","IMPLEMENTED","VALIDATED","BLOCKED"}: errors.append(f"{p}.discovery_status is invalid")
        if item.get("license_state") not in {"NOT_REVIEWED","REVIEWED_COMPATIBLE","REVIEWED_RESTRICTED","PROPRIETARY","UNKNOWN"}: errors.append(f"{p}.license_state is invalid")
        if item.get("integration_state") not in {"NOT_IMPLEMENTED","PROPOSED","IMPLEMENTED","TESTED","BLOCKED"}: errors.append(f"{p}.integration_state is invalid")
        if item.get("evidence_state") not in {"SOURCE_LINKED","METADATA_CHECKED","CAPABILITY_REVIEWED","TESTED","FIELD_VALIDATED"}: errors.append(f"{p}.evidence_state is invalid")
        if item.get("permission_class") not in {"P0","P1","P2","P3","P4","P5"}: errors.append(f"{p}.permission_class is invalid")
    return errors

def main() -> int:
    try: data=json.loads(CATALOG.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"FAIL: cannot parse catalog: {exc}"); return 1
    errors=validate(data)
    if errors:
        print("\n".join(f"FAIL: {e}" for e in errors)); return 1
    print(f"PASS: {len(data['entries'])} tool records; unique IDs and required fields valid.")
    print("NOTE: catalog validation does not establish upstream availability, license compatibility, installation or runtime behavior.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
