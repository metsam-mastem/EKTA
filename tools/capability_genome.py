#!/usr/bin/env python3
"""Build a read-only, revision-bound graph from EKTA's canonical capability registries."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path, PurePosixPath
from typing import Any

import yaml

GENERATOR_VERSION = "0.1.0"
SOURCE_FILES = {
    "agents": "orchestration/agents.yml",
    "plugins": "orchestration/plugins.yml",
    "engines": "orchestration/processing-engines.yml",
    "execution": "execution-lab/execution-capabilities.json",
    "enablement": "enablement/registry.yml",
}


class GenomeError(RuntimeError):
    """Raised when a source revision or canonical registry cannot be read."""


def _git(root: Path, *args: str) -> bytes:
    try:
        result = subprocess.run(
            ["git", *args], cwd=root, check=True, capture_output=True
        )
    except FileNotFoundError as exc:
        raise GenomeError("Git executable is not available") from exc
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", errors="replace").strip()
        raise GenomeError(detail or f"Git command failed: {' '.join(args)}") from exc
    return result.stdout


def _resolve_revision(root: Path, revision: str) -> str:
    return _git(root, "rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}").decode("ascii").strip()


def _read_at(root: Path, revision: str, relative: str) -> str:
    try:
        return _git(root, "show", f"{revision}:{relative}").decode("utf-8")
    except UnicodeDecodeError as exc:
        raise GenomeError(f"canonical registry is not UTF-8 text: {relative}") from exc


def _load_yaml_or_json(raw: str, path: str) -> Any:
    try:
        if path.endswith(".json"):
            return json.loads(raw)
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return yaml.safe_load(raw)
    except (json.JSONDecodeError, yaml.YAMLError) as exc:
        raise GenomeError(f"cannot parse {path}: {exc}") from exc


def _require_list(data: Any, key: str, path: str) -> list[dict[str, Any]]:
    value = data.get(key) if isinstance(data, dict) else None
    if not isinstance(value, list):
        raise GenomeError(f"{path}: expected '{key}' to be a list")
    return [item for item in value if isinstance(item, dict)]


def _artifact_exists(root: Path, revision: str, path: str) -> bool:
    if not path or path.startswith("/") or ".." in PurePosixPath(path).parts:
        return False
    result = subprocess.run(
        ["git", "cat-file", "-e", f"{revision}:{path}"],
        cwd=root,
        capture_output=True,
    )
    return result.returncode == 0


def build_genome(repo_root: Path, revision: str = "HEAD") -> dict[str, Any]:
    """Build deterministic graph from canonical registry files at an exact Git commit."""
    root = Path(repo_root).resolve()
    if not root.is_dir():
        raise GenomeError(f"repository root is not a directory: {root}")
    resolved = _resolve_revision(root, revision)
    sources = {
        key: _load_yaml_or_json(_read_at(root, resolved, path), path)
        for key, path in SOURCE_FILES.items()
    }

    nodes: dict[str, dict[str, Any]] = {}
    edges: dict[str, dict[str, Any]] = {}
    unresolved: list[dict[str, str]] = []

    def add_node(node_id: str, node_type: str, label: str, source_path: str, **attrs: Any) -> None:
        nodes[node_id] = {
            "id": node_id,
            "type": node_type,
            "label": label,
            "source_path": source_path,
            **{key: value for key, value in attrs.items() if value is not None},
        }

    def add_edge(source: str, relation: str, target: str, target_exists: bool, source_path: str) -> None:
        edge_id = f"{source}|{relation}|{target}"
        edges[edge_id] = {
            "id": edge_id,
            "source": source,
            "relation": relation,
            "target": target,
            "resolution": "resolved" if target_exists else "unresolved",
            "source_path": source_path,
        }
        if not target_exists:
            unresolved.append({
                "source": source,
                "relation": relation,
                "target": target,
                "source_path": source_path,
            })

    def add_artifact_ref(source_id: str, relation: str, path: str, source_path: str) -> None:
        artifact_id = f"artifact:{path}"
        exists = _artifact_exists(root, resolved, path)
        if artifact_id not in nodes:
            add_node(artifact_id, "repository_artifact", path, path, exists_at_revision=exists)
        add_edge(source_id, relation, artifact_id, exists, source_path)

    agent_path = SOURCE_FILES["agents"]
    for item in _require_list(sources["agents"], "agents", agent_path):
        key = str(item.get("agent_id", "")).strip()
        if not key:
            continue
        node_id = f"agent:{key}"
        add_node(node_id, "agent_profile", item.get("name", key), agent_path,
                 canonical_id=key, version=item.get("version"), status=item.get("status"),
                 autonomy_mode=item.get("autonomy_mode"), capabilities=item.get("capabilities", []))
        role = str(item.get("role", "")).strip()
        if role:
            role_id = f"role:{role}"
            if role_id not in nodes:
                add_node(role_id, "role_projection", role, agent_path, derived_from_agent_profiles=True)
            add_edge(node_id, "assigned_role", role_id, True, agent_path)
        for dependency in item.get("plugin_dependencies", []) or []:
            target = f"plugin:{dependency}"
            add_edge(node_id, "depends_on", target, target in {
                f"plugin:{p.get('plugin_id')}" for p in _require_list(sources["plugins"], "plugins", SOURCE_FILES["plugins"])
            }, agent_path)
        for field in ("input_contract", "output_contract"):
            path = item.get(field)
            if isinstance(path, str) and path:
                add_artifact_ref(node_id, "uses_contract", path, agent_path)

    plugin_path = SOURCE_FILES["plugins"]
    plugin_items = _require_list(sources["plugins"], "plugins", plugin_path)
    plugin_ids = {str(item.get("plugin_id")) for item in plugin_items if item.get("plugin_id")}
    for item in plugin_items:
        key = str(item.get("plugin_id", "")).strip()
        if not key:
            continue
        node_id = f"plugin:{key}"
        add_node(node_id, "plugin_adapter", item.get("name", key), plugin_path,
                 canonical_id=key, version=item.get("version"), status=item.get("status"),
                 execution_mode=item.get("execution_mode"), capabilities=item.get("capabilities", []),
                 permissions=item.get("permissions", []), license=item.get("license"))
        for dependency in item.get("dependencies", []) or []:
            add_edge(node_id, "depends_on", f"plugin:{dependency}", str(dependency) in plugin_ids, plugin_path)

    engine_path = SOURCE_FILES["engines"]
    engine_items = _require_list(sources["engines"], "engines", engine_path)
    engine_ids = {str(item.get("engine_id")) for item in engine_items if item.get("engine_id")}
    for item in engine_items:
        key = str(item.get("engine_id", "")).strip()
        if not key:
            continue
        node_id = f"engine:{key}"
        implementation = item.get("implementation") if isinstance(item.get("implementation"), dict) else {}
        add_node(node_id, "processing_engine", item.get("name", key), engine_path,
                 canonical_id=key, version=item.get("version"), maturity=item.get("maturity"),
                 implementation_status=implementation.get("status"), domains=item.get("domains", []),
                 inputs=item.get("inputs", []), outputs=item.get("outputs", []))
        for dependency in item.get("dependencies", []) or []:
            add_edge(node_id, "depends_on", f"engine:{dependency}", str(dependency) in engine_ids, engine_path)
        for module in implementation.get("modules", []) or []:
            if isinstance(module, str):
                add_artifact_ref(node_id, "implemented_by", module, engine_path)

    execution_path = SOURCE_FILES["execution"]
    for item in _require_list(sources["execution"], "entries", execution_path):
        key = str(item.get("id", "")).strip()
        if not key:
            continue
        node_id = f"execution_capability:{key}"
        add_node(node_id, "executable_capability", item.get("title", key), execution_path,
                 canonical_id=key, status=item.get("status"),
                 verification_status=(item.get("verification") or {}).get("status")
                 if isinstance(item.get("verification"), dict) else None,
                 execution_mode=item.get("execution_mode"))
        implementation = item.get("implementation")
        if isinstance(implementation, str) and implementation:
            add_artifact_ref(node_id, "implemented_by", implementation, execution_path)

    enablement_path = SOURCE_FILES["enablement"]
    for item in _require_list(sources["enablement"], "components", enablement_path):
        key = str(item.get("id", "")).strip()
        if not key:
            continue
        node_id = f"enablement_capability:{key}"
        add_node(node_id, "enablement_capability", item.get("name", key), enablement_path,
                 canonical_id=key, status=item.get("status"), owner=item.get("owner"),
                 authority=item.get("authority"))
        for path in item.get("canonical_paths", []) or []:
            if isinstance(path, str):
                add_artifact_ref(node_id, "documented_by", path, enablement_path)

    node_values = sorted(nodes.values(), key=lambda item: item["id"])
    edge_values = sorted(edges.values(), key=lambda item: item["id"])
    summary = {
        "node_count": len(node_values),
        "edge_count": len(edge_values),
        "resolved_edge_count": sum(edge["resolution"] == "resolved" for edge in edge_values),
        "unresolved_edge_count": sum(edge["resolution"] == "unresolved" for edge in edge_values),
        "agent_profile_count": sum(node["type"] == "agent_profile" for node in node_values),
        "role_projection_count": sum(node["type"] == "role_projection" for node in node_values),
        "plugin_count": sum(node["type"] == "plugin_adapter" for node in node_values),
        "processing_engine_count": sum(node["type"] == "processing_engine" for node in node_values),
        "execution_capability_count": sum(node["type"] == "executable_capability" for node in node_values),
        "enablement_capability_count": sum(node["type"] == "enablement_capability" for node in node_values),
        "skill_registry_status": "NOT_REGISTERED",
        "unresolved_reference_count": len(unresolved),
    }
    return {
        "genome_id": "EKTA-CAPABILITY-GENOME-0001",
        "generator_version": GENERATOR_VERSION,
        "source_revision": resolved,
        "scope": "canonical_registry_projection_read_only",
        "content_scanned": True,
        "canonical_sources": SOURCE_FILES,
        "summary": summary,
        "nodes": node_values,
        "edges": edge_values,
        "unresolved_references": sorted(unresolved, key=lambda item: (item["source"], item["relation"], item["target"])),
        "limitations": [
            "This is a derived graph; canonical identities remain in their owning registries.",
            "Role nodes are projections from agent profile role fields, not a separate role registry.",
            "No canonical Skill registry is present in the selected source set; skills are not inferred from arbitrary documents.",
            "File references establish repository-path presence, not runtime availability or successful execution.",
            "Registration, implementation, authorization, verification and production readiness are independent states.",
            "The graph does not infer semantic compatibility, security approval, license clearance or runtime reachability.",
        ],
    }


def render_markdown(genome: dict[str, Any]) -> str:
    summary = genome["summary"]
    lines = [
        "# EKTA Capability Genome",
        "",
        f"- Source revision: `{genome['source_revision']}`",
        f"- Generator: `{genome['generator_version']}`",
        f"- Scope: `{genome['scope']}`",
        f"- Nodes: **{summary['node_count']}**",
        f"- Edges: **{summary['edge_count']}**",
        f"- Resolved references: **{summary['resolved_edge_count']}**",
        f"- Unresolved references: **{summary['unresolved_reference_count']}**",
        f"- Skill registry: **{summary['skill_registry_status']}**",
        "",
        "## Node classes",
        "",
        "| Class | Count |",
        "|---|---:|",
    ]
    for key in ("agent_profile_count", "role_projection_count", "plugin_count",
                "processing_engine_count", "execution_capability_count", "enablement_capability_count"):
        lines.append(f"| {key.replace('_count', '').replace('_', ' ').title()} | {summary[key]} |")
    lines.extend(["", "## Unresolved references", ""])
    if genome["unresolved_references"]:
        lines.extend(
            f"- `{item['source']}` — {item['relation']} → `{item['target']}` (source: `{item['source_path']}`)"
            for item in genome["unresolved_references"]
        )
    else:
        lines.append("None.")
    lines.extend(["", "## Limitations", ""])
    lines.extend(f"- {item}" for item in genome["limitations"])
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--output", type=Path, help="optional output file; stdout is the default")
    args = parser.parse_args()
    try:
        genome = build_genome(args.root, args.revision)
    except GenomeError as exc:
        print(f"Capability genome: FAIL: {exc}", file=sys.stderr)
        return 2
    rendered = (
        json.dumps(genome, ensure_ascii=False, indent=2) + "\n"
        if args.format == "json" else render_markdown(genome)
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Capability genome written to {args.output}")
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
