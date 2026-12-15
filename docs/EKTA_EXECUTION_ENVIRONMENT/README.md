# EKTA Execution Environment (EEE)

**Document ID:** EKTA-EEE-0001  
**Version:** 0.1.0  
**Status:** INTEGRATION SPECIFICATION / repository implementation map  
**Target:** Human and AI-operated engineering workspaces  
**Repository:** `metsam-mastem/EKTA`

## 1. Purpose

EEE is the integrated operating environment assembled from EKTA's existing runtime, workbench, workspace, agent ecosystem, plugin orchestration, processing engines, project governance, evidence system and GitHub Actions. It is an integration layer, not a replacement runtime and not a second registry.

The goal is to make the repository usable as an operational environment: discover capabilities, select a workspace, define a task, compose tools, plan a workflow, authorize actions, execute through bounded adapters, verify outputs and preserve evidence.

## 2. Current baseline (verified from repository source)

| Capability | Existing authority | Current boundary |
|---|---|---|
| Human workbench | `runtime/web/workbench.html`, `docs/EKTA_WORKBENCH/` | Browser interface; repository browsing is read-only |
| Operational workspace | `runtime/ekta_runtime/workspace.py`, `docs/WORKSPACE_GUIDE.md` | Local staging, drafts, self-test, backup and restore preview |
| Universal workspace composition | `docs/UNIVERSAL_WORKBENCH/`, `schemas/workspace-manifest.schema.json`, `schemas/domain-profile.schema.json`, `schemas/toolbox.schema.json` | Contracts and roadmap; resolver and full shell integration are not implied |
| Agent profiles and factory | `orchestration/agents.yml`, `runtime/ekta_runtime/agent_factory.py`, `docs/AGENT_ECOSYSTEM/` | Descriptor generation and deterministic plan-only routing |
| Plugin/tool registry | `orchestration/plugins.yml`, `schemas/plugin-manifest.schema.json` | Deny-by-default metadata registry |
| Workflow planning | `runtime/ekta_runtime/plugin_orchestrator.py`, `schemas/plugin-workflow.schema.json` | Deterministic DAG validation and plan preview; no general execution broker |
| Processing engines | `orchestration/processing-engines.yml`, `runtime/ekta_runtime/processing.py` | Capability declarations and partial/specialist implementations |
| Human/AI work packages | PR #184 (merged) | Dual-actor execution contracts are in main; runtime maturity remains bounded by implemented components |
| Application generation | PR #186 (pending review) | Web/PWA generator increment; not merged at this baseline |
| Intelligent browser | PR #185 (pending review) | Android-first PWA companion; not merged at this baseline |
| Capability fallback | PR #187 (pending review) | Resolver foundation; not merged at this baseline |
| CI and repository checks | `.github/workflows/` | Existing automated validation; each result must be checked against exact commit |

This table deliberately distinguishes merged source from open pull requests. A PR is not part of the mainline runtime until merged.

## 3. Actor interfaces

### Human interface
- Workbench navigation, project/workspace switcher and domain profile selection.
- Task intake, task board, workflow visualization and approval queue.
- File/document explorer, editor handoff, terminal handoff and artifact viewer.
- Tool/agent catalog with status, version, compatibility, license and permissions.
- Logs, tests, resource usage, evidence and audit history.
- Persian RTL and English LTR; keyboard-first interaction and responsive Android layout.

### AI interface
- Machine-readable task/work-package envelope.
- Agent profile, skill, tool and adapter discovery.
- Stable API contracts and MCP-compatible tool descriptions.
- Explicit context package with source revision, assets, constraints and acceptance criteria.
- Plan/authorize/execute/verify lifecycle with bounded inputs and resource budgets.
- Structured result envelope, evidence references and handoff protocol.

Both interfaces address the same workspace, task, tool and evidence identities. Neither interface is an authorization authority.

## 4. Required subsystems

| ID | Subsystem | Required responsibility |
|---|---|---|
| EEE-EXP | Experience shell | Navigation, command palette, tabs, panels, layout and accessibility |
| EEE-WS | Workspace manager | Create, validate, switch, snapshot, recover and close workspaces |
| EEE-CTX | Context assembler | Bind project, task, revision, sources, assets and constraints |
| EEE-CAT | Capability catalog | Read-only discovery of agents, skills, scripts, bots, tools and engines |
| EEE-RES | Resolver | Match capability, platform, version, license and dependency constraints |
| EEE-WF | Workflow coordinator | Reuse canonical DAG planner; expose dependencies, gates and progress |
| EEE-POL | Policy/approval | Actor- and target-scoped least-privilege decisions; deny by default |
| EEE-EXE | Execution broker | Bounded local/remote adapter invocation, timeout and cancellation |
| EEE-JOB | Job ledger | Durable job state, idempotency, retries and event history |
| EEE-ART | Artifact manager | Staging, version references, digests and safe import/export |
| EEE-EVD | Evidence manager | Revision-bound logs, tests, measurements and audit records |
| EEE-RESM | Resource manager | CPU/RAM/GPU/storage/time/concurrency quotas and locks |
| EEE-INT | Integration gateway | GitHub, MCP, APIs, CLI, browser, device and external service adapters |
| EEE-OBS | Observability | Health, diagnostics, metrics, traces and failure reporting |

Existing authorities must be extended rather than duplicated. In particular, Plugin Orchestration remains the plugin/workflow policy boundary; canonical EKTA registries remain the identity authority.

## 5. Agent and automation classes

- Coordinator agents: intake, decomposition, dependency planning and handoff.
- Research agents: web/source discovery, evidence extraction and provenance.
- Knowledge agents: taxonomy, concept, graph and source-record proposals.
- Engineering agents: software, hardware, electronics, mechanical, data and simulation analysis.
- Implementation agents: code, configuration, scripts and bounded artifact generation.
- Verification agents: test selection, execution evidence, independent review and acceptance.
- Operations agents: Git, CI, issues, PRs, releases and repository maintenance.
- Security agents: threat analysis, permission review, dependency/license and supply-chain review.
- Bots: chat/notification, issue triage, repository events, scheduled reports and webhook adapters.
- Scripts: deterministic CLI utilities, validators, import/export, build/test and maintenance commands.
- Workflows: reusable versioned DAGs with human gates, timeouts, retry policy and evidence requirements.

A profile, skill, script or bot registration does not mean it is installed, available, authorized or executing.

## 6. Execution maturity vocabulary

Use these exact states in catalogs and UI:

- `AVAILABLE`: callable within the declared read-only or explicitly authorized boundary.
- `PARTIAL`: a bounded subset is implemented; missing operations are explicit.
- `PLAN_ONLY`: discovery and deterministic planning only.
- `RESEARCH_ONLY`: researched/declared; no operational adapter.
- `PROPOSED`: specification only.
- `BLOCKED`: an identified prerequisite or policy gate prevents progress.
- `NOT_IMPLEMENTED`: no implementation exists.
- `NOT_RUN`: verification or operation has not been executed.
- `DEPRECATED`: retained for compatibility; do not select for new work.

Execution outcomes remain `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`. Never translate missing evidence into PASS.

## 7. Mandatory and optional capability profile

### Mandatory baseline
- Git-native source control, branch isolation, PR review and exact-head CI.
- Python runtime and documented local startup path.
- Human workbench and local workspace operations.
- Canonical agent, plugin, workflow and processing-engine registries.
- Typed schemas, validators and test fixtures.
- Read-only discovery and deterministic workflow preview.
- Approval boundaries, deny-by-default policy and audit/evidence contracts.
- Local-first operation without a cloud model provider.
- Persian RTL / English LTR and Android browser usability.

### Optional adapters and extensions
- Local model providers (Ollama, llama.cpp and compatible OpenAI-style endpoints).
- Hosted model providers and model routing.
- MCP servers and third-party connectors.
- Browser automation and isolated browser workers.
- Desktop terminal/editor/notebook integration.
- Containers, VMs, remote workers and distributed queues.
- GPU acceleration, CAD/CAE, EDA, simulation and rendering engines.
- Android native bridge, Termux integration and device services.
- Hardware interfaces (USB, serial, GPIO, instruments); always separately authorized.
- Messaging bots, webhooks, scheduled jobs and external SaaS.
- Vector databases, graph databases and optional cloud synchronization.

Optional means adapter-gated, not implicitly enabled. Every external component requires exact version, source, license, compatibility, permissions, resource envelope and test evidence.

## 8. Operational lifecycle

`INTAKE → CLASSIFY → CONTEXTUALIZE → DECOMPOSE → DISCOVER → RESOLVE → PLAN → AUTHORIZE → EXECUTE → VERIFY → RECORD → HANDOFF`

- Planning never implies execution.
- Approval is bound to actor, target, revision, capability and time window.
- A retry must be idempotent or explicitly classified as side-effecting.
- Shared canonical writes are serialized.
- Physical device control, flashing, publishing, deployment, payments and destructive operations require fresh explicit approval.
- Tool output and model-generated content are untrusted input until validated.

## 9. Delivery sequence

1. **P0 — Reconcile:** map all existing workbenches, registries, workflows, scripts and open PRs; resolve ownership and duplicate boundaries.
2. **P1 — Catalog:** expose read-only, schema-validated catalog APIs and a unified human/AI capability index.
3. **P2 — Workspace shell:** connect project/workspace context, panels, command palette and task navigation to existing runtime APIs.
4. **P3 — Job ledger:** persist job state, events, cancellation and evidence references without enabling arbitrary code execution.
5. **P4 — Safe execution:** implement a narrow subprocess adapter with path allowlists, environment isolation, resource/time limits and explicit grants.
6. **P5 — Agent runtime:** connect model adapters to task envelopes and tools through the same broker; start in approval-gated mode.
7. **P6 — Domain packs:** add software, research, electronics/hardware, data, creative and business profiles based on measurable usage.
8. **P7 — Distributed adapters:** remote workers, MCP, browser and device adapters after threat-model and recovery tests.
9. **P8 — Productization:** install/update, backup/restore drills, license review, packaging, cost controls and user acceptance.

## 10. Repository navigation

- Capability engineering and growth architecture: [CAPABILITY_ENGINEERING.md](CAPABILITY_ENGINEERING.md)\n- Derived capability genome implementation: [YEKSOO Capability Genome](../ENGINEERING_ENABLEMENT/CAPABILITY_GENOME.md)
- Agent profiles: `orchestration/agents.yml`
- Plugin/tool descriptors: `orchestration/plugins.yml`
- Processing engines: `orchestration/processing-engines.yml`
- Agent schemas: `schemas/agent-profile.schema.json`, `schemas/agent-task.schema.json`
- Plugin/workflow schemas: `schemas/plugin-manifest.schema.json`, `schemas/plugin-workflow.schema.json`
- Workspace/toolbox schemas: `schemas/workspace-manifest.schema.json`, `schemas/toolbox.schema.json`, `schemas/tool-invocation.schema.json`, `schemas/tool-result.schema.json`
- Agent runtime: `runtime/ekta_runtime/agent_factory.py`
- Workflow planner: `runtime/ekta_runtime/plugin_orchestrator.py`
- Workbench frontend: `runtime/web/workbench.html`, `workbench.css`, `workbench.js`
- Operational workspace: `runtime/ekta_runtime/workspace.py`, `runtime/web/workspace.html`
- Scripts and validators: `tools/`
- Tests: `tests/`
- CI workflows: `.github/workflows/`

## 11. Non-goals for this increment

This specification does not claim that every agent, bot, script, workflow, MCP server, external tool, sandbox, scheduler, model provider, Android bridge or remote worker is operational. It does not install dependencies, enable privileged execution, modify a device, merge PRs, deploy services or publish releases.

## 12. Acceptance criteria

- Human and AI clients resolve the same stable workspace/task/tool identities.
- Catalog entries link to an authoritative manifest, schema or source path.
- Missing/incompatible/unauthorized tools fail closed.
- Every planned or executed workflow exposes dependencies and approval gates.
- Execution results carry exact revisions, tool versions, exit status, artifacts and evidence.
- Workspace restore does not replay side effects or restore privileged grants.
- No second plugin registry, agent registry, workflow planner or evidence authority is introduced.
- All implementation claims are verified against the exact branch head.
