#!/usr/bin/env python3
"""Validate EKTA Atlas of Atlases registry data using Python's standard library."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REG = ROOT / "registry"
STATUS = {"REQUESTED", "PROPOSED", "DOCUMENTED", "RESEARCHED", "IMPLEMENTED", "VALIDATED", "BLOCKED", "DEPRECATED", "UNKNOWN"}
RELATIONS = {"DEPENDS_ON", "USES_TAXONOMY", "MAPS_TO_FIELD", "OVERLAPS_WITH", "COMPLEMENTS", "CONTRIBUTES_TO", "INTEGRATES_WITH", "SUPERSEDES", "REFERENCES"}
VERSION_RE = re.compile(r"^[0-9]+\\.[0-9]+\\.[0-9]+$")
ATLAS_ID_RE = re.compile(r"^EKTA-ATL-[0-9]{6}$")
FIELD_ID_RE = re.compile(r"^UKA-[0-9]{2}$")
errors: list[str] = []
warnings: list[str] = []


def load_json(path: Path):
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(value, dict):
            raise ValueError("top-level JSON value must be an object")
        return value
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {exc}")
        return {}


def safe_repo_path(raw: object, label: str, *, must_exist: bool) -> None:
    if not isinstance(raw, str) or not raw.strip():
        errors.append(f"{label}: path must be a non-empty string")
        return
    candidate = (ROOT / raw).resolve()
    try:
        candidate.relative_to(ROOT.resolve())
    except ValueError:
        errors.append(f"{label}: path escapes repository root: {raw}")
        return
    if must_exist and not candidate.exists():
        warnings.append(f"{label}: repository path not found: {raw}")


def main() -> int:
    atlas_schema = load_json(REG / "atlas.schema.json")
    atlases = load_json(REG / "atlases.json")
    relations = load_json(REG / "relations.json")
    candidates = load_json(REG / "candidate-atlases.json")

    if atlas_schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        errors.append("atlas.schema.json: expected JSON Schema draft 2020-12 declaration")
    version_pattern = atlas_schema.get("properties", {}).get("version", {}).get("pattern")
    if version_pattern != r"^[0-9]+\\.[0-9]+\\.[0-9]+$":
        errors.append("atlas.schema.json: version pattern must be a valid semantic-version pattern")
    try:
        re.compile(version_pattern or "")
    except re.error as exc:
        errors.append(f"atlas.schema.json: invalid version regex: {exc}")

    entries = atlases.get("entries")
    if not isinstance(entries, list):
        errors.append("atlases.json: entries must be an array")
        entries = []
    atlas_ids: list[str] = []
    for index, entry in enumerate(entries):
        label = f"atlases.json entries[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{label}: entry must be an object")
            continue
        atlas_id = entry.get("atlas_id")
        if not isinstance(atlas_id, str) or not ATLAS_ID_RE.fullmatch(atlas_id):
            errors.append(f"{label}: invalid atlas_id")
        else:
            atlas_ids.append(atlas_id)
        for key in ("name", "version", "summary", "repository", "canonical_path", "entry_document"):
            if not isinstance(entry.get(key), str) or not entry[key].strip():
                errors.append(f"{label}: missing or empty {key}")
        if isinstance(entry.get("version"), str) and not VERSION_RE.fullmatch(entry["version"]):
            errors.append(f"{label}: invalid semantic version")
        if entry.get("status") not in STATUS:
            errors.append(f"{label}: invalid status")
        maturity = entry.get("maturity")
        if not isinstance(maturity, dict):
            errors.append(f"{label}: maturity must be an object")
            maturity = {}
        for dimension in ("content", "runtime", "evidence", "validation"):
            if maturity.get(dimension) not in STATUS:
                errors.append(f"{label}: invalid maturity.{dimension}")
        fields = entry.get("uka_fields")
        if not isinstance(fields, list) or any(not isinstance(x, str) or not FIELD_ID_RE.fullmatch(x) for x in fields):
            errors.append(f"{label}: uka_fields must contain UKA-NN identifiers")
        elif len(fields) != len(set(fields)):
            errors.append(f"{label}: duplicate UKA field mapping")
        evidence = entry.get("evidence")
        if not isinstance(evidence, list) or any(not isinstance(x, str) or not x.strip() for x in evidence):
            errors.append(f"{label}: evidence must be a non-empty-string array")
        if entry.get("repository", "").lower() == "metsam-mastem/ekta":
            safe_repo_path(entry.get("canonical_path"), f"{label} canonical_path", must_exist=True)
            safe_repo_path(entry.get("entry_document"), f"{label} entry_document", must_exist=True)
            for evidence_path in evidence if isinstance(evidence, list) else []:
                safe_repo_path(evidence_path, f"{label} evidence", must_exist=True)

    if len(atlas_ids) != len(set(atlas_ids)):
        errors.append("atlases.json: duplicate atlas_id")

    relation_types = relations.get("relation_types")
    edges = relations.get("relations")
    if not isinstance(relation_types, list) or set(relation_types) != RELATIONS:
        errors.append("relations.json: relation_types must exactly match the controlled vocabulary")
    if not isinstance(edges, list):
        errors.append("relations.json: relations must be an array")
        edges = []
    atlas_id_set = set(atlas_ids)
    seen_edges: set[tuple[str, str, str]] = set()
    for index, edge in enumerate(edges):
        label = f"relations.json relations[{index}]"
        if not isinstance(edge, dict):
            errors.append(f"{label}: relation must be an object")
            continue
        source, target, kind = edge.get("from"), edge.get("to"), edge.get("type")
        if source not in atlas_id_set or target not in atlas_id_set:
            errors.append(f"{label}: dangling relation endpoint")
        if kind not in RELATIONS:
            errors.append(f"{label}: unknown relation type")
        if edge.get("status") not in STATUS:
            errors.append(f"{label}: invalid status")
        if not isinstance(edge.get("rationale"), str) or not edge["rationale"].strip():
            errors.append(f"{label}: rationale is required")
        key = (str(source), str(target), str(kind))
        if key in seen_edges:
            errors.append(f"{label}: duplicate typed relation")
        seen_edges.add(key)

    candidate_entries = candidates.get("candidates")
    if not isinstance(candidate_entries, list):
        errors.append("candidate-atlases.json: candidates must be an array")
        candidate_entries = []
    candidate_ids: list[str] = []
    for index, item in enumerate(candidate_entries):
        label = f"candidate-atlases.json candidates[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{label}: candidate must be an object")
            continue
        candidate_id = item.get("candidate_id")
        if not isinstance(candidate_id, str) or not re.fullmatch(r"CAND-[0-9]{3}", candidate_id):
            errors.append(f"{label}: invalid candidate_id")
        else:
            candidate_ids.append(candidate_id)
        for key in ("name", "scope", "evidence_context"):
            if not isinstance(item.get(key), str) or not item[key].strip():
                errors.append(f"{label}: missing or empty {key}")
        if item.get("status") not in {"REQUESTED", "PROPOSED", "RESEARCHED", "BLOCKED"}:
            errors.append(f"{label}: candidate status must remain in candidate lifecycle")
        fields = item.get("suggested_uka_fields")
        if not isinstance(fields, list) or any(not isinstance(x, str) or not FIELD_ID_RE.fullmatch(x) for x in fields):
            errors.append(f"{label}: suggested_uka_fields must contain UKA-NN identifiers")
    if len(candidate_ids) != len(set(candidate_ids)):
        errors.append("candidate-atlases.json: duplicate candidate_id")

    print(f"Atlas entries: {len(entries)}")
    print(f"Relations: {len(edges)}")
    print(f"Candidates: {len(candidate_entries)}")
    for warning in warnings:
        print("WARNING:", warning)
    for error in errors:
        print("ERROR:", error)
    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"PASS: registry checks clean ({len(warnings)} warning(s)).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
