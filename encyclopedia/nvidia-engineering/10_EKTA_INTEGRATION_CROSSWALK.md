# 10 — EKTA Integration Crosswalk

## 1. Integration intent

NCEA is a vendor-specific technical extension inside EKTA. It must connect to existing canonical mathematical, semiconductor, software, engineering and simulation knowledge without duplicating their definitions.

## 2. Existing workstream relationships

| EKTA workstream | Relationship to NCEA | Integration rule |
|---|---|---|
| GTCSA (PR #40) | Company ecosystem, vendor comparison and heterogeneous computing context | NCEA adds NVIDIA-specific depth; do not duplicate company overview |
| Mathematical Universe (MUA) | Mathematical objects, coordinate frames, numerical trust and representations | Link to existing mathematical entities; do not redefine MUA |
| Semiconductor Atlas | GPU/SoC/package identification, processor architecture, manufacturing and datasheet evidence | Add device-family detail only through existing schemas and ID governance |
| UMSF | Systems modeling, interfaces and data contracts | Reuse system decomposition and contract semantics |
| VEL / engineering runtime work | Typed models, execution and validation | Treat CUDA/runtime integration as adapter research, not a new EKTA runtime by default |
| Existing simulation/robotics projects | Domain-specific requirements and project identity | Cross-reference only; do not absorb independent project scope |

## 3. Existing taxonomy alignment

Candidate existing domains include:
- `semiconductor-ic`
- `computer-engineering`
- `software-engineering`
- `ai-ml-systems`
- `computer-graphics` (only if present in the current controlled registry; otherwise map to the nearest existing approved domain without inventing a value)
- `systems-engineering`
- `robotics-automation` (only if present in controlled registry)
- `simulation-modeling` (only if present in controlled registry)
- `devops-sre`
- `networking-telecommunications`

Candidate existing layers include hardware architecture, physical implementation, firmware/control, operating system, platform/runtime, service/data and application/agent. The exact controlled values must be checked before structured record creation.

Candidate knowledge types include architecture, component, specification, method, standard, research, evidence, tool, platform, implementation and test. Do not add a new controlled value in this workstream.

## 4. Stable identity and graph policy

- This document set uses workstream-local source labels only (NCEA-SRC, NCEA-GH, NCEA-STD). They are not canonical EKTA concept IDs.
- Before creating canonical concept records, inspect the current ID registry and all open branches/PRs.
- Never recycle an ID or overwrite an existing concept.
- Use only existing relation predicates. If a missing predicate is necessary, propose a separate taxonomy/graph change with impact analysis and validator tests.
- A source registration is not equivalent to a verified concept.
- Keep source, claim, method, product, architecture and benchmark entities distinct.

## 5. Proposed knowledge graph patterns

Examples below are semantic patterns, not new schema declarations:

- CUDA platform **implements** a GPU programming model.
- cuBLAS library **accelerates** dense linear algebra operations.
- Warp framework **supports** differentiable simulation workflows.
- PhysX SDK **models** rigid-body and contact dynamics.
- OpenUSD **represents** composed scene descriptions.
- NCCL **provides** collective communication primitives.
- A benchmark run **evaluates** a specific workload on an exact hardware/software configuration.
- A simulation result **is validated by** a named reference dataset or physical experiment.

Map each pattern to the repository's actual controlled predicate vocabulary before adding graph edges.

## 6. Intake and promotion gates

1. Validate source and licensing.
2. Separate documented facts from inference and measurement.
3. Review scope and duplicate detection.
4. Confirm domain/layer/knowledge-type values.
5. Confirm canonical ID and relation predicates.
6. Add schema-compliant record and provenance.
7. Add deterministic validation tests if the record format requires them.
8. Run all repository validators and unit tests.
9. Review evidence and maturity status.
10. Promote from research baseline only after approval and passing evidence gates.

## 7. Explicit non-changes

This workstream does not edit existing canonical concepts, taxonomy registries, schemas, validators, README navigation or runtime code. Those changes require a separate scoped proposal and compatibility review.
