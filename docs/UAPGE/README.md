# UAPGE — Universal Application Packaging & Generation Engine

**Subsystem ID:** UAPGE  
**Version:** 0.1.0  
**Status:** PROPOSED FOUNDATION; standalone prototype reviewed, not imported as trusted runtime  
**Canonical repository:** https://github.com/metsam-mastem/EKTA

UAPGE defines a local-first, format-aware engineering pipeline for inspecting source projects, resolving compatible build routes, composing approved packs, invoking platform-specific build adapters, and producing traceable distribution artifacts.

## Start here

1. [Project Charter](PROJECT_CHARTER.md)
2. [Architecture](ARCHITECTURE.md)
3. [Pack Specification](PACK_SPECIFICATION.md)
4. [Build Compatibility Matrix](BUILD_MATRIX.md)
5. [Security Model](SECURITY_MODEL.md)
6. [Android Forge Integration](ANDROID_FORGE_INTEGRATION.md)
7. [Implementation Plan](IMPLEMENTATION_PLAN.md)
8. [Pack Manifest Schema](../../schemas/uapge-pack.schema.json)
9. [Project Manifest Schema](../../schemas/uapge-project.schema.json)

## Scope

Target outputs: Android APK, Windows EXE, Web/HTML, PWA, ZIP distribution bundle, and portable application bundles. Target inputs include source directories, archives, Git worktrees and recognized project manifests. Input recognition is broader than guaranteed output compatibility: every conversion route must be explicitly supported by an adapter and compatibility check.

## Relationship to existing EKTA capabilities

- UAPGE is a packaging/generation subsystem, not a new taxonomy, runtime platform, dependency registry, plugin executor or CI system.
- JARYAN Android Forge (JAF) remains the Android-specialist subsystem and its existing Android manifest, CLI and engine contracts remain authoritative for Android-specific work.
- UAPGE owns the cross-platform project/pack contracts and route-selection policy. Android execution is delegated through a versioned JAF adapter contract; shared runtime services are reused rather than copied.
- EKTA taxonomy, evidence, provenance, governance, schemas, tests and CI remain canonical.

## Current implementation boundary

The prior UAPGE 0.1 prototype demonstrated a small HTML/PWA/ZIP path and an Android WebView scaffold. Its source is not imported as trusted EKTA runtime: review identified destructive output-directory replacement, source-tree mutation during ZIP generation, and build process execution without the complete approval/timeout boundary required by EKTA. These behaviors must be corrected and covered by tests before code integration.

No APK or EXE compilation, signing, installer compilation, device installation, publishing or external service execution is claimed by this foundation.

## Status vocabulary

Use EKTA evidence states precisely: PASS, FAIL, NOT RUN and BLOCKED. A generated scaffold is not a compiled package; a package file is not proof of installation or runtime correctness.
