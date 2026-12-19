#!/usr/bin/env python3
"""Deterministic, explainable feature-overlap scorer for EKTA Poetic Engineering.

This is a small evaluation scaffold, not an NLP/LLM discovery engine.
It scores only explicitly supplied feature sets and must not be interpreted
as proof of literary meaning, authorial intent, engineering correctness,
or scientific validity.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

WEIGHTS = {
    "structure": 20,
    "function": 20,
    "relations": 15,
    "constraints": 10,
    "context": 10,
    "evidence": 10,
    "differences": 5,
    "clarity": 5,
    "utility": 5,
}


def _tokens(value: Any) -> set[str]:
    if value is None:
        return set()
    if not isinstance(value, list):
        raise ValueError("Each feature dimension must be a JSON array of strings.")
    if any(not isinstance(item, str) or not item.strip() for item in value):
        raise ValueError("Feature arrays may contain only non-empty strings.")
    return {item.strip().casefold() for item in value}


def jaccard(left: set[str], right: set[str]) -> float:
    if not left and not right:
        return 0.0
    return len(left & right) / len(left | right)


def evaluate_mapping(record: dict[str, Any]) -> dict[str, Any]:
    """Score explicit correspondence dimensions from 0 to 5 each."""
    dimensions = record.get("dimensions")
    if not isinstance(dimensions, dict):
        raise ValueError("Record must contain a 'dimensions' object.")

    details: dict[str, Any] = {}
    weighted_total = 0.0
    assessed_weight = 0
    missing: list[str] = []

    for name, weight in WEIGHTS.items():
        item = dimensions.get(name)
        if item is None:
            missing.append(name)
            continue
        if not isinstance(item, dict):
            raise ValueError(f"Dimension '{name}' must be an object.")
        if item.get("status") == "NOT_ASSESSED":
            missing.append(name)
            continue
        left = _tokens(item.get("source_features", []))
        right = _tokens(item.get("target_features", []))
        overlap = jaccard(left, right)
        # Human-entered review rating is intentionally separate from raw overlap.
        rating = item.get("review_rating")
        if rating is None:
            missing.append(name)
            continue
        if not isinstance(rating, (int, float)) or not 0 <= rating <= 5:
            raise ValueError(f"Dimension '{name}' review_rating must be between 0 and 5.")
        weighted = weight * (rating / 5.0)
        weighted_total += weighted
        assessed_weight += weight
        details[name] = {
            "weight": weight,
            "review_rating": rating,
            "feature_jaccard": round(overlap, 4),
            "source_feature_count": len(left),
            "target_feature_count": len(right),
            "shared_features": sorted(left & right),
            "weighted_points": round(weighted, 2),
        }

    complete = not missing and assessed_weight == 100
    return {
        "mapping_id": record.get("mapping_id", "UNSPECIFIED"),
        "status": "SCORED" if complete else "INCOMPLETE",
        "score_profile": "EKTA-PE-SCORE-0001",
        "score_0_to_100": round(weighted_total, 2) if complete else None,
        "assessed_weight": assessed_weight,
        "missing_dimensions": missing,
        "dimensions": details,
        "limitations": [
            "The score is based on explicit human-entered ratings, not model truth.",
            "Jaccard overlap is a transparent lexical feature diagnostic, not semantic proof.",
            "Source authenticity, attribution, engineering correctness and rights are independent gates.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Mapping JSON record")
    parser.add_argument("--output", type=Path, help="Optional output JSON path")
    args = parser.parse_args()
    record = json.loads(args.input.read_text(encoding="utf-8"))
    result = evaluate_mapping(record)
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
