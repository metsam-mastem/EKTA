# FontLab Continuity and Handoff

**Purpose:** make EKTA FontLab understandable and operable without relying on the originating chat.  
**Canonical owner:** `projects/fontlab/`  
**Knowledge authority:** `docs/TYPE_ATLAS/`  
**Flagship consumer:** `docs/TYPE_ATLAS/VAZIR_NEXT/`

## Product definition

EKTA FontLab is a local-first, hybrid font engineering workbench. It coordinates discovery, provenance, licensing, inventory, metadata inspection, source preparation, build pipelines, shaping, rendering and QA. It is not a replacement for specialist font engines.

## User-approved profile

- Execution: hybrid acquisition, offline-first operation.
- Scope: all scripts and writing systems, with staged coverage rather than unsupported completeness claims.
- AI: basic assistance; deterministic local tools remain authoritative.
- Deliverable: repository-native project with reproducible source, tests, docs and manifests.
- Priority: usable engineering workflow, modularity, low resource use and offline operation.

## Ownership boundaries

| Area | Canonical location | Responsibility |
|---|---|---|
| Typography science, terminology, standards and concepts | `docs/TYPE_ATLAS/` | Knowledge authority |
| FontLab CLI, adapters, local index, build orchestration | `projects/fontlab/` | Executable workbench |
| Vazir Next glyph design and font project | `docs/TYPE_ATLAS/VAZIR_NEXT/` | Flagship font project |
| Shared repository governance | Existing EKTA root docs, schemas and workflows | Cross-project contracts |

Do not create a second typography taxonomy or duplicate shared registries.

## Architecture

1. Knowledge layer: canonical atlas documents, concepts, source records and research evidence.
2. Source/provenance layer: upstream URL, pinned revision, retrieval timestamp, checksum, license evidence and local asset path.
3. Local asset layer: font binaries and large upstream checkouts outside ordinary Git history.
4. Intake layer: safe file discovery, hashing, format and metadata inspection.
5. Data layer: rebuildable SQLite projection; Git manifests remain canonical.
6. Engine layer: replaceable adapters for FontTools, FontForge, fontmake/ufo2ft, HarfBuzz, FreeType, FontBakery, ICU, FriBidi and Pango.
7. Experience layer: CLI first; local API/UI; project workspace and persisted job/artifact/QA views are next; AI assistance must cite artifacts and evidence.
8. Verification layer: unit, integration, script coverage, rendering, shaping, regression and reproducibility tests.

## Operational safety

- Never execute imported upstream code automatically.
- Never install imported fonts automatically.
- Never infer a font license from repository visibility or file extension.
- Preserve original files; record SHA-256 before transformation.
- Pin source revisions and record provenance.
- Keep generated binaries, caches and SQLite databases out of Git unless a small, explicit fixture is required.
- Treat malformed font files as untrusted input. Run parsers with resource/time limits in a future isolated worker.
- Network acquisition is explicit; offline commands must not silently access the network.
- Human review is required for licensing, release and destructive operations.

## Current CLI

Python 3.11+:

```bash
python -m pip install -e ".[dev,fonts]"
ekta-fontlab doctor
ekta-fontlab sources validate sources.lock.json
ekta-fontlab init-db ./var/fontlab.sqlite3
ekta-fontlab inventory ./fonts --output ./var/inventory.json --db ./var/fontlab.sqlite3
pytest -q
```

Commands implemented in the current full-stack branch:
- `doctor`, `init-db`, `inventory`: environment, SQLite and local font indexing.
- `sources validate`, `sources fetch`: registry checks and explicit checksum-gated GitHub source acquisition.
- `build`, `qa`, `fontforge`: build, quality checks and optional conversion.
- `shape`, `render`, `text-audit`: shaping, glyph rasterization and Unicode/bidi diagnostics.
- `serve`: loopback-only read-only local API and static workbench.
- `bundle`: portable Python wheelhouse archive with wheel checksums.

## Latest verified repository state

Branch: `feature/fontlab-full-stack-2026-12-19-v2`  
Checked head: `856c0831761ddaac5a99384ca5c530576656ce80`  
PR: https://github.com/metsam-mastem/EKTA/pull/330 (open, draft, not merged).

Successful CI:
- EKTA validation: https://github.com/metsam-mastem/EKTA/actions/runs/50440980660
- EKTA FontLab: https://github.com/metsam-mastem/EKTA/actions/runs/50440980597

The FontLab run passed the six-platform CLI matrix (Ubuntu, Windows and macOS with Python 3.11 and 3.12) and the engine-tool smoke job. The latter built an original UFO fixture and exercised metadata inventory, Fontmake, FontBakery, FontForge command discovery, HarfBuzz and FreeType shaping/rasterization. Repository docs/runtime validation also passed.

The text-audit script labels are heuristics, not a full Unicode Script property or UAX #9 implementation. The offline bundle contains Python wheels, not native FontForge binaries. Source acquisition is implemented and CI-tested, but live public-network retrieval and real digest recording have not yet been completed. The current smoke fixture does not establish Persian glyph coverage or comprehensive multilingual correctness.

## Status vocabulary

- `PROPOSED`: design only.
- `RESEARCHED`: source reviewed and recorded.
- `IMPLEMENTED`: code or documentation exists.
- `VALIDATED`: a named test was run and evidence recorded.
- `NOT_RUN`: test exists or is required but has not run.
- `BLOCKED`: cannot proceed due to a named dependency.
- `DEFERRED`: intentionally moved to a later milestone.

Never upgrade a status without evidence.

## Restart procedure

1. Read this file, `README.md`, `ARCHITECTURE.md`, `DATA_MODEL.md`, `OFFLINE_SYNC.md` and `PROGRESS.md`.
2. Run the quick-start commands and tests.
3. Inspect the current PR and CI state; do not assume an old status is current.
4. Record exact command, platform, dependency versions and test results.
5. Continue from `ROADMAP.md` and `COMPLETION_MATRIX.md`.
6. Update `PROGRESS.md` in the same change as any new feature.

## Completion boundary

The current branch establishes a CI-validated local-first foundation and chat-independent continuity, not the finished long-term FontLab product. Live source retrieval, license review, multiscript QA, richer project workspace, clean-machine offline validation and production font artifacts remain open gates.
