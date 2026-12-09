# JARYAN Android Forge — Architecture

**Document ID:** EKTA-ARCH-JAF-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Architecture overview

Android Forge is a local application factory organized around a stable project manifest and engine adapter boundary.

```mermaid
flowchart TD
  U[Owner / Developer] --> CLI[Local CLI / Future Desktop UI]
  CLI --> ORCH[Forge Orchestrator]
  ORCH --> SPEC[Brief + Project Manifest]
  ORCH --> ENV[Environment Doctor]
  ORCH --> REG[Engine Registry]
  REG --> AD[Engine Adapter]
  AD --> TPL[Versioned Template]
  AD --> TOOL[Local SDK / Build Toolchain]
  TOOL --> ART[APK / AAB / AAR / Source]
  ORCH --> QA[Validation and Test Runner]
  QA --> EV[Evidence + Build Report]
  ART --> STORE[Local Artifact Store]
  EV --> STORE
  STORE --> EXP[Export / Backup]
```

The diagram is a target architecture, not an implementation inventory.

## 2. Logical components

| Component | Responsibility | V0.1 status |
|---|---|---|
| Project Intake | Convert user brief to normalized requirements and manifest | Specified |
| Manifest Validator | Validate identity, engine, package ID, SDK and build profile | Schema added; runtime validator not implemented |
| Environment Doctor | Detect OS, CPU architecture, Java, Android SDK, Gradle, Flutter, Node and disk space | Specified |
| Engine Registry | Discover adapters and declared capabilities | Contract specified |
| Template Manager | Resolve pinned templates and preview file changes | Specified |
| Orchestrator | Coordinate lifecycle, approvals, logs and state | Specified |
| Build Runner | Execute allow-listed engine commands with timeout and captured output | Specified |
| Test Runner | Execute unit, instrumentation and static checks | Specified |
| Artifact Store | Store outputs, checksums, metadata and retention state | Specified |
| Evidence Ledger | Record revision, environment, commands, results and timestamps | Specified |
| UI | CLI first; desktop/web UI later | CLI target |
| AI Bridge | Optional interface for requirement extraction and code assistance | Future |

## 3. Project lifecycle

`NEW → BRIEFED → SPECIFIED → VALIDATED → SCAFFOLDED → BUILT → TESTED → PACKAGED → EXPORTED`

Failure states: `FAILED`, `BLOCKED`, `CANCELLED`. A project may return to `SPECIFIED` after a reviewed change. Lifecycle transitions must be recorded with timestamp, actor, input revision and outcome.

A state is not promoted because an AI agent says it is done. It requires the relevant validator or tool result.

## 4. Multi-engine adapter boundary

The orchestrator must not contain framework-specific build logic. Each adapter declares:
- Stable engine ID and supported adapter API version.
- Framework and supported version range.
- Required local tools and minimum versions.
- Supported project types and Android build targets.
- Capabilities (scaffold, validate, build debug, build release, test, install, export).
- Required environment variables and safe handling policy.
- Commands as structured argument arrays, never interpolated shell strings.
- Output artifact patterns and metadata mapping.
- Known limitations and unsupported features.

The adapter contract is defined in [ENGINE_CONTRACT.md](ENGINE_CONTRACT.md).

## 5. Recommended initial engine strategy

| Engine | Strength | Main constraints | Position |
|---|---|---|---|
| Kotlin + Gradle | Native Android APIs, predictable platform access | Java/Android SDK/Gradle setup and build complexity | Reference adapter |
| Flutter | Unified UI and multi-platform potential | Flutter SDK, Dart packages, plugin/native bridge constraints | Second executable candidate |
| React Native / Expo | Fast UI iteration and broad JS ecosystem | Native modules and prebuild/EAS distinctions; local Android builds still need native toolchain | Subsequent adapter |
| Capacitor | Reuse web technology and package into Android | Native plugin quality and WebView performance/behavior | Later adapter |

The engine registry must distinguish capability availability from toolchain readiness. A declared feature is not available on a host until all prerequisites are satisfied.

## 6. Local runtime and process model

- One local workspace root per owner; projects are isolated by directory and manifest ID.
- CLI is the first control surface. A future local API/UI must bind to loopback by default.
- All external process execution uses a fixed executable plus argument array, explicit working directory, bounded timeout, environment allow-list and captured stdout/stderr.
- No `shell=True`, command concatenation, implicit privilege elevation or arbitrary post-generation hooks.
- Build output and caches are separated from canonical source.
- A build record binds project manifest hash, source revision, engine version, toolchain versions, command, exit code, logs, artifact hashes and test evidence.

## 7. Artifact model

Supported artifact classes:
- Source export (directory or ZIP).
- APK (debug/internal or signed release).
- AAB (Play distribution package).
- Optional AAR for Android libraries.
- Build logs, test reports, SBOM and checksums where implemented.

Debug APK, signed release APK and AAB are different deliverables. Signing is a separate protected operation. Release signing credentials must be stored in OS-protected secret storage or a dedicated signing service, never in the repository or manifest. The default V0.1 path should create debug artifacts only until signing controls are implemented.

## 8. Security model

Threats include malicious templates/dependencies, prompt-injected project content, arbitrary generated scripts, path traversal, dependency confusion, secret leakage, unsafe Gradle tasks, compromised SDKs and accidental release signing.

Required controls:
1. Treat generated source, templates and dependency metadata as untrusted input.
2. Preview file writes and reject paths escaping the project root.
3. Require explicit approval for script execution, dependency installation, device installation, signing and release operations.
4. Use least privilege; do not run the orchestrator as administrator/root.
5. Pin template revisions and record dependency lockfiles.
6. Redact secrets from logs and reports.
7. Restrict local service binding to loopback; add authentication before any LAN exposure.
8. Keep signing keys outside Git and outside generated project archives.
9. Provide cancellation and process timeouts.
10. Record all high-impact actions in an audit/evidence log.

## 9. EKTA integration boundaries

- EKTA taxonomy remains canonical; do not create a duplicate master taxonomy.
- Forge-specific engine IDs and manifest schema live under the subsystem's declared paths.
- Architecture decisions and trade-offs are recorded under EKTA decision governance.
- Playbooks link to canonical concepts and existing workflows; they do not copy them.
- Generated indexes/reports are derived artifacts and must identify source revision and generator version.
- No changes to EKTA's existing runtime API or search behavior are required for this documentation/schema foundation.

## 10. Quality attributes

| Attribute | Required direction |
|---|---|
| Reproducibility | Pinned templates/toolchain metadata; deterministic manifests |
| Portability | OS-aware adapters; avoid host-specific absolute paths in project records |
| Extensibility | Versioned adapter API and capability declarations |
| Safety | Explicit approvals, least privilege, bounded execution |
| Observability | Structured lifecycle events, logs, evidence and artifact hashes |
| Maintainability | Small modules, adapter isolation, automated contract tests |
| Offline use | Core manifest/validation/scaffolding should not require hosted AI |
| Commercial evolution | Tenant/project isolation and audit/security gates before multi-user use |
