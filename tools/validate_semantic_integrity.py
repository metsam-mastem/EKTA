#!/usr/bin/env python3
"""Audit canonical concept identity and typed semantic relationships.

This is a read-only validator over the existing EKTA concept graph. It does
not introduce a second ontology, mutate records, allocate IDs, or promote
unresolved relationships.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from ekta_runtime.content import load_concepts, load_yaml_file  # noqa: E402
from ekta_runtime.graph import extract_relationships  # noqa: E402


def semantic_key(value: str) -> str:
    """Normalize presentation variants for comparison, never for identity."""
    value = unicodedata.normalize("NFKC", value).casefold()
    value = value.replace("ي", "ی").replace("ى", "ی").replace("ك", "ک")
    return re.sub(r"\s+", " ", value).strip()


def audit_records(records: Iterable[Any], relation_registry: set[str]) -> dict[str, Any]:
    records = list(records)
    errors: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []
    ids: dict[str, list[str]] = defaultdict(list)
    labels: dict[str, set[str]] = defaultdict(set)
    label_sources: dict[str, list[str]] = defaultdict(list)

    for record in records:
        source_file = str(getattr(record, "source_file", ""))
        record_id = str(getattr(record, "id", ""))
        ids[record_id].append(source_file)
        for label in (record_id, getattr(record, "canonical_name", ""), *getattr(record, "aliases", ())):
            key = semantic_key(str(label))
            if key:
                labels[key].add(record_id)
                label_sources[key].append(source_file)

    for record_id, paths in sorted(ids.items()):
        if not record_id or len(paths) > 1:
            errors.append({
                "code": "DUPLICATE_OR_EMPTY_CONCEPT_ID",
                "subject": record_id or "(empty)",
                "detail": ", ".join(sorted(paths)),
            })

    ambiguous_labels = {
        label: sorted(record_ids)
        for label, record_ids in sorted(labels.items())
        if len(record_ids) > 1
    }
    for label, record_ids in ambiguous_labels.items():
        warnings.append({
            "code": "AMBIGUOUS_CANONICAL_LABEL",
            "subject": label,
            "detail": "label maps to: " + ", ".join(record_ids),
        })

    edge_count = 0
    resolved_count = 0
    unresolved_count = 0
    ambiguous_edge_count = 0
    invalid_predicate_count = 0
    self_reference_count = 0

    for record in records:
        source_id = str(getattr(record, "id", ""))
        source_file = str(getattr(record, "source_file", ""))
        for predicate, target_label in extract_relationships(str(getattr(record, "body", ""))):
            edge_count += 1
            if predicate not in relation_registry:
                invalid_predicate_count += 1
                errors.append({
                    "code": "UNKNOWN_RELATION_PREDICATE",
                    "subject": source_id,
                    "detail": f"{predicate} -> {target_label} ({source_file})",
                })
                continue
            target_key = semantic_key(target_label.strip().strip("`'").strip(chr(34)))
            candidates = labels.get(target_key, set())
            if not candidates:
                unresolved_count += 1
                warnings.append({
                    "code": "UNRESOLVED_RELATION_TARGET",
                    "subject": source_id,
                    "detail": f"{predicate} -> {target_label} ({source_file})",
                })
            elif len(candidates) > 1:
                ambiguous_edge_count += 1
                warnings.append({
                    "code": "AMBIGUOUS_RELATION_TARGET",
                    "subject": source_id,
                    "detail": f"{predicate} -> {target_label}; candidates: {', '.join(sorted(candidates))}",
                })
            else:
                target_id = next(iter(candidates))
                resolved_count += 1
                if target_id == source_id:
                    self_reference_count += 1
                    warnings.append({
                        "code": "SELF_REFERENTIAL_RELATION",
                        "subject": source_id,
                        "detail": f"{predicate} -> {target_label} ({source_file})",
                    })

    return {
        "scope": "encyclopedia/concepts/*.md",
        "concept_count": len(records),
        "unique_concept_ids": len(ids),
        "edge_count": edge_count,
        "resolved_edge_count": resolved_count,
        "unresolved_edge_count": unresolved_count,
        "ambiguous_label_count": len(ambiguous_labels),
        "ambiguous_edge_count": ambiguous_edge_count,
        "invalid_predicate_count": invalid_predicate_count,
        "self_reference_count": self_reference_count,
        "errors": errors,
        "warnings": warnings,
        "result": "FAIL" if errors else ("PASS_WITH_WARNINGS" if warnings else "PASS"),
    }


def validate(root: Path = ROOT) -> dict[str, Any]:
    records = load_concepts(root)
    registry = load_yaml_file(root / "taxonomy" / "relations.yml")
    return audit_records(records, set(registry.get("relations", [])))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="optional JSON report destination")
    args = parser.parse_args()
    report = validate()
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
