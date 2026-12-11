# KNOT Topology Analysis Engine

## Scope
The v0.1 topology analyzer computes deterministic structural metrics over the declarative graph. It is read-only and has no runtime, network, filesystem-write or plugin capability.

## Metrics
- Node and edge counts.
- Source and sink nodes based on directed in-degree/out-degree.
- Per-node in-degree and out-degree.
- Nodes reachable from any zero-in-degree source.
- Unreachable nodes.
- Weakly connected components (undirected projection).
- Articulation points and bridge edges (undirected projection; edge identity is preserved for parallel edges).

## Failure scenarios\nSee [Failure Scenario Analysis](FAILURE_SCENARIOS.md) for deterministic node/edge failure reachability analysis.\n\n## Interpretation limits
These metrics describe graph structure only. They do not measure service reliability, physical rope strength, availability, fault probability, security or execution correctness. Articulation points and bridges are calculated on the undirected projection; direction-sensitive failure analysis requires a separate model.

## Complexity
The implementation uses adjacency sets and graph traversal. Expected time complexity is O(V + E) for traversal and low-link analysis, plus deterministic sorting overhead. Memory complexity is O(V + E).

## Contract
Input is a KNOT graph-shaped Python mapping. This analyzer assumes structurally parseable nodes and edges; run the structural validator first. Output is deterministic JSON-compatible data and always includes execution_authorized=false.
