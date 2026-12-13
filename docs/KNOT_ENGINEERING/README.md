# KNOT Engineering — Knot-inspired Systems Architecture

**Status:** PROPOSED / initial repository foundation  
**Version:** 0.1.0  
**Canonical scope:** Engineering patterns derived from rope-knot mechanics and topology; software/system mappings are hypotheses until validated.

KNOT Engineering studies how properties of physical rope connections can inspire formal models for software architecture, workflow orchestration, dependency management, fault analysis and developer tooling. It does not claim that a software graph is mechanically equivalent to a climbing system.

## Objectives
- Build a traceable catalog of physical knot structures and their verified properties.
- Separate physical observations from abstract graph properties and software design hypotheses.
- Define typed nodes, edges, constraints, lifecycle and evidence.
- Generate inspectable architecture and workflow graphs.
- Validate topology, dependencies, cycles, reachability and failure scenarios.
- Provide a path toward a local-first visual developer workbench.

## Scope boundaries
KNOT is an additive EKTA engineering domain. It reuses existing EKTA taxonomy, evidence/provenance, graph conventions, Agent Ecosystem and Plugin Orchestration. It MUST NOT create a competing agent runtime, global taxonomy, permission authority or generic workflow runtime.

Physical climbing safety, load ratings and knot selection remain outside software-pattern validation. Any climbing use requires authoritative climbing references and qualified instruction.

## Package map
- [Architecture](ARCHITECTURE.md)
- [Domain model and ontology](DOMAIN_MODEL.md)
- [Pattern mapping and limitations](PATTERN_MAPPING.md)
- [Workflow specification](WORKFLOW_SPECIFICATION.md)
- [Topology analysis](TOPOLOGY_ANALYSIS.md)
- [Failure scenario analysis](FAILURE_SCENARIOS.md)
- [Join semantics analysis](JOIN_SEMANTICS.md)
- [WBS and acceptance gates](IMPLEMENTATION_PLAN.md)
- [Data schema](../../schemas/knot-system.schema.json)
- [Example graph](../../examples/knot-engineering/parallel-agent-workflow.json)
- [Read-only validator](../../tools/knot_engineering/validate.py)
- [Topology analyzer](../../tools/knot_engineering/topology.py)
- [Failure scenario analyzer](../../tools/knot_engineering/scenarios.py)
- [Failure scenario and join tests](../../tests/knot_engineering/test_scenarios.py)
- [Validator tests](../../tests/knot_engineering/test_validate.py)
- [Topology tests](../../tests/knot_engineering/test_topology.py)

## Maturity
| Capability | Status |
|---|---|
| Domain boundary and conceptual architecture | PROPOSED |
| JSON data contract | PROPOSED |
| Example topology | PROPOSED |
| Structural validator | IMPLEMENTED in source; execution NOT_RUN |
| Deterministic topology metrics | IMPLEMENTED in source; execution NOT_RUN |
| Structural failure scenario analysis | IMPLEMENTED in source; main CI SUCCESS |
| Explicit ALL/ANY/QUORUM join analysis | IMPLEMENTED in feature branch; exact-head CI pending |
| Visual editor / simulator / code generation | NOT_IMPLEMENTED |
| Physical knot evidence catalog | RESEARCH_REQUIRED |

## Engineering lifecycle
Discover → Model → Map → Validate → Analyze → Simulate → Review → Generate → Verify.

Every mapping must identify its source property, abstraction step, target software property, assumptions, counterexamples and verification method.
