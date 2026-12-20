# EKTA Repository Intelligence

**Status:** implementation PR  
**Purpose:** prepare small, repeatable inputs for GitIngest and architecture review without changing the source repository.

The inspected main revision contained 1,315 tracked files and 215 directories. Markdown accounted for 883 tracked files; the largest individual tracked file was approximately 140 KB. These characteristics make unfiltered, repository-wide ingestion and visualization unnecessarily expensive even though the GitHub repository size is modest.

## Safety contract

- Read-only against tracked source files.
- Uses git ls-files when run in a Git checkout; falls back to a deterministic filesystem walk.
- No network calls, third-party packages, model calls, or remote API dependency.
- Excludes common generated/cache directories and binary/non-UTF-8 files.
- Writes generated data beneath build/repo-intelligence/, which is already ignored by the repository.
- Does not delete, rename, rewrite, or automatically ignore source material.

## Run

From the repository root:

    python tools/repo_intelligence.py --profile quick
    python tools/repo_intelligence.py --profile architecture
    python tools/repo_intelligence.py --profile full

Optional controls:

    python tools/repo_intelligence.py --profile architecture --max-file-bytes 262144 --max-total-chars 1200000 --chunk-chars 160000 --max-diagram-nodes 100

## Profiles

| Profile | Selection | Recommended use |
|---|---|---|
| quick | Entry-point docs, repository map, project metadata and CLI | First-pass understanding |
| architecture | Quick set plus architecture docs, Python runtime, taxonomy, schemas, orchestration, CI workflows and tests | Architecture analysis and GitDiagram context |
| full | All tracked text files, subject to binary, per-file and total-character limits | Deep ingestion, split into bounded parts |

The tool emits:

- manifest.json: inventory, file sizes, hashes, profile coverage and skipped-file reasons.
- gitingest/<profile>/part-*.txt: bounded text bundles with explicit source-file boundaries.
- dependency-graph.json: static Python import edges and external import roots.
- diagrams/repository-structure.mmd: bounded directory map.
- diagrams/python-imports.mmd: static Python import graph.
- SUMMARY.md: concise run summary.

## GitIngest

Use the generated text parts as controlled input. For a full profile, submit the parts separately rather than one oversized prompt. Keep manifest.json alongside the parts so every excerpt remains traceable to its source path and SHA-256 digest.

The local tool does not invoke GitIngest and does not upload data. If using the hosted service, review its current privacy and size limits separately.

## GitDiagram

The hosted GitDiagram service may inspect the whole repository and does not necessarily honor this tool's local selection. Use the generated Mermaid diagrams and dependency graph as focused architecture references. For very large areas, analyze one subsystem at a time; do not treat a single graph as a complete dependency proof.

The static import graph covers Python imports only. Dynamic imports, plugin registration, YAML-driven wiring, JavaScript imports and runtime behavior require separate analysis.

## Recommended operating sequence

1. Run quick to establish repository context.
2. Run architecture for module and subsystem analysis.
3. Run full only when a comprehensive text corpus is genuinely needed.
4. Review manifest.json and skipped-file reasons before relying on a bundle.
5. Keep generated output local or as a CI artifact; do not commit generated snapshots by default.
6. Re-run after source changes. The manifest hashes make changes auditable; caching/incremental refresh is a later optimization.

## Validation

Tests are in tests/test_repo_intelligence.py. The utility uses only Python's standard library. CI must run the tests before the change is merged.


Custom output paths are constrained to the repository-local ignored `build/` directory. The tool rejects traversal paths and symlinked build roots, and oversized source files are split into traceable character ranges rather than silently truncated. Each emitted part respects the configured chunk limit.


## External tool integration atlas

For the formal GitIngest and GitDiagram operating guides, source-kit register, privacy controls, repository readiness criteria, workflow contracts and reverse-engineering method, see the [Repository Intelligence Atlas](REPOSITORY_INTELLIGENCE/README.md). The existing local utility remains the bounded, offline-first source preparation tool; the external services are optional consumers.
