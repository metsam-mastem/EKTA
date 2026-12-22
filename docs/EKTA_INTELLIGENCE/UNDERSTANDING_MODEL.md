# EKTA — Understanding and Intelligence Model

**Status:** PROPOSED target model; current-state assessment included  
**Date:** 2026-12-09

## 1. Why this document exists

EKTA must distinguish between having information, representing its meaning, and reasoning or acting correctly with that information. A large repository is not automatically an intelligent system. A graph is not automatically understanding. A successful CI run is not proof of engineering correctness.

## 2. Three levels of understanding

### Level 1 — Knowledge Storage

The system can preserve and retrieve documents, source code, schemas, datasheets, references, canonical identities, revisions, aliases, provenance, claims, evidence, decisions and test records.

**Current assessment:** substantial foundation exists in Git-native records, source/evidence conventions, taxonomy, EID and local-first runtime. Coverage is not exhaustive and varies by repository area.

### Level 2 — Structural and Semantic Understanding

The system can represent canonical concepts and aliases; independent classification axes (territory, domain, layer, knowledge type); typed directed relations with provenance and status; component hierarchies, dependencies, interfaces and constraints; and cross-references among requirements, designs, code, tests, tools and evidence.

It can answer structural questions such as what depends on a component, which requirements a design claims to satisfy, which evidence supports a claim, and where a relation remains unresolved.

**Current assessment:** meaningful foundations exist in taxonomy, stable IDs, typed concept graph, UMSF, USDO, MUA, VEL/VES and EID. Repository-wide semantic coverage is incomplete. Current graph generation is not a full graph of all repository files, projects and source code.

### Level 3 — Engineering Reasoning and Action

The system can compare alternatives under explicit constraints; calculate and analyze with traceable assumptions; detect contradictions, missing dependencies and unsupported claims; propose architecture and experiments; plan multi-tool workflows; execute approved operations through adapters; verify outputs against requirements and independent evidence; and learn from failed hypotheses and measured deviations.

**Current assessment:** this is a target capability, not a completed EKTA capability. Some bounded validators and runtimes exist, but generalized engineering reasoning, autonomous tool use and comprehensive hardware validation are not established.

## 3. Five Engineering Intelligence capabilities

| Capability | Responsibility | Required evidence |
|---|---|---|
| Semantic Intelligence | Understand terms, identities, aliases, relations and context | Canonical records, typed graph, provenance, coverage and unresolved links |
| Architectural Intelligence | Understand system decomposition, interfaces, constraints and dependencies | Architecture models, dependency graph, versioned interfaces and impact tests |
| Analytical Intelligence | Compare, calculate, model and detect contradictions | Explicit assumptions, units, methods, source data, uncertainty and reproducible calculations |
| Operational Intelligence | Select and coordinate tools, plugins, agents and workflows | Capability registry, permission grants, execution manifests, logs and outputs |
| Verification Intelligence | Check whether a result satisfies its claims and requirements | Independent tests, exact revision, environment, evidence, reviewer and acceptance criteria |

No one capability substitutes for another. A semantically correct description can still contain a bad calculation; a successful tool execution can still produce an invalid design.

## 4. Understanding contract

Every system answer or generated engineering recommendation should identify the question and interpretation; canonical concepts and revisions used; source/evidence supporting material claims; assumptions, constraints and units; unresolved ambiguity and contradictory evidence; reasoning or calculation method; tool/plugin and version used; validation performed and what was not validated; and confidence or abstention reason where evidence is insufficient.

Use UNKNOWN, AMBIGUOUS, NOT_RUN and BLOCKED rather than filling gaps with invented certainty.

## 5. Measurable maturity

Track separate measures:
- Knowledge coverage: indexed and catalogued scope / declared scope.
- Relation resolution: resolved, unresolved, disputed and orphan edges.
- Provenance coverage: claims with source and revision / source-dependent claims.
- Retrieval quality: precision, recall and citation correctness on benchmark questions.
- Reasoning quality: correctness under controlled engineering benchmark cases.
- Contradiction quality: true-positive and false-positive rates.
- Operational reliability: successful, failed, cancelled and timed-out jobs.
- Verification quality: independent test coverage and reproducibility.
- Safety: denied unauthorized operations and policy violations (target zero).

Publish denominator, benchmark revision, dataset version and measurement method. Never report a percentage without its denominator.

## 6. Non-goals

Do not market EKTA as generally sentient or as fully understanding its repository. Do not infer semantic relations from proximity, shared words or visual layout alone. Do not promote a proposed or simulated result to verified physical truth. Do not use model confidence as a substitute for evidence. Do not hide uncertainty or failed experiments.

## Knowledge retrieval and interoperability

The RAG and MCP architecture is specified in [`docs/KNOWLEDGE_INTELLIGENCE/`](../KNOWLEDGE_INTELLIGENCE/README.md). RAG supplies source-grounded retrieval and evidence assembly; MCP supplies host/client/server interoperability. Both reuse the existing canonical knowledge, typed graph, provenance, Plugin Orchestration and policy boundaries. Their general-purpose runtime capabilities remain separately gated and must not be inferred from this conceptual model.

## 7. Relationship to HES

HES supplies a demanding engineering domain for exercising all three levels: Level 1 stores datasheets, component cases, design artifacts and measurements; Level 2 links components, pins, nets, firmware, board revisions, requirements and tests; Level 3 plans simulations and builds, compares results, and verifies designs against controlled bench evidence.

The Hardware Digital Twin is a versioned evidence-linked model that helps connect these levels; it is not itself proof of correctness.
