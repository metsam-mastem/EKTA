# KNOT Join Semantics Analysis

## Purpose
Join analysis evaluates explicitly declared input requirements at selected graph nodes after a failure scenario. It does not infer join behavior from graph shape, node labels, or the number of inbound edges.

## Scenario contract
The optional `join_policies` object is keyed by target node ID. Each policy contains:
- `mode`: `ALL`, `ANY`, or `QUORUM`;
- `required_edge_ids`: non-empty, unique edge IDs that must target the keyed node;
- `quorum`: required only for `QUORUM`, an integer from 1 through the number of declared edges.

Unknown fields, unknown node/edge IDs, duplicate edge IDs, edges targeting another node, and invalid quorum values are rejected.

## Availability semantics
A declared input edge is available only when:
1. the edge is not declared failed;
2. its source node is not failed and remains reachable from an original baseline source;
3. the target node itself has not failed.

## Join status
- `ALL`: `SATISFIED` only when every declared input is available; otherwise `BLOCKED`.
- `ANY`: `BLOCKED` when zero inputs are available; `SATISFIED` when all are available; otherwise `DEGRADED`.
- `QUORUM`: `BLOCKED` below the declared threshold; `SATISFIED` when all declared inputs are available; otherwise `DEGRADED`.

A failed target is always `BLOCKED`.

## Output
Each `join_analysis` item reports target node, mode, status, required/available/unavailable edge IDs, counts, threshold and target failure state. Results are sorted deterministically.

## Non-goals and limits
- No task execution, scheduling, retry, timeout, cancellation or compensation.
- No automatic inference of required inputs.
- No probability, reliability, availability or safety estimate.
- No automatic mapping to EKTA Plugin Orchestration tasks.
- `SATISFIED` means only that the declared structural input threshold is met; it does not prove that payloads are valid, fresh, correct or semantically compatible.

## Integration boundary
KNOT owns the graph-specific declaration and diagnostic result. EKTA Plugin Orchestration remains authoritative for task dependency planning, plugin capability policy, approvals and execution boundaries. This analyzer must not create another workflow planner or runtime.
