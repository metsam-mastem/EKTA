# Computational Intelligence Atlas — Implementation Roadmap

**Version:** 0.1.0 · **Status:** PROPOSED

| Package | Deliverable | Dependencies | Acceptance gate |
|---|---|---|---|
| CIA-00 | Atlas, architecture, catalog and source register | Current EKTA docs/registries | Link, terminology, duplicate and source review |
| CIA-01 | Canonical crosswalk and typed descriptors | Taxonomy, EEF decision, PR #99 contract | No duplicate authority; schema/registry validation |
| CIA-02 | Model and simulation artifact contracts | CESA, units/frames, evidence model | Schema tests and deterministic fixtures |
| CIA-03 | Simulation adapter prototype | CIA-02 and selected solver | Reproducible manifest, analytic fixture and error bounds |
| CIA-04 | Digital-twin profiles | Existing twin schema, HES/UEIL | Identity, time sync, calibration, stale-data tests |
| CIA-05 | Memory/context integration | Canonical records, graph and retrieval | Scope isolation, provenance, retention and retrieval benchmark |
| CIA-06 | Agentic integration | Agent Ecosystem and Plugin Orchestration | Task routing, policy boundary, bounded execution and audit |
| CIA-07 | Workflow adapters | Existing planner; selected workflow engine | Idempotency, retries, cancellation and approvals |
| CIA-08 | Git engineering adapters | GitHub integration and project lifecycle | Branch isolation, diff integrity and evidence handoff |
| CIA-09 | Intelligent network simulation | Model contracts and source register | Reproducible topology, latency/loss and fault fixtures |
| CIA-10 | Classical automata/formal verification | Model contracts | Golden automata, reachability and counterexamples |
| CIA-11 | Quantum automata research/simulation | Formal quantum model contract | State/measurement semantics and independent simulator fixtures |
| CIA-12 | Integrated workbench | EKTA Studio/UEIL decisions | UX, security, performance and end-to-end acceptance |

## Recommended order
1. Reconcile contracts and existing PRs before runtime changes.
2. Add machine-readable catalog descriptors and validators.
3. Implement a minimal deterministic simulation adapter using a lightweight engine.
4. Extend the existing hardware twin schema with domain profiles.
5. Add provenance-preserving memory retrieval over canonical EKTA data.
6. Integrate agent tasks with the existing planner and separately reviewed execution broker.
7. Add one workflow adapter selected by workload evidence.
8. Add Git change-impact and evidence handoff adapters.
9. Add network simulation and formal automata adapters.
10. Keep quantum automata as research/educational simulation until a concrete use case and evaluation suite justify more.

## Measurable acceptance
- New descriptors validate against pinned schemas.
- No duplicate engine, agent, plugin, taxonomy or twin authority.
- Every candidate integration has source URL, license state and version policy.
- At least one deterministic model fixture reproduces an analytic reference.
- Simulation manifests capture model, engine, inputs, seed, environment and outputs.
- Twin profiles reject missing referent identity, timestamps and calibration state where required.
- Memory retrieval returns source references and respects scope.
- Workflow planning rejects cycles, unknown tasks, missing dependencies and unauthorized capabilities.
- Agent execution remains disabled until execution broker and policy tests pass.
- Initial network adapters are read-only.
- CI runs against the exact PR head.

## Explicit non-goals for CIA-00
No full IDE, n8n server, distributed queue, model hosting cluster, vector database, PLC deployment, network controller, twin synchronization service, quantum hardware interface or autonomous physical controller is delivered by this foundation. Each requires a separate package, resource selection, security review and measured acceptance.

## Status reporting
Use PASS, FAIL, NOT RUN and BLOCKED. Record exact commit, changed paths, test command, CI URL, environment, result and deviations. Documents alone do not complete a phase.
