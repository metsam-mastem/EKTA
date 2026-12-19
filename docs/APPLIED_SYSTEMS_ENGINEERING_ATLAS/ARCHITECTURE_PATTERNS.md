# ASEA Architecture Patterns and Selection

## Architecture is a set of decisions
Architecture selection must be driven by requirements, context, constraints, risk and evidence. Pattern names alone do not prove suitability. Real systems commonly combine several patterns.

## Pattern catalogue
| Pattern | Structure | Strengths | Main costs and risks | Typical use |
|---|---|---|---|---|
| Centralized | Authority and/or processing concentrated in a central node | Simple coordination and governance | Central failure, bottleneck, network dependence | Small control systems, central services |
| Distributed | Processing, data or control across networked nodes | Scale, locality, fault containment potential | Coordination, consistency, network partitions | Distributed computing, sensor networks |
| Modular | Components with explicit contracts | Replaceability, parallel development, bounded change | Interface design and integration cost | Product platforms, maintainable equipment |
| Layered | Responsibilities separated by abstraction layers | Separation of concerns | Cross-layer leakage and latency | Software and communication stacks |
| Hierarchical | Supervisory and subordinate control/decision levels | Decomposition and coordination | Propagated delays, rigid hierarchy | Industrial control |
| Event-driven | Components react to events through defined channels | Loose temporal coupling | Ordering, duplication and observability | Monitoring and automation |
| Pipeline | Sequential or graph-structured processing stages | Traceability and throughput optimization | Stage bottlenecks and error propagation | Data, media and manufacturing |
| Service-oriented | Capabilities exposed through service contracts | Independent deployment and reuse | Network and service governance overhead | Enterprise platforms |
| Edge-cloud | Work split between local nodes and remote infrastructure | Local response and centralized capacity | Sync, privacy, connectivity complexity | IoT and hybrid AI |
| Federated | Autonomous systems cooperate through shared contracts | Preserves ownership and autonomy | Trust, identity, version and policy coordination | Systems-of-systems |
| Hybrid | Deliberate composition of multiple patterns | Context-specific trade-offs | More complex verification and operations | Cyber-physical platforms |

## Selection procedure
1. Establish mission, context, boundary and operating scenarios.
2. Convert needs into measurable functional and quality requirements.
3. Identify hard constraints: safety, latency, energy, cost, bandwidth, size, skills, law and environment.
4. Identify critical failure modes and trust boundaries.
5. Generate at least two viable architecture candidates where feasible.
6. Eliminate candidates violating hard constraints.
7. Compare remaining candidates using weighted criteria and sensitivity analysis.
8. Record assumptions, evidence gaps, decision owner and reversal conditions.
9. Prototype the highest-risk interfaces and behaviors.
10. Re-evaluate against measured evidence.

## Trade-off matrix
| Criterion | Weight | Candidate A | Candidate B | Evidence needed |
|---|---:|---:|---:|---|
| Requirement coverage | TBD | TBD | TBD | Traceability |
| Performance | TBD | TBD | TBD | Benchmark/model |
| Reliability | TBD | TBD | TBD | FMEA/test/field data |
| Security | TBD | TBD | TBD | Threat model/test |
| Maintainability | TBD | TBD | TBD | Change/repair analysis |
| Interoperability | TBD | TBD | TBD | Interface tests |
| Energy/resource use | TBD | TBD | TBD | Measurement |
| Lifecycle cost | TBD | TBD | TBD | TCO estimate |
| Manufacturability/deployability | TBD | TBD | TBD | Process/toolchain |
| Reversibility | TBD | TBD | TBD | Migration/exit plan |

A suggested 1–5 scale is ordinal and must not be treated as a physical measurement. Do not publish a single weighted score without showing weights, evidence quality, uncertainty and sensitivity.

## Common failure modes
Premature technology selection; missing system boundary; hidden dependencies; interfaces defined by implementation details; single points of failure; unbounded trust; over-fragmentation; missing degraded mode; no configuration baseline; and treating a conceptual diagram as an executable specification.

Every material choice should record context, decision drivers, candidates, decision, consequences, rejected alternatives, evidence, uncertainty, owner and review trigger.
