# UWIA — Implementation Roadmap and Acceptance

**Status:** ACTIVE PLAN / architecture baseline  
**Version target:** 0.1 integration increment

## 1. Delivery stages

| Stage | Scope | Deliverables | Exit criteria |
|---|---|---|---|
| P0 | Architecture integration | UWIA docs, reuse map, ownership ADR, profile catalog | Cross-links and boundary review complete |
| P1 | Data contracts | Workspace manifest, profile descriptor, toolbox descriptor, invocation/result envelope | Versioned schemas and positive/negative tests |
| P2 | Catalog and resolver | Read-only tool/profile discovery, compatibility and dependency resolution | Deterministic resolution; missing dependencies fail closed |
| P3 | Workspace shell | Project switcher, tabs, split panes, command palette, layout persistence | Keyboard, RTL/LTR, accessibility and recovery tests |
| P4 | Local execution | Isolated process adapter, terminal handoff, job state, cancellation and audit | Resource limits, path boundaries and reproducible test evidence |
| P5 | Workflow orchestration | Reuse Plugin Orchestration DAG planner, approvals, retries and evidence binding | Cycle, dependency, policy and idempotency tests |
| P6 | Domain packs | Software, research, electronics, AI, data and creative production | Each profile has adapter matrix and domain acceptance tests |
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

The existing UWIA package includes architecture, workspace model, toolbox/adapter contract, domain profiles, security/execution model, workspace/profile/toolbox/invocation/result schemas and focused schema tests. These are contract-level capabilities. They do not imply a running universal shell, resolver, sandbox or general execution broker.

Separately, EKTA contains:
- UCM v0.1 deterministic reference runtime and focused tests.
- Existing Workspace staging/draft/backup services.
- Existing EKTA Studio browser workbench and local runtime API.
- Media & Motion Foundry bounded local project/intake/validation/FFmpeg rough-cut pipeline.
- JARYAN Creative Studio architecture and project contracts.
- Model Gateway implementation proposal in PR #343 and UCM v0.2 extension in PR #342.

Exact-head test and CI outcomes must be recorded independently for each branch. The current integration branch has not yet been validated by CI.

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

**Evidence state:** Existing test source is present. Exact-head test execution for this new integration branch remains NOT RUN until GitHub Actions reports a completed run.

## 7. Memory, IDE and creative integration

The new integration contract is [MEMORY_AND_CREATIVE_INTEGRATION.md](MEMORY_AND_CREATIVE_INTEGRATION.md). It maps UCM, Knowledge Intelligence, the existing graph/search services, AI Model Gateway, EKTA Studio/UWIA, Media & Motion Foundry, JARYAN Creative Studio and specialist engines.

Implementation sequence:
1. Reconcile UCM v0.2 (PR #342) and Model Gateway (PR #343) contracts without duplicating their owners.
2. Reuse existing workspace/file staging and Media Foundry asset intake.
3. Deliver one read-only UCM context retrieval path scoped by project/workspace/task.
4. Deliver one end-to-end media job through the existing FFmpeg renderer with output digest and evidence registration.
5. Deliver one code workspace smoke path using existing editor/terminal handoff.
6. Add additional modality workers only after per-worker licensing, sandbox, resource and conformance gates.

### Worker maturity policy

- `IMPLEMENTED`: executable code exists and focused tests pass on the exact revision.
- `PARTIAL`: a bounded operation exists; unsupported operations are explicit.
- `CANDIDATE`: researched engine; no EKTA adapter is claimed.
- `NOT RUN`: required execution/CI evidence is absent.
- `BLOCKED`: a prerequisite or policy gate prevents execution.

## 8. Required integration test cases

- UCM memory reference resolves to source and digest; unrelated project context is excluded.
- Model Gateway local-only routing never selects remote adapters.
- Workspace asset registration preserves original bytes and does not overwrite source.
- Media Foundry ingest → validate → render produces a digest-bound evidence record.
- Worker resolution rejects missing version, incompatible platform, unknown license and ungranted capability.
- Preview never executes active content in the parent workbench origin.
- Mobile profile exposes only platform-supported capabilities and delegates heavy jobs.
