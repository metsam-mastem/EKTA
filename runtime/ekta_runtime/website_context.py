"""Read-only, deterministic atlas selection for the UAPGE Website profile."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


BASELINE_ATLAS_IDS = (
    "EKTA-ATL-000001",  # EKTA taxonomy, stable identifiers and provenance
    "EKTA-ATL-000002",  # Universal Knowledge Atlas
    "EKTA-ATL-000009",  # Software Intelligence
    "EKTA-ATL-000011",  # Applied Systems Engineering
    "EKTA-ATL-000018",  # Typography and Type Engineering
    "EKTA-ATL-000022",  # Artifact Engineering and Delivery
)
ALLOWED_RELATION_TYPES = {"COMPLEMENTS", "INTEGRATES_WITH"}
EXCLUDED_STATUSES = {"DEPRECATED", "BLOCKED", "UNKNOWN", "REQUESTED"}


def _normalize_tag(value: str) -> str:
    value = str(value).strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")


def _brief_tags(brief: dict[str, Any], known_tags: set[str]) -> set[str]:
    requested = {_normalize_tag(tag) for tag in brief.get("topic_tags", []) if _normalize_tag(tag)}
    if requested:
        return requested

    app_type = brief.get("app_type", "")
    type_tags = {
        "website": {"web"},
        "web_app": {"web", "software"},
        "pwa": {"web", "software"},
        "android_app": {"android", "mobile"},
        "ios_app": {"mobile"},
        "desktop_app": {"desktop", "software"},
        "api_service": {"software", "api"},
        "cross_platform": {"software"},
    }
    requested.update(type_tags.get(app_type, set()))

    text = " ".join([
        str(brief.get("name", "")),
        str(brief.get("description", "")),
        " ".join(str(item) for item in brief.get("features", [])),
    ]).lower()
    normalized_text = _normalize_tag(text)
    padded_text = f"-{normalized_text}-"
    for tag in known_tags:
        if f"-{tag}-" in padded_text:
            requested.add(tag)
    return requested


def resolve_website_context(
    brief: dict[str, Any],
    repository_root: Path,
    *,
    max_hops: int = 1,
) -> dict[str, Any]:
    """Resolve canonical atlas references without modifying files or fetching the network."""
    if not isinstance(brief, dict):
        raise ValueError("brief must be an object")
    if not isinstance(max_hops, int) or max_hops < 0 or max_hops > 2:
        raise ValueError("max_hops must be an integer between 0 and 2")

    # Import lazily to avoid coupling the generic brief schema to the website resolver.
    from .uapge import validate_brief

    errors = validate_brief(brief)
    if errors:
        raise ValueError("Invalid UAPGE brief: " + "; ".join(errors))

    root = Path(repository_root).expanduser().resolve()
    atlas_path = root / "registry" / "atlases.json"
    relation_path = root / "registry" / "relations.json"
    try:
        registry = json.loads(atlas_path.read_text(encoding="utf-8"))
        relation_registry = json.loads(relation_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Unable to read canonical atlas registries: {exc}") from exc

    entries = registry.get("entries", [])
    by_id = {entry.get("atlas_id"): entry for entry in entries if entry.get("atlas_id")}
    if len(by_id) != len(entries):
        raise ValueError("Atlas registry contains missing or duplicate atlas IDs")

    active = {
        atlas_id: entry
        for atlas_id, entry in by_id.items()
        if entry.get("status") not in EXCLUDED_STATUSES
    }
    known_tags = {
        tag
        for entry in active.values()
        for tag in entry.get("routing_tags", [])
    }
    requested_tags = _brief_tags(brief, known_tags)
    unresolved_tags = sorted(requested_tags - known_tags)

    matched: dict[str, set[str]] = {}
    for atlas_id, entry in active.items():
        overlap = requested_tags.intersection(entry.get("routing_tags", []))
        if overlap:
            matched[atlas_id] = set(overlap)

    selected: dict[str, dict[str, Any]] = {}
    for atlas_id in BASELINE_ATLAS_IDS:
        if atlas_id in active:
            selected[atlas_id] = {"reason": "baseline", "matched_tags": []}
    for atlas_id, overlap in matched.items():
        selected[atlas_id] = {"reason": "topic_match", "matched_tags": sorted(overlap)}

    relations = relation_registry.get("relations", [])
    frontier = set(matched)
    visited = set(frontier)
    for _ in range(max_hops):
        next_frontier: set[str] = set()
        for edge in relations:
            if edge.get("status") in EXCLUDED_STATUSES:
                continue
            if edge.get("type") not in ALLOWED_RELATION_TYPES:
                continue
            source, target = edge.get("from"), edge.get("to")
            if source in frontier and target in active and target not in visited:
                selected[target] = {
                    "reason": f"related_to:{source}:{edge['type']}",
                    "matched_tags": [],
                }
                next_frontier.add(target)
            if target in frontier and source in active and source not in visited:
                selected[source] = {
                    "reason": f"related_to:{target}:{edge['type']}",
                    "matched_tags": [],
                }
                next_frontier.add(source)
        visited.update(next_frontier)
        frontier = next_frontier

    def sort_key(atlas_id: str) -> int:
        try:
            return int(atlas_id.rsplit("-", 1)[1])
        except (ValueError, IndexError):
            return 0

    selected_ids = sorted(selected, key=sort_key)
    selected_set = set(selected_ids)
    atlas_records = []
    for atlas_id in selected_ids:
        entry = active[atlas_id]
        document = entry.get("entry_document")
        if not document or not (root / document).is_file():
            raise ValueError(f"Atlas entry document is missing: {atlas_id} -> {document}")
        atlas_records.append({
            "atlas_id": atlas_id,
            "name": entry.get("name"),
            "status": entry.get("status"),
            "entry_document": document,
            "routing_tags": entry.get("routing_tags", []),
            "matched_tags": selected[atlas_id]["matched_tags"],
            "selection_reason": selected[atlas_id]["reason"],
            "evidence": entry.get("evidence", []),
        })

    selected_relations = [
        edge for edge in relations
        if edge.get("from") in selected_set
        and edge.get("to") in selected_set
        and edge.get("status") not in EXCLUDED_STATUSES
    ]
    return {
        "schema_version": "1.0",
        "profile_id": "uapge.profile.website",
        "project_id": brief.get("project_id"),
        "read_only": True,
        "registry_version": registry.get("registry_version"),
        "relations_version": relation_registry.get("registry_version"),
        "requested_tags": sorted(requested_tags),
        "unresolved_tags": unresolved_tags,
        "selected_atlas_ids": selected_ids,
        "atlases": atlas_records,
        "relations": selected_relations,
        "policy": {
            "baseline_atlas_ids": [atlas_id for atlas_id in BASELINE_ATLAS_IDS if atlas_id in active],
            "max_hops": max_hops,
            "allowed_relation_types": sorted(ALLOWED_RELATION_TYPES),
            "excluded_statuses": sorted(EXCLUDED_STATUSES),
            "content_copied": False,
            "network_access": False,
        },
        "source_refs": ["registry/atlases.json", "registry/relations.json"],
    }
