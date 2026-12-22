"""Deterministic, read-only analytics over EKTA canonical records and projections."""
from __future__ import annotations

from collections import Counter, defaultdict
import subprocess
from pathlib import Path
from typing import Any

from .normalization import normalize_label
from .repository import AtlasRepository


def _label_key(value: str) -> str:
    return normalize_label(value)


def _counts(counter: Counter[str]) -> dict[str, int]:
    return {key: counter[key] for key in sorted(counter)}


def _tracked_file_inventory(root: Path) -> dict[str, Any]:
    """Count Git-tracked files without reading their contents."""
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z"],
            check=True,
            capture_output=True,
            timeout=15,
        )
    except (OSError, subprocess.SubprocessError):
        return {
            "status": "UNAVAILABLE",
            "method": "git_ls_files",
            "path_count": None,
            "file_count": None,
            "tracked_directory_path_count": None,
            "total_worktree_bytes": None,
            "by_root": {},
            "by_extension": {},
            "missing_worktree_file_count": None,
        }

    paths = sorted(
        value.decode("utf-8", errors="surrogateescape")
        for value in result.stdout.split(bytes([0]))
        if value
    )
    root_counts: Counter[str] = Counter()
    extension_counts: Counter[str] = Counter()
    total_bytes = 0
    tracked_file_count = 0
    tracked_directory_path_count = 0
    missing_worktree_files = 0
    for relative in paths:
        path = root / relative
        root_counts[relative.split("/", 1)[0] if "/" in relative else "[root]"] += 1
        extension_counts[path.suffix.casefold() or "[no_extension]"] += 1
        try:
            if path.is_file():
                tracked_file_count += 1
                total_bytes += path.stat().st_size
            elif path.is_dir():
                tracked_directory_path_count += 1
            else:
                missing_worktree_files += 1
        except OSError:
            missing_worktree_files += 1
    return {
        "status": "AVAILABLE",
        "method": "git_ls_files",
        "path_count": len(paths),
        "file_count": tracked_file_count,
        "tracked_directory_path_count": tracked_directory_path_count,
        "total_worktree_bytes": total_bytes,
        "by_root": _counts(root_counts),
        "by_extension": _counts(extension_counts),
        "missing_worktree_file_count": missing_worktree_files,
        "note": "Git-tracked paths only; generated and untracked files are excluded.",
    }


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
    edge_source_ids = {edge.get("source") for edge in edges if edge.get("source")}
    edge_target_ids = {edge.get("target") for edge in edges if edge.get("target")}
    dangling_source_ids = sorted(edge_source_ids - node_ids)
    dangling_target_ids = sorted(edge_target_ids - node_ids)
    node_id_counts = Counter(
        node.get("id") for node in graph.get("nodes", []) if node.get("id")
    )
    duplicate_node_ids = sorted(
        identifier for identifier, count in node_id_counts.items() if count > 1
    )
    invalid_predicate_count = sum(not edge.get("predicate_valid", True) for edge in edges)
    resolved_edge_count = sum(
        edge.get("target_resolution") == "resolved" and edge.get("predicate_valid", True)
        for edge in edges
    )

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
    concept_id_counts = Counter(record.id for record in repository.records)
    duplicate_concept_ids = sorted(
        identifier for identifier, count in concept_id_counts.items() if count > 1
    )
    tracked_inventory = _tracked_file_inventory(repository.root)
    concept_count = len(repository.records)
    edge_count = len(edges)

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
            "tracked_path_count": tracked_inventory["path_count"],
            "tracked_file_count": tracked_inventory["file_count"],
            "tracked_directory_path_count": tracked_inventory["tracked_directory_path_count"],
            "tracked_worktree_bytes": tracked_inventory["total_worktree_bytes"],
            "duplicate_concept_id_count": len(duplicate_concept_ids),
            "dangling_graph_source_count": len(dangling_source_ids),
            "dangling_graph_target_count": len(dangling_target_ids),
        },
        "taxonomy": {
            "territory_count": len(territories),
            "domain_count": len(domains),
            "layer_count": len(layers),
            "knowledge_type_count": len(knowledge_types),
            "relation_predicate_count": len(repository.relations),
            "domains_without_territory": unmapped_domains,
            "concept_domain_classification_rate": (
                round((concept_count - unclassified_domain_count) / concept_count, 4)
                if concept_count else 1.0
            ),
            "concept_layer_classification_rate": (
                round((concept_count - unclassified_layer_count) / concept_count, 4)
                if concept_count else 1.0
            ),
            "concept_knowledge_type_classification_rate": (
                round((concept_count - unclassified_type_count) / concept_count, 4)
                if concept_count else 1.0
            ),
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
            "duplicate_node_ids": duplicate_node_ids,
            "duplicate_concept_ids": duplicate_concept_ids,
            "dangling_source_ids": dangling_source_ids,
            "dangling_target_ids": dangling_target_ids,
            "edge_resolution_rate": (
                round(resolved_edge_count / edge_count, 4) if edge_count else 1.0
            ),
            "edge_provenance_completeness_rate": (
                round((edge_count - missing_edge_source) / edge_count, 4)
                if edge_count else 1.0
            ),
            "invalid_predicate_count_recomputed": invalid_predicate_count,
        },
        "repository_inventory": tracked_inventory,
    }
