# EKTA Repository Intelligence

**Document ID:** EKTA-RI-0001  
**Version:** 1.0.0  
**Status:** DOCUMENTATION BASELINE + EXISTING LOCAL TOOLING  
**Scope:** GitHub repository discoverability, deterministic codebase ingestion, architecture visualization, static analysis and evidence-led reverse engineering.

## Direct service entry points

- [Open EKTA in GitIngest](https://gitingest.com/metsam-mastem/EKTA)
- [Open EKTA in GitDiagram](https://gitdiagram.com/metsam-mastem/EKTA)
- [GitDiagram Markdown endpoint](https://gitdiagram.com/metsam-mastem/EKTA.md)
- [GitDiagram MCP endpoint](https://gitdiagram.com/mcp)

These are direct service URLs, not evidence that a digest or diagram has already been generated.

## Purpose

This subsystem makes EKTA easier to inspect with repository-analysis services and AI coding tools while keeping EKTA's canonical source, taxonomy, schemas and governance authoritative.

It integrates three distinct layers:

1. **Repository presentation:** GitHub metadata, README navigation, topics, license and contribution signals.
2. **Local evidence preparation:** the existing `tools/repo_intelligence.py` utility, bounded text bundles, SHA-256 manifest and Mermaid maps.
3. **External analysis adapters:** GitIngest for text extraction and GitDiagram for architecture visualization.

The external services are optional consumers. Neither is a source of truth, and neither replaces local tests, static analysis, dependency resolution, threat modeling or review.

## Current repository facts

- Repository: [metsam-mastem/EKTA](https://github.com/metsam-mastem/EKTA)
- Default branch observed: `main`
- Visibility observed: public
- Existing local utility: `tools/repo_intelligence.py`
- Existing tests: `tests/test_repo_intelligence.py`
- Existing operational documentation: [legacy Repository Intelligence guide](../REPOSITORY_INTELLIGENCE.md)
- Existing governance: [AGENTS.md](../../AGENTS.md), [GOVERNANCE.md](../../GOVERNANCE.md), [CONTRIBUTING.md](../../CONTRIBUTING.md)

The local utility already creates bounded GitIngest-style bundles and Mermaid maps. This package documents the external tools, defines safe workflows and adds source provenance; it does not duplicate that implementation.

## Navigation

- [GitIngest Atlas](GITINGEST_ATLAS.md)
- [GitDiagram Atlas](GITDIAGRAM_ATLAS.md)
- [Repository Readiness Standard](REPOSITORY_READINESS.md)
- [Operational Workflows](WORKFLOWS.md)
- [Reverse Engineering Method](REVERSE_ENGINEERING.md)
- [Open-source Source and Kit Register](SOURCE_REGISTER.md)
- [External Repository Intelligence Adapters](EXTERNAL_ADAPTERS.md)
- [Code Intelligence Engines — Reverse Engineering](CODE_INTELLIGENCE_ENGINES.md)
- [Machine-readable external adapter registry](../../config/repository-intelligence/external-adapter-registry.json)
- [External adapter registry schema](../../schemas/repository-intelligence/external-adapter-registry.schema.json)
- [Awesome-REA native-analysis dataset manifest](../../data/repository-intelligence/awesome-rea-native-analysis.manifest.json)
- [Awesome-REA record schema](../../schemas/repository-intelligence/awesome-rea-native-analysis-record.schema.json)
- [Adapter router CLI](../../tools/repository_intelligence_adapters/README.md)
- [Machine-readable tool profile](tool-profile.yml)

## Architecture

```mermaid
flowchart TD
  A["EKTA Git repository"] --> B["GitHub repository presentation"]
  A --> C["Local repository intelligence"]
  C --> D["Manifest + SHA-256 provenance"]
  C --> E["Bounded text bundles"]
  C --> F["Mermaid structure and import maps"]
  E --> G["GitIngest / gitingest.com"]
  A --> H["GitDiagram / gitdiagram.com"]
  F --> I["GitHub Mermaid rendering"]
  H --> J["Interactive architecture map"]
  G --> K["LLM-ready codebase digest"]
  D --> L["Evidence review"]
  I --> L
  J --> L
  K --> L
  L --> M["Human-reviewed findings / ADR / tests"]
```

## Operating principles

- Public visibility is not permission to expose secrets, credentials, personal data, unreleased assets or sensitive operational details to third-party processors.
- Never send PATs, API keys, private environment files, signing material or production secrets in a digest, prompt, issue or README.
- For private repositories, use least-privilege read access and review what data leaves the controlled environment.
- Prefer local generation for sensitive or exhaustive analysis.
- Pin analysis to a full commit SHA; a branch name alone is mutable.
- Record tool name, URL, source revision, access date, profile, filters, limits and output hashes.
- Treat AI-generated diagrams and summaries as hypotheses until paths, imports, contracts and runtime behavior are independently checked.
- Do not copy entire third-party websites or source repositories into EKTA. Store original technical summaries, exact source links, license metadata, revision pins and only the minimum code required under the source license.
- Keep generated snapshots under ignored `build/` or as controlled CI artifacts; do not commit large transient digests by default.

## Status semantics

| Status | Meaning |
|---|---|
| `DOCUMENTED` | Operating procedure and source record exist. |
| `IMPLEMENTED` | Code or configuration exists in the repository. |
| `VALIDATED` | Exact test or CI evidence exists for the exact revision. |
| `NOT_RUN` | No execution evidence was collected. |
| `BLOCKED` | A named dependency or permission prevents execution. |

This documentation baseline does not claim that a live GitIngest or GitDiagram analysis of EKTA has been executed.
