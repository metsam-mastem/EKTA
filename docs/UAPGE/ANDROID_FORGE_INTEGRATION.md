# UAPGE ↔ JARYAN Android Forge Integration

**Document ID:** EKTA-INT-UAPGE-JAF-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Decision boundary

UAPGE is the cross-platform packaging and route-selection subsystem. JARYAN Android Forge (JAF) remains the Android-specific project-generation and build subsystem.

## 2. Ownership

| Capability | Owner |
|---|---|
| Cross-platform project intake and classification | UAPGE |
| Pack identity, pack schema and composition planning | UAPGE |
| Target selection and compatibility routing | UAPGE |
| Android project manifest and Android engine registry | JAF |
| Android-native scaffold/build/test/package operations | JAF |
| Windows, Web/PWA, ZIP and portable adapters | UAPGE adapter family |
| Shared repository, evidence, provenance and CI | EKTA |

## 3. Integration mechanism

UAPGE must consume JAF through a versioned adapter contract. It must not import or fork JAF implementation files, create a second Android project schema, or duplicate the `jaf` CLI. The adapter maps UAPGE's normalized project intent into a validated JAF manifest and translates JAF diagnostics/artifact records back into UAPGE's build record.

## 4. Compatibility requirements

- Preserve JAF's existing manifest fields, IDs, engine registry and CLI behavior.
- Add contract tests for manifest mapping and error/status propagation.
- Ensure missing Android SDK/JDK/Gradle results in BLOCKED, not an attempted install.
- Require explicit approval before invoking build or test processes.
- Do not perform device installation, release signing or publishing through implicit adapter behavior.

## 5. Migration rule

No shared runtime refactor is authorized by this document. If a later implementation requires extracting common project-intake, process-runner or artifact-store primitives, submit a separate ADR with impact analysis and regression coverage before changing JAF or EKTA runtime.
