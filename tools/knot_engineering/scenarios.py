"""Deterministic, read-only failure propagation analysis for KNOT graphs."""
from __future__ import annotations

from collections import deque
from typing import Any


def simulate_failure_scenario(graph: dict[str, Any], scenario: dict[str, Any]) -> dict[str, Any]:
    """Analyze structural reachability after declared node/edge failures.

    This is a deterministic graph analysis, not a reliability model or executor.
    The input graph must satisfy the KNOT structural contract.
    """
    if not isinstance(graph, dict):
        raise ValueError("graph must be an object")
    nodes = graph.get("nodes")
    edges = graph.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        raise ValueError("graph nodes and edges must be arrays")
    if not isinstance(scenario, dict):
        raise ValueError("scenario must be an object")

    node_ids = [node.get("id") for node in nodes if isinstance(node, dict)]
    if len(node_ids) != len(nodes) or any(not isinstance(node_id, str) for node_id in node_ids):
        raise ValueError("every node must have a string id")
    if len(set(node_ids)) != len(node_ids):
        raise ValueError("node ids must be unique")

    edge_ids = [edge.get("id") for edge in edges if isinstance(edge, dict)]
    if len(edge_ids) != len(edges) or any(not isinstance(edge_id, str) for edge_id in edge_ids):
        raise ValueError("every edge must have a string id")
    if len(set(edge_ids)) != len(edge_ids):
        raise ValueError("edge ids must be unique")

    node_set, edge_set = set(node_ids), set(edge_ids)
    for edge in edges:
        source, target = edge.get("from"), edge.get("to")
        if not isinstance(source, str) or not isinstance(target, str):
            raise ValueError(f"edge {edge['id']} endpoints must be strings")
        if source not in node_set or target not in node_set:
            raise ValueError(f"edge {edge['id']} references an unknown endpoint")

    failed_nodes = scenario.get("failed_nodes", [])
    failed_edges = scenario.get("failed_edges", [])
    if not isinstance(failed_nodes, list) or not isinstance(failed_edges, list):
        raise ValueError("failed_nodes and failed_edges must be arrays")
    if any(not isinstance(item, str) for item in failed_nodes + failed_edges):
        raise ValueError("failure references must be strings")
    if len(failed_nodes) != len(set(failed_nodes)) or len(failed_edges) != len(set(failed_edges)):
        raise ValueError("failure references must be unique")
    unknown_nodes = set(failed_nodes) - node_set
    unknown_edges = set(failed_edges) - edge_set
    if unknown_nodes or unknown_edges:
        raise ValueError(
            f"unknown failure references: nodes={sorted(unknown_nodes)}, edges={sorted(unknown_edges)}"
        )

    def reachable(
        active_nodes: set[str], excluded_edges: set[str], roots: list[str] | None = None
    ) -> tuple[list[str], list[str]]:
        indegree = {node_id: 0 for node_id in active_nodes}
        adjacency = {node_id: set() for node_id in active_nodes}
        for edge in edges:
            if edge["id"] in excluded_edges:
                continue
            src, dst = edge["from"], edge["to"]
            if src in active_nodes and dst in active_nodes:
                adjacency[src].add(dst)
                indegree[dst] += 1
        sources = sorted(
            node_id for node_id, degree in indegree.items() if degree == 0
        ) if roots is None else sorted(set(roots) & active_nodes)
        seen: set[str] = set()
        queue = deque(sources)
        while queue:
            current = queue.popleft()
            if current in seen:
                continue
            seen.add(current)
            queue.extend(sorted(adjacency[current] - seen))
        return sources, sorted(seen)

    all_nodes = set(node_ids)
    baseline_sources, baseline_reachable = reachable(all_nodes, set())
    active_nodes = all_nodes - set(failed_nodes)
    surviving_sources, after_reachable = reachable(
        active_nodes, set(failed_edges), roots=baseline_sources
    )
    baseline_set, after_set = set(baseline_reachable), set(after_reachable)
    unavailable = sorted(baseline_set - after_set)
    failed_edge_set = set(failed_edges)
    failed_node_set = set(failed_nodes)
    lost_input_targets = {
        edge["to"] for edge in edges
        if edge["to"] in active_nodes
        and (edge["id"] in failed_edge_set or edge["from"] in failed_node_set)
    }

    join_policies = scenario.get("join_policies", {})
    if not isinstance(join_policies, dict):
        raise ValueError("join_policies must be an object keyed by target node id")
    if any(not isinstance(target_id, str) for target_id in join_policies):
        raise ValueError("join policy target IDs must be strings")
    join_results = []
    edges_by_id = {edge["id"]: edge for edge in edges}
    for target_id in sorted(join_policies):
        if target_id not in node_set:
            raise ValueError(f"join policy references unknown target node: {target_id}")
        policy = join_policies[target_id]
        if not isinstance(policy, dict):
            raise ValueError(f"join policy for {target_id} must be an object")
        if set(policy) - {"mode", "required_edge_ids", "quorum"}:
            raise ValueError(f"join policy for {target_id} contains unsupported fields")
        mode = policy.get("mode")
        required = policy.get("required_edge_ids")
        if not isinstance(mode, str) or mode not in {"ALL", "ANY", "QUORUM"}:
            raise ValueError(f"join policy for {target_id} has invalid mode")
        if not isinstance(required, list) or not required:
            raise ValueError(f"join policy for {target_id} requires non-empty required_edge_ids")
        if any(not isinstance(edge_id, str) for edge_id in required):
            raise ValueError(f"join policy for {target_id} edge references must be strings")
        if len(required) != len(set(required)):
            raise ValueError(f"join policy for {target_id} has duplicate edge references")
        unknown = set(required) - edge_set
        if unknown:
            raise ValueError(f"join policy for {target_id} references unknown edges: {sorted(unknown)}")
        wrong_target = [edge_id for edge_id in required if edges_by_id[edge_id]["to"] != target_id]
        if wrong_target:
            raise ValueError(f"join policy for {target_id} includes edges targeting another node: {sorted(wrong_target)}")

        if mode == "QUORUM":
            quorum = policy.get("quorum")
            if isinstance(quorum, bool) or not isinstance(quorum, int) or not 1 <= quorum <= len(required):
                raise ValueError(f"join policy for {target_id} quorum must be between 1 and required edge count")
        else:
            if "quorum" in policy:
                raise ValueError(f"join policy for {target_id} may set quorum only in QUORUM mode")
            quorum = len(required) if mode == "ALL" else 1

        available = sorted(
            edge_id for edge_id in required
            if target_id in active_nodes
            and edges_by_id[edge_id]["from"] in after_set
            and edge_id not in failed_edge_set
        )
        unavailable_inputs = sorted(set(required) - set(available))
        threshold_met = len(available) >= quorum
        if not threshold_met or target_id not in active_nodes:
            join_status = "BLOCKED"
        elif len(available) == len(required):
            join_status = "SATISFIED"
        else:
            join_status = "DEGRADED"
        join_results.append({
            "target_node": target_id,
            "mode": mode,
            "status": join_status,
            "required_edge_ids": sorted(required),
            "available_edge_ids": available,
            "unavailable_edge_ids": unavailable_inputs,
            "required_input_count": len(required),
            "available_input_count": len(available),
            "threshold": quorum,
            "target_failed": target_id not in active_nodes,
        })

    return {
        "scenario_id": str(scenario.get("scenario_id", "unnamed")),
        "status": "ANALYZED",
        "failed_nodes": sorted(failed_nodes),
        "failed_edges": sorted(failed_edges),
        "baseline_sources": baseline_sources,
        "surviving_sources": surviving_sources,
        "reachable_nodes": after_reachable,
        "unavailable_nodes": unavailable,
        "newly_unreachable_nodes": sorted(set(unavailable) - failed_node_set),
        "nodes_with_lost_inputs": sorted(lost_input_targets),
        "join_analysis": join_results,
        "baseline_unreachable_nodes": sorted(all_nodes - baseline_set),
        "execution_authorized": False,
        "probability_model_applied": False,
    }
