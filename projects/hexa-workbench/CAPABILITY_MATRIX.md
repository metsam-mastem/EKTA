# HEXA Capability Matrix — Existing EKTA Registries

**Snapshot:** 2026-12-24  
**Source registries:** `orchestration/plugins.yml`, `orchestration/agents.yml`, `orchestration/processing-engines.yml`  
**Purpose:** expose real registry maturity without presenting proposals as executable tools.

The revision-bound automated capability, graph, traceability and offline-readiness results are recorded in [AUTOMATED_AUDIT_SNAPSHOT.md](AUTOMATED_AUDIT_SNAPSHOT.md). Treat that report as a historical evidence snapshot, not a current-head result.

## 1. Plugin registry

Registry total: 16. Two entries are marked `available`; fourteen are `research_only`.

| Plugin ID | Registry name | Registry status |
|---|---|---|
| `ekta.knowledge.core` | EKTA Knowledge Core | AVAILABLE |
| `ekta.hes.workflow-planner` | EKTA HES Workflow Planner | AVAILABLE |
| `altium.designer.adapter` | Altium Designer Adapter | RESEARCH_ONLY |
| `proteus.design-suite.adapter` | Proteus Design Suite Adapter | RESEARCH_ONLY |
| `arduino.cli.adapter` | Arduino CLI Adapter | RESEARCH_ONLY |
| `raspberry-pi.edge.adapter` | Raspberry Pi Edge Adapter | RESEARCH_ONLY |
| `plugin-autopilot` | JARYAN Plugin Autopilot Guidance | RESEARCH_ONLY |
| `plugin-creator` | JARYAN Plugin Creator Guidance | RESEARCH_ONLY |
| `plugin-creator-plus` | JARYAN Plugin Creator Plus Guidance | RESEARCH_ONLY |
| `gpt-to-plugin` | GPT to Plugin Conversion Guidance | RESEARCH_ONLY |
| `plugin-eval` | Plugin Evaluation Guidance | RESEARCH_ONLY |
| `universal-plugin-installer` | Universal Plugin Installer Guidance | RESEARCH_ONLY |
| `personal-control-plane` | Personal Control Plane Guidance | RESEARCH_ONLY |
| `jaryan-rea-lab` | JARYAN REA Lab Guidance | RESEARCH_ONLY |
| `jaryan-reverse-engineering-lab` | JARYAN Reverse Engineering Lab Guidance | RESEARCH_ONLY |
| `engineering-atlas-research` | Engineering Atlas Research Guidance | RESEARCH_ONLY |

`AVAILABLE` is the registry declaration, not proof that a plugin is currently connected to a user's ChatGPT session or authorized for every action. `RESEARCH_ONLY` entries are guidance/candidate records, not callable adapters.

## 2. Agent registry

Registry total: 14 profiles. These are role definitions, not 14 running background processes.

| Agent ID | Role | Responsibility |
|---|---|---|
| `ekta.orchestrator` | workflow_coordinator | Workflow coordination |
| `ekta.research` | source_research | Source discovery and research |
| `ekta.knowledge` | knowledge_engineering | Knowledge structuring |
| `ekta.engineering` | engineering_analysis | Engineering analysis |
| `ekta.developer` | software_implementation | Software implementation |
| `ekta.reviewer` | independent_review | Independent technical review |
| `ekta.validation` | verification_and_quality | Verification and quality |
| `ekta.documentation` | technical_documentation | Technical documentation |
| `ekta.data` | data_analysis_and_quality | Data analysis and quality |
| `ekta.operations` | repository_and_workflow_operations | Repository/workflow operations |
| `ekta.security` | security_policy_and_supply_chain | Security and supply-chain policy |
| `ekta.hardware.architect` | hardware_system_architecture | Hardware architecture |
| `ekta.hardware.worker` | bounded_hardware_job_worker | Bounded hardware jobs |
| `ekta.omnimind` | universal_software_intelligence | Cross-domain software intelligence |

## 3. Processing-engine registry

Registry total: 21; 13 `PARTIAL`, 8 `PROPOSED`.

| Engine ID | Function | Maturity |
|---|---|---|
| `EKTA-ENG-INGEST` | Source Ingestion | PARTIAL |
| `EKTA-ENG-NORMALIZE` | Content Normalization | PARTIAL |
| `EKTA-ENG-CLASSIFY` | Taxonomy Classification | PROPOSED |
| `EKTA-ENG-EXTRACT` | Structured Extraction | PARTIAL |
| `EKTA-ENG-INDEX` | Knowledge Indexing | PARTIAL |
| `EKTA-ENG-GRAPH` | Knowledge Graph Projection | PARTIAL |
| `EKTA-ENG-RETRIEVE` | Evidence-aware Retrieval | PARTIAL |
| `EKTA-ENG-SEMANTIC` | Semantic Retrieval | PROPOSED |
| `EKTA-ENG-REASON` | Reasoning and Synthesis | PROPOSED |
| `EKTA-ENG-MATH` | Mathematical Computation | PARTIAL |
| `EKTA-ENG-GEOMETRY` | Geometric Computation | PARTIAL |
| `EKTA-ENG-VISION` | Computer Vision | PROPOSED |
| `EKTA-ENG-DOCUMENT` | Document Processing | PARTIAL |
| `EKTA-ENG-VALIDATE` | Contract and Quality Validation | PARTIAL |
| `EKTA-ENG-PROVENANCE` | Provenance and Evidence | PARTIAL |
| `EKTA-ENG-WORKFLOW` | Workflow Planning | PARTIAL |
| `EKTA-ENG-ANALYTICS` | Engineering Analytics | PARTIAL |
| `EKTA-ENG-SIMULATION` | Engineering Simulation | PROPOSED |
| `EKTA-ENG-SIGNAL` | Signal and Time-series Analysis | PROPOSED |
| `EKTA-ENG-HARDWARE` | Hardware and Instrument Integration | PROPOSED |
| `EKTA-ENG-EXPORT` | Artifact Export and Packaging | PROPOSED |

## 4. Skill packages and prompt assets

The capability-genome audit reports `skill_registry_status: NOT_REGISTERED`. A separate source-tree audit found 12 explicit `SKILL.md` files and three prompt-library assets. The repository's Agent Skills standard deliberately keeps skill ownership in existing subsystems and does not authorize a parallel canonical registry or autonomous runtime. HEXA therefore exposes a derived, read-only [Skill Source Index](SKILL_SOURCE_INDEX.md), not a new execution authority.

## 5. HEXA activation rules

1. Read the canonical registry; do not copy it into a second editable registry.
2. Show registry status and implementation maturity separately.
3. Before invoking a plugin or worker, resolve its operation contract, input/output schema, permission scope, resource requirements and side effects.
4. A registered agent profile does not start a process. A registered engine does not guarantee a working adapter.
5. The HES planner may produce deterministic execution waves; it is not a general-purpose scheduler.
6. Model-generated plans are untrusted until schema, dependency, policy and resource checks pass.
7. Workers execute only through an explicit, bounded adapter and return revision-bound evidence.

## 6. Current practical interpretation

- **Usable registry foundations:** Knowledge Core and HES Workflow Planner are marked available; existing read-only EWAR/UEIL surfaces expose capability discovery.
- **Partially implemented engines:** ingestion, normalization, extraction, indexing, graph projection, evidence retrieval, math, geometry, documents, validation, provenance, workflow planning and analytics need per-operation acceptance tests.
- **Proposed engines:** taxonomy classification, semantic retrieval, synthesis, vision, simulation, signal analysis, hardware integration and export need implementation before they can be advertised as operational.
