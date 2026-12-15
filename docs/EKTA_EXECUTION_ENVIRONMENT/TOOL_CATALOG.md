# EKTA Capability and Tool Catalog

**Document ID:** EKTA-EEE-CAT-0001  
**Version:** 0.1.0  
**Status:** REPOSITORY INDEX / NOT AN EXECUTION GRANT

This is a navigation and classification index. Canonical declarations remain in the referenced registries and source files. Do not copy this index into a second runtime registry.

## 1. Agent catalog

Canonical source: `orchestration/agents.yml`. Profiles currently include the following role families (exact IDs and capabilities are maintained in that file):

| Role family | Typical responsibility | Default execution posture |
|---|---|---|
| Orchestration | Task decomposition, routing and handoff | Plan only |
| Research | Source discovery and provenance | Plan only |
| Knowledge engineering | Concepts, taxonomy and graph proposals | Plan only |
| Engineering analysis | Calculations, designs and verification plans | Plan only |
| Software development | Isolated code changes and tests | Approval gated |
| Independent review | Diff, architecture and security review | Plan only |
| Validation | Test selection and evidence evaluation | Plan only |
| Documentation | Technical and operational documentation | Plan only |
| Data quality | Dataset quality and analytical validity | Plan only |
| Operations | Repository, CI, issue and PR operations | Approval gated |
| Security and policy | Threat, permission and supply-chain review | Plan only |
| Hardware architecture | Requirements, interfaces, budgets and verification | Plan only |
| Hardware execution worker | Bounded hardware jobs through approved adapters | Plan only |

The list is a role-family summary, not a promise that every profile has a live model, tool binding or runtime executor.

## 2. Script and CLI catalog

Canonical source directory: `tools/`. Current repository paths include:

| Script / package | Purpose |
|---|---|
| `tools/analyze_repository.py` | Repository analysis |
| `tools/audit_identifier_integrity.py` | Canonical identifier and reference audit |
| `tools/audit_reference_coverage.py` | Reference coverage audit |
| `tools/build_graph.py` | Knowledge graph build/export |
| `tools/ekta_cse_benchmark.py` | CSE benchmark runner |
| `tools/engineering_enablement_inventory.py` | Engineering enablement inventory |\n| `tools/capability_genome.py` | Revision-bound capability genome projection from canonical registries |
| `tools/pmcs_validation.py` | PMCS validation |
| `tools/uhcs_prototype.py` | UHCS prototype |
| `tools/upds_validation.py` | UPDS validation |
| `tools/validate_docs.py` | Documentation validation |
| `tools/validate_enablement.py` | Enablement contract validation |
| `tools/validate_execution_catalog.py` | Execution catalog validation |
| `tools/validate_orchestration.py` | Orchestration validation |
| `tools/validate_semantic_integrity.py` | Semantic integrity validation |
| `tools/validate_traceability.py` | Traceability validation |
| `tools/validate_frontend.py` | Frontend validation |
| `tools/knot_engineering/` | Knot topology and failure-scenario analysis |

This is a curated navigation list, not an exhaustive filesystem inventory. Use the repository tree and each script's CLI help/docstring for the complete current interface. Never invoke a script merely because it appears here.

## 3. Workflow and automation catalog

| Automation class | Canonical location | Intended use | Execution gate |
|---|---|---|---|
| Repository CI | `.github/workflows/validate.yml` | Docs, schemas, tests and integrity checks | GitHub Actions permissions |
| JARYAN workstation CI | `.github/workflows/jaryan-workstation.yml` | Workstation-specific checks | Workflow configuration |
| CESA Rust CI | `.github/workflows/cesa-rust.yml` | Rust component validation | Workflow configuration |
| Agent task routing | `runtime/ekta_runtime/agent_factory.py` | Deterministic profile routing | Plan only |
| Plugin workflow planning | `runtime/ekta_runtime/plugin_orchestrator.py` | DAG validation and wave planning | Plan only |
| Knowledge intake | `workflows/knowledge-intake.md` | Source-to-staging process | Human review before canonical promotion |
| Engineering organization | `workflows/ENGINEERING_ORGANIZATION_ORCHESTRATION.md` | Workstream and dependency coordination | Branch/PR governance |
| USDO orchestration | `workflows/USDO_ORCHESTRATION.md` | Specialist domain workflow | Domain-specific gates |
| GitHub documentation intake | `workflows/INGEST_GITHUB_DOCS.md` | Source ingestion and provenance | Rights/provenance review |
| Bot/webhook/scheduled automation | Future adapter class | Notifications, triage and scheduled tasks | Adapter + credentials + explicit grants |

GitHub Actions are repository automation, not the general-purpose EKTA agent runtime. Workflow dispatch, secrets, deployments and destructive jobs must remain separately controlled.

## 4. Tool and plugin catalog

Canonical source: `orchestration/plugins.yml`.

Existing declarations include:
- EKTA Knowledge Core — read-only knowledge, taxonomy, graph and evidence access.
- EKTA HES Workflow Planner — deterministic dependency and capability planning.
- Altium Designer adapter — research-only, future metadata/export integration.
- Proteus Design Suite adapter — research-only, future project inspection/simulation integration.
- Arduino CLI adapter — research-only, future board/build integration; flashing separately gated.
- Raspberry Pi Edge adapter — research-only, future edge inventory/integration; GPIO/device control not enabled.

The canonical registry may contain additional entries as it evolves. Always inspect the current registry and validator output before selecting a tool.

## 5. Processing engine catalog

Canonical source: `orchestration/processing-engines.yml`. Engine families include:
- Source ingestion and capture.
- Content normalization.
- Taxonomy classification.
- Structured extraction.
- Knowledge indexing and graph projection.
- Workflow planning and routing.
- Validation and evidence processing.
- Specialist domain engines registered by their owning workstreams.

Engine maturity is declared per entry. A named engine can be PROPOSED or PARTIAL; name presence is not evidence of executable implementation.

## 6. Skills catalog

Skills are reusable task instructions and operational playbooks, not executable permissions. No canonical Skill registry is currently identified by the capability-genome source set; the genome therefore reports `NOT_REGISTERED` and does not infer skills from arbitrary Markdown files. Store repository-owned skills under the owning subsystem or project. Each skill should declare:
- stable ID, version, purpose and owner;
- triggering conditions and non-trigger conditions;
- required context and input contract;
- steps, tool references and expected outputs;
- safety constraints and approval gates;
- validation procedure and evidence requirements;
- dependencies, compatibility and source/license.

External plugin skills remain governed by their provider and must be version-pinned before redistribution or offline bundling.

## 7. MCP and API integrations

MCP is an integration protocol, not a trust level. Each MCP server/tool must be represented by an adapter descriptor that includes:
- server identity, transport and endpoint trust;
- exact tool names and input/output schemas;
- read/write/execute/network/device permissions;
- credential reference (never the secret value);
- timeout, cancellation, rate limits and cost model;
- output sanitization, audit and evidence rules;
- provider/version compatibility and license terms.

The same applies to REST APIs, CLI tools, browser automation, local model endpoints and remote workers.

## 8. Workspace profiles

Initial profile candidates:
- Software engineering: Git, issue/PR tracker, editor, test runner, static analysis, build tools.
- AI/agent engineering: model gateway, prompt/skill registry, eval harness, MCP catalog, trace viewer.
- Research: browser/search, source capture, citation/provenance, notebooks and claim register.
- Electronics/hardware: EDA, firmware toolchain, simulator, serial monitor, instrument adapters and safety interlocks.
- Data engineering: SQL, Python, notebook, data quality, lineage and visualization.
- Creative production: asset library, image/audio/video tools, editor, render pipeline and rights register.
- Operations: logs, metrics, alerts, runbooks, backup/restore and incident workflow.
- Business/product: CRM, finance, sales, analytics, proposal and customer-support adapters.

Profiles compose existing tools; they do not bundle or install every candidate by default.

## 9. Tool selection checklist

Before a tool is offered as executable, verify:
1. Is its authoritative manifest present?
2. Is the implementation actually available at the declared version?
3. Is its license/source and redistribution status known?
4. Are platform and runtime constraints satisfied?
5. Are input/output schemas and resource bounds declared?
6. Is the requested capability granted to this actor and target?
7. Is the adapter isolated, cancellable and observable?
8. Are side effects and recovery behavior documented?
9. Are tests and evidence bound to the exact implementation revision?
10. Is there a safe fallback, or must the task be BLOCKED?

## 10. Derived capability genome\n\nThe read-only builder `tools/capability_genome.py` derives a revision-bound graph from the canonical agent, plugin, processing-engine, execution-capability and YEKSOO enablement registries. It is a projection, not a second registry or a replacement for the canonical concept graph. See [Capability Genome Builder](../ENGINEERING_ENABLEMENT/CAPABILITY_GENOME.md).\n\n## 11. Inventory maintenance

Update the canonical registry first, then update this navigation index. CI should validate every referenced path and detect stale links. A future generated catalog view should derive from canonical YAML/JSON and repository tree data rather than hand-maintained duplicate records.
