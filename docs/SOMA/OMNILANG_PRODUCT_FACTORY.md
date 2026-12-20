# OMNILANG inside SOMA — Polyglot Construction and Commercial Product Factory

**Document ID:** EKTA-SOMA-0005  
**Version:** 0.1.0  
**Status:** ARCHITECTURE PROPOSAL

## 1. Consolidated vision

The original language-combination question should not be solved by merging every programming language's syntax into one language. Languages encode different paradigms, type systems, memory models, execution models, ecosystems and trade-offs.

The practical opportunity is to let independent languages and libraries cooperate inside a single governed product body, then help the developer deliver a complete product.

OMNILANG is therefore a SOMA subsystem, not the whole platform.

## 2. Product family

- **OMNILANG Bridge:** connect existing languages, libraries and runtimes.
- **OMNILANG Studio:** compose, inspect and debug polyglot organs.
- **OMNILANG Runtime:** coordinate supported native, component and service execution.
- **OMNILANG Compiler Research:** investigate common IR and semantic transformations where useful.
- **OMNILANG Library Registry:** index capability, interface, version, platform, license and evidence.
- **OMNILANG Product Factory integration:** turn a composed body into target-specific release artifacts.
- **OMNI language research:** long-term exploration of a higher-level declarative language; not required for the MVP.

## 3. Interoperability mechanisms

| Mechanism | Best fit | Main costs/risks |
|---|---|---|
| Direct native call / FFI | tight in-process integration | ABI, memory ownership, panic/exception and lifetime rules |
| WebAssembly Component Model + WIT | portable component boundary where toolchains support it | interface and runtime feature limitations; host integration |
| gRPC + Protocol Buffers | independent services and network/process boundaries | latency, deployment and operational complexity |
| Shared file/schema exchange | batch and offline workflows | synchronization, consistency and schema evolution |
| Event/message bus | asynchronous decoupled collaboration | ordering, replay, delivery semantics and observability |
| Language-native bindings | ecosystem-specific reuse | generated binding quality and maintenance |

No single mechanism is best for every organ. SOMA chooses the narrowest sufficient boundary.

## 4. Initial language portfolio

| Language | Candidate responsibility |
|---|---|
| Rust | core engine, performance-critical and safety-sensitive modules |
| Python | AI, data processing, research and automation |
| Go | network services, orchestration and concurrent workers |
| TypeScript | web UI, developer tooling and application clients |

C/C++, Java, Kotlin, Swift, C#, Julia, R, Lua, Zig and other ecosystems can be added by capability and demand. There is no claim of complete support until an adapter is implemented and tested.

## 5. Why not one universal syntax first?

A new syntax cannot by itself unify:
- memory ownership and garbage collection;
- concurrency and scheduling;
- type systems and runtime representations;
- exceptions, panics and error values;
- numeric precision and units;
- async models;
- platform APIs and hardware access;
- dependency and license ecosystems;
- performance and deployment requirements.

A declarative body description can provide a common construction language without forcing all implementation code into one syntax.

## 6. Product Factory: full delivery chain

The developer should receive a complete product, not only an integration framework.

### Product lifecycle

`Idea → Requirements → Body Constitution → Architecture → Organ Selection → Implementation → Integration → Verification → Packaging → Release → Distribution → Support → Evolution`

### Engines

1. Idea and requirements engine.
2. Body architecture and genome engine.
3. Capability discovery and library sourcing.
4. Language and runtime selection.
5. Code and adapter generation.
6. UI/UX and accessibility.
7. Data and migration.
8. AI/model and agent integration.
9. Testing and verification.
10. Security and supply-chain assurance.
11. Build and reproducibility.
12. Packaging and signing.
13. Release and distribution.
14. Licensing, billing and entitlement.
15. Documentation, onboarding and support.
16. Observability, feedback and update orchestration.

These are functional workstreams, not a requirement to build 16 separate services.

## 7. Output targets

- Web application and PWA.
- Desktop application for declared operating systems.
- Android and iOS application.
- Backend/API and distributed service.
- Embedded firmware and IoT.
- 3D/XR and simulation.
- Hardware/software products.

Cross-platform delivery is conditional on target APIs, toolchains, dependencies, signing, certification and testing. "One click builds everything" is not a credible baseline promise.

## 8. Commercial release bundle

A commercial release may include:
- versioned binaries/installers or deployment bundle;
- source and reproducible build recipe;
- SBOM and dependency inventory;
- license and third-party notices;
- security and test reports;
- signed artifacts and provenance;
- migration, backup and rollback tools;
- user and administrator documentation;
- accessibility and localization evidence;
- privacy and data-handling disclosures;
- branding and store assets;
- product page and release notes;
- support, maintenance and update policy.

The exact bundle depends on product type and market.

## 9. Readiness gates

| State | Meaning |
|---|---|
| Built | an artifact was generated |
| Tested | declared tests passed |
| Release Candidate | a candidate is available for release evaluation |
| Production Ready | operational criteria pass for a named target |
| Commercial Ready | legal, security, distribution, documentation and support criteria pass for a named market |

A green build is not commercial readiness.

## 10. Business model opportunities

- Community/local edition.
- Professional developer and studio subscription.
- Enterprise and regulated deployment.
- Private registry and governance.
- Marketplace for organs, adapters, templates and bodies.
- Integration, migration and product engineering services.
- Support and lifecycle management.

Revenue hypotheses must be tested with customer discovery and actual willingness-to-pay data.

## 11. MVP

Build one end-to-end product body, not a universal factory:
- local-first desktop or web application;
- Rust core organ;
- Python analysis organ;
- TypeScript UI;
- explicit contracts;
- one organ replacement experiment;
- reproducible build;
- test and license report;
- release bundle and documentation.

Go can be added where a real service boundary is justified. The initial MVP must measure integration cost, reliability, performance and replacement effort against a conventional baseline.

## 12. Relationship to EKTA

Use the existing Software Intelligence Atlas, Language Systems Atlas, Rust Atlas, AI Systems Engineering Atlas, Capability Genome, Engineering Fabric, Universal Workbench, Runtime Modes and Invention Factory as canonical knowledge sources. Do not copy their registries into a new OMNILANG database.
