# Knowledge-to-Capability Extraction Catalog

This catalog defines how EKTA converts computer-science knowledge into useful product and engineering features. It is a candidate backlog, not a claim that the listed features are implemented.

## Capability classes

| Class | Purpose | Typical interface |
|---|---|---|
| Knowledge navigation | Browse concepts, prerequisites, relations and learning paths | Web / PWA / API |
| Engineering analysis | Compare architectures, complexity, cost and constraints | Workbench / CLI |
| Build automation | Reproducible project generation and packaging | CLI / pipeline |
| Verification | Execute schemas, tests, static checks and evidence capture | CLI / CI |
| Runtime operations | Inspect health, logs, resources and lifecycle | CLI / API / UI |
| Integration adapters | Connect external tools through bounded contracts | API / MCP / plugin |
| Data intelligence | Search, graph, vector retrieval, lineage and evaluation | API / local service |
| Security assurance | Threat models, SBOM, provenance, policy and scanning | CI / CLI |
| Product engineering | Convert capability gaps into validated MVPs | Decision Lab / Execution Lab |

## Prioritized candidate capabilities

| Priority | Candidate capability | Knowledge basis | Proposed outcome | Existing owner to inspect | Acceptance evidence |
|---|---|---|---|---|---|
| P0 | Knowledge coverage auditor | AL, DM, SE | Detect unmapped areas, missing concepts and weak source coverage | Encyclopedia, taxonomy, graph | Coverage report with denominator and stable IDs |
| P0 | Repository architecture explorer | SE, OS, DM, HCI | Navigate path ownership, modules, dependencies and interfaces | Repository Platform, Atlas Explorer | Exact-tree inventory and tested navigation |
| P0 | Knowledge-to-code traceability | SE, SDF, SEC | Trace concept → requirement → capability → code → test | Execution Lab, graph, evidence | No dangling trace links in validation |
| P0 | Reproducible engineering validator | SDF, SE, SEC | Run schema, link, policy, test and provenance checks | tools/, tests/, CI | Deterministic CLI and CI report |
| P1 | Technology selection workbench | AL, SE, SEP | Compare tools by license, maturity, platform, cost and fit | ESIA, Decision Lab | Evidence-backed comparison with explicit unknowns |
| P1 | Dependency and SBOM inspector | SEC, DM, SE | Produce dependency inventory, license and vulnerability evidence | SOURCE, CI, security | SBOM and policy report tied to build |
| P1 | Offline readiness analyzer | OS, NC, DM, SEC | Identify missing dependencies and verify network-disabled setup | Runtime Modes, Delivery | Clean offline install/test record |
| P1 | API and adapter contract tester | FPL, NC, SE | Validate external integration compatibility and error semantics | Plugin Orchestration, schemas | Contract tests and compatibility matrix |
| P1 | Performance benchmark runner | AL, AR, OS, PDC | Compare runtime and tool performance on defined workloads | Runtime, execution tools | Reproducible benchmark dataset |
| P1 | AI/RAG evaluation harness | AI, DM, SEC, MSF | Measure retrieval, groundedness, latency and resource cost | Knowledge Intelligence, AI Atlas | Versioned evaluation set and report |
| P2 | Architecture decision assistant | SE, HCI, SEP | Generate alternatives, trade-offs and ADR drafts | Decision Lab | Human-approved ADR and linked evidence |
| P2 | Learning/practice path generator | SDF, AL, FPL, HCI | Build prerequisite-aware exercises and practical labs | Encyclopedia, Atlas Explorer | Tested learning path and completion rubric |
| P2 | Cross-platform build matrix | SPD, OS, AR | Select and verify toolchains for Android, desktop, web and embedded | Android Forge, Delivery | Per-target build artifacts and device tests |
| P2 | Observability profile generator | OS, PDC, NC, SE | Define logs, metrics, traces and SLOs per service | Runtime, SRE documentation | Instrumentation tests and sample dashboards |
| P2 | Engineering product opportunity mapper | SEP, SE, AI, DM | Map user problems to reusable capability combinations | Invention Factory, Commercialization | Interview/experiment evidence and cost model |

## Capability selection scoring

Score each candidate from 0–5; keep evidence links beside each score.

`PriorityScore = 0.25×UserValue + 0.20×Reuse + 0.15×Feasibility + 0.15×RiskReduction + 0.15×CommercialPotential + 0.10×EvidenceReadiness`

Use this only as a transparent prioritization aid, not as an objective truth. Any score without evidence is marked UNKNOWN and excluded from the computed total until reviewed.

## Implementation sequence

1. **Inventory:** map existing modules, schemas, tests, registries and ownership before proposing new code.
2. **Gap analysis:** compare current evidence against capability acceptance requirements.
3. **Reuse decision:** identify the canonical owner; reject parallel registries and runtimes.
4. **Contract:** define inputs, outputs, errors, permissions and lifecycle.
5. **Test-first implementation:** add failing tests for new behavior before implementation.
6. **Integration:** connect through the approved owner interface.
7. **Verification:** run focused tests, full suite, static checks and exact-head CI.
8. **Evidence:** store commit SHA, workflow run, test report and limitations.
9. **Promotion:** update maturity only after independent evidence review.

## Commercial filters

Prefer capabilities that:
- solve a recurring and expensive workflow;
- reduce manual labor, rework or tool switching;
- can be demonstrated in a small MVP;
- reuse mature open-source components without copying or violating licenses;
- operate on low-cost hardware or offer a clear hosted option;
- have a defined buyer, measurable ROI and support boundary.

Do not prioritize breadth of feature lists over a working vertical slice.
