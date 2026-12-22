# UAPGE — Architecture

**Document ID:** EKTA-ARCH-UAPGE-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Architecture overview

```mermaid
flowchart TD
  SRC[Source Directory / Archive / Git Worktree / Pack] --> IN[Intake and Safe Inspection]
  IN --> DET[Project and Format Analyzer]
  DET --> PLAN[Build Route Planner]
  PLAN --> COMP[Compatibility and Toolchain Doctor]
  COMP --> POLICY[Policy and Approval Gate]
  POLICY --> COMP[Approved Adapter Invocation]
  COMP --> WEB[Web / PWA Adapter]
  COMP --> JAF[JAF Android Adapter]
  COMP --> WIN[Windows Desktop Adapter]
  COMP --> ZIP[Archive and Portable Adapter]
  WEB --> VAL[Validation and Test Runner]
  JAF --> VAL
  WIN --> VAL
  ZIP --> VAL
  VAL --> ART[Artifact Store + SHA-256 + Build Record]
```

The diagram is a target architecture, not an inventory of implemented components.

## 2. Planes and components

| Component | Responsibility | 0.1 status |
|---|---|---|
| Intake | Accept local paths and archive references; enforce size/path limits | Proposed |
| Analyzer | Detect project markers without executing source | Proposed |
| Pack Registry | Resolve pack identity, version, provenance and compatibility | Schema proposed |
| Route Planner | Match project requirements to target adapters | Proposed |
| Compatibility Doctor | Check OS, architecture, toolchain and adapter requirements | Reuse JAF patterns; UAPGE implementation not run |
| Composer | Produce a previewed file plan and resolve collisions | Proposed |
| Policy Gate | Enforce approvals for writes, process execution, network, signing and install | Required; not implemented |
| Adapter Host | Invoke allow-listed adapter operations using argument arrays | Proposed |
| Build Runner | Bounded subprocess execution, logs, timeout and cancellation | Not implemented |
| Validator | Validate output structure and package metadata | Not implemented |
| Artifact Store | Store artifacts, checksums and provenance records | Reuse EKTA conventions; UAPGE adapter not implemented |

## 3. Core lifecycle

`RECEIVED → INSPECTED → CLASSIFIED → ROUTE_PLANNED → COMPATIBILITY_CHECKED → APPROVAL_PENDING → COMPOSED → BUILT → VALIDATED → PACKAGED → EXPORTED`

Failure and interruption states: `FAILED`, `BLOCKED`, `CANCELLED`, `NOT_RUN`.

Each transition records the input revision/hash, actor, timestamp, operation, outcome and evidence reference. Inspection must not execute build hooks, package scripts or installer scripts.

## 4. Adapter contract

Each adapter declares:
- Stable adapter ID and adapter API version.
- Supported input project kinds and target artifact kinds.
- Supported host OS/CPU combinations.
- Required tools and version constraints.
- Operations: inspect, plan, scaffold, build, test, package, validate and export.
- Whether an operation writes files, executes a process, accesses network, signs or installs.
- Output discovery rules and evidence mapping.
- Unsupported features and known limitations.

The effective capability set is the intersection of adapter declarations, host readiness, project compatibility and user policy.

## 5. Build execution boundary

- Use fixed executables with argument arrays; never interpolate untrusted strings into shell commands.
- Set an explicit working directory contained within an approved workspace.
- Apply process timeouts, cancellation, environment allow-lists and bounded log capture.
- Do not overwrite or recursively delete an existing destination.
- Do not execute project scripts during analysis.
- Network access, dependency installation, signing, device installation and publishing are separate approval-gated operations.
- Build output is separated from source input.

## 6. Relationship to JARYAN Android Forge

JAF remains the Android specialist. UAPGE must call a versioned JAF adapter boundary rather than duplicate `runtime/ekta_runtime/android_forge.py`, the `jaf` CLI, Android project schema, Android engine registry or Android-specific documentation. JAF's Android-native engine contract remains authoritative. Any shared contract extraction requires an ADR and compatibility tests before refactoring.

## 7. Artifact and evidence model

Every build record should include:
- UAPGE project and pack IDs/versions.
- Source Git revision or source archive SHA-256.
- Project and pack manifest hashes.
- Selected adapter ID/API version and declared capabilities.
- Host OS/architecture and detected toolchain versions.
- Exact command arguments (secrets redacted), working directory class, start/end time and exit code.
- Test/validation results and artifact SHA-256 values.
- Approval references for privileged operations.

Debug APK, signed release APK, AAB, Windows executable, installer and portable archive are distinct artifact classes.

## 8. Security properties

Treat source archives, manifests, packs, templates, dependencies and generated content as untrusted. Enforce archive traversal protection, symlink containment, file-count/size limits, duplicate-path detection, manifest schema validation, license/provenance checks, secret scanning and non-destructive writes. Signing keys remain outside Git and exported bundles.
