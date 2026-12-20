# EMEW Product Requirements

**Document ID:** EKTA-EMEW-REQ-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. User and deployment model

Primary operator: one owner using an ARM64 Android phone. Initial device profile: Xiaomi Redmi Note 13 Pro 5G, Android 16 / HyperOS 3 as previously supplied by the owner. Device-specific build and firmware compatibility must be reconfirmed against live device diagnostics before release.

Deployment modes:
- OFFLINE: local operations only; external network egress denied by default.
- ONLINE: selected providers may access network under explicit policy.
- HYBRID: local-first with selected remote workers and sync.

## 2. Functional requirements

| ID | Requirement | Acceptance evidence |
|---|---|---|
| EMEW-F-001 | Provide native Android app shell and adaptive navigation | Instrumented navigation test and device screenshots |
| EMEW-F-002 | Provide terminal sessions with PTY backend adapter boundary | Interactive shell test: stdin, stdout, stderr, resize, signal, exit |
| EMEW-F-003 | Provide multi-runtime registry | Schema validation and adapter contract tests |
| EMEW-F-004 | Execute Python locally when a compatible runtime package is installed | Python smoke test on ARM64 device |
| EMEW-F-005 | Support language adapters without hard-coding language logic into UI | Adapter discovery and capability negotiation tests |
| EMEW-F-006 | Provide package/framework/compiler/toolchain catalogs | Search, detail, install-state and provenance tests |
| EMEW-F-007 | Provide code editor, syntax and language-service integration | Editor and LSP integration tests |
| EMEW-F-008 | Provide Git inspection and controlled write operations | Repository fixture tests and approval audit |
| EMEW-F-009 | Provide local file manager using app-private storage and SAF | URI permission persistence and path-boundary tests |
| EMEW-F-010 | Provide MCP client and optional local server adapters | Protocol conformance tests for negotiated capabilities |
| EMEW-F-011 | Provide RAG ingestion, hybrid retrieval and citations | Corpus fixtures, source-span and access-filter tests |
| EMEW-F-012 | Provide knowledge graph visualization and navigation | Graph contract and cycle/edge validation tests |
| EMEW-F-013 | Provide script, job, bot and agent management | Lifecycle, cancellation, timeout and audit tests |
| EMEW-F-014 | Provide floating quick actions and widgets as optional features | Permission-state and lifecycle tests |
| EMEW-F-015 | Provide device capability and permission diagnostics | Device API tests and explicit limitation reporting |
| EMEW-F-016 | Provide offline documentation and examples | Network-disabled documentation retrieval test |
| EMEW-F-017 | Classify installed resources into correct registries | Manifest classifier contract tests |
| EMEW-F-018 | Export/import reproducible environment bundles | Hash, dependency and restore tests |

## 3. Quality requirements

- Reliability: no silent process loss; all jobs have state, cancellation and exit metadata.
- Performance: cold-start, memory, CPU, storage and battery budgets must be measured on target hardware.
- Accessibility: scalable text, TalkBack semantics, contrast, keyboard navigation and reduced-motion behavior.
- Localization: Persian RTL and English LTR, including mixed-direction code and paths.
- Security: deny-by-default capabilities, bounded execution, secret redaction and audit records.
- Portability: Android API and ABI compatibility are declared per adapter.
- Reproducibility: dependency versions and checksums are pinned.
- Recoverability: interrupted downloads and package installs resume or roll back safely.
- Offline: core navigation, file access, local execution and documentation remain usable without network where dependencies are present.

## 4. Operational acceptance gates

A feature is not accepted solely because a screen or catalog entry exists. Each feature must have:
1. Requirement ID and test case.
2. Supported Android API / ABI declaration.
3. Permission and data-flow review.
4. Source/license/provenance record for external dependencies.
5. Functional test evidence.
6. Failure and cancellation behavior.
7. Documentation and migration notes.

## 5. Explicitly deferred

- Arbitrary root shell.
- Kernel modules and custom drivers.
- System-app or privileged-ROM integration.
- Full desktop IDE parity.
- Every language/compiler running on-device.
- Automatic Play Store publishing.
- Unrestricted autonomous agents.
- Background execution that bypasses Android/OEM lifecycle controls.
