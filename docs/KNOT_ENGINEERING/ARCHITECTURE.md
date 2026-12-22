# KNOT Engineering Architecture

## 1. System context
KNOT is a domain-specific modeling and validation layer inside EKTA. It consumes typed engineering records and emits graph models, validation findings and workflow specifications. It does not execute arbitrary workflows.

## 2. Logical components
1. **Physical Knot Catalog** — source-backed physical knot records, use context and limitations.
2. **Abstraction Mapper** — records the transformation from observed physical properties to abstract graph properties.
3. **Topology Model** — typed nodes, directed edges, ports, constraints and graph metadata.
4. **Pattern Registry** — reusable software architecture hypotheses with applicability and anti-patterns.
5. **Workflow Model** — dependency graph, gates, retries, branches, joins and compensation declarations.
6. **Static Validator** — deterministic, read-only structural checks.
7. **Scenario Analyzer** — deterministic node/edge failure reachability and explicit ALL/ANY/QUORUM join analysis; retry and compensation simulation remain unimplemented.
8. **Workbench Adapter** — planned import/export and visual editing surface.

## 3. Data flow
```text
Sources / Observations
        |
        v
Physical Knot Record ----> Evidence & Provenance
        |
        v
Abstraction Mapping -----> Assumptions / Limits
        |
        v
Typed Topology Graph
        |
        +----> Pattern Registry
        |
        v
Static Validation
        |
        +----> Findings / Diagnostics
        |
        v
Scenario Analyzer (deterministic, read-only)
        |
        v
Reviewed Workflow / Architecture Artifact
```

## 4. Core entities
- **KnotRecord:** physical form, intended context, source evidence and inspection notes.
- **MappingRecord:** source property, abstraction rule, target property, assumptions and confidence.
- **Node:** stable ID, type, role, inputs, outputs and configuration.
- **Edge:** stable ID, source/target node and ports, relation type and constraints.
- **Constraint:** graph invariant or execution policy.
- **WorkflowGate:** condition that must be evidenced before transition.
- **Finding:** severity, rule ID, affected IDs, explanation and remediation.
- **Evidence:** source URI, publisher, version/date, access date, claim and rights note.

## 5. Design principles
- Typed relations over unqualified links.
- Stable IDs; no identity derived from display names.
- Explicit directionality and cardinality.
- No implicit execution from graph parsing or validation.
- Fail closed on unknown node/edge types and malformed references.
- Reproducible validation with deterministic output.
- Physical safety claims are not inferred from software topology.
- Every cross-domain mapping carries assumptions and a confidence/maturity state.

## 6. Integration contracts
KNOT may reference EKTA graph, evidence and taxonomy IDs. It may publish workflow descriptions for existing orchestration services through a future adapter, subject to their contracts and permissions. It must not bypass YEKSOO/governance controls or duplicate Plugin Orchestration.

## 7. Security model
The current validator reads local JSON and emits findings only. It does not access network, execute node payloads, load plugins, run shell commands, acquire locks or mutate source data. Future execution adapters require separate threat modeling, capability allowlists, sandboxing, audit logs, human approval and explicit side-effect declarations.

## 8. Non-goals
- Climbing instruction or certification.
- Rope-strength calculations or anchor safety certification.
- Automatic production deployment.
- General-purpose agent runtime or workflow scheduler.
- Automatic source-code generation before target contracts and validation rules are approved.
