# SRRA Architecture

## 1. Placement

SRRA is an ESIA domain extension. It consumes canonical software identities and evidence references. ESIA remains the system of record for software discovery; existing EKTA components retain ownership of source provenance, repository analysis, execution approvals, tests and product experiments.

## 2. Component boundaries

| Component | Responsibility | State |
|---|---|---|
| Case catalog | Curated migration and reimplementation cases | IMPLEMENTED |
| Record schema | Typed machine-readable case contract | IMPLEMENTED |
| Catalog validator | Deterministic structural and URL checks | IMPLEMENTED |
| Contract analyzer | Extract API/behavior contracts from source repositories | PROPOSED |
| Dependency mapper | Build language/package/runtime dependency graph | REUSE repository intelligence; integration NOT RUN |
| Test corpus manager | Golden fixtures, compatibility suites and test provenance | PROPOSED |
| Differential runner | Execute old/new implementations in isolated workers | PROPOSED |
| Benchmark harness | Reproducible workload and resource comparison | PROPOSED |
| Migration planner | Decompose scope into reversible migration units | DOCUMENTED |
| Rollout controller | Canary, traffic routing and rollback | PROPOSED; approval-gated |

## 3. Data flow

`Software Identity → Case Record → Scope & Contract → Dependency Graph → Test Corpus → Candidate Implementation → Differential Evaluation → Benchmark & Security Review → Migration Decision`

The catalog stores metadata and evidence links. It does not store third-party source code, secrets, credentials, downloaded binaries or unreviewed benchmark claims.

## 4. Core entities

- `MigrationCase`: one bounded migration or reimplementation effort.
- `SourceImplementation`: original or incumbent implementation.
- `TargetImplementation`: replacement implementation.
- `CompatibilityContract`: observable behavior and interface requirements.
- `MigrationStage`: independently deployable migration unit.
- `TestEvidence`: command, environment, revision, result and artifact reference.
- `BenchmarkEvidence`: workload, hardware, configuration, statistics and raw-data reference.
- `Deviation`: documented behavior difference and disposition.
- `RollbackPlan`: recovery and routing reversal procedure.

## 5. Safety and integrity constraints

- Never execute an upstream repository or downloaded binary during catalog ingestion.
- Treat repository content and generated code as untrusted.
- Use isolated, resource-limited workers for future build/test execution.
- Keep secrets out of records, logs, fixtures and artifacts.
- Do not copy upstream code without a license and provenance review.
- Preserve the original implementation until compatibility and recovery gates pass.
- A performance claim must identify workload, hardware, version, configuration and measurement method.
- Never compare benchmarks with materially different workloads as if they were equivalent.
- Do not auto-merge, publish, deploy or migrate production traffic from this subsystem.

## 6. Integration points

| EKTA owner | SRRA integration |
|---|---|
| ESIA | Canonical software identities, alternatives and lifecycle |
| Repository Intelligence | Source inventory and dependency graph |
| Evidence / source registry | Provenance, source snapshots and claim review |
| Test infrastructure | Unit, integration, differential and regression evidence |
| Execution Lab / Workbench Runner | Future isolated execution, only through approved policies |
| Plugin Orchestration | Future tool routing and explicit approval |
| Decision Lab | Trade-off and migration decisions |
| Invention Factory | Commercial product hypotheses and experiments |

## 7. Roadmap

- S0: catalog, schema, validator and documentation — IMPLEMENTED in this PR.
- S1: ESIA navigation and migration-case search — NOT IMPLEMENTED.
- S2: repository contract/dependency extraction — NOT IMPLEMENTED.
- S3: golden-corpus and differential test runner — NOT IMPLEMENTED.
- S4: reproducible benchmark harness — NOT IMPLEMENTED.
- S5: sandboxed migration worker and adapter lifecycle — NOT IMPLEMENTED.
- S6: canary and rollback integration — NOT IMPLEMENTED.
