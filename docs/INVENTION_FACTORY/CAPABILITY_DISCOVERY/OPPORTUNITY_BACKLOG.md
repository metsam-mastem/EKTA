# Opportunity Backlog

**Package:** EKTA-IF-CD-001  
**Status:** PROPOSED; no opportunity in this backlog is represented as implemented.

Each opportunity is intentionally bounded. The first deliverable should produce inspectable evidence and should not require a new platform.

## IF-CAP-001 — Capability Compiler

**Hypothesis:** A problem description can be transformed into a traceable, human-reviewed plan composed from existing EKTA knowledge, skills, tools, engines and execution contracts.

**Reuse:** PROMETHEUS capability domain; EEE capability inventory and YEE Capability Genome Builder; EKTA Studio; Agent Ecosystem; Plugin Orchestration.

**MVP:** A deterministic, read-only planner. Input: problem statement, target environment, constraints and acceptance criteria. Output: ranked capability references, prerequisites, proposed toolchain, unresolved assumptions, risks and test plan. Every recommendation must link to canonical EKTA IDs or be explicitly marked as an unregistered proposal.

**Acceptance:** schema-valid output; all referenced IDs resolve; missing prerequisites are reported; same input and pinned repository revision produce deterministic output; no tools are executed.

**Defer:** autonomous code generation, agent execution, self-modifying plans and a new capability registry.

## IF-KDI-001 — Knowledge Discovery Intelligence

**Hypothesis:** Existing Discovery, source/claim evidence and typed graph assets can be composed into a repeatable technology-discovery workflow.

**Reuse:** Discovery, Knowledge Intelligence, Invention Factory source/claim registries, canonical graph and Decision Lab.

**MVP:** One case study that maps a concrete engineering problem to source-backed candidate technologies, typed relationships, conflicts, gaps and next experiments.

**Acceptance:** every factual claim links to a source/claim record; hypotheses are distinct from facts; unsupported edges remain unresolved; the report records search scope and access date.

**Defer:** automatic novelty claims and universal autonomous scientific discovery.

## IF-RND-001 — RE-NODE Hardware Reuse

**Hypothesis:** A capability-based assessment can identify safe, useful second-life roles for selected surplus devices and boards more reliably than classifying them only by original product category.

**Reuse:** HES, EID, Orchestration Atlas resource plane, Invention Factory portfolio and existing asset/evidence conventions.

**MVP:** A hardware assessment record for one known device: identity, CPU/MCU, memory, storage, interfaces, boot/firmware status, measured idle/load power where safe, thermal observations, operating-system compatibility, security state, known faults and candidate roles.

**Acceptance:** identity and measurement provenance are retained; unknown values remain unknown; candidate roles include prerequisites and confidence; no board is powered or modified without an explicit safe test procedure.

**Defer:** universal motherboard conversion, distributed scheduler, battery or mains modification and autonomous physical control.

## IF-F2A-001 — Failure-to-Asset

**Hypothesis:** Failure reports, corrective actions and test evidence can become reusable engineering lessons when linked to exact revisions, environments and affected requirements.

**Reuse:** UPDS document lifecycle, UCM memory representation, Invention Factory experiments, source/evidence registries and project continuity.

**MVP:** A structured failure/lesson record with symptom, context, expected/actual result, reproduction steps, hypotheses, tests, confirmed cause or unknown status, corrective action, retest evidence and affected revision.

**Acceptance:** failed and inconclusive tests remain visible; a lesson cannot be promoted to verified without retest evidence; links resolve to source revision and project/requirement IDs.

**Defer:** a second incident database, automatic root-cause certainty and cross-project data exposure without authorization.

## IF-PFL-001 — Engineering Preflight

**Hypothesis:** A pre-execution assessment can identify compatibility, resource, dependency, security and validation gaps before costly implementation begins.

**Reuse:** Decision Lab, EEE, Execution Environment, tool catalogs, project requirements and existing CI/validation contracts.

**MVP:** A read-only preflight report for one target (initial candidate: Android/Termux). It checks declared target constraints against pinned tool/runtime metadata and produces PASS/FAIL/NOT RUN/BLOCKED per criterion.

**Acceptance:** all checks cite their input evidence; estimates are labeled estimates; unknown environment facts are not guessed; no install, build, network mutation or system change is performed.

**Defer:** universal feasibility oracle and claims of exact cost/performance prediction.

## IF-POL-001 — Polyglot Engineering Optimizer

**Hypothesis:** Language selection should be made per subsystem against explicit requirements and lifecycle cost, not by choosing one language as a project-wide identity.

**Reuse:** Software Engineering Atlas, Decision Lab, EEE toolchain inventory and project ADRs.

**MVP:** A decision worksheet comparing at least two viable implementation options for one real subsystem. Criteria include target support, runtime, performance evidence, memory, ecosystem, security, maintainability, interoperability, developer capability and total lifecycle cost.

**Acceptance:** weights and assumptions are explicit; hard constraints eliminate invalid options; sensitivity analysis shows whether small weight changes alter the recommendation; decision is recorded as an ADR.

**Defer:** an automated compiler that rewrites arbitrary projects across languages.

## IF-VME-001 — Verifiable Engineering Memory

**Hypothesis:** Engineering decisions and operational knowledge become more reliable when each record is revision-bound and separates observation, inference, test and verification.

**Reuse:** UCM, UPDS, Git history, source registry, evidence registry and existing status vocabulary.

**MVP:** A crosswalk and example record linking one decision, one source revision, one execution event and one test result without introducing a second memory store.

**Acceptance:** provenance fields resolve; superseded records remain traceable; derived summaries identify their source revision; uncertainty and access scope are explicit.

**Defer:** replacement of UCM, a parallel graph or automatic capture of private human knowledge.

## IF-MKT-001 — Capability Marketplace

**Hypothesis:** A narrowly scoped engineering service can be packaged and sold as a defined outcome, with its underlying workflow represented as reusable capabilities.

**Reuse:** Commercialization, AI Business Ecosystem, EEE, Invention Factory and the current Applied Systems Studio workstream (PR #332; review independently).

**MVP:** One service offer with target customer, problem evidence, deliverables, exclusions, pricing hypothesis, delivery workflow, acceptance criteria and customer interview/pilot plan.

**Acceptance:** at least one real customer discovery conversation is recorded before market-fit claims; delivery effort and direct costs are measured; no revenue is claimed before payment evidence.

**Defer:** a multi-vendor public marketplace, automated payments and platform commissions.

## IF-AEL-001 — Autonomous Engineering Lab

**Hypothesis:** Experiment planning and evidence analysis can be partially automated while keeping experiment authorization, safety and interpretation under human control.

**Reuse:** Invention Factory experiments, Execution Lab, VES/MUA, HES, EKTA Studio and Plugin Orchestration.

**MVP:** A software-only experiment planner for one bounded simulation or dataset. It creates a hypothesis, variables, protocol, expected outputs, safety/ethics notes, reproducibility manifest and analysis template.

**Acceptance:** experiment is reproducible from pinned inputs; no external action occurs; raw observations and derived interpretations remain separate; a human approves any real-world experiment.

**Defer:** autonomous lab hardware control, unrestricted self-directed research and unsupported scientific conclusions.

## IF-DTC-001 — Digital Twin of Capability

**Hypothesis:** A typed, revision-bound model of one capability can improve compatibility planning and impact analysis across software and hardware assets.

**Reuse:** VES/MUA, EEE, HES, EKTA Studio asset model and canonical graph relations.

**MVP:** Model one bounded capability (for example, a local sensor-ingestion service) with inputs, outputs, interfaces, dependencies, resource requirements, constraints, failure modes, test evidence and source revision.

**Acceptance:** model fields map to existing canonical identities; unknown properties remain unknown; model is explicitly a descriptive model, not a validated physical simulation; changes can be diffed across revisions.

**Defer:** a universal physics simulator or a second canonical asset graph.

## Cross-opportunity dependencies

| Dependency | Needed by | Existing owner |
|---|---|---|
| Stable capability references | CAP, PFL, POL, DTC | EEE / canonical registries |
| Source and claim provenance | KDI, F2A, VME, AEL | Invention Factory / evidence contracts |
| Revision-bound run/test evidence | CAP, F2A, PFL, VME, AEL | UPDS / Execution Lab |
| Hardware identity and measurements | RND, DTC, AEL | HES / EID |
| Decision and trade-off records | CAP, PFL, POL, MKT | Decision Lab |
| Customer and delivery evidence | MKT | Commercialization |

## Prioritization rule

Do not rank opportunities by novelty language. Score each candidate using:
- customer/problem evidence;
- time to first useful result;
- implementation effort;
- direct cost and resource requirements;
- technical uncertainty;
- safety/security/license risk;
- reuse of existing EKTA assets;
- reversibility and learning value.

A weighted score is a triage aid, not proof of feasibility or market demand.
