# EKTA Capability Engineering and Growth Architecture

**Document ID:** EKTA-EEE-CAP-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — architecture and operating contract; runtime implementation NOT RUN  
**Owner:** EKTA Execution Environment (EEE)  
**Canonical boundaries:** Agent Ecosystem, Plugin Orchestration, EEE registries, Execution Lab, EKTA Studio Self-Evolution Governance

## 1. Purpose

Define a governed capability-engineering layer that improves how EKTA discovers, composes, evaluates, hardens and evolves AI-enabled workflows.

The target is not a second agent runtime, skill registry, plugin registry, workflow planner, permission broker, evidence store or knowledge graph. This architecture composes existing EKTA authorities and adds a coherent engineering method around them.

The central design objective is:

> Convert a task specification into a traceable, testable and policy-bounded capability composition, then improve that composition using measured evidence.

This is capability synthesis, not unrestricted autonomous self-modification.

## 2. Scope and terminology

| Term | Definition | Canonical boundary |
|---|---|---|
| Capability | A named ability to produce a defined result under stated constraints | EEE catalog / owning subsystem |
| Skill | Reusable procedure, context requirements and quality gates | Owning subsystem or project |
| Role | Responsibility and decision boundary assigned to an actor/profile | Agent Ecosystem |
| Agent profile | Versioned descriptor for a proposed specialist worker | `orchestration/agents.yml` |
| Tool / adapter | Bounded interface to a local or external operation | `orchestration/plugins.yml` |
| Workflow | Dependency graph of tasks, capabilities and gates | Plugin Orchestration |
| Benchmark | Versioned workload and scoring method for comparing outcomes | Benchmark/evaluation assets |
| Capability composition | A compatible set of skills, roles, tools and workflow steps | Derived plan; not a new registry |
| Capability genome | A revision-bound graph of capability dependencies, interfaces, evidence and compatibility | Derived projection over canonical records |
| Capability compiler | Planner that resolves a task into a proposed capability composition | EEE integration; reuse existing planner |
| Evolution | Evidence-backed proposal and evaluation of a changed composition | Self-Evolution Governance |

Capability, implementation maturity, authorization, verification outcome and source confidence are independent dimensions. A registered item is not necessarily installed, callable, authorized, safe or verified.

## 3. Existing authority map

| Concern | Existing authority | Required reuse |
|---|---|---|
| Agent identities and profiles | `orchestration/agents.yml`, Agent Ecosystem | Do not mint parallel agent IDs |
| Agent/task contracts | `schemas/agent-profile.schema.json`, `schemas/agent-task.schema.json` | Extend only through reviewed schema changes |
| Tools and plugin adapters | `orchestration/plugins.yml` | Preserve deny-by-default declarations |
| Workflow planning | `runtime/ekta_runtime/plugin_orchestrator.py` | Reuse deterministic DAG validation and planning |
| Agent descriptor/routing | `runtime/ekta_runtime/agent_factory.py` | Preserve plan-only boundary until runtime controls exist |
| Capability discovery | EEE Capability Catalog and canonical registries | Read-only discovery; no duplicate catalog |
| Executable interfaces | `execution-lab/execution-capabilities.json` | Reuse capability IDs and execution gates |
| Self-change lifecycle | `docs/EKTA_STUDIO/SELF_EVOLUTION_GOVERNANCE.md` | Reuse autonomy levels, review, approval and rollback |
| Knowledge and evidence | EKTA canonical records, provenance and evidence contracts | Do not create a parallel knowledge/evidence authority |
| Runtime execution | EEE execution broker target architecture | No arbitrary execution implied |

The capability genome is a derived view. Its nodes and edges must retain canonical record IDs, source paths, revisions and evidence references. It must never become an alternative identity authority.

## 4. Logical architecture

```mermaid
flowchart TD
    T[Task specification] --> C[Context assembler]
    C --> D[Capability discovery]
    D --> R[Compatibility and policy resolver]
    R --> S[Capability composition]
    S --> P[Existing workflow planner]
    P --> G[Authorization gates]
    G --> X[Bounded execution adapter]
    X --> V[Benchmark and verification]
    V --> E[Evidence and outcome record]
    E --> O[Independent review]
    O -->|approved proposal| U[Self-evolution governance]
    U --> D
    E --> K[Derived capability genome]
    K --> D
```

### 4.1 Capability compiler pipeline

1. **INTAKE:** accept an objective, constraints, expected outputs and acceptance criteria.
2. **CONTEXTUALIZE:** bind project, task, source revision, assets, environment and resource budget.
3. **DECOMPOSE:** split the objective into typed subtasks with explicit dependencies.
4. **DISCOVER:** query existing agent, skill, tool, engine and executable-capability authorities.
5. **RESOLVE:** reject incompatible platform, version, license, dependency, permission or resource combinations.
6. **COMPOSE:** construct a proposed DAG from compatible capability descriptors.
7. **PLAN:** submit the DAG to the existing Plugin Orchestration planner.
8. **AUTHORIZE:** request actor-, target-, revision- and operation-scoped approval where required.
9. **EXECUTE:** invoke only supported bounded adapters; otherwise return PLAN_ONLY, BLOCKED or NOT_IMPLEMENTED.
10. **VERIFY:** run task-specific tests and independent evaluation.
11. **RECORD:** persist exact revision, versions, inputs, outputs, measurements, logs and limitations.
12. **LEARN:** propose a revised composition only when the evidence supports a change.

A compiler result must distinguish a proposed plan from an executed workflow. A successful planning response is not evidence of execution.

## 5. Capability package contract

A capability package is a structured description of a reusable unit. It may be represented by existing skill, agent, plugin, workflow or executable-capability records. Do not introduce a second canonical record format without a schema and architecture decision.

Required information, whether directly stored or referenced:

- stable canonical ID and version;
- owning subsystem and lifecycle state;
- purpose, trigger conditions and exclusions;
- input/output contract and data classification;
- required context and preconditions;
- procedure or adapter interface;
- dependencies and compatibility constraints;
- platform, model and provider constraints where applicable;
- license, provenance and redistribution restrictions;
- permissions, side effects and approval requirements;
- resource envelope: time, CPU, RAM, GPU, storage, network and cost;
- failure modes, timeout, cancellation and recovery behavior;
- tests, benchmark fixtures and acceptance criteria;
- evidence references and last-reviewed revision.

Do not infer missing contract fields. Mark unknown values explicitly and block unsafe composition.

## 6. Capability genome

The capability genome is a revision-bound, derived graph that exposes how capabilities relate.

### 6.1 Node classes

- Capability
- Skill
- Agent profile
- Role definition
- Tool / adapter
- Workflow
- Model/provider
- Benchmark
- Test fixture
- Evidence record
- Source / license
- Runtime environment

### 6.2 Edge classes

- `requires`
- `implements`
- `invokes`
- `delegates_to`
- `composes_with`
- `incompatible_with`
- `verified_by`
- `derived_from`
- `supersedes`
- `constrained_by`

These are conceptual relation candidates, not permission to add new EKTA graph predicates. Before using them in canonical graph records, map them to existing predicates or propose a governed predicate change.

### 6.3 Projection invariants

- Every node resolves to a canonical ID or is marked unresolved.
- Every edge carries provenance and source revision.
- Compatibility is contextual: platform, version, model, license, data class and permissions matter.
- Derived graph data is reproducible and disposable.
- Missing edges are visible coverage gaps, not silently inferred relationships.
- Graph centrality or popularity never substitutes for safety or evidence.

## 7. Dynamic role engineering

Dynamic roles are task-scoped allocations of responsibility over registered agent profiles. They do not create new agent identities or permissions.

Supported composition patterns:

- **Specialization:** constrain a profile to a narrow subproblem.
- **Delegation:** route a bounded subtask to another registered profile.
- **Composition:** coordinate several profiles through the existing workflow DAG.
- **Competition:** compare independent proposals against the same fixture and budget.
- **Adversarial review:** assign an independent reviewer to search for failure modes.
- **Rotation:** vary reviewers or methods to reduce correlated blind spots.

Role assignment must state objective, inputs, outputs, decision boundary, allowed tools, prohibited actions, resource budget and escalation path. A role label alone grants no authority.

## 8. Skill composition and synthesis

Skill composition is allowed when interfaces and preconditions are compatible.

Composition checks:

1. Output-to-input type compatibility.
2. Required context availability.
3. Dependency and version compatibility.
4. Data classification and privacy constraints.
5. License and redistribution compatibility.
6. Permission and side-effect compatibility.
7. Resource budget feasibility.
8. Failure recovery and idempotency.
9. Test fixture coverage.
10. Evidence traceability.

A generated skill or workflow remains a draft until reviewed. Generated instructions and external tool outputs are untrusted data and must be validated before use.

## 9. White-hat capability challenge

The challenge system tests EKTA-owned or explicitly authorized assets in isolated environments. It is not a mechanism for bypassing third-party controls.

Challenge classes:

- prompt-injection and untrusted-content handling;
- tool-output spoofing and schema violations;
- over-broad permission requests;
- data leakage across task boundaries;
- dependency and supply-chain risks;
- malformed, adversarial or oversized inputs;
- retry, timeout, cancellation and partial-failure behavior;
- role conflict, circular delegation and runaway loops;
- benchmark contamination and evaluation gaming;
- cost exhaustion and resource starvation.

Required controls:

- explicit target scope and authorization;
- isolated fixtures or sandbox;
- synthetic or approved test data;
- network deny-by-default;
- bounded time, memory, concurrency and iteration count;
- no secrets in prompts, logs or fixtures;
- stop conditions and rollback;
- independent review of findings;
- disclosure and remediation policy for any third-party finding.

## 10. Benchmark and evaluation model

Compare capability compositions on a fixed, versioned workload. Report raw measurements and uncertainty; do not collapse all dimensions into a single opaque score.

| Dimension | Example measurement |
|---|---|
| Correctness | Accepted outputs / evaluated outputs |
| Task completion | Completed tasks / eligible tasks |
| Robustness | Performance under defined perturbations |
| Reliability | Failure rate and recovery rate |
| Latency | Median and tail latency |
| Cost | Model, tool, compute and human-review cost |
| Resource use | CPU, RAM, GPU, storage and network |
| Security | Policy violations and unresolved findings |
| Traceability | Outputs with complete provenance |
| Maintainability | Change surface, dependency burden and rollback complexity |

Benchmark protocol:

- freeze task fixtures and scoring version;
- record model/provider and exact tool versions;
- control random seeds where supported;
- separate training/tuning fixtures from holdout evaluation;
- prevent test-set leakage;
- run repeated trials when variance matters;
- report failures and missing runs;
- compare against a baseline composition;
- preserve raw results and exact revision.

A capability is not declared improved unless the comparison is reproducible and the change does not violate mandatory safety or correctness thresholds.

## 11. Evolution and optimization

The optimization loop is constrained and evidence-driven:

`OBSERVE → HYPOTHESIZE → GENERATE_CANDIDATES → SANDBOX → BENCHMARK → RED_TEAM → REVIEW → APPROVE → PROMOTE → MONITOR`

Candidate transformations may include:

- changing the order of workflow steps;
- replacing an adapter with a compatible alternative;
- specializing a skill for a known task class;
- decomposing an overloaded role;
- combining compatible skills;
- adding validation or recovery steps;
- selecting a lower-cost model that meets the same acceptance threshold;
- reducing context size without losing required evidence.

Selection is multi-objective. Maintain a Pareto set across correctness, reliability, security, latency, cost and resource use. Never optimize cost or speed by silently weakening safety, privacy, provenance or acceptance criteria.

Anti-regression rules:

- preserve the baseline and initial failure evidence;
- cap candidate count, mutation depth and iteration budget;
- detect circular or self-referential optimization;
- require independent evaluation for changes to the evaluator itself;
- prohibit self-modification of policy, permission broker, execution broker or promotion rules in the same change;
- retain a rollback point for every promoted version.

## 12. Capability acquisition and source intake

External capability discovery may inspect public repositories, documentation, package registries and MCP catalogs. Discovery is not adoption.

For every candidate, record:

- canonical upstream URL and exact revision/release;
- maintainer and maintenance activity;
- license and redistribution obligations;
- supported platforms and dependency tree;
- security advisories and known limitations;
- network/data handling behavior;
- offline support and resource requirements;
- overlap with existing EKTA capabilities;
- proposed adapter boundary;
- validation fixtures and adoption decision.

Do not copy code or redistribute assets before rights review. Prefer adapters and references over vendoring. Never install a candidate merely because it was discovered.

## 13. Autonomy and approval boundaries

Use the autonomy levels already defined by Self-Evolution Governance:

- L0 Observe: inspect and report.
- L1 Recommend: propose changes and candidate compositions.
- L2 Sandbox: create isolated drafts and run explicitly allowed tests.
- L3 Branch: commit to a feature branch and open a PR under bounded authorization.
- L4 Promote: merge, release, publish or change policy only with separate explicit approval.

No component may elevate its own autonomy level. A benchmark result, model confidence or role assignment is not an approval token.

## 14. Delivery roadmap

| Phase | Deliverable | Exit criteria |
|---|---|---|
| P0 — Reconcile | Map current agent, skill, tool, workflow, execution and evidence authorities | No duplicate registries; ownership and maturity recorded |
| P1 — Contract | Capability package mapping and compiler result contract | Existing schemas reused; gaps listed explicitly |
| P2 — Read-only genome | Derived capability dependency graph | Canonical IDs, revision binding and unresolved edges validated |
| P3 — Composition planner | Task-to-capability plan using existing planner | Deterministic plan; incompatible candidates rejected |
| P4 — Benchmark harness | Fixed fixtures, metrics and baseline reports | Reproducible results and holdout separation |
| P5 — Challenge harness | Isolated white-hat adversarial test suite | Scope, resource limits, stop conditions and evidence |
| P6 — Controlled evolution | Candidate generation and comparison | No self-authorization; rollback and independent review |
| P7 — Productization | Capability packages and governed marketplace/export | License, compatibility, security and support obligations met |

## 15. Initial implementation slice

The first practical increment should remain read-only and avoid a new runtime:

1. Build a revision-bound inventory from existing canonical registries.
2. Normalize capability references without allocating duplicate IDs.
3. Derive a dependency graph and report unresolved references.
4. Define a small benchmark fixture set for existing plan-only workflows.
5. Compare two or more hand-authored workflow compositions against the same fixtures.
6. Publish a report with correctness, latency, cost estimates, security findings and missing evidence.
7. Use findings to propose one narrow improvement through the existing branch/PR workflow.

Do not start with autonomous mutation, a marketplace, model fine-tuning or a new execution broker.

## 16. Acceptance criteria

- Existing registries and runtimes remain the sole authorities for their domains.
- No new agent, skill, tool, workflow or evidence registry is introduced.
- Capability plans are deterministic for the same revision and inputs, where the underlying adapters permit determinism.
- Every proposed composition exposes dependencies, compatibility, resource bounds and approval gates.
- Missing or incompatible capabilities fail closed.
- Benchmark comparisons identify baseline, fixtures, versions, environment and exact revision.
- Security and correctness thresholds are hard gates, not weighted preferences.
- Genome projections are reproducible and clearly marked as derived.
- Generated skills and roles remain proposals until reviewed.
- No self-granted permissions, default-branch writes, merges, deployments or external publication.
- Runtime implementation and test outcomes remain NOT RUN until exercised on an exact commit.

## 17. Related documents

- [EKTA Execution Environment](README.md)
- [Capability and Tool Catalog](TOOL_CATALOG.md)
- [Agent Ecosystem](../AGENT_ECOSYSTEM/README.md)
- [Agent Security Model](../AGENT_ECOSYSTEM/SECURITY_MODEL.md)
- [Plugin Orchestration](../PLUGIN_ORCHESTRATION/README.md)
- [Self-Evolution Governance](../EKTA_STUDIO/SELF_EVOLUTION_GOVERNANCE.md)
- [Executable Knowledge Catalog](../../execution-lab/EXECUTABLE_KNOWLEDGE.md)
- [Executable Capability Data](../../execution-lab/execution-capabilities.json)
- [Knowledge Operating Workflow](../KNOWLEDGE_OPERATING_WORKFLOW.md)
