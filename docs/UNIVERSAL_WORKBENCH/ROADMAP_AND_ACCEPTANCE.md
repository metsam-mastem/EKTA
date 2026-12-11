# UWIA — Implementation Roadmap and Acceptance

**Status:** PROPOSED  
**Version target:** 0.1 architecture baseline

## 1. Delivery stages

| Stage | Scope | Deliverables | Exit criteria |
|---|---|---|---|
| P0 | Architecture integration | UWIA docs, reuse map, ownership ADR, profile catalog | Cross-links and boundary review complete |
| P1 | Data contracts | Workspace manifest, profile descriptor, toolbox descriptor, invocation/result envelope | Versioned schemas and positive/negative tests |
| P2 | Catalog and resolver | Read-only tool/profile discovery, compatibility and dependency resolution | Deterministic resolution; missing dependencies fail closed |
| P3 | Workspace shell | Project switcher, tabs, split panes, command palette, layout persistence | Keyboard, RTL/LTR, accessibility and recovery tests |
| P4 | Local execution | Isolated process adapter, terminal handoff, job state, cancellation and audit | Resource limits, path boundaries and reproducible test evidence |
| P5 | Workflow orchestration | Reuse Plugin Orchestration DAG planner, approvals, retries and evidence binding | Cycle, dependency, policy and idempotency tests |
| P6 | Domain packs | First profiles for software, research, electronics, AI, data and creative production | Each profile has adapter matrix and domain acceptance tests |
| P7 | Hybrid and distributed | Optional model, remote worker and sync adapters | Threat model, authentication, transfer policy and failure recovery |
| P8 | Commercial readiness | Packaging, licensing, support, update channel, telemetry policy and cost model | Release review and user validation |

## 2. Recommended implementation order

Start with read-only catalog resolution and workspace manifests. Then add local file/project navigation and existing tool handoff. Add execution only after isolation, capability policy, audit and cancellation are testable. Add domain profiles incrementally based on measurable demand.

Do not begin with a universal plugin marketplace, microservices, autonomous agent execution or cloud hosting.

## 3. Acceptance gates

### Architecture
- No duplicate ownership for taxonomy, project registry, plugin registry, workflow engine or evidence model.
- Every integration points to an existing authority or a separately approved contract.
- Android, browser, desktop and remote execution limitations are explicit.

### Data contracts
- All manifests carry schema version and stable ID.
- Unknown fields and incompatible versions are handled deterministically.
- Import/export is preview-first and non-overwriting by default.
- Workspace state cannot silently widen permissions.

### Tooling and execution
- Tool resolution checks version, platform, license and declared capabilities.
- A manifest cannot grant itself permissions.
- Denied or missing capability prevents execution.
- Cancellation and timeout are observable.
- Side effects are enumerated and auditable.

### Evidence
- Every executed job binds exact workspace revision, tool version, environment and inputs.
- PASS requires acceptance evidence; an exit code alone is insufficient.
- NOT RUN and BLOCKED remain visible.
- Generated artifacts are linked by digest and provenance.

### Product quality
- RTL/Farsi and LTR technical content render correctly.
- Layout restore does not rerun jobs or restore privileged grants.
- Low-resource profiles have declared memory/storage budgets.
- Core local workflows remain usable without cloud providers.

## 4. Required test families

Schema validation; manifest compatibility; profile resolution; dependency graph cycle detection; permission denial; path traversal; import/export round-trip; concurrent revision conflict; job timeout/cancel; resource exhaustion; audit completeness; evidence digest verification; RTL/LTR rendering; Android browser/PWA smoke; desktop clean-install; offline operation.

## 5. Current evidence status

This documentation package is an architecture proposal. No runtime, schema validator, plugin sandbox, Android integration, browser automation, domain adapter or performance benchmark is implemented by this change. Those gates are `NOT RUN` until a corresponding implementation and exact-revision evidence exist.

## 6. P1 contract implementation state

The following machine-readable contracts have been added:
- `schemas/workspace-manifest.schema.json`
- `schemas/domain-profile.schema.json`
- `schemas/toolbox.schema.json`
- `schemas/tool-invocation.schema.json`
- `schemas/tool-result.schema.json`

The existing `plugin-manifest.schema.json`, `plugin-workflow.schema.json` and execution capability catalog remain authoritative for plugin identity, workflow task structure and capability vocabulary. UWIA contracts reference plugin IDs and capability semantics without introducing a second plugin registry or permission-grant mechanism.

Automated tests cover Draft 2020-12 schema validity, positive fixtures, invalid/unknown capabilities, rejection of embedded workspace grants and auto-execution flags, required result envelope fields, and parity with the canonical plugin capability list.

**Implementation boundary:** These are declarative contracts and tests. They do not yet implement a workspace/profile/toolbox resolver, runtime manifest loader, authorization service, execution broker or persistence migration.

**Evidence state:** schema/test execution is pending the exact-head GitHub Actions run. Until the run completes successfully, schema validation is NOT RUN from the repository CI perspective.
