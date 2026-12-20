# SOMA Development Method — From Components to Coherent Products

**Document ID:** EKTA-SOMA-0003  
**Version:** 0.1.0  
**Status:** PROPOSED METHOD

## 1. Shift in development unit

Conventional development often begins with a language, framework, repository or service. SOMA begins with the **capability and responsibility of the intended system body**.

The developer does not first ask, "Which framework should I use?" The developer first asks:
- What entity are we building?
- What must it do?
- What must it never do?
- What belongs inside its boundary?
- Which responsibilities must exist?
- What evidence will prove each responsibility works?

Technology selection follows capability decomposition.

## 2. Body-first lifecycle

1. **Discover:** clarify user problem, environment, stakeholders and constraints.
2. **Constitute:** establish identity, mission, boundary, policies and non-goals.
3. **Decompose:** map required capabilities into organs and subsystems.
4. **Source:** search EKTA and external ecosystems for candidate components.
5. **Adjudicate:** compare candidates by capability, maturity, platform, license, security, performance and evidence.
6. **Contract:** define technical, semantic, behavioral, resource and lifecycle contracts.
7. **Compose:** integrate organs using the least costly safe mechanism.
8. **Verify:** test organ contracts, cross-organ behavior, whole-body invariants and failure handling.
9. **Package:** build target-specific artifacts and supply-chain evidence.
10. **Release:** sign, publish, document, support and maintain.
11. **Observe:** collect operational evidence and user feedback.
12. **Evolve:** propose and validate body-genome changes without losing identity or history.

## 3. Capability-first decomposition

A capability is a user-visible or system-level ability. An organ is a governed implementation responsible for one or more related capabilities.

Example: an offline document and knowledge product.

| Capability | Candidate organ | Evidence |
|---|---|---|
| Import files | ingestion | format fixtures and import tests |
| Detect file types | identification | corpus precision/recall and edge cases |
| Extract text | extraction | language and layout test corpus |
| Store metadata | metadata store | schema and migration tests |
| Search | retrieval | relevance and latency evaluation |
| Preview | rendering | visual regression and format coverage |
| Version content | history | deterministic change and restore tests |
| Protect data | security | threat model and access tests |
| Export | delivery | round-trip and integrity tests |

The same capability can be fulfilled by one library, several components, a native module or an external service.

## 4. Technology selection

Selection is constrained optimization, not popularity ranking.

For each candidate, record:
- functional fit;
- language and runtime;
- platform support;
- maintenance and release activity;
- license and redistribution obligations;
- security advisories and supply-chain posture;
- performance and resource profile;
- offline behavior;
- integration cost;
- testability and observability;
- vendor or network dependency;
- evidence quality and date.

A candidate with unknown license or unknown provenance is not automatically acceptable for a commercial product.

## 5. Polyglot construction and OMNILANG

OMNILANG is the interoperability workstream inside SOMA.

### Practical interoperability stack

- **In-process/native:** FFI and stable ABI where ownership and memory rules are explicit.
- **Portable components:** WebAssembly Component Model and WIT where supported by language toolchains and host runtime.
- **Service boundary:** gRPC and Protocol Buffers for independent processes and network services.
- **Build orchestration:** language-native build tools coordinated by a reproducible project build layer.
- **Compiler infrastructure:** LLVM/MLIR for compiler and transformation projects where justified; not a universal requirement.
- **Data interchange:** versioned schemas with explicit units, semantics and error models.

### Suggested initial language roles

| Language | Initial candidate role | Constraint |
|---|---|---|
| Rust | core, safety-sensitive libraries, performance-critical modules | FFI ownership and ABI need explicit contracts |
| Python | AI, research, data processing and automation | packaging and runtime footprint must be controlled |
| Go | network services, orchestration and concurrent workers | avoid unnecessary process boundaries |
| TypeScript | UI, developer experience and web clients | browser/runtime security and platform constraints |

These are initial role hypotheses, not exclusive language assignments.

## 6. Integration patterns

Use the narrowest sufficient boundary:
1. direct function call within one language/module;
2. native FFI for in-process cross-language calls;
3. Wasm component for portable sandboxed modules;
4. local IPC for process isolation;
5. RPC/event stream for distributed services;
6. human-reviewed manual workflow for high-risk physical or regulated operations.

Do not turn every organ into a microservice. Distributed boundaries add latency, failure modes, deployment cost and operational complexity.

## 7. Semantic compatibility

For every data or operation contract, define:
- canonical field meaning;
- units and precision;
- timezone and clock semantics;
- ordering and consistency;
- identity and reference behavior;
- null/missing/unknown distinction;
- error categories and retry safety;
- side effects and idempotency;
- ownership and lifetime;
- version compatibility.

Adapters should translate semantics explicitly. Silent coercion is a defect.

## 8. Verification gates

| Gate | Required evidence |
|---|---|
| G0 — Problem fit | accepted requirements and non-goals |
| G1 — Body constitution | identity, boundary and invariants |
| G2 — Organ readiness | candidate review, provenance and contracts |
| G3 — Integration | interface, semantic and behavioral tests |
| G4 — System verification | end-to-end, resilience, performance and security evidence |
| G5 — Release candidate | reproducible build and target-platform test |
| G6 — Commercial readiness | licensing, SBOM, notices, signing, documentation, distribution and support plan |

Passing a gate is target-specific and evidence-bound.

## 9. Product Factory

The product factory must produce a release bundle, not just an executable.

Potential outputs:
- source and reproducible build instructions;
- installers, binaries, containers, web deployment bundles or firmware images;
- versioned manifest and SBOM;
- dependency and license notices;
- test, security and performance reports;
- signature and provenance attestations;
- configuration and migration tools;
- documentation, onboarding and accessibility/localization assets;
- update, rollback and recovery mechanism;
- product metadata, branding and distribution package;
- support and maintenance policy.

Hardware bodies additionally need CAD/EDA source, BOM, sourcing alternatives, DFM/DFT, assembly instructions, manufacturing tests and relevant certification evidence.

## 10. MVP scope

First MVP should demonstrate:
- a single bounded local-first software body;
- two or three language/runtime boundaries;
- at least two organs with machine-readable contracts;
- one replaceable organ;
- a validator and deterministic build;
- integration and regression tests;
- dependency/license report;
- one packaged target artifact.

Do not begin with every language, every platform, every hardware class or a new universal programming language.

## 11. Metrics

Measure:
- time from requirement to verified organ;
- integration defects per boundary;
- percentage of organs with explicit contracts;
- percentage of dependencies with known license/provenance;
- organ replacement effort and regression rate;
- build reproducibility;
- offline capability coverage;
- test and evidence coverage;
- release failure and rollback rate;
- resource use versus declared envelope.

A claim of productivity improvement requires a baseline and repeatable measurement.

## 12. Commercial readiness distinction

- Built: artifact produced.
- Tested: declared tests passed.
- Release candidate: candidate is stable enough for release evaluation.
- Production ready: target operational requirements satisfied.
- Commercial ready: legal, security, packaging, distribution, documentation and support requirements satisfied for the target market.

These states must never be conflated.
