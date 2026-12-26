# EKTA WorkBuddy-Inspired Platform — Architecture Decision Record

**Date:** 2026-12-23  
**Status:** Architecture baseline accepted for prototyping; no runtime integration claimed  
**Related source registry:** [WORKBUDDY_SOURCE_REGISTRY_2026-12-23.md](WORKBUDDY_SOURCE_REGISTRY_2026-12-23.md)  
**Related PR:** https://github.com/metsam-mastem/EKTA/pull/462

## 1. Decision

Build an independent WorkBuddy-like experience **inside EKTA**, using the imported repositories as bounded reference implementations and optional adapters. EKTA remains the canonical control plane, knowledge layer, task ledger, and delivery authority.

Do not merge the seven source projects into one application, and do not replace EKTA's existing RINGFORGE, PPE, ECP, graph, registry, or Workbench with duplicate engines.

The target is a local-first, provider-neutral workbench with:
- projects and persistent workspaces;
- plans, bounded tasks, and specialist agents;
- reusable skills and connectors;
- file/library context and knowledge retrieval;
- human approvals and sandboxed execution;
- evidence-backed deliverables, test results, and provenance;
- optional desktop shell and portable/offline distribution.

Tencent WorkBuddy itself is not the source code being imported. The official product is proprietary; these public repositories are independent projects inspired by it.

## 2. Source-by-source engineering assessment

| Source | Strength to reuse | Constraints / risks | Decision |
|---|---|---|---|
| WorkDSH | Closest complete workspace model: projects, library, experts, skills, connectors, deliverable workspace; DSH plugin ecosystem | Desktop toolchain requires Node `^22.19.0 || >=24` and Yarn 4.18; this environment's Node 22.16 is below the declared minimum. Enterprise/model forwarding can be network-dependent. | **Primary UI/workspace candidate for a controlled prototype**, not yet selected for production. |
| MiniWorkBuddy | Broad full-stack reference: AgentScope teams, skills, research, ontology, vector knowledge, MCP, scheduling, FastAPI APIs | Heavy service stack: PostgreSQL, Redis, pgvector/Neo4j/Graphiti-related components; README's embedding client uses HTTP APIs. Not an offline-first drop-in. Many upstream docs contain site-root-relative and machine-local links that fail EKTA's repository-wide link checker. | **Reference implementation only** for agent-team, knowledge, and API patterns; do not transplant its backend wholesale. |
| OpenBuddy | Tauri 2 + React desktop shell; Rust-based packaging; MIT | Its README describes an in-process Grok agent and lists Windows/macOS; provider-neutral and Linux portability are not established by this snapshot. | **Alternative shell prototype**; compare against WorkDSH before choosing one desktop UI. |
| WorkBuddy AppBuilderSkill | Ontology-driven app generation, reusable skills, schema/form patterns | A skill/pattern collection, not a complete runtime or general application platform by itself. | Adapt patterns to EKTA canonical schemas and UI components. |
| Lincyaw/workbuddy | Issue/task-driven orchestration, worktrees, workers, deployment and operational skills | Separate orchestration/deployment assumptions; some skills can perform high-impact repository operations. Must be mediated by EKTA policy and approval gates. | Reuse bounded worktree/task patterns; do not install its automation wholesale. |
| workbuddy-mcp | Small MCP bridge to the official WorkBuddy CLI; useful interoperability shape | README documents `WB_SKIP_PERMISSIONS=true` as the default, adding `--dangerously-skip-permissions`. This is unacceptable as EKTA's default execution policy. It also requires the proprietary CLI to be installed and signed in. | **Security-blocked as-is**. Fork/adapt only with approval-first defaults, path sandboxing, timeout, and audit evidence. |
| Codex WorkBuddy Orchestrator | Strong task packet, allowed-path validation, reversible backups, proof-based acceptance, bounded worker handoff | Requires an installed and signed-in WorkBuddy desktop/CLI for real delegation; it is not a standalone WorkBuddy replacement. | Reuse its task/evidence contract and optional adapter; keep EKTA as final reviewer and acceptor. |

## 3. Canonical EKTA integration topology

```text
EKTA Workbench (web / desktop / mobile surfaces)
                 |
                 v
             ECP Control
       intent -> TaskSpec -> policy
                 |
                 v
          PPE Execution Plane
     queue / worktree / checkpoint / retry
                 |
        +--------+---------+
        |                  |
        v                  v
  EKTA Agent Runtime   MCP / CLI Adapters
  local or remote      approval-gated only
        |                  |
        +--------+---------+
                 |
                 v
      RINGFORGE + Knowledge Graph
   repo scan / provenance / retrieval
                 |
                 v
       Evidence & Delivery Ledger
   tests / artifacts / checksums / review
```

The imported sources sit behind adapters or remain reference projects. They do not become competing control planes.

## 4. Integration boundaries

### 4.1 Workspace and UI

- Prototype WorkDSH's project/library/skills/experts interaction model.
- Compare OpenBuddy as a smaller desktop-shell alternative.
- Preserve EKTA's existing web Workbench and APIs; desktop must be another surface, not a second source of truth.
- Do not select a shell until build, offline, memory, accessibility, and platform tests pass.

### 4.2 Agents and orchestration

- ECP owns intent normalization, TaskSpec, policy, approvals, and delegation eligibility.
- PPE owns execution lifecycle, queues, worktrees, checkpoints, retries, and finalization.
- Agent Runtime executes bounded tasks; no imported framework may bypass ECP/PPE.
- Adopt Codex Orchestrator's evidence packet and allowed-path checks as patterns.
- Treat Lincyaw's issue/worktree patterns as optional adapters, not the canonical task database.

### 4.3 Knowledge and app generation

- EKTA canonical concept IDs, taxonomies, schemas, graph, and provenance remain authoritative.
- Map MiniWorkBuddy ontology/vector retrieval to existing EKTA knowledge interfaces; do not introduce a second canonical ontology or graph.
- Adapt AppBuilderSkill to generate EKTA schema-backed views, forms, and project templates.
- Every imported fact or artifact must retain source URL, upstream commit, license, and extraction timestamp.

### 4.4 MCP and external tools

- MCP tools are untrusted capabilities, not trusted agents.
- Default permissions are deny-by-default; destructive, network, credential, and repository-write actions require explicit policy/approval.
- No `--dangerously-skip-permissions` in production defaults.
- Every invocation records actor, tool, input digest, allowed paths, approval, exit status, output digest, and artifact links.
- Credentials are injected at runtime from a secret store/environment and never committed.

## 5. Fastest safe implementation sequence

| Priority | Work package | Output | Acceptance gate |
|---|---|---|---|
| P0 | Source intake and provenance | Seven pinned submodules + source archive + license ledger | Clean recursive checkout; all pins match; checksum verified |
| P1 | Runtime compatibility spike | WorkDSH and OpenBuddy build matrices; MiniWorkBuddy dependency map | Reproducible build or documented blocker for each candidate |
| P2 | EKTA task adapter | ECP TaskSpec ↔ PPE task/worktree adapter | Contract tests; no bypass of approvals or lifecycle |
| P3 | Safe MCP bridge | MCP tool registry, allowlists, timeout, approval, audit | Deny-by-default tests; path traversal and secret-leak tests |
| P4 | Skills and ontology adapter | Import/export skill package; schema-to-form mapping | Schema validation; provenance; no duplicate canonical IDs |
| P5 | Workspace vertical slice | Project → plan → bounded task → artifact → evidence → review | End-to-end local test with mock/local model and network disabled |
| P6 | Desktop/offline packaging | Selected shell, local data store, offline installer | Reproducible package, SBOM, clean-machine smoke and rollback |
| P7 | Evaluation | EKTA-native Code/Web/Office/Security task suites | Deterministic grading and evidence; only legally cleared tasks |

## 6. Mandatory security and offline gates

1. **Network-off test:** a local/mock provider must complete the vertical slice with outbound network disabled.
2. **Filesystem boundary:** an agent can read/write only its declared workspace and approved paths.
3. **Approval boundary:** no destructive, external, privileged, or repository-write action without an explicit approval record.
4. **Credential boundary:** secret values never appear in prompts, logs, artifacts, source bundles, or Git.
5. **Supply chain:** pin dependencies, produce an SBOM, scan licenses and vulnerabilities, and record upstream commits.
6. **Recovery:** interrupted tasks can resume or roll back without losing source evidence or corrupting canonical records.
7. **Acceptance:** only EKTA's reviewer/acceptance policy can mark a deliverable accepted.

## 7. Validation evidence and known blockers

- GitHub Actions source-package workflow: **PASS**; seven imported submodules checked out at their recorded pins and an archive artifact was uploaded.
- Downloaded source archive: **141 MiB**, 7 source trees, 8,682 files; local SHA-256 verification passed.
- Codex WorkBuddy Orchestrator: **18/18 Node tests passed** in the available runtime; its optional external skill-creator validator could not run because that tool is not installed.
- workbuddy-mcp: Node syntax checks passed for `server.js`, `cli.js`, and `install.js`; dependency-backed smoke tests were not run.
- MiniWorkBuddy: Python `compileall` passed for `backend/app`; full-stack tests/build were not run because PostgreSQL, Redis, model/embedding services and the complete dependency environment were not provisioned. Its README and requirements show embedding calls over HTTP, so offline readiness is not established.
- WorkDSH build not run: available Node 22.16 is below its declared Node 22.19 minimum (and the repo declares Yarn 4.18).
- Lincyaw/workbuddy: Go tests blocked because the repository requests Go 1.26 and the toolchain download could not reach `proxy.golang.org` in the network-restricted environment.
- OpenBuddy desktop build not run: Tauri/Rust target toolchain and platform packaging were not provisioned.
- EKTA's first validation run failed because the repository-wide Markdown link checker interpreted MiniWorkBuddy's upstream site-root-relative and machine-local links as EKTA-local links. The current branch scopes EKTA's link checker to EKTA-owned Markdown and leaves upstream documentation intact; rerun validation before claiming a pass.
- No runtime feature has yet been integrated into EKTA; source intake and architecture baseline are complete, implementation packages P1–P7 remain open.

## 8. Existing EKTA baseline — verified against current main

The current EKTA architecture already defines most of the required control boundaries. The imported projects must be mapped onto these contracts rather than treated as a greenfield replacement:

- `docs/EKTA_AGENT_SYSTEM.md`: **PROPOSED** governed plan-and-review workflow. The documented lifecycle is REQUEST → CLASSIFY → RETRIEVE → PLAN → REVIEW_PLAN → APPROVE → EXECUTE → VERIFY → HUMAN_REVIEW → HANDOFF. It explicitly says autonomous execution, plugin sandboxing, credential broker, durable agent queue and hardware control are not implemented.
- `docs/AGENT_ECOSYSTEM/FACTORY_RUNTIME.md`: Agent Factory descriptor generation and deterministic plan-only routing are **IMPLEMENTED**; execution is **NOT ENABLED**.
- `docs/KNOWLEDGE_INTELLIGENCE/MCP_ARCHITECTURE.md`: general MCP client/server/gateway/federated registry are **PROPOSED**. The document identifies a bounded ICI local stdio MCP server, while broader invocation and gateway capabilities remain planned.
- `docs/WBR/ARCHITECTURE.md`: the Workbench Runner target is **PROPOSED**, with a bounded packaging adapter implemented; its first vertical slice explicitly prohibits shell execution.
- `docs/UNIVERSAL_WORKBENCH/SECURITY_AND_EXECUTION.md`: default-deny grants, exact-target approvals, isolation tiers, secret handling, supply-chain review and evidence requirements are mandatory design constraints.

**Implementation consequence:** P2/P3 are not merely wiring existing autonomous execution together. They require a separately reviewed, minimal execution slice that conforms to these contracts. Until that exists, agents remain plan-only and all imported CLI/MCP bridges remain disabled or inspection-only.

## 9. Explicit non-goals

- Recreating Tencent's proprietary internal source code.
- Copying or executing WorkBuddy Bench under the repository license's EU restriction.
- Importing agent-memory code before a license/permission is established.
- Replacing EKTA's existing ECP/PPE/RINGFORGE/graph with parallel frameworks.
- Enabling unreviewed autonomous PR merges, unrestricted shell execution, or permission bypasses.
