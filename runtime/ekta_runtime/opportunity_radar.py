"""Deterministic, explainable opportunity triage for EKTA Invention Factory.

Scores are heuristic decision aids from explicitly supplied estimates. They are
not measurements, forecasts, or evidence of technical feasibility.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

WEIGHTS = {
    "impact": 0.30,
    "feasibility": 0.25,
    "reuse_potential": 0.20,
    "confidence": 0.15,
    "novelty": 0.10,
}
EVIDENCE_PENALTIES = {
    "DISCOVERED": 12.0,
    "RESEARCHED": 5.0,
    "PROPOSED": 0.0,
    "IMPLEMENTED": 0.0,
    "EXPERIMENTED": 0.0,
    "VALIDATED": 0.0,
    "BLOCKED": 25.0,
    "NOT_RUN": 8.0,
}
LICENSE_PENALTIES = {
    "CLEAR": 0.0,
    "REFERENCE_ONLY": 2.0,
    "REVIEW_REQUIRED": 8.0,
    "UNKNOWN": 15.0,
    "INCOMPATIBLE": 100.0,
}
RATING_FIELDS = tuple(WEIGHTS)
REQUIRED_FIELDS = {
    "id", "title", "problem", "impact", "feasibility", "reuse_potential",
    "confidence", "novelty", "evidence_state", "license_state",
    "time_to_prototype_days", "cost_band",
}


class OpportunityValidationError(ValueError):
    """Raised when an opportunity input violates the intake contract."""


def validate_payload(payload: Any) -> list[dict[str, Any]]:
    if not isinstance(payload, dict) or payload.get("schema_version") != "0.1.0":
        raise OpportunityValidationError("schema_version must equal '0.1.0'")
    items = payload.get("opportunities")
    if not isinstance(items, list):
        raise OpportunityValidationError("opportunities must be an array")
    seen: set[str] = set()
    for index, item in enumerate(items):
        prefix = f"opportunities[{index}]"
        if not isinstance(item, dict):
            raise OpportunityValidationError(f"{prefix} must be an object")
        missing = REQUIRED_FIELDS - item.keys()
        if missing:
            raise OpportunityValidationError(f"{prefix} missing fields: {', '.join(sorted(missing))}")
        identifier = item["id"]
        if not isinstance(identifier, str) or not identifier.strip() or identifier in seen:
            raise OpportunityValidationError(f"{prefix}.id must be non-empty and unique")
        seen.add(identifier)
        for field in RATING_FIELDS + ("cost_band",):
            value = item[field]
            if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
                raise OpportunityValidationError(f"{prefix}.{field} must be an integer from 1 to 5")
        days = item["time_to_prototype_days"]
        if isinstance(days, bool) or not isinstance(days, int) or days < 0:
            raise OpportunityValidationError(f"{prefix}.time_to_prototype_days must be a non-negative integer")
        if item["evidence_state"] not in EVIDENCE_PENALTIES:
            raise OpportunityValidationError(f"{prefix}.evidence_state is not supported")
        if item["license_state"] not in LICENSE_PENALTIES:
            raise OpportunityValidationError(f"{prefix}.license_state is not supported")
        for field in ("title", "problem"):
            if not isinstance(item[field], str) or not item[field].strip():
                raise OpportunityValidationError(f"{prefix}.{field} must be a non-empty string")
    return items


def score_opportunity(item: dict[str, Any]) -> dict[str, Any]:
    """Return a transparent heuristic score and explicit gating state."""
    weighted = sum(item[field] * weight for field, weight in WEIGHTS.items()) / 5 * 100
    evidence_penalty = EVIDENCE_PENALTIES[item["evidence_state"]]
    license_penalty = LICENSE_PENALTIES[item["license_state"]]
    time_penalty = min(item["time_to_prototype_days"] / 365 * 5, 5)
    cost_penalty = (item["cost_band"] - 1) * 1.5
    score = round(max(0.0, min(100.0, weighted - evidence_penalty - license_penalty - time_penalty - cost_penalty)), 2)
    blocked = item["license_state"] == "INCOMPATIBLE" or item["evidence_state"] == "BLOCKED"
    evidence_gated = item["evidence_state"] in {"DISCOVERED", "NOT_RUN"}
    return {
        "id": item["id"],
        "title": item["title"],
        "score": score,
        "decision_state": "BLOCKED" if blocked else ("EVIDENCE_REVIEW_REQUIRED" if evidence_gated else "TRIAGE_CANDIDATE"),
        "score_components": {
            "weighted_merit": round(weighted, 2),
            "evidence_penalty": evidence_penalty,
            "license_penalty": license_penalty,
            "time_penalty": round(time_penalty, 2),
            "cost_penalty": round(cost_penalty, 2),
        },
        "next_action": (
            "Resolve license incompatibility or replace the source."
            if item["license_state"] == "INCOMPATIBLE" else
            "Collect primary-source evidence before ranking this as actionable."
            if evidence_gated else
            "Run a bounded feasibility experiment with measurable acceptance criteria."
        ),
        "limitations": [
            "Heuristic ranking only; ratings are user-supplied estimates.",
            "A high score does not establish novelty, feasibility, safety, or market demand.",
        ],
    }


def rank_opportunities(payload: Any, limit: int | None = None) -> dict[str, Any]:
    items = validate_payload(payload)
    ranked = [score_opportunity(item) for item in items]
    ranked.sort(key=lambda result: (-result["score"], result["id"]))
    if limit is not None:
        if limit < 1:
            raise ValueError("limit must be at least 1")
        ranked = ranked[:limit]
    return {
        "engine": "EKTA Opportunity Radar",
        "version": "0.1.0",
        "method": "weighted-merit-minus-explicit-penalties",
        "status": "HEURISTIC_NOT_EVIDENCE",
        "count": len(ranked),
        "results": ranked,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Rank EKTA invention opportunities using an explainable heuristic.")
    parser.add_argument("input", type=Path, help="JSON file following opportunity-intake.schema.json")
    parser.add_argument("--limit", type=int, default=None, help="Maximum number of ranked results")
    parser.add_argument("--output", type=Path, default=None, help="Optional output JSON path")
    args = parser.parse_args()
    payload = json.loads(args.input.read_text(encoding="utf-8"))
    result = rank_opportunities(payload, args.limit)
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
