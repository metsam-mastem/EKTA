# JARYAN Android Forge — Project Charter

**Document ID:** EKTA-PROJ-JAF-0001  
**Version:** 0.1.0  
**Status:** PROPOSED BASELINE — configuration approved by owner  
**Configuration:** LOCAL / MULTI-ENGINE / PERSONAL-TO-COMMERCIAL

## 1. Mission

Provide a reproducible, local-first workbench that helps an individual or engineering team create, inspect, build, test and package Android applications through one consistent workflow, while allowing different Android technology stacks to be selected through replaceable engine adapters.

## 2. Problem

Android application creation currently requires coordinating requirements, project scaffolding, language/framework toolchains, SDK versions, build configuration, signing, tests, device/emulator execution, artifacts and documentation. AI-assisted code generation alone does not solve environment reproducibility, build failures, test evidence, credential safety or long-term maintainability.

Android Forge treats application generation as an engineering pipeline rather than a prompt-to-code shortcut.

## 3. Product outcomes

1. Capture a structured application brief and convert it into a versioned project manifest.
2. Check local prerequisites before generation or build.
3. Select an engine using explicit capability and compatibility data.
4. Generate projects from versioned templates.
5. Validate structure, configuration, dependencies and security-sensitive settings.
6. Invoke the native engine toolchain locally and preserve logs/exit codes.
7. Run configured tests and record exact evidence.
8. Export source and build artifacts with checksums and provenance.
9. Keep projects portable and independent of a particular AI chat or hosted vendor.
10. Support a controlled transition from personal use to a commercial product.

## 4. In scope for V0.1

- Canonical project identity and manifest schema.
- Multi-engine architecture and adapter contract.
- Initial engine capability registry design.
- Local environment discovery and prerequisite checks specification.
- Project lifecycle, artifact provenance and evidence model.
- CLI-first operator experience specification.
- Security, signing and commercial-readiness boundaries.
- EKTA integration and user/developer documentation.

## 5. Explicitly out of scope for V0.1

- Claiming a complete visual IDE or drag-and-drop designer.
- Autonomous unrestricted shell execution.
- Automatic Play Store publishing or account operations.
- Cloud-first generation or mandatory SaaS dependency.
- Storing signing keys or credentials in project files or Git.
- Guaranteeing that all engines compile on Android/Termux or low-resource devices.
- Supporting every framework, plugin, architecture or Android API level.
- Commercial distribution before licensing, privacy, security, support and legal review.

## 6. Configuration decisions

### Deployment = LOCAL

The control plane, workspace, project files, logs and default build execution are local. Localhost services, if introduced, must bind to loopback by default. Offline operation is a design goal, but SDK/package downloads may be required for initial setup and dependency resolution.

### Engine = MULTI

The engine layer is plugin-based. Candidate adapters, in recommended implementation order:

1. **Android Native (Kotlin + Gradle):** reference adapter and native capability baseline.
2. **Flutter (Dart + Flutter CLI):** cross-platform UI and application adapter.
3. **React Native / Expo:** JavaScript/TypeScript application adapter; native-module compatibility must be declared.
4. **Capacitor:** web-first hybrid adapter, later and only where justified.

The list is a target compatibility roadmap, not a claim that these adapters are implemented. An engine is selectable only when its adapter declares capabilities and its required toolchain is detected.

### Scope = PERSONAL → COMMERCIAL

The initial product is optimized for one owner and local projects. Commercialization is a gated evolution: team identity/access, project isolation, audit logs, licensing, privacy, support, secure signing, reproducible releases and operational policies must be implemented and reviewed before commercial claims.

## 7. Operating principles

- Local-first, portable, inspectable and reversible.
- Engine-neutral manifest; engine-specific details remain in adapters.
- Deterministic scaffolding and pinned toolchain metadata.
- No silent overwrites; generation must support preview and explicit conflict handling.
- Human approval before executing arbitrary project scripts or signing/releasing.
- Evidence before status promotion: PASS / FAIL / NOT RUN / BLOCKED.
- Secrets never enter source control, logs or exported project manifests.
- Generated source remains user-owned and editable, subject to third-party license terms.
- AI is an optional authoring assistant, not a hidden authority or required runtime.

## 8. Success measures

V0.1 succeeds when the schema is valid, engine contract is unambiguous, setup is reproducible on a documented host, a minimal project can be scaffolded and validated for at least one engine, and a local build can produce an artifact with captured logs and checksums. Multi-engine architecture is proven by a second adapter contract and compatibility test, not by merely listing framework names.

## 9. Governance

EKTA remains the canonical knowledge and documentation repository. Android Forge retains its subsystem identity and local implementation boundaries. No unrelated project is imported. Changes are additive, branch-based and reviewable. The default branch is not modified directly. Merge and release require owner review.

## 10. Open decisions

- Supported host OS matrix and minimum resource profile.
- Python/runtime packaging choice for the local orchestrator.
- First implementation language and CLI framework.
- Exact template licensing and third-party dependency policy.
- Whether Android Native or Flutter is the first executable vertical slice.
- Artifact retention and backup policy.
- Future AI provider interface and local model integration.
- Commercial license, pricing, support and distribution model.
