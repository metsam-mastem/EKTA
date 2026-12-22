"""Prepare a non-canonical review packet from a validated WWH working case."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from tools.validate_what_why_how_case import validate_case


def build_review_packet(case_path: Path, source_revision: str | None = None) -> dict:
    raw = case_path.read_bytes()
    value = json.loads(raw.decode("utf-8"))
    errors = validate_case(value)
    if errors:
        raise ValueError("; ".join(errors))
    digest = hashlib.sha256(raw).hexdigest()
    return {
        "schema_version": "1.0.0",
        "packet_id": f"WWH-REVIEW-{digest[:12]}",
        "packet_type": "WHAT_WHY_HOW_REVIEW",
        "disposition": "REVIEW_PENDING",
        "canonical_write_performed": False,
        "source": {
            "path": case_path.as_posix(),
            "sha256": digest,
            "source_revision": source_revision,
        },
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
            "automatic_promotion": False,
            "requires_human_review": True,
            "target_systems": [
                "existing Knowledge Intelligence services",
                "existing evidence and source authorities",
                "existing Delivery Control Plane",
            ],
            "note": "This packet is a review handoff, not a canonical record or evidence verification.",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--source-revision")
    args = parser.parse_args()
    output = args.output or args.case.with_suffix(".review-packet.json")
    if args.case.resolve() == output.resolve():
        parser.error("output must not overwrite the source case")
    try:
        packet = build_review_packet(args.case, args.source_revision)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"FAIL: {exc}")
        return 1
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(packet, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"OK: {packet['packet_id']} -> {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
