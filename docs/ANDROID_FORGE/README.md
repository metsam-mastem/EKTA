# JARYAN Android Forge

**Subsystem ID:** JAF  
**Version:** 0.1.0 (foundation specification)  
**Status:** PARTIAL IMPLEMENTATION / LOCAL CLI FOUNDATION  
**Owner:** EKTA project owner  
**Canonical repository:** https://github.com/metsam-mastem/EKTA

JARYAN Android Forge is a local-first, multi-engine Android application engineering workbench. It converts a reviewed application brief into a reproducible project, selects a compatible engine, validates the environment and project contract, invokes an explicitly configured local build toolchain, and records artifacts and evidence.

> This V0.1 contribution establishes the subsystem charter, architecture, engine contract, project manifest, local setup procedure, acceptance criteria and roadmap. A first executable CLI foundation is now included: environment inspection, engine registry, JSON Schema manifest validation and a non-overwriting Kotlin source scaffold. Gradle project generation, build execution, device tests, APK/AAB packaging and Flutter/Expo/Capacitor adapters remain unimplemented.

## Configuration baseline

| Dimension | Decision |
|---|---|
| Deployment | **LOCAL** — user-controlled workstation; no mandatory hosted service |
| Engine | **MULTI** — pluggable engine adapters behind one stable contract |
| Scope | **PERSONAL → COMMERCIAL** — personal projects first; commercial controls are designed in, activated only after legal/security/product gates |

Local means the orchestrator and project workspace run on the user's own machine. It does not mean every engine can compile on every device. Android SDK/Gradle, Flutter SDK, Node/Java, device drivers and signing tools remain engine-specific prerequisites. A remote build provider is an optional future adapter and is not part of the default execution path.

## Start here

1. [Project Charter](PROJECT_CHARTER.md) — identity, scope, principles and boundaries.
2. [Architecture](ARCHITECTURE.md) — components, data flow, engine adapters and security.
3. [Engine Contract](ENGINE_CONTRACT.md) — adapter interface and capability model.
4. [V0.1 Implementation Plan](V0.1_IMPLEMENTATION_PLAN.md) — milestones and acceptance gates.
5. [Local Setup and Operations](LOCAL_SETUP.md) — workstation prerequisites and intended commands.
6. [Project Manifest Schema](../../schemas/android-forge-project.schema.json) — machine-readable project contract.

## Integration with EMEW

EMEW (Android Engineering Workstation) is a separate end-user Android application product. JAF remains the project scaffolding and build orchestration subsystem used to create and package EMEW when its Gradle generator and build adapter are implemented. EMEW must not duplicate JAF's engine registry, manifest validator or build orchestration. See [EMEW product specification](../EMEW/README.md) and [integration contract](../EMEW/INTEGRATION_CONTRACT.md).

## Integration with EKTA

Android Forge is an engineering subsystem, not a second taxonomy or an unrelated product repository. It reuses EKTA's existing engineering territories, domains, layers, knowledge types, evidence/provenance conventions, decision records, templates, tools, tests and execution workflows. The subsystem owns its project-specific engine registry and manifest schema beneath the paths documented here.

Suggested cross-links:
- Software engineering, platform/runtime, mobile application, build/release and testing knowledge in `encyclopedia/`.
- Architecture alternatives and engine decisions in `decision-lab/`.
- Repeatable local setup, build, signing and release procedures in `workflows/` and `execution-lab/`.
- Schemas in `schemas/`; executable validators and adapters in `tools/` and `runtime/` after implementation.

## Executable local CLI foundation

Install the EKTA runtime dependencies in editable mode, then use:

```bash
python -m pip install -e ".[dev]"
jaf doctor
jaf engines list
jaf project validate ./path/to/Project
jaf project init --manifest ./project.json --path ./NewProject
```

The init command requires a valid manifest JSON file and refuses to overwrite an existing destination. The initial Kotlin adapter creates a manifest, README, Kotlin entry-point placeholder and secret/cache-safe .gitignore; it does not yet create a Gradle application module or APK.

## Current evidence state

| Deliverable | State |
|---|---|
| Configuration baseline | APPROVED by project owner in chat; recorded here as requested |
| Charter / architecture / plan | Present on main as proposed baseline |
| JSON Schema | IMPLEMENTED; validated by exact-main CI run `48373900293` |
| Local CLI: doctor, engine registry, manifest validate/init | IMPLEMENTED IN MAIN; exact-main CI PASS (`f4cfa878e86869702fc9296127a2557dfa2df6e8`) |
| Kotlin/Gradle adapter | SCAFFOLD ONLY; no Gradle project/build |
| Local build / APK generation | NOT RUN |
| Automated tests / CI | PASS on exact main SHA `f4cfa878e86869702fc9296127a2557dfa2df6e8`; run `48373900293` |
| Commercial readiness | BLOCKED pending security, licensing, privacy, signing, support and market gates |

## Change policy

Additive integration only. Preserve existing EKTA paths, IDs, taxonomies and runtime behavior. Do not copy EKTA's existing runtime into a second application. Do not store signing keys, passwords, API tokens, customer data or generated APKs in Git. Any future code implementation must first inspect repository conventions and use test-driven development for behavior changes.
