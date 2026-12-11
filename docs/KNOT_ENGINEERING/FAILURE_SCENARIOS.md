# KNOT Failure Scenario Analysis

## Purpose
The scenario analyzer evaluates declared node and edge failures against a KNOT graph and reports structural reachability changes. It is a deterministic, read-only analysis utility. It is not a workflow executor, reliability estimator or probabilistic simulator.

## Input contract
A scenario contains:
- `scenario_id`: stable scenario label;
- `failed_nodes`: node IDs removed from the active topology;
- `failed_edges`: edge IDs removed from the active topology.

All references must resolve uniquely in the graph. The graph must satisfy the KNOT structural contract before analysis.

## Analysis semantics
1. Compute baseline source nodes and nodes reachable from those sources.
2. Remove the declared failed nodes and edges.
3. Recompute reachability from the surviving members of the original baseline source set. A node that becomes a new zero-indegree node after a fault is not silently promoted to a new source.
4. Report unavailable baseline-reachable nodes, newly unreachable nodes, and nodes whose incoming connections include a failed node or edge.
5. Preserve `execution_authorized=false` and `probability_model_applied=false`.

## Interpretation limits
- Reachability is not task completion.
- A reachable join/gate may still lack required inputs. `nodes_with_lost_inputs` exposes direct input loss, but the analyzer does not infer AND/OR join semantics from labels or prose constraints.
- No retry, timeout, cancellation, compensation, quorum, failover or correlated-failure behavior is simulated.
- No failure probability, availability, reliability, safety or physical rope property is inferred.
- Results are conditional on the supplied graph and failure set; they are not forecasts.

## Explicit join policies
Optional scenario-level `join_policies` may declare required input edge IDs and an `ALL`, `ANY` or `QUORUM` rule for a target node. See [Join Semantics Analysis](JOIN_SEMANTICS.md). No join behavior is inferred when a policy is absent.

## Integration boundary
KNOT owns graph-specific structural diagnostics. EKTA Plugin Orchestration remains authoritative for workflow DAG planning, plugin capability policy, approvals and any future execution control. KNOT must not create a second planner, scheduler, job queue or execution broker.

## Verification targets
- Unknown and duplicate failure references are rejected.
- A failed edge disconnects downstream nodes unless an alternate path from an original source remains.
- Parallel edges and alternate paths are treated distinctly.
- Results are deterministic and never authorize execution.
