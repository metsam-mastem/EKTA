# EKTA OMNIMIND — Charter, Feasibility Audit and Delivery Plan

**Document ID:** EKTA-OMNI-CHARTER-0001  
**Version:** 0.2.0  
**Status:** PROPOSED ROLE + REGISTERED PROFILE CANDIDATE; NOT AN ACTIVE AUTONOMOUS RUNTIME
**Audit refresh:** 2026-12-21 — previous feature branch was 199 commits behind current main and is not mergeable as-is.  
**Owner:** EKTA Agent Ecosystem / SOURCE / UCM integration  
**Target:** Local-first universal software installation, composition, regeneration and delivery intelligence

## 1. Executive decision

OMNIMIND is one user-facing intelligence role that can discover, understand, select, acquire, install, compose, regenerate, package, verify, repair and deliver software from EKTA's governed resource universe.

It is not a new model, a new agent runtime, a replacement package manager, a new memory database, or a claim that ingesting 100 TB creates 100 TB of intelligence.

**Decision: conditionally feasible.** The architecture is feasible as a layered system, but the promised universal autonomous capability is not currently implemented. The first deliverable must be a governed installer and resource-learning operator with bounded capabilities, not a fully autonomous universal software engineer.

The user experience must remain installer-simple:
1. State the desired outcome.
2. OMNIMIND inspects the platform and available resources.
3. It chooses the safest ready-made package or approved build path.
4. It installs or produces the artifact.
5. It verifies the result and reports what happened.

Internal complexity is hidden behind explicit states, evidence and approvals.

## 2. Mission and role definition

**Agent ID:** \`ekta.omnimind\`  
**Display name:** EKTA OMNIMIND — Universal Software Intelligence  
**Role:** \`universal_software_intelligence\`  
**Mission:** Convert governed resources and verified operational knowledge into usable software outcomes with the least unnecessary work.

### Core duties
- Discover software, source repositories, releases, package managers, runtimes, drivers, documentation, build tools and platform-specific dependencies.
- Maintain source provenance, immutable version/revision pins, license state, checksums, security state and platform compatibility.
- Determine whether a request can be fulfilled by install, configure, compose, build-from-source or custom generation.
- Prefer official ready-made installers and native package managers over rebuilding software.
- Reuse existing verified artifacts and cached dependency closures.
- Acquire missing resources through approved SOURCE/RAKE and AI Foundry adapters.
- Convert documentation and tested procedures into versioned, evidence-backed operational skills.
- Install only through approved platform adapters; verify installed state, launchability and expected behavior.
- Generate portable bundles, native installers, offline deployment bundles and compressed packages when appropriate.
- Record outcomes, failures, recovery actions and reusable lessons in existing EKTA evidence and UCM authorities.
- Report uncertainty and abstain when evidence, permission, license, compatibility or platform information is insufficient.

### Non-goals
- Training a foundation model from scratch.
- Treating all bytes as knowledge or automatically executing every downloaded file.
- Replacing Agent Ecosystem, Plugin Orchestration, UCM, Knowledge Intelligence, SOURCE, RAKE, AI Foundry, UCEF, HyperCompress or Delivery.
- Claiming universal compatibility or a 15-minute install guarantee for every machine and product.
- Bypassing software licensing, gated access, signatures, security controls or user approvals.
- Writing directly to protected OS areas, firmware, bootloader, kernel or device controls without explicit authorization and recovery plan.

## 3. Hard feasibility audit

### 3.1 Feasible now, with existing foundations
- Resource metadata and acquisition governance in SOURCE.
- Manifest-driven HTTP(S) acquisition, resume, SHA-256 content addressing and safe archive extraction in RAKE's initial implementation.
- Pinned source and model acquisition helpers in AI Foundry.
- Existing agent profiles, task envelopes and plan-only orchestration.
- UCM memory specifications and an initial local runtime slice.
- Existing knowledge taxonomy, source/evidence conventions and typed concept graph.
- Existing HyperCompress and Delivery proposals/initial code in open PRs.

These are reusable foundations, not proof of end-to-end product readiness.

### 3.2 Not yet proven or not implemented
- Generalized resource-to-knowledge ingestion and graph integration.
- Complete repository-wide file indexing and semantic retrieval coverage.
- Production Context Firewall and evaluated retrieval quality.
- Autonomous Agent Ecosystem execution; existing profiles are registered, not active workers.
- A complete universal installer with tested native adapters across Windows, Linux, macOS and Android.
- An end-to-end script/source-to-executable-to-installer pipeline across language ecosystems.
- Durable 100-TB object storage, independent backup, and successful restore evidence.
- Complete package dependency closures and offline installation tests for the intended software catalog.
- A verified Office binary acquisition and local installation workflow. The 2026-12-20 resource launch report recorded 30 Office catalog entries but zero Office payload bytes downloaded. Recheck the live acquisition ledger before treating this as current.
- Production sandbox enforcement, authenticated authorization, secret handling, cancellation and rollback across all execution adapters.

### 3.3 Critical objections and required remedies

| Objection | Severity | Required remedy / gate |
|---|---|---|
| Resource catalog mistaken for acquired files | Critical | Separate DISCOVERED, LINKED, ACQUIRED, VERIFIED and TESTED states |
| Actions artifacts treated as durable storage | Critical | External durable vault, checksum reconciliation and independent restore drill |
| Agent profile mistaken for active agent | Critical | Runtime adapter, permission broker, worker health and exact execution evidence |
| LLM output treated as executable truth | Critical | Typed plan, deterministic policy checks, sandbox and approval |
| Unreviewed installers or source scripts executed | Critical | Signature/hash/provenance checks, malware/supply-chain review and isolation |
| License of code assumed to cover weights/data/assets | High | Separate license and redistribution review per artifact class |
| Competing registries and databases created | High | Reuse canonical registries, UCM, graph and runtime ledger |
| Duplicate or conflicting resources silently removed | High | Hash duplicates automatically; semantic conflict requires reviewed disposition |
| Every source rebuilt from scratch | High | Prefer official binaries, native package managers, cached artifacts and incremental builds |
| "Learned" means merely indexed | High | Require a tested procedure and evidence before promoting an operational skill |
| One giant index consumes all RAM | High | Tiered storage, bounded indexes, lazy retrieval and platform-aware resource budgets |
| Unbounded download or extraction | Critical | Per-resource byte caps, archive limits, quotas, timeouts and cancellation |

## 4. Existing EKTA baseline and integration decision

This role must compose existing authorities; it must not create parallel subsystems.

| Concern | Canonical EKTA authority | OMNIMIND integration |
|---|---|---|
| Agent identity/lifecycle | \`orchestration/agents.yml\`, Agent Ecosystem | Register one role; reuse existing lifecycle |
| Task planning and tool grants | Plugin Orchestration / HES workflow planner | Submit typed plans; never self-grant permissions |
| Resource catalog and provenance | SOURCE | Discover and track sources/artifact classes |
| Generic acquisition | SOURCE/RAKE | Use existing manifest CLI and cache |
| Git source snapshots | SOURCE source_fetcher | Reuse pinned snapshot adapter |
| Model weights and hardware | AI Foundry | Reuse model_fetch and hardware_probe |
| Memory | UCM | Reuse episodic, semantic and procedural memory contracts |
| Retrieval and graph | Knowledge Intelligence + canonical graph | Use current services; mark missing adapters as gaps |
| Execution capabilities | UCEF / EKTA Runtime / Plugin Orchestration | Consume only approved, health-checked adapters |
| Compression | HyperCompress | Reuse after PR review and test evidence |
| Delivery manifests | Delivery control plane | Reuse after PR review and test evidence |
| User interface | Existing Workbench / Studio | Add a simple "install/build/repair" surface later |

### Current repository evidence snapshot (2026-12-20/21)
- SOURCE acquisition ledger: 50 curated source repository snapshots, 3.138 GiB reported source archive payload across 11 batches. This is not the whole discovered resource universe.
- Resource Vault launch: six design source archives acquired; 49,244,032 bytes (46.96 MiB) source payload; 95,216,616 bytes (90.79 MiB) Actions artifact including reports and combined bundle.
- The same launch reports 30 Office catalog entries but 0 Office bytes downloaded. Office is link/catalog state, not an acquired offline installer set.
- RAKE README reports generic HTTP(S), resumable transfer, content-addressed SHA-256 deduplication and safe extraction as an implementation slice; CI/runtime integration and graph ingestion remain pending.
- AI Foundry documents pinned source/model acquisition, but candidate catalogs are not evidence of acquisition or hardware compatibility.
- Agent Ecosystem README says execution status NOT ENABLED; the registry's 11 existing profiles are registered, not available workers.
- UCM is specification plus first runtime slice; its own README requires exact-branch/test verification.
- Knowledge Intelligence README explicitly says generalized RAG runtime is not implemented and indexes/graph coverage are incomplete.
- Open PRs observed: #375 HyperCompress MVP, #376 UCEF foundation (draft), #377 Delivery control-plane foundation. Their descriptions explicitly retain pending CI, review or production limitations. Do not treat them as merged or production-ready.

**Important snapshot rule:** Re-fetch the live default branch, open PR heads and exact-head CI before every implementation or merge decision. Historical audit files are not current-state authority.

## 5. Storage and "brain size" model

OMNIMIND has a logical brain, not one monolithic database.

### Storage planes
1. **Artifact vault:** original bytes, installers, source archives, models, datasets and generated outputs. Content-addressed, external to normal Git history.
2. **Resource catalog:** source identity, artifact identity, revision, license, size, hashes, platform, dependencies and lifecycle.
3. **Knowledge layer:** extracted facts, concepts, procedures, compatibility statements and source-linked claims.
4. **Graph layer:** typed relations among products, modules, versions, platforms, dependencies, procedures, tests and evidence.
5. **Memory layer:** UCM episodic, semantic, procedural and project memory.
6. **Retrieval projections:** lexical, metadata, graph and optional vector indexes. Rebuildable; never the sole canonical authority.
7. **Model/runtime layer:** one or more inference models and their runtime dependencies. Model weights are engines, not the knowledge store.

### Illustrative capacity envelope for a 100-TB artifact corpus
These are planning ranges, not measured EKTA sizes:
- Original artifact vault: 100 TB (by definition of the scenario).
- Extracted text and normalized records: from hundreds of GB to several TB, depending on how much of the corpus is text, source, PDF, media or binary.
- Metadata and manifests: tens of GB to a few hundred GB for a large file/resource population; measure actual record count and schema.
- Lexical indexes: tens to hundreds of GB, potentially more for huge extracted text corpora.
- Vector embeddings: roughly 1.5 KB per 768-dimensional FP16 vector before index overhead; 100 million chunks would be about 154 GB raw vectors, while 1 billion chunks would be about 1.54 TB raw vectors. ANN index overhead and metadata add more.
- Graph projections: from GBs to hundreds of GB or more depending on node/edge granularity and provenance detail.
- Model weights: independent capacity, from a few GB to hundreds of GB or multiple TB for a portfolio of large models.

A plausible broad planning envelope for the *derived knowledge/index plane* is approximately 0.2–5 TB for a well-controlled corpus, but it can exceed that if the corpus is heavily chunked, multimodal or duplicated. Do not pre-allocate blindly: benchmark a representative 1% sample, measure bytes per file/chunk/edge, then extrapolate.

The total physical footprint may therefore be 100 TB plus indexes, extracted derivatives, models, caches, backups and generated artifacts. Compression and deduplication can reduce repeated bytes, but no honest fixed compression ratio can be promised for mixed binaries, models, videos and already-compressed archives.

### What "learned" means
- INDEXED: searchable metadata/content exists.
- UNDERSTOOD: structured extraction with source locators and confidence/epistemic status exists.
- PROCEDURE_DRAFTED: a candidate runbook or capability recipe exists.
- SANDBOX_TESTED: procedure passed in a bounded test environment.
- VERIFIED: exact versions, environment and evidence satisfy acceptance criteria.
- OPERATIONAL: an approved adapter can execute it under policy.
- STALE / REVOKED: source, license, version, security or test evidence no longer supports use.

Only VERIFIED or OPERATIONAL knowledge may be advertised as a proven skill. A model's fluent answer is not proof of learning.

## 6. The unknown-skill discovery and learning loop

When OMNIMIND receives a request it cannot confidently perform:

1. CLASSIFY the unknown: missing knowledge, missing artifact, missing platform adapter, missing permission, or unsupported task.
2. SEARCH local sources, resource catalog, prior runbooks, graph relations and verified artifacts.
3. If still unknown, create a gap record with exact question, required artifact class, target platform, expected outcome and acceptance tests.
4. DISCOVER authoritative sources and candidate packages. Record URLs, upstream owner, revision/release, file list, license, size, platform and trust evidence.
5. REVIEW license, terms, security, access and storage requirements. Do not bypass gates.
6. RESOLVE immutable version/revision and dependencies.
7. REQUEST explicit approval where required.
8. ACQUIRE through RAKE, source_fetcher, AI Foundry or a future package-manager adapter. Use Actions only for bounded orchestration/staging.
9. HASH, verify signatures/checksums, scan and preserve original files.
10. EXTRACT documentation and metadata without executing untrusted code.
11. BUILD a source-linked knowledge package and candidate procedure.
12. TEST in a disposable sandbox/VM/container or platform test image.
13. REVIEW failures and contradictions; do not silently promote failed attempts.
14. PROMOTE verified procedure and evidence into the canonical registries/UCM through the existing write lifecycle.
15. REGISTER the capability adapter only after contract, permission, test and rollback requirements pass.
16. RETEST when upstream versions, platform versions or security advisories change.

If no safe source, license, permission, platform or reproducible test exists, OMNIMIND must say "unknown / not installable yet" and offer the resource gap record rather than inventing a procedure.

## 7. Unified execution decision tree

For each user request, select the least costly valid route:

A. READY_LOCAL_PACKAGE → verify → native install → smoke test.  
B. OFFICIAL_ONLINE_INSTALLER → resolve source/version/license → download → verify → install.  
C. NATIVE_PACKAGE_MANAGER → resolve exact package/version/channel → install → verify.  
D. PORTABLE_OR_CONTAINER_ARTIFACT → verify manifest/digest → unpack/import → test.  
E. SOURCE_BUILD → pinned source + complete dependency closure + isolated reproducible build + SBOM + tests.  
F. COMPOSE_EXISTING_MODULES → compatibility plan + integration tests + package.  
G. CUSTOM_GENERATION → only when A–F cannot satisfy the requirement; create bounded source change, tests and reproducible installer.  
H. BLOCKED → missing rights, artifact, permission, adapter, hardware or test evidence; do not pretend success.

Priority is A → B/C → D → E/F → G, subject to security and license. "Build from scratch" is the exception, not the default.

## 8. Office 15-minute acceptance target

The 15-minute goal is a conditional service-level objective for a pre-acquired, verified, license-valid Office deployment package on a supported Windows machine with adequate disk, no blocking reboot and known edition/language.

Required prerequisites:
- Exact Office product/channel/architecture/language selection.
- Official Microsoft deployment path and installer/configuration.
- Required local payload already cached, or measured network bandwidth.
- License/activation handled legitimately and separately.
- Windows health, disk space, permissions and conflicting Office versions preflighted.
- Install, launch and version verification steps automated and logged.

Acceptance: from user confirmation to verified launchable Office installation in <=15 minutes on the defined reference machine and exact package. If the required payload is not local or bandwidth is insufficient, report the measured ETA and do not claim the 15-minute target. Activation or user sign-in may be a separate user action.

## 9. GitHub Actions and storage constraints

GitHub Actions is a control-plane and bounded staging worker, not a 100-TB vault.

The current official GitHub documentation lists, for GitHub Free, 500 MB Actions artifact storage, 2,000 standard-runner minutes/month and 10 GB cache storage per repository (plan/usage details can change; confirm account settings). Public repositories and self-hosted runners have different billing treatment, but neither turns Actions artifacts into durable bulk storage.

Policy:
- Keep Git history limited to code, schemas, manifests, small reports and source references.
- Use Actions for discovery, metadata validation, lightweight checks, bounded acquisition and small staging artifacts.
- Use a configured local vault, NAS or object store for large durable binaries.
- Keep immutable manifests and SHA-256 records in Git; store payload bytes externally.
- Never mark an artifact durable until upload, remote checksum and independent restore are verified.
- Keep a retention register and expiry alarms for every temporary Actions artifact.
- Avoid putting secrets in workflow files, URLs, logs or manifests.

## 10. Memory and database design

OMNIMIND does not own a competing master database.

Reuse:
- UCM memory record schema and SQLite/filesystem runtime where implemented and verified.
- Existing resource manifest and SOURCE catalog as artifact authority.
- Existing concept/taxonomy/typed graph as knowledge authority.
- Existing runtime execution/evidence ledger for jobs, traces and results.
- Existing Agent Ecosystem profile/task contracts for identity and task envelopes.

Required logical memory collections (implemented as UCM types/relations or projections, not a new master registry):
- resource_observation
- source_revision
- capability_knowledge
- procedure_version
- install_event
- build_event
- test_evidence
- failure_episode
- compatibility_fact
- unresolved_gap
- approval_event
- supersession_or_conflict

Each record must include stable ID, scope, source/evidence refs, timestamps, version, epistemic status, validity interval, license/access class where relevant, and links to artifacts or execution runs.

Derived indexes must be disposable and rebuildable. Backups must include raw source objects, manifests, UCM canonical records, graph authority, indexes/configuration and model/runtime locks. Restore tests must prove that a cold machine can reconstruct the required capabilities.

## 11. Security and governance

- Default autonomy: plan-only until the runtime and authorization boundary is verified.
- No self-granting capabilities. Agent output is untrusted.
- External network, installation, build, canonical writes, publication and privileged actions require explicit grants/approval according to existing EKTA policy.
- Execute downloaded scripts and builds only in disposable sandboxes with resource, network and filesystem limits.
- Treat package install scripts, post-install hooks, model code, notebooks, archives and plugins as untrusted.
- Verify signatures where available, hashes always, SBOM/provenance where supported.
- Keep credentials in approved secret stores, never in Git, manifests or command-line logs.
- Protect OS registry/system paths through native installers and package managers; no blind registry edits.
- Kernel, driver, bootloader, firmware, flashing, device control and destructive operations require separate risk review, recovery path and explicit user confirmation.
- Record who/what authorized every side effect.
- Support cancellation, idempotency, rollback where technically possible, and truthful partial-failure reporting.

## 12. Delivery phases and measurable gates

### Phase 0 — Baseline and authority reconciliation
- Reconcile main SHA, open PRs, branch heads and exact-head CI.
- Inspect RAKE, AI Foundry, UCM, Agent Ecosystem, Knowledge Intelligence, UCEF, HyperCompress and Delivery.
- Identify canonical owners and duplicate/overlap risks.
- Output: current-state matrix and approved integration map.

### Phase 1 — Registered OMNIMIND role
- Add one profile to the existing agent registry.
- Add charter, role contract, gap-learning protocol, source directory and memory crosswalk.
- Keep execution disabled; validate schema, YAML, links and identifier integrity.
- Output: reviewable role package and PR.

### Phase 2 — Resource learning vertical slice
- Select 10 small, license-clear, diverse software resources.
- Discover → catalog → pin → acquire → hash → inspect → extract docs → index → test procedure → record evidence.
- Output: 10 evidence-backed knowledge/capability records and reproducible reports.

### Phase 3 — Installer vertical slice
- Support one Windows package route and one Linux package route first.
- Add platform preflight, local cache lookup, install adapter, verification and failure report.
- Office <=15-minute target is one named acceptance test, not a universal promise.
- Output: end-to-end tested installs on reference environments.

### Phase 4 — Regeneration and packaging
- Script-to-executable for selected supported languages.
- Source-to-binary using pinned toolchains and complete dependency locks.
- Portable/native/offline packages; compression and dedup only after correctness.
- Output: reproducible build/install artifacts and SBOMs.

### Phase 5 — Durable scale and multi-worker operations
- External object store/NAS, backup and restore, cache policy, self-hosted workers.
- Add retrieval benchmarks, graph coverage and agent execution controls.
- Scale only after 1% sample measurements and restore tests.

### Phase 6 — Capability expansion
- Add platform, language, application and hardware adapters based on measured demand and verified resource availability.
- Retire stale procedures when sources, licenses or compatibility change.

## 13. Acceptance criteria

A release candidate is not accepted unless:
1. Role profile validates against the canonical agent-profile schema.
2. No duplicate agent ID or competing memory/resource registry is introduced.
3. Every knowledge claim points to source/evidence and a revision or retrieval locator.
4. Unknown/contradictory/unsupported states remain visible.
5. Acquisition is resumable, bounded, hash-verified and license-gated.
6. No downloaded payload is executed during ingestion.
7. Install/build operations are permission-gated, sandboxed and auditable.
8. A reference Windows install and Linux install pass on exact recorded environments.
9. Office 15-minute target is measured end-to-end on a named reference environment.
10. Artifact vault backup and independent restore pass.
11. Exact-head CI passes and review is complete before merge.
12. Documentation states exactly what is implemented, tested, verified, blocked and not run.

## 14. Current decision

**GO:** register the OMNIMIND role, integrate existing authorities, build a small verified learning/install vertical slice, and establish durable storage.

**NO-GO for now:** claiming 100-TB acquisition, universal autonomous execution, full RAG coverage, fully learned software catalog, production-grade cross-platform installer, or autonomous self-modification.

The right strategy is to make the system useful at small scale first, while ensuring every added resource increases reusable capability rather than merely increasing disk usage.

## 15. Source references

- [EKTA SOURCE](../../SOURCE/README.md)
- [RAKE](../../SOURCE/RAKE/README.md)
- [AI Foundry](../AI_FOUNDRY/README.md)
- [Agent Ecosystem](../AGENT_ECOSYSTEM/README.md)
- [UCM](../UCM/README.md)
- [Knowledge Intelligence](../KNOWLEDGE_INTELLIGENCE/README.md)
- [Resource Vault launch report](../RESOURCE_VAULT/LAUNCH_REPORT_2026-12-20.md)
- [Repository intelligence audit](../audits/EKTA_REPOSITORY_INTELLIGENCE_AUDIT_2026-12-20.md)
- [Integration and dependency register](../audits/EKTA_INTEGRATION_AND_DEPENDENCY_REGISTER_2026-12-20.md)
- [GitHub Actions limits](https://docs.github.com/en/actions/reference/limits)
- [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)


## Companion documents

- [Source directory and unknown-skill learning queue](SOURCE_DIRECTORY_AND_LEARNING.md)
- [Brain, graph, memory and database crosswalk](MEMORY_GRAPH_AND_BRAIN.md)


## 16. 2026-12-21 integration audit update

The earlier OMNIMIND branch was closed and must not be merged: it had diverged from current `main` by 199 commits behind and its validation run failed in an unrelated repository-wide unit-test import. The failing test was `tests/test_web_adapter.py`, which could not import `tools/build_web_adapter.py` due to a malformed regex literal on that older branch. The current `main` version of that file uses a triple-quoted raw regex and no longer contains that syntax error. This does not prove the full current-main CI is green; it only identifies and separates the historical failure from OMNIMIND.

This v0.2 branch is created from current `main`. Re-run exact-head CI and schema validation. Do not copy the old branch wholesale, force-push over concurrent work, or merge based on historical checks.


## 17. Agent capability-contract gap discovered during v0.2.1 audit

The current canonical agent-profile and agent-task schemas do not define first-class INSTALL, CONFIGURE, REPAIR or PACKAGE capabilities. The OMNIMIND profile therefore remains a registered planning/research/inspection role and does not receive executable installation authority merely because its purpose mentions installation.

Do not smuggle these operations under BUILD, IMPORT or another unrelated capability. Before enabling installation, prepare a separate contract-impact change:
1. Define narrowly scoped capabilities and their risk classes.
2. Update both canonical schemas and all validators, fixtures, policy mappings and workflow planners.
3. Map each capability to a concrete adapter and exact target scope.
4. Add approval, sandbox, timeout, rollback/compensation and evidence requirements.
5. Test deny-by-default behavior, unauthorized calls, replay/idempotency and failure recovery.
6. Only then change the OMNIMIND profile from plan-only for the specifically verified operation.

This is a deliberate blocker, not a cosmetic missing enum. It prevents the project from claiming that an agent can install software before the execution contract and enforcement path exist.


## Companion document — installer execution contract

- [Simple user-facing installer workflow, platform adapter contract, security gates and 15-minute acceptance target](INSTALLER_EXECUTION_CONTRACT.md)
