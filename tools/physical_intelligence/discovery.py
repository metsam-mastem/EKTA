#!/usr/bin/env python3
"""Deterministic, dependency-free query planning and candidate triage.

This module does not perform web/image search, OCR, or component verification.
It turns observed markings and explicitly supplied candidate evidence into a
reproducible search plan and a review-priority ordering.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

CONFUSABLES = {
    "0": "O", "O": "0",
    "1": "I", "I": "1",
    "5": "S", "S": "5",
    "8": "B", "B": "8",
}


def normalize_marking(value: str) -> str:
    """Normalize whitespace/case while retaining punctuation and original elsewhere."""
    return re.sub(r"\s+", " ", value.strip()).upper()


def marking_variants(value: str) -> list[str]:
    """Generate bounded OCR-confusable variants; never replace the literal observation."""
    normalized = normalize_marking(value)
    variants = [normalized]
    for index, char in enumerate(normalized):
        replacement = CONFUSABLES.get(char)
        if replacement:
            variants.append(normalized[:index] + replacement + normalized[index + 1 :])
    # Include joined form only when whitespace exists.
    if " " in normalized:
        variants.append(normalized.replace(" ", ""))
    # Stable de-duplication and bounded fan-out.
    return list(dict.fromkeys(variants))[:12]


def build_query_plan(intake: dict[str, Any]) -> dict[str, Any]:
    observations = intake.get("observations") or {}
    markings = observations.get("markings") or []
    object_class = str(intake.get("object_class") or "physical product")
    queries: list[dict[str, str]] = []
    for marking in markings:
        if not isinstance(marking, str) or not marking.strip():
            continue
        for variant in marking_variants(marking):
            queries.append({"lane": "exact_marking", "query": f'"{variant}"'})
            queries.append({"lane": "product_context", "query": f'"{variant}" {object_class}'})
            queries.append({"lane": "manufacturer_document", "query": f'"{variant}" datasheet OR manual OR manufacturer'})
    if observations.get("led_count") and observations.get("led_layout"):
        queries.append({
            "lane": "visual_fingerprint",
            "query": f'{observations["led_count"]} LED PCB {observations["led_layout"]} layout board',
        })
    if observations.get("copper_pattern"):
        queries.append({
            "lane": "pcb_topology",
            "query": f'PCB serpentine copper trace pattern {object_class}',
        })
    queries.extend([
        {"lane": "repository_discovery", "query": f'{object_class} open hardware GitHub source files'},
        {"lane": "image_discovery", "query": f'{object_class} reverse image search distinctive board layout'},
    ])
    return {
        "case_id": intake.get("case_id"),
        "status": "QUERY_PLAN_ONLY",
        "network_search_performed": False,
        "queries": queries,
        "limitations": [
            "Queries are leads, not identity evidence.",
            "OCR alternatives must remain linked to the literal observed marking.",
            "No provider search or image matching is executed by this local utility.",
        ],
    }


def rank_candidate(candidate: dict[str, Any]) -> dict[str, Any]:
    """Transparent ordinal triage. Points are not probabilities or verification."""
    points = 0
    reasons: list[str] = []
    evidence = candidate.get("evidence") or {}
    contradictions = candidate.get("contradictions") or []

    weights = {
        "exact_marking_match": 3,
        "package_or_geometry_match": 2,
        "pinout_or_interface_match": 3,
        "primary_source_available": 3,
        "board_context_match": 1,
        "independent_corroboration": 2,
    }
    for key, weight in weights.items():
        if evidence.get(key) is True:
            points += weight
            reasons.append(f"+{weight}:{key}")
    if contradictions:
        reasons.extend(f"BLOCK:{item}" for item in contradictions)

    if contradictions:
        state = "CONFLICT"
    elif points >= 9 and evidence.get("primary_source_available") is True:
        state = "HIGH_REVIEW_PRIORITY"
    elif points >= 4:
        state = "REVIEW"
    else:
        state = "WEAK_LEAD"

    return {
        "candidate_id": candidate.get("candidate_id", "UNNAMED"),
        "title": candidate.get("title"),
        "triage_points": points,
        "triage_state": state,
        "contradictions": list(contradictions),
        "reasons": reasons,
        "verified": False,
        "note": "Ordinal triage only; never a calibrated probability or identity decision.",
    }


def analyze(intake: dict[str, Any]) -> dict[str, Any]:
    candidates = intake.get("candidate_evidence") or []
    ranked = [rank_candidate(c) for c in candidates]
    ranked.sort(key=lambda item: (item["triage_state"] == "CONFLICT", -item["triage_points"], item["candidate_id"]))
    return {
        "case_id": intake.get("case_id"),
        "query_plan": build_query_plan(intake),
        "candidate_triage": ranked,
        "decision": {
            "status": intake.get("status", "UNIDENTIFIED"),
            "canonical_identity_promoted": False,
            "reason": "This utility cannot promote an identity; EID review and authoritative evidence are required.",
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Path to a JSON intake record")
    parser.add_argument("--output", help="Output JSON path; defaults to stdout")
    args = parser.parse_args(argv)
    try:
        intake = json.loads(Path(args.input).read_text(encoding="utf-8"))
        if not isinstance(intake, dict):
            raise ValueError("intake root must be a JSON object")
        result = analyze(intake)
        rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            Path(args.output).write_text(rendered, encoding="utf-8")
        else:
            sys.stdout.write(rendered)
        return 0
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"physical-intelligence: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
