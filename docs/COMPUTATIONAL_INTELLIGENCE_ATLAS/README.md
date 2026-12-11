# EKTA Computational Intelligence, Simulation & Autonomous Systems Atlas

**Domain ID:** CIA  
**Version:** 0.1.0  
**Status:** PROPOSED — architecture and catalog foundation

## Purpose
Connect computational modelling, simulation, digital twins, second-brain memory, intelligent models, agentic systems, workflow orchestration, Git engineering, intelligent networks, industrial automation, automata theory and quantum automata in one traceable EKTA domain.

This is an atlas and integration specification, not a claim that every engine is implemented.

## Scope map

| Domain | Coverage | Primary output |
|---|---|---|
| Computational modelling | State-space, discrete-event, continuous, hybrid, stochastic, agent-based, system dynamics, constraints and optimization | Formal model and assumptions |
| Simulation engineering | Numerical solvers, event simulation, co-simulation, Monte Carlo, software/hardware-in-the-loop | Reproducible run and validation evidence |
| Digital twins | Asset, product, process, system and network twins; synchronization, calibration and state estimation | Versioned twin linked to evidence |
| Second-brain / knowledge memory | Capture, normalization, indexing, retrieval, context, reconciliation, retention and provenance | Scoped memory projections over canonical records |
| Intelligent models | LLM, VLM, embedding, reranker, predictive, causal, planning, symbolic and multimodal models | Versioned model profile and evaluation |
| Agents and agentic systems | Planning, delegation, tools, multi-agent coordination, evaluation and governance | Governed task execution |
| Workflow orchestration | DAG, event-driven, durable execution, retries, compensation, schedules and approvals | Versioned workflow and run ledger |
| Git engineering | Repository discovery, branching, diff, review, provenance, release and change impact | Auditable change set |
| Intelligent networks | Topology, graph routing, SDN, service discovery, telemetry, edge/fog and distributed control | Topology/state model |
| Automation engineering | PLC/SCADA/DCS, IEC 61131-3, IEC 61499, OPC UA, MQTT, fieldbus and robotics | Control/interface model and test evidence |
| Automata and formal systems | DFA/NFA, pushdown/Turing, cellular, timed, probabilistic and hybrid automata | Formal state model and verification |
| Quantum automata | Quantum finite automata, quantum walks, quantum cellular automata and circuits | Research-grade formal model |
| Development environments | IDE, terminal, notebook, workflow/model/simulation editors, visual debugger | Reproducible workspace |
| Tooling and libraries | SDKs, adapters, APIs, schemas, datasets, simulators, debuggers and observability | Versioned toolchain catalog |

## Shared architecture and reuse
Reuse EKTA taxonomy, canonical IDs, source/evidence/provenance, graph and vector projections, Agent Ecosystem, Plugin Orchestration, processing-engine registry/planner (PR #99), Engineering Fabric proposal (PR #93 subject to review), hardware digital-twin schema, CESA mathematics/simulation foundations and UEIL toolchain/safety architecture.

No parallel identity, knowledge graph, agent registry, workflow planner, plugin registry, evidence store or authorization authority is introduced.

## Architecture layers
1. Knowledge: concepts, sources, standards, schemas, datasets, models and evidence.
2. Model: boundaries, state variables, transitions, equations, constraints and uncertainty.
3. Compute: engine registry, solver adapters, runtimes, schedulers and resource profiles.
4. Orchestration: workflow DAGs, event routing, agent tasks and durable run state.
5. Policy: identity, grants, scope, approvals, quotas, sandbox and safety interlocks.
6. Integration: API, CLI, MCP, events, Git, n8n-compatible adapters and domain protocols.
7. Observability: traces, logs, metrics, experiment records and evidence bundles.
8. Workbench: IDEs, notebooks, editors, simulation UI, graph/twin viewers and command center.

## Execution invariants
- Registration does not grant execution permission.
- Planning, authorization, approval, execution and verification are separate.
- Default behavior is plan-only until a separately authorized executor exists.
- Physical actuation, network mutation, firmware flashing, paid cloud compute and destructive Git operations require explicit authorization.
- Simulation is prediction under assumptions, not physical proof.
- A digital twin declares synchronization source, cadence, calibration, uncertainty and stale-data behavior.
- Memory preserves source, scope, retention and deletion semantics; summaries are projections, not canonical truth.
- Agent/model outputs are untrusted and validated.
- Every run records input revision, tool/model version, configuration, policy decision, result and evidence.
- Quantum automata are formal/research topics; no quantum hardware capability is implied.

## Maturity
Use canonical EKTA statuses. For capability inventory, distinguish CATALOGUED, SPECIFIED, ADAPTER_PROTOTYPE, IMPLEMENTED, VALIDATED, OPERATIONAL, NOT_RUN and BLOCKED. A document does not establish implementation.

## Navigation
- Architecture: ARCHITECTURE.md
- Capability/toolchain catalog: CAPABILITY_CATALOG.md
- Roadmap and acceptance: IMPLEMENTATION_ROADMAP.md
- Sources: SOURCE_REGISTER.md

## Current-state statement
This foundation adds an atlas specification and crosswalk. It does not deliver a general-purpose simulation engine, digital-twin runtime, memory service, autonomous executor, n8n deployment, network controller, PLC runtime, quantum computer or production IDE. Existing implementations remain authoritative.
