#!/usr/bin/env python3
"""Validate the EKTA Atlas of Atlases registries using Python stdlib only."""
from __future__ import annotations
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REG = ROOT / "registry"
STATUS = {"REQUESTED","PROPOSED","DOCUMENTED","RESEARCHED","IMPLEMENTED","VALIDATED","BLOCKED","DEPRECATED","UNKNOWN"}
RELATIONS = {"DEPENDS_ON","USES_TAXONOMY","MAPS_TO_FIELD","OVERLAPS_WITH","COMPLEMENTS","CONTRIBUTES_TO","INTEGRATES_WITH","SUPERSEDES","REFERENCES"}
MATURITY = {"REQUESTED","PROPOSED","DOCUMENTED","RESEARCHED","IMPLEMENTED","VALIDATED","BLOCKED","DEPRECATED","UNKNOWN"}
errors: list[str] = []
warnings: list[str] = []

def load(name):
    try:
        return json.loads((REG / name).read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{name}: cannot parse JSON: {exc}")
        return {}

atlases = load("atlases.json")
relations = load("relations.json")
candidates = load("candidate-atlases.json")
entries = atlases.get("entries", [])
ids = [a.get("atlas_id") for a in entries]
if len(ids) != len(set(ids)):
    errors.append("Duplicate atlas_id detected.")
for i, a in enumerate(entries):
    prefix = f"entries[{i}]"
    if not re.fullmatch(r"EKTA-ATL-[0-9]{6}", str(a.get("atlas_id",""))):
        errors.append(f"{prefix}: invalid atlas_id.")
    for key in ("name","version","summary","repository","canonical_path","entry_document"):
        if not isinstance(a.get(key), str) or not a[key].strip():
            errors.append(f"{prefix}: missing/empty {key}.")
    if a.get("status") not in STATUS:
        errors.append(f"{prefix}: invalid status.")
    for dimension in ("content","runtime","evidence","validation"):
        if a.get("maturity",{}).get(dimension) not in MATURITY:
            errors.append(f"{prefix}: invalid maturity.{dimension}.")
    if not isinstance(a.get("uka_fields"), list):
        errors.append(f"{prefix}: uka_fields must be an array.")
    elif any(not re.fullmatch(r"UKA-[0-9]{2}", str(x)) for x in a["uka_fields"]):
        errors.append(f"{prefix}: malformed UKA field reference.")
    if not isinstance(a.get("evidence"), list):
        errors.append(f"{prefix}: evidence must be an array.")
    # Only check paths for this repository; remote repositories are not fetched.
    if a.get("repository") == "metsam-mastem/ekta":
        for key in ("canonical_path","entry_document"):
            target = ROOT / a.get(key,"")
            if not target.exists():
                warnings.append(f"{prefix}: repository path not found: {a.get(key)}")
rel_ids = set(ids)
for i, edge in enumerate(relations.get("relations", [])):
    p = f"relations[{i}]"
    if edge.get("from") not in rel_ids or edge.get("to") not in rel_ids:
        errors.append(f"{p}: dangling relation endpoint.")
    if edge.get("type") not in RELATIONS:
        errors.append(f"{p}: unknown relation type.")
    if edge.get("status") not in STATUS:
        errors.append(f"{p}: invalid relation status.")
candidate_ids = [x.get("candidate_id") for x in candidates.get("candidates", [])]
if len(candidate_ids) != len(set(candidate_ids)):
    errors.append("Duplicate candidate_id detected.")
if set(ids) & set(candidate_ids):
    errors.append("Candidate IDs collide with atlas IDs.")
print(f"Atlas entries: {len(entries)}")
print(f"Relations: {len(relations.get('relations', []))}")
print(f"Candidates: {len(candidates.get('candidates', []))}")
for msg in warnings: print("WARNING:", msg)
for msg in errors: print("ERROR:", msg)
if errors:
    print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1)
print(f"PASS: registry checks clean ({len(warnings)} warning(s)).")
