"""Build a typed, traceable graph from canonical concept records."""
from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

from .content import ConceptRecord

RELATION_LINE = re.compile(r"^\s*-\s*([A-Z][A-Z0-9_]*):\s*(.+?)\s*$")


def _key(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip()).casefold()


def extract_relationships(body: str) -> list[tuple[str, str]]:
    in_section = False
    found: list[tuple[str, str]] = []
    for line in body.splitlines():
        heading = line.strip()
        if heading.startswith("#"):
            in_section = heading.casefold() in {"## relationships", "## relationships and links"}
            continue
        if not in_section:
            continue
        match = RELATION_LINE.match(line)
        if match:
            found.append((match.group(1), match.group(2).strip().strip("`'\\\\")))
    return found


def build_graph(records: list[ConceptRecord], relation_registry: set[str]) -> dict[str, Any]:
    # Preserve all identities for a normalized label; never silently choose
    # the last record when aliases collide.
    by_name: dict[str, set[str]] = defaultdict(set)
    for record in records:
        for label in (record.canonical_name, *record.aliases, record.id):
            normalized = _key(label)
            if normalized:
                by_name[normalized].add(record.id)

    nodes = [{
        "id": item.id,
        "label": item.canonical_name,
        "status": item.status,
        "revision": item.revision,
        "domains": list(item.domains),
        "layers": list(item.layers),
        "knowledge_types": list(item.knowledge_types),
        "source_file": item.source_file,
    } for item in records]

    edges: list[dict[str, Any]] = []
    for record in records:
        for predicate, target_label in extract_relationships(record.body):
            candidates = sorted(by_name.get(_key(target_label), set()))
            target_id = candidates[0] if len(candidates) == 1 else None
            predicate_valid = predicate in relation_registry
            target_resolution = (
                "resolved" if len(candidates) == 1 else
                "ambiguous" if len(candidates) > 1 else
                "unresolved"
            )
            status = (
                "invalid_predicate" if not predicate_valid else
                "ambiguous_target" if target_resolution == "ambiguous" else
                "unresolved_target" if target_resolution == "unresolved" else
                "resolved"
            )
            edges.append({
                "id": f"{record.id}:{predicate}:{target_id or _key(target_label)}",
                "source": record.id,
                "predicate": predicate,
                "predicate_valid": predicate_valid,
                "target": target_id,
                "target_label": target_label,
                "target_resolution": target_resolution,
                "candidate_target_ids": candidates,
                "status": status,
                "source_file": record.source_file,
            })

    status_counts = {
        status: sum(edge["status"] == status for edge in edges)
        for status in ("resolved", "unresolved_target", "ambiguous_target", "invalid_predicate")
    }
    return {
        "schema_version": 1,
        "generator": "ekta-runtime",
        "nodes": nodes,
        "edges": edges,
        "summary": {
            "node_count": len(nodes),
            "edge_count": len(edges),
            "resolved_edge_count": sum(
                edge["target_resolution"] == "resolved" and edge["predicate_valid"]
                for edge in edges
            ),
            "unresolved_edge_count": sum(
                edge["target_resolution"] == "unresolved" for edge in edges
            ),
            "ambiguous_edge_count": sum(
                edge["target_resolution"] == "ambiguous" for edge in edges
            ),
            "invalid_predicate_count": sum(
                not edge["predicate_valid"] for edge in edges
            ),
        },
    }
