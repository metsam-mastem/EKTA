"""Build claim-level review reports from a WWH review packet."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any

DECISIONS = {"NOT_REVIEWED", "ACCEPTED", "REJECTED", "NEEDS_MORE_EVIDENCE"}


def build_claim_report(packet: dict[str, Any], decisions: dict[str, Any] | None = None) -> dict[str, Any]:
    case = packet.get("case", {})
    proof = case.get("proof", {}) if isinstance(case, dict) else {}
    claims = proof.get("claim_records", []) if isinstance(proof, dict) else []
    resolutions = packet.get("authority_resolutions", [])
    decision_rows = (decisions or {}).get("decisions", [])
    decision_map: dict[str, dict[str, Any]] = {}
    for item in decision_rows:
        if not isinstance(item, dict):
            raise ValueError("each decision must be an object")
        claim_id = item.get("claim_id")
        if not isinstance(claim_id, str) or not claim_id.strip():
            raise ValueError("decision claim_id must be non-empty")
        if claim_id in decision_map:
            raise ValueError(f"duplicate decision for claim_id: {claim_id}")
        status = item.get("status", "NOT_REVIEWED")
        if status not in DECISIONS:
            raise ValueError(f"unsupported reviewer decision: {status}")
        decision_map[claim_id] = {"status": status, "reviewer": item.get("reviewer"),
                                  "reviewed_at": item.get("reviewed_at"),
                                  "rationale": item.get("rationale", "")}
    claim_ids = {item["claim_id"] for item in claims}
    unknown = sorted(set(decision_map) - claim_ids)
    if unknown:
        raise ValueError("decisions reference unknown claims: " + ", ".join(unknown))
    rows = []
    for claim in claims:
        claim_id = claim["claim_id"]
        linked = [ref for ref in resolutions if ref.get("claim_id") == claim_id]
        rows.append({
            "claim_id": claim_id, "statement": claim["statement"],
            "references": [{
                "reference_id": ref.get("reference_id"), "record_type": ref.get("record_type"),
                "canonical_id": ref.get("canonical_id"), "relation": ref.get("relation"),
                "resolver_status": ref.get("status"), "provenance": ref.get("provenance")
            } for ref in linked],
            "reference_coverage": "REFERENCED" if linked else "NO_REFERENCE",
            "reviewer_decision": decision_map.get(claim_id, {
                "status": "NOT_REVIEWED", "reviewer": None, "reviewed_at": None, "rationale": ""
            })
        })
    orphan = [ref.get("reference_id") for ref in resolutions
              if ref.get("claim_id") is None or ref.get("claim_id") not in claim_ids]
    return {
        "report_type": "WWH_CLAIM_LEVEL_REVIEW", "report_version": "0.1.0",
        "packet_id": packet.get("packet_id"), "case_id": case.get("case_id"),
        "canonical_write_performed": False, "automatic_promotion": False,
        "claim_count": len(rows), "claims": rows, "unassigned_reference_ids": orphan,
        "interpretation": {"resolver_status": "identity_and_provenance_only",
                           "reviewer_decision": "explicit_human_input_only",
                           "claim_truth_verified": False}
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [f"# Claim-level review — {report.get('case_id') or 'Unknown case'}", "",
             f"- Packet: {report.get('packet_id')}", f"- Claims: {report.get('claim_count', 0)}",
             "- Canonical writes: none", "- Automatic promotion: disabled", ""]
    for claim in report.get("claims", []):
        lines.extend([f"## {claim['claim_id']}", "", claim["statement"], "",
                      f"**Reference coverage:** {claim['reference_coverage']}",
                      f"**Reviewer decision:** {claim['reviewer_decision']['status']}", ""])
        if claim["references"]:
            lines.extend(["| Reference | Type | ID | Relation | Resolver |",
                          "|---|---|---|---|---|"])
            for ref in claim["references"]:
                lines.append(f"| {ref.get('reference_id')} | {ref.get('record_type')} | {ref.get('canonical_id')} | {ref.get('relation')} | {ref.get('resolver_status')} |")
            lines.append("")
        else:
            lines.extend(["No authority reference is linked to this claim.", ""])
        if claim["reviewer_decision"].get("rationale"):
            lines.extend([f"**Reviewer rationale:** {claim['reviewer_decision']['rationale']}", ""])
    if report.get("unassigned_reference_ids"):
        lines.extend(["## Unassigned references", "", ", ".join(str(x) for x in report["unassigned_reference_ids"]), ""])
    lines.extend(["## Interpretation boundary", "",
                  "A resolved reference proves only that one authority record with the requested ID was found. "
                  "It does not prove the claim. Reviewer decisions are separate explicit human inputs. "
                  "This report does not verify claim truth or promote records.", ""])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("--decisions", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--markdown", type=Path)
    args = parser.parse_args()
    try:
        packet = json.loads(args.packet.read_text(encoding="utf-8"))
        decisions = json.loads(args.decisions.read_text(encoding="utf-8")) if args.decisions else None
        report = build_claim_report(packet, decisions)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"FAIL: {exc}")
        return 1
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.markdown:
        args.markdown.write_text(render_markdown(report) + "\n", encoding="utf-8")
    print(f"OK: {report['claim_count']} claims -> {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
