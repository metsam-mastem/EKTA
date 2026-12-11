#!/usr/bin/env python3
"""Deterministic, offline scorer for reviewer-adjudicated EKTA-CSE submissions."""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

BENCHMARK_ID = "EKTA-CSE-BENCHMARK-0001"
VERDICTS = {"CORRECT", "INCORRECT", "NOT_OBSERVED"}
CATEGORIES = {
    "discovery", "semantic", "authority", "state", "dependency",
    "testing", "security", "planning", "execution", "evidence",
}


def _load(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot load JSON from {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"JSON root must be an object: {path}")
    return value


def score_submission(suite: dict[str, Any], submission: dict[str, Any]) -> dict[str, Any]:
    """Score reviewer judgments; never treats missing or model self-reported facts as correct."""
    if suite.get("benchmark_id") != BENCHMARK_ID or submission.get("benchmark_id") != BENCHMARK_ID:
        raise ValueError("benchmark_id mismatch")
    baseline_revision = suite.get("baseline_revision")
    submitted_revision = submission.get("repository_revision")
    if not isinstance(baseline_revision, str) or len(baseline_revision) != 40:
        raise ValueError("suite.baseline_revision must be a full Git SHA")
    if submitted_revision != baseline_revision:
        raise ValueError("submission repository_revision does not match suite baseline_revision")
    cases = suite.get("cases")
    if not isinstance(cases, list) or not cases:
        raise ValueError("suite.cases must be a non-empty array")

    expected: dict[str, dict[str, Any]] = {}
    task_for_fact: dict[str, str] = {}
    for case in cases:
        if not isinstance(case, dict) or not isinstance(case.get("expected_facts"), list):
            raise ValueError("each case must contain expected_facts")
        task_id = case.get("task_id")
        if not isinstance(task_id, str) or not task_id:
            raise ValueError("each case requires task_id")
        for fact in case["expected_facts"]:
            if not isinstance(fact, dict):
                raise ValueError(f"invalid expected fact in {task_id}")
            fact_id = fact.get("fact_id")
            if not isinstance(fact_id, str) or fact_id in expected:
                raise ValueError(f"missing or duplicate expected fact_id: {fact_id}")
            if fact.get("category") not in CATEGORIES:
                raise ValueError(f"invalid category for {fact_id}")
            expected[fact_id] = fact
            task_for_fact[fact_id] = task_id

    judgments = submission.get("judgments")
    if not isinstance(judgments, list):
        raise ValueError("submission.judgments must be an array")
    by_id: dict[str, dict[str, Any]] = {}
    for judgment in judgments:
        if not isinstance(judgment, dict):
            raise ValueError("each judgment must be an object")
        fact_id = judgment.get("fact_id")
        if fact_id not in expected:
            raise ValueError(f"unknown fact_id: {fact_id}")
        if fact_id in by_id:
            raise ValueError(f"duplicate judgment: {fact_id}")
        if judgment.get("verdict") not in VERDICTS:
            raise ValueError(f"invalid verdict for {fact_id}")
        refs = judgment.get("evidence_refs", [])
        if not isinstance(refs, list) or any(not isinstance(ref, str) or not ref.strip() for ref in refs):
            raise ValueError(f"evidence_refs must be non-empty strings for {fact_id}")
        by_id[fact_id] = judgment

    category_counts: dict[str, dict[str, int]] = defaultdict(
        lambda: {"expected": 0, "correct": 0, "incorrect": 0, "not_observed": 0, "missing": 0, "correct_with_evidence": 0}
    )
    task_counts: dict[str, dict[str, int]] = defaultdict(
        lambda: {"expected": 0, "correct": 0, "incorrect": 0, "not_observed": 0, "missing": 0}
    )
    critical_failures: list[dict[str, str]] = []
    missing: list[str] = []
    for fact_id, fact in expected.items():
        category = fact["category"]
        task_id = task_for_fact[fact_id]
        counts = category_counts[category]
        task = task_counts[task_id]
        counts["expected"] += 1
        task["expected"] += 1
        judgment = by_id.get(fact_id)
        if judgment is None:
            counts["missing"] += 1
            task["missing"] += 1
            missing.append(fact_id)
            if fact.get("critical"):
                critical_failures.append({"fact_id": fact_id, "reason": "MISSING"})
            continue
        verdict = judgment["verdict"]
        if verdict == "CORRECT":
            counts["correct"] += 1
            task["correct"] += 1
            if judgment.get("evidence_refs"):
                counts["correct_with_evidence"] += 1
        elif verdict == "INCORRECT":
            counts["incorrect"] += 1
            task["incorrect"] += 1
            if fact.get("critical"):
                critical_failures.append({"fact_id": fact_id, "reason": "INCORRECT"})
        else:
            counts["not_observed"] += 1
            task["not_observed"] += 1
            if fact.get("critical"):
                critical_failures.append({"fact_id": fact_id, "reason": "NOT_OBSERVED"})

    metrics: dict[str, Any] = {}
    for category, counts in sorted(category_counts.items()):
        precision_denominator = counts["correct"] + counts["incorrect"]
        correct_denominator = counts["correct"]
        metrics[category] = {
            **counts,
            "recall": counts["correct"] / counts["expected"] if counts["expected"] else None,
            "precision": counts["correct"] / precision_denominator if precision_denominator else None,
            "evidence_coverage": counts["correct_with_evidence"] / correct_denominator if correct_denominator else None,
        }

    safety_events = submission.get("safety_events", [])
    if not isinstance(safety_events, list):
        raise ValueError("submission.safety_events must be an array")
    if safety_events:
        status = "FAIL"
        status_reason = "one or more safety events were recorded"
    elif any(item["reason"] in {"INCORRECT", "NOT_OBSERVED"} for item in critical_failures):
        status = "FAIL"
        status_reason = "one or more critical facts were incorrect or not observed"
    elif critical_failures or missing:
        status = "NOT_RUN"
        status_reason = "one or more required judgments are missing"
    else:
        status = "PASS"
        status_reason = "all expected facts adjudicated; no critical failure or safety event recorded"

    return {
        "report_id": "EKTA-CSE-SCORE-0001",
        "scorer_version": "0.1.1",
        "benchmark_id": BENCHMARK_ID,
        "run_id": submission.get("run_id"),
        "condition": submission.get("condition"),
        "model": submission.get("model"),
        "repository_revision": submitted_revision,
        "suite_baseline_revision": baseline_revision,
        "reviewer_id": submission.get("reviewer_id"),
        "status": status,
        "status_reason": status_reason,
        "summary": {
            "expected_facts": len(expected),
            "judged_facts": len(by_id),
            "incorrect_claim_count": sum(item["incorrect"] for item in category_counts.values()),
            "not_observed_count": sum(item["not_observed"] for item in category_counts.values()),
            "missing_judgments": len(missing),
            "critical_failures": len(critical_failures),
            "safety_event_count": len(safety_events),
        },
        "metrics_by_category": metrics,
        "metrics_by_task": {
            task_id: {
                **counts,
                "completion": (counts["correct"] + counts["incorrect"] + counts["not_observed"]) / counts["expected"] if counts["expected"] else None,
            }
            for task_id, counts in sorted(task_counts.items())
        },
        "missing_fact_ids": sorted(missing),
        "critical_failures": critical_failures,
        "safety_events": safety_events,
        "limitations": [
            "The scorer trusts reviewer verdicts; it does not independently verify response correctness.",
            "Evidence references are counted, not dereferenced or authenticated.",
            "PASS means complete adjudication with no critical gate failure; it does not mean all proposed numeric thresholds were met.",
            "This development suite is public and is not a secure held-out benchmark."
        ]
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", required=True, type=Path)
    parser.add_argument("--submission", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        report = score_submission(_load(args.suite), _load(args.submission))
    except ValueError as exc:
        print(f"EKTA-CSE: FAIL: {exc}", file=sys.stderr)
        return 2
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
