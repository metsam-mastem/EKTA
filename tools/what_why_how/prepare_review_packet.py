"""Prepare a non-canonical review packet from a validated WWH working case."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
from tools.validate_what_why_how_case import validate_case
from tools.what_why_how.resolve_authority import AUTHORITY_PATHS, resolve_authority


def build_review_packet(case_path: Path, source_revision: str | None = None,
                        authority_references: list[tuple[str, str]] | None = None,
                        root: Path | None = None) -> dict:
    raw = case_path.read_bytes()
    value = json.loads(raw.decode("utf-8"))
    errors = validate_case(value)
    if errors:
        raise ValueError("; ".join(errors))
    digest = hashlib.sha256(raw).hexdigest()
    packet = {
        "schema_version": "1.0.0",
        "packet_id": f"WWH-REVIEW-{digest[:12]}",
        "packet_type": "WHAT_WHY_HOW_REVIEW",
        "disposition": "REVIEW_PENDING",
        "canonical_write_performed": False,
        "source": {"path": case_path.as_posix(), "sha256": digest, "source_revision": source_revision},
        "case": value,
        "review_gates": [
            {"id": "scope-and-definition", "status": "NOT_RUN"},
            {"id": "assumptions-and-alternatives", "status": "NOT_RUN"},
            {"id": "architecture-and-dependencies", "status": "NOT_RUN"},
            {"id": "claims-and-evidence", "status": "NOT_RUN"},
            {"id": "acceptance-and-delivery", "status": "NOT_RUN"},
            {"id": "security-license-and-data-policy", "status": "NOT_RUN"},
        ],
        "promotion_policy": {
            "automatic_promotion": False, "requires_human_review": True,
            "target_systems": ["existing Knowledge Intelligence services",
                               "existing evidence and source authorities",
                               "existing Delivery Control Plane"],
            "note": "This packet is a review handoff, not a canonical record or evidence verification.",
        },
    }
    declared = [(x["record_type"], x["canonical_id"], x["reference_id"], x["purpose"], x["relation"], x.get("claim_id"))
                for x in value.get("authority_references", [])]
    supplied = [(t, cid, f"cli-{i+1}", "CLI supplied reference", "context", None)
                for i, (t, cid) in enumerate(authority_references or [])]
    references = declared + supplied
    if references:
        resolutions = []
        for record_type, canonical_id, reference_id, purpose, relation, claim_id in references:
            if record_type not in AUTHORITY_PATHS:
                raise ValueError(f"unsupported authority type: {record_type}")
            result = resolve_authority(root or Path("."), record_type, canonical_id, source_revision)
            result.update({"reference_id": reference_id, "purpose": purpose, "relation": relation})
            if claim_id is not None:
                result["claim_id"] = claim_id
            resolutions.append(result)
        all_resolved = all(x["status"] == "RESOLVED" for x in resolutions)
        packet["authority_resolutions"] = resolutions
        packet["reference_resolution"] = {
            "status": "PASS" if all_resolved else "BLOCKED",
            "requested": len(resolutions),
            "resolved": sum(x["status"] == "RESOLVED" for x in resolutions),
            "unresolved": sum(x["status"] != "RESOLVED" for x in resolutions),
            "policy": "Every declared or supplied reference must resolve to exactly one record.",
        }
        if not all_resolved:
            packet["disposition"] = "REVIEW_BLOCKED"
    return packet


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--source-revision")
    parser.add_argument("--root", type=Path, default=Path("."),
                        help="Repository root containing the existing EKTA authorities.")
    parser.add_argument("--resolve-reference", action="append", default=[], metavar="TYPE:ID",
                        help="Resolve an existing source, evidence, or repository_resource ID. Repeatable.")
    args = parser.parse_args()
    output = args.output or args.case.with_suffix(".review-packet.json")
    if args.case.resolve() == output.resolve():
        parser.error("output must not overwrite the source case")
    references = []
    for raw_reference in args.resolve_reference:
        if ":" not in raw_reference:
            parser.error("--resolve-reference must use TYPE:ID")
        record_type, canonical_id = raw_reference.split(":", 1)
        if not canonical_id.strip():
            parser.error("--resolve-reference ID must be non-empty")
        references.append((record_type, canonical_id))
    try:
        packet = build_review_packet(args.case, args.source_revision, references, args.root)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"FAIL: {exc}")
        return 1
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(packet, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    print(f"OK: {packet['packet_id']} -> {output}")
    if packet.get("reference_resolution", {}).get("status") == "BLOCKED":
        print("BLOCKED: one or more authority references did not resolve uniquely")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
