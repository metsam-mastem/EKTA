# KNOT Engineering Domain Model

## 1. Classification
KNOT records three distinct layers:
- **Physical layer:** rope path, crossings, turns, loading context, dressing and inspection characteristics.
- **Abstract topology layer:** vertices, edges, paths, cycles, articulation points, connectivity and constraints.
- **Software realization layer:** modules, ports, dependencies, events, workflow steps, gates and runtime adapters.

A property at one layer does not automatically transfer to another.

## 2. Typed graph model
A KNOT graph is a directed multigraph:
`G = (V, E, P, C, M)`
where V = nodes, E = typed edges, P = ports, C = constraints and M = metadata.

Minimum node classes:
- anchor — stable reference or boundary, not a physical safety claim;
- junction — controlled branching or joining point;
- processor — transforms an input into output;
- gate — evaluates a condition and controls transition;
- resource — represented dependency or capability;
- observer — emits measurements or evidence;
- sink/source — graph boundary.

Minimum edge classes:
- data_flow, control_flow, dependency, containment, observation, resource_binding, evidence_link.

## 3. Invariants
- Every node and edge ID is unique within a graph.
- Every edge endpoint resolves to an existing node.
- Port references, when present, resolve against the endpoint node.
- Edge type is explicit.
- A dependency cycle is rejected by default; an explicitly declared feedback loop must name its loop policy and termination/guard condition.
- Every required gate has an acceptance predicate and evidence policy.
- Unknown fields are rejected by the JSON Schema.
- No graph is executable merely because it validates.

## 4. Mapping record
Each physical-to-software mapping includes:
- source_knot_id and source_property;
- abstraction_method;
- target_pattern and target_property;
- assumptions and known_non_equivalences;
- evidence references;
- maturity: PROPOSED, RESEARCHED, VERIFIED or DEPRECATED;
- validation_method and counterexample_notes.

## 5. Maturity semantics
PROPOSED = analogy or hypothesis; RESEARCHED = supported by cited investigation; VERIFIED = tested in a named bounded context; IMPLEMENTED = code exists; VALIDATED = acceptance criteria passed with revision-bound evidence. These states are not interchangeable.

## 6. Candidate topology metrics
Candidate static metrics include node/edge counts, in-degree/out-degree, reachable-node ratio, weakly/strongly connected components, articulation points, bridge edges, dependency depth and cycle count. Metrics describe graph structure; they do not prove reliability, availability or safety.
