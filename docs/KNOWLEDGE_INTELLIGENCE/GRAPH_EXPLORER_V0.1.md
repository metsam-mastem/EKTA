# EKTA Knowledge Graph Explorer v0.1

**Status:** IMPLEMENTATION PROPOSAL — read-only UI slice  
**Route:** `/knowledge-graph`  
**Data source:** `GET /api/v1/graph`

## Scope

The explorer presents the existing canonical concept graph. It provides:
- node and edge summary metrics;
- text search over concept ID, label, domains and layers;
- predicate and edge-status filters;
- incoming, outgoing or bidirectional neighborhood traversal;
- bounded traversal depth (1–3);
- selectable nodes with concept metadata and incoming/outgoing relation lists;
- direct links to the existing concept detail API.

## Authority and safety

- Git-native canonical records remain authoritative.
- The page is read-only and does not create, edit, approve or delete canonical records.
- Graph edges and their current resolution states are displayed as supplied by the existing graph API.
- Unresolved, ambiguous and invalid relations are not hidden by default.
- All remote/canonical text is inserted as text nodes; it is never interpreted as HTML or executed.
- The page has no third-party runtime dependency and can be served by the existing local runtime.

## Limits

This first slice visualizes the current concept graph only. It does not claim repository-wide artifact coverage, vector retrieval, automated semantic inference, graph database persistence, or evidence-grade edge provenance. It does not infer a semantic relation from visual proximity.

## Acceptance checks

- `GET /knowledge-graph` serves the page.
- The page loads `GET /api/v1/graph` and renders nodes and directed edges.
- Predicate, status, direction and depth filters affect the visible subgraph.
- Selecting a node displays its ID, metadata and incoming/outgoing relations.
- Empty, failed and partial graph states remain visible.
- No canonical write endpoint is called.
