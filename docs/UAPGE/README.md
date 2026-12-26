# UAPGE — Universal Application Packaging & Generation Engine

**Subsystem ID:** UAPGE  
**Version:** 0.2.0  
**Status:** PARTIAL IMPLEMENTATION — deterministic Web/PWA scaffold generator added; automated verification NOT RUN  
**Canonical repository:** https://github.com/metsam-mastem/EKTA

UAPGE is EKTA's local-first, format-aware application intake, generation, packaging and distribution subsystem. Human requests and AI-agent requests normalize to one versioned application brief. Compatible target routes are selected only through explicit adapter capabilities, host readiness and policy checks.

## Start here

1. [Project Charter](PROJECT_CHARTER.md)
2. [Architecture](ARCHITECTURE.md)
3. [Human and AI Input Contract](HUMAN_AI_INPUT_CONTRACT.md)
4. [Operations Guide](OPERATIONS_GUIDE.md)
5. [Pack Specification](PACK_SPECIFICATION.md)
6. [Build Compatibility Matrix](BUILD_MATRIX.md)
7. [Security Model](SECURITY_MODEL.md)
8. [Android Forge Integration](ANDROID_FORGE_INTEGRATION.md)
9. [Implementation Plan](IMPLEMENTATION_PLAN.md)
10. [Application Brief Schema](../../schemas/uapge-app-brief.schema.json)
11. [Pack Manifest Schema](../../schemas/uapge-pack.schema.json)
12. [Project Manifest Schema](../../schemas/uapge-project.schema.json)
13. [Website Engineering Factory Profile](WEBSITE_ENGINEERING_FACTORY.md)
14. [Website Pipeline and QA](WEBSITE_PIPELINE_AND_QA.md)
15. [Atlas Integration and Deduplication Audit](ATLAS_INTEGRATION_AND_DEDUPLICATION.md)
16. [SHEED PowerHub website brief](examples/sheed-powerhub-brief.json)
17. [Plan-only website generation workflow](../../orchestration/workflows/uapge-website-generation.json)
18. [SHEED PowerHub concept sample](../../samples/website-maker/sheed-powerhub/README.md)
19. [Website Factory Implementation Roadmap](WEBSITE_IMPLEMENTATION_ROADMAP.md)
20. [UAPGE Website Atlas Context Resolver](../../runtime/ekta_runtime/website_context.py): read-only selection of active canonical atlas references.

## Scope and adapter boundaries

Target formats include Web/HTML, PWA, Android APK, Windows EXE, ZIP distribution and portable bundles. Source recognition is not equivalent to build compatibility. Each route requires a compatible adapter, supported host/toolchain and explicit policy authorization.

JARYAN Android Forge (JAF) remains the Android-specialist subsystem. UAPGE must use a versioned JAF adapter rather than duplicate its Android runtime, CLI, schemas or engine registry.

## Executable capability added in 0.2

The `uapge` CLI is registered in the EKTA Python package:

```bash
uapge engines
uapge validate --brief ./application-brief.json
uapge generate --brief ./application-brief.json --output ./output/my-app
```

The current generator creates a deterministic static Web/PWA starter from the canonical brief. The Website Engineering Factory is a domain profile within UAPGE; it reuses the existing application brief, processing-engine catalog, plugin policy, atlas federation, design authorities and delivery control plane rather than creating a parallel generator. It refuses an existing output path, does not execute generated code, and does not install dependencies or access the network. The PWA scaffold includes a manifest and service-worker registration.

## Capability status

| Capability | State |
|---|---|
| Canonical human/AI application brief | IMPLEMENTED — schema added |
| Brief validation | IMPLEMENTED — automated verification NOT RUN |
| Web HTML scaffold | IMPLEMENTED — automated verification NOT RUN |
| PWA scaffold | IMPLEMENTED — browser verification NOT RUN |
| Android APK | JAF adapter required; NOT ACTIVE in this generator |
| Windows EXE / native installers | Adapter required; NOT RUN |
| ZIP / portable packaging | Existing prototype requires security remediation before trusted activation |
| Build, signing, install, publish | Approval-gated; NOT ACTIVE |

A generated scaffold is not a production-ready application, compiled package, successful installation or deployment. Promote maturity only after focused tests and exact-revision CI evidence.
