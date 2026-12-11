"""Deterministic, read-only analytics over EKTA canonical records and projections."""
from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from .normalization import normalize_label
from .repository import AtlasRepository


def _label_key(value: str) -> str:
    return normalize_label(value)


def _counts(counter: Counter[str]) -> dict[str, int]:
    return {key: counter[key] for key in sorted(counter)}


def analyze_repository(root: Path, source_revision: str | None = None) -> dict[str, Any]:
    """Build an explainable snapshot; never mutate canonical files or derived indexes."""
    repository = AtlasRepository(Path(root))
    taxonomy = repository.taxonomy()
    domain_items = taxonomy["domains"].get("domains", [])
    layer_items = taxonomy["layers"].get("layers", [])
    territory_items = taxonomy["territories"].get("territories", [])
    knowledge_types = taxonomy["knowledge_types"].get("knowledge_types", [])

    domains = sorted(
        item["id"] for item in domain_items
        if isinstance(item, dict) and isinstance(item.get("id"), str)
    )
    layers = sorted(
        item["id"] for item in layer_items
        if isinstance(item, dict) and isinstance(item.get("id"), str)
    )
    territories = sorted(
        item["id"] for item in territory_items
        if isinstance(item, dict) and isinstance(item.get("id"), str)
    )

    domain_counts: Counter[str] = Counter()
    layer_counts: Counter[str] = Counter()
    type_counts: Counter[str] = Counter()
    status_counts: Counter[str] = Counter()
    territory_counts: Counter[str] = Counter()
    alias_index: dict[str, set[str]] = defaultdict(set)

    for record in repository.records:
        domain_counts.update(set(record.domains))
        layer_counts.update(set(record.layers))
        type_counts.update(set(record.knowledge_types))
        status_counts.update([record.status])
        record_territories = {
            territory_id
            for domain_id in record.domains
            for territory_id in repository.domain_to_territories.get(domain_id, set())
        }
        territory_counts.update(record_territories)
        for label in (record.canonical_name, *record.aliases, record.id):
            normalized = _label_key(label)
            if normalized:
                alias_index[normalized].add(record.id)

    alias_collisions = [
        {"normalized_label": label, "candidate_ids": sorted(ids)}
        for label, ids in sorted(alias_index.items())
        if len(ids) > 1
    ]

    graph = repository.graph_data
    edges = graph.get("edges", [])
    node_ids = {node["id"] for node in graph.get("nodes", []) if node.get("id")}
    connected_ids = {
        identifier
        for edge in edges
        for identifier in (edge.get("source"), edge.get("target"))
        if identifier
    }
    isolated_ids = sorted(node_ids - connected_ids)
    self_loops = [
        edge.get("id") for edge in edges
        if edge.get("source") and edge.get("source") == edge.get("target")
    ]
    duplicate_edge_ids = sorted(
        identifier for identifier, count in Counter(
            edge.get("id") for edge in edges if edge.get("id")
        ).items() if count > 1
    )
    relation_counts = Counter(edge.get("predicate", "") for edge in edges)
    missing_edge_source = sum(not edge.get("source_file") for edge in edges)

    document_kind_counts = Counter(document.kind for document in repository.documents)
    document_root_counts = Counter(
        document.source_file.split("/", 1)[0]
        for document in repository.documents
        if document.source_file
    )
    unmapped_domains = sorted(set(domains) - set(repository.domain_to_territories))
    unclassified_domain_count = sum(not record.domains for record in repository.records)
    unclassified_layer_count = sum(not record.layers for record in repository.records)
    unclassified_type_count = sum(not record.knowledge_types for record in repository.records)

    return {
        "schema_version": 1,
        "generator": "ekta-runtime-analytics",
        "source_revision": source_revision,
        "summary": {
            "concept_count": len(repository.records),
            "indexed_document_count": len(repository.documents),
            "searchable_item_count": len(repository.records) + len(repository.documents),
            "graph_node_count": len(graph.get("nodes", [])),
            "graph_edge_count": len(edges),
            "alias_collision_count": len(alias_collisions),
            "unmapped_domain_count": len(unmapped_domains),
            "isolated_graph_node_count": len(isolated_ids),
        },
        "taxonomy": {
            "territory_count": len(territories),
            "domain_count": len(domains),
            "layer_count": len(layers),
            "knowledge_type_count": len(knowledge_types),
            "relation_predicate_count": len(repository.relations),
            "domains_without_territory": unmapped_domains,
        },
        "concept_coverage": {
            "by_domain": {domain: domain_counts[domain] for domain in domains},
            "by_layer": {layer: layer_counts[layer] for layer in layers},
            "by_territory": {territory: territory_counts[territory] for territory in territories},
            "by_knowledge_type": _counts(type_counts),
            "by_status": _counts(status_counts),
            "without_domain_count": unclassified_domain_count,
            "without_layer_count": unclassified_layer_count,
            "without_knowledge_type_count": unclassified_type_count,
        },
        "document_coverage": {
            "by_kind": _counts(document_kind_counts),
            "by_root": _counts(document_root_counts),
            "coverage_note": (
                "Counts represent the current selective document index plus the separate "
                "canonical concept collection; they are not a full tracked-file inventory."
            ),
        },
        "graph_integrity": {
            **graph.get("summary", {}),
            "relation_count_by_predicate": _counts(relation_counts),
            "isolated_node_ids": isolated_ids,
            "self_loop_edge_ids": self_loops,
            "duplicate_edge_ids": duplicate_edge_ids,
            "edges_missing_source_file_count": missing_edge_source,
            "alias_collisions": alias_collisions,
        },
    }
