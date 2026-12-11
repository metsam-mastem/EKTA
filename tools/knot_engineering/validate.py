#!/usr/bin/env python3
"""Read-only structural validator for EKTA KNOT graph documents."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
import sys

NODE_TYPES = {"anchor", "junction", "processor", "gate", "resource", "observer", "source", "sink"}
EDGE_TYPES = {"data_flow", "control_flow", "dependency", "containment", "observation", "resource_binding", "evidence_link"}
ID_RE = re.compile(r"^[A-Z][A-Z0-9_-]+$")


def validate_graph(graph: dict) -> list[str]:
    errors: list[str] = []
    if not isinstance(graph, dict):
        return ["graph must be an object"]
    if graph.get("schema_version") != "0.1.0":
        errors.append("schema_version must equal 0.1.0")
    if graph.get("execution_mode") != "PLAN_ONLY":
        errors.append("execution_mode must be PLAN_ONLY")
    nodes = graph.get("nodes")
    edges = graph.get("edges")
    if not isinstance(nodes, list) or not nodes:
        return errors + ["nodes must be a non-empty array"]
    if not isinstance(edges, list):
        return errors + ["edges must be an array"]
    node_ids: set[str] = set()
    for i, node in enumerate(nodes):
        if not isinstance(node, dict):
            errors.append(f"nodes[{i}] must be an object")
            continue
        node_id = node.get("id")
        if not isinstance(node_id, str) or not ID_RE.fullmatch(node_id):
            errors.append(f"nodes[{i}].id is invalid")
        elif node_id in node_ids:
            errors.append(f"duplicate node id: {node_id}")
        else:
            node_ids.add(node_id)
        if node.get("type") not in NODE_TYPES:
            errors.append(f"nodes[{i}].type is unknown")
    edge_ids: set[str] = set()
    adjacency: dict[str, list[str]] = {n: [] for n in node_ids}
    for i, edge in enumerate(edges):
        if not isinstance(edge, dict):
            errors.append(f"edges[{i}] must be an object")
            continue
        edge_id = edge.get("id")
        if not isinstance(edge_id, str) or not ID_RE.fullmatch(edge_id):
            errors.append(f"edges[{i}].id is invalid")
        elif edge_id in edge_ids:
            errors.append(f"duplicate edge id: {edge_id}")
        else:
            edge_ids.add(edge_id)
        if edge.get("type") not in EDGE_TYPES:
            errors.append(f"edges[{i}].type is unknown")
        src, dst = edge.get("from"), edge.get("to")
        if src not in node_ids or dst not in node_ids:
            errors.append(f"edges[{i}] references an unknown endpoint")
            continue
        adjacency[src].append(dst)
        if edge.get("allow_cycle") and not edge.get("guard"):
            errors.append(f"edges[{i}] allows a cycle without a guard")
    # Reject all directed cycles in this first version. Explicit guarded feedback
    # loops are reserved for a later version and are not yet accepted.
    color = {n: 0 for n in node_ids}
    def visit(node: str) -> bool:
        color[node] = 1
        for nxt in adjacency[node]:
            if color[nxt] == 1:
                return True
            if color[nxt] == 0 and visit(nxt):
                return True
        color[node] = 2
        return False
    if any(color[n] == 0 and visit(n) for n in node_ids):
        errors.append("directed cycle detected; feedback loops are unsupported in v0.1.0")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    args = parser.parse_args()
    try:
        graph = json.loads(args.graph.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    errors = validate_graph(graph)
    if errors:
        print(json.dumps({"status": "FAIL", "errors": errors}, indent=2))
        return 1
    print(json.dumps({"status": "STRUCTURALLY_VALID", "execution_authorized": False, "errors": []}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
