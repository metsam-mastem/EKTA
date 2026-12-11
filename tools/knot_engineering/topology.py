"""Deterministic, read-only topology metrics for EKTA KNOT graphs."""
from __future__ import annotations
from collections import deque


def analyze_topology(graph: dict) -> dict:
    """Return structural metrics for a graph; does not execute graph payloads."""
    nodes = graph.get("nodes", [])
    edges = graph.get("edges", [])
    node_ids = sorted(n["id"] for n in nodes if isinstance(n, dict) and isinstance(n.get("id"), str))
    directed = {n: set() for n in node_ids}
    undirected = {n: set() for n in node_ids}
    indegree = {n: 0 for n in node_ids}
    outdegree = {n: 0 for n in node_ids}
    for edge in edges:
        if not isinstance(edge, dict):
            continue
        src, dst = edge.get("from"), edge.get("to")
        if src not in directed or dst not in directed:
            continue
        directed[src].add(dst)
        undirected[src].add(dst)
        undirected[dst].add(src)
        outdegree[src] += 1
        indegree[dst] += 1

    reachable_from_sources: set[str] = set()
    sources = [n for n in node_ids if indegree[n] == 0]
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
            queue.extend(sorted(undirected[current] - component))
        components.append(sorted(component))

    discovery, low, parent = {}, {}, {}
    articulation, bridges = set(), []
    clock = 0

    def dfs(node: str) -> None:
        nonlocal clock
        clock += 1
        discovery[node] = low[node] = clock
        children = 0
        for neighbor in sorted(undirected[node]):
            if neighbor not in discovery:
                parent[neighbor] = node
                children += 1
                dfs(neighbor)
                low[node] = min(low[node], low[neighbor])
                if node not in parent and children > 1:
                    articulation.add(node)
                if node in parent and low[neighbor] >= discovery[node]:
                    articulation.add(node)
                if low[neighbor] > discovery[node]:
                    bridges.append([node, neighbor] if node < neighbor else [neighbor, node])
            elif parent.get(node) != neighbor:
                low[node] = min(low[node], discovery[neighbor])

    for node in node_ids:
        if node not in discovery:
            dfs(node)

    return {
        "node_count": len(node_ids),
        "edge_count": len(edges),
        "source_nodes": sources,
        "sink_nodes": [n for n in node_ids if outdegree[n] == 0],
        "in_degree": {n: indegree[n] for n in node_ids},
        "out_degree": {n: outdegree[n] for n in node_ids},
        "reachable_from_sources": sorted(reachable_from_sources),
        "unreachable_from_sources": sorted(set(node_ids) - reachable_from_sources),
        "weakly_connected_components": components,
        "articulation_points": sorted(articulation),
        "bridge_edges": sorted(bridges),
        "execution_authorized": False,
    }
