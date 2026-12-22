"""Deterministic, read-only topology metrics for EKTA KNOT graphs."""
from __future__ import annotations

from collections import deque


def analyze_topology(graph: dict) -> dict:
    """Return structural metrics for a graph; does not execute graph payloads."""
    nodes = graph.get("nodes", [])
    edges = graph.get("edges", [])
    node_ids = sorted(
        n["id"] for n in nodes
        if isinstance(n, dict) and isinstance(n.get("id"), str)
    )
    directed = {node_id: set() for node_id in node_ids}
    undirected: dict[str, list[tuple[str, int]]] = {node_id: [] for node_id in node_ids}
    indegree = {node_id: 0 for node_id in node_ids}
    outdegree = {node_id: 0 for node_id in node_ids}

    for edge_index, edge in enumerate(edges):
        if not isinstance(edge, dict):
            continue
        src, dst = edge.get("from"), edge.get("to")
        if src not in directed or dst not in directed:
            continue
        directed[src].add(dst)
        # Keep edge identity: KNOT is a multigraph, so parallel edges must not
        # collapse when computing bridges.
        undirected[src].append((dst, edge_index))
        undirected[dst].append((src, edge_index))
        outdegree[src] += 1
        indegree[dst] += 1

    reachable_from_sources: set[str] = set()
    sources = [node_id for node_id in node_ids if indegree[node_id] == 0]
    queue = deque(sources)
    while queue:
        current = queue.popleft()
        if current in reachable_from_sources:
            continue
        reachable_from_sources.add(current)
        queue.extend(sorted(directed[current] - reachable_from_sources))

    components = []
    unseen = set(node_ids)
    while unseen:
        start = min(unseen)
        component = set()
        queue = deque([start])
        while queue:
            current = queue.popleft()
            if current in component:
                continue
            component.add(current)
            unseen.discard(current)
            queue.extend(sorted(
                neighbor for neighbor, _ in undirected[current]
                if neighbor not in component
            ))
        components.append(sorted(component))

    discovery: dict[str, int] = {}
    low: dict[str, int] = {}
    parent: dict[str, str] = {}
    articulation: set[str] = set()
    bridges: list[list[str]] = []
    clock = 0

    def dfs(node: str, parent_edge: int | None = None) -> None:
        nonlocal clock
        clock += 1
        discovery[node] = low[node] = clock
        children = 0
        for neighbor, edge_index in sorted(undirected[node], key=lambda item: (item[0], item[1])):
            if edge_index == parent_edge:
                continue
            if neighbor not in discovery:
                parent[neighbor] = node
                children += 1
                dfs(neighbor, edge_index)
                low[node] = min(low[node], low[neighbor])
                if node not in parent and children > 1:
                    articulation.add(node)
                if node in parent and low[neighbor] >= discovery[node]:
                    articulation.add(node)
                if low[neighbor] > discovery[node]:
                    bridges.append(sorted([node, neighbor]))
            else:
                low[node] = min(low[node], discovery[neighbor])

    for node_id in node_ids:
        if node_id not in discovery:
            dfs(node_id)

    return {
        "node_count": len(node_ids),
        "edge_count": len(edges),
        "source_nodes": sources,
        "sink_nodes": [node_id for node_id in node_ids if outdegree[node_id] == 0],
        "in_degree": {node_id: indegree[node_id] for node_id in node_ids},
        "out_degree": {node_id: outdegree[node_id] for node_id in node_ids},
        "reachable_from_sources": sorted(reachable_from_sources),
        "unreachable_from_sources": sorted(set(node_ids) - reachable_from_sources),
        "weakly_connected_components": components,
        "articulation_points": sorted(articulation),
        "bridge_edges": sorted(bridges),
        "execution_authorized": False,
    }
