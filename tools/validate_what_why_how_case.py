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
REFERENCE_TYPES = {"source", "evidence", "repository_resource"}
REFERENCE_RELATIONS = {"supports", "contradicts", "context"}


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
    references = value.get("authority_references", [])
    if not isinstance(references, list):
        errors.append("authority_references must be an array")
    else:
        seen: set[str] = set()
        for index, reference in enumerate(references):
            prefix = f"authority_references[{index}]"
            if not isinstance(reference, dict):
                errors.append(f"{prefix} must be an object")
                continue
            for field in ("reference_id", "canonical_id", "purpose"):
                if not isinstance(reference.get(field), str) or not reference[field].strip():
                    errors.append(f"{prefix}.{field} must be a non-empty string")
            ref_id = reference.get("reference_id")
            if isinstance(ref_id, str) and ref_id.strip():
                if ref_id in seen:
                    errors.append(f"{prefix}.reference_id is duplicated: {ref_id}")
                seen.add(ref_id)
            if reference.get("record_type") not in REFERENCE_TYPES:
                errors.append(f"{prefix}.record_type is unsupported")
            if reference.get("relation") not in REFERENCE_RELATIONS:
                errors.append(f"{prefix}.relation is unsupported")
            if "claim_id" in reference and (not isinstance(reference["claim_id"], str) or not reference["claim_id"].strip()):
                errors.append(f"{prefix}.claim_id must be a non-empty string")
            unknown_ref = set(reference) - {"reference_id", "record_type", "canonical_id", "purpose", "relation", "claim_id"}
            if unknown_ref:
                errors.append(f"{prefix} has unknown fields: " + ", ".join(sorted(unknown_ref)))
    claim_records = value.get("proof", {}).get("claim_records", []) if isinstance(value.get("proof"), dict) else []
    if not isinstance(claim_records, list):
        errors.append("proof.claim_records must be an array")
    else:
        seen_claims: set[str] = set()
        for index, claim in enumerate(claim_records):
            prefix = f"proof.claim_records[{index}]"
            if not isinstance(claim, dict):
                errors.append(f"{prefix} must be an object")
                continue
            for field in ("claim_id", "statement"):
                if not isinstance(claim.get(field), str) or not claim[field].strip():
                    errors.append(f"{prefix}.{field} must be a non-empty string")
            claim_id = claim.get("claim_id")
            if isinstance(claim_id, str) and claim_id.strip():
                if claim_id in seen_claims:
                    errors.append(f"{prefix}.claim_id is duplicated: {claim_id}")
                seen_claims.add(claim_id)
            if set(claim) - {"claim_id", "statement"}:
                errors.append(f"{prefix} has unknown fields")
    if isinstance(references, list) and isinstance(claim_records, list):
        known_claim_ids = {c.get("claim_id") for c in claim_records if isinstance(c, dict)}
        for index, reference in enumerate(references):
            if isinstance(reference, dict) and reference.get("claim_id") and reference["claim_id"] not in known_claim_ids:
                errors.append(f"authority_references[{index}].claim_id does not match a proof.claim_records entry")

    allowed = {"case_id", "title", "version", "status", "created_at", "updated_at", *SECTIONS, "authority_references"}
    unknown = set(value) - allowed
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
