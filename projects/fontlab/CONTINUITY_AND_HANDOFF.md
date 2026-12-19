# FontLab Continuity and Handoff

**Purpose:** make EKTA FontLab understandable and operable without relying on the originating chat.
**Canonical owner:** `projects/fontlab/`
**Knowledge authority:** `docs/TYPE_ATLAS/`
**Flagship consumer:** `docs/TYPE_ATLAS/VAZIR_NEXT/`

## 1. Product definition

EKTA FontLab is a local-first, hybrid font engineering workbench. It coordinates discovery, provenance, licensing, inventory, metadata inspection, source preparation, build pipelines, shaping, rendering, QA and release evidence. It is not a replacement for specialist font engines.

## 2. User-approved profile

- Execution: hybrid acquisition, offline-first operation.
- Scope: all scripts and writing systems, with staged coverage rather than an unsupported claim of completeness.
- AI: basic assistance; deterministic local tools remain authoritative.
- Deliverable: repository-native project with reproducible source, tests, docs and manifests.
- Priority: usable engineering workflow, modularity, low resource use and offline operation.

## 3. Ownership boundaries

| Area | Canonical location | Responsibility |
|---|---|---|
| Typography science, terminology, standards and concepts | `docs/TYPE_ATLAS/` | Knowledge authority |
| FontLab CLI, adapters, local index, build orchestration | `projects/fontlab/` | Executable workbench |
| Vazir Next glyph design and font project | `docs/TYPE_ATLAS/VAZIR_NEXT/` | Flagship font project |
| Shared repository governance | Existing EKTA root docs, schemas and workflows | Cross-project contracts |

Do not create a second typography taxonomy or duplicate shared registries.

## 4. Architecture

1. **Knowledge layer:** canonical atlas documents, concepts, source records and research evidence.
2. **Source/provenance layer:** upstream URL, pinned revision, retrieval timestamp, checksum, license evidence and local asset path.
3. **Local asset layer:** font binaries and large upstream checkouts outside ordinary Git history.
4. **Intake layer:** safe file discovery, hashing, format and metadata inspection.
5. **Data layer:** rebuildable SQLite projection; Git manifests remain canonical.
6. **Engine layer:** replaceable adapters for FontTools, FontForge, fontmake/ufo2ft, HarfBuzz, FreeType, FontBakery, ICU, FriBidi and Pango.
7. **Experience layer:** CLI first; local API/UI later; AI assistance must cite artifacts and evidence.
8. **Verification layer:** unit, integration, script coverage, rendering, shaping, regression and reproducibility tests.

## 5. Operational safety

- Never execute imported upstream code automatically.
- Never install imported fonts automatically.
- Never infer a font license from repository visibility or file extension.
- Preserve original files; record SHA-256 before transformation.
- Pin source revisions and record provenance.
- Keep generated binaries, caches and SQLite databases out of Git unless a small, explicit fixture is required.
- Treat malformed font files as untrusted input. Run parsers with resource/time limits in a future isolated worker.
- Network acquisition is explicit; offline commands must not silently access the network.
- Human review is required for licensing, release and destructive operations.

## 6. Status vocabulary

- `PROPOSED`: design only.
- `RESEARCHED`: source reviewed and recorded.
- `IMPLEMENTED`: code or documentation exists.
- `VALIDATED`: a named test was run and evidence recorded.
- `NOT_RUN`: test exists or is required but has not run.
- `BLOCKED`: cannot proceed due to a named dependency.
- `DEFERRED`: intentionally moved to a later milestone.

Never upgrade a status without evidence.

## 7. Current implementation boundary

The initial CLI supports environment diagnosis, local font inventory, SHA-256 and optional FontTools metadata, plus a SQLite index. The follow-up hardening work adds more explicit inspection outcomes and metadata persistence. It does not yet provide font authoring, glyph editing, a graphical UI, shaping/rendering engines, automated license approval or production font binaries.

## 8. Next operator procedure

1. Read this file, `README.md`, `ARCHITECTURE.md`, `DATA_MODEL.md`, `OFFLINE_SYNC.md` and `ROADMAP.md`.
2. Run `python -m pip install -e ".[dev,fonts]"`.
3. Run `pytest -q` and `ekta-fontlab doctor`.
4. Run inventory against a user-selected local font directory.
5. Inspect JSON and SQLite outputs; verify hashes independently.
6. Record exact command, platform, dependency versions and test results in `PROGRESS.md`.
7. Only then add an engine adapter or UI slice.

## 9. Chat-independent decision log

- FontLab is an additive subsystem under `projects/fontlab/`.
- `docs/TYPE_ATLAS/` remains the canonical knowledge authority.
- Vazir Next is the first flagship consumer.
- Hybrid acquisition with offline-first execution is the target.
- All writing systems are in scope, but coverage is incremental and evidence-based.
- Basic AI assistance is allowed; AI is not the source of truth.
- Git stores source, docs, manifests, tests and small fixtures; large assets stay in a local asset store.
- PR #316 was merged into main on 2026-12-19. Its initial tests were added but not yet evidenced as executed in the original authoring session.

## 10. Definition of handoff independence

A new contributor should be able to identify purpose, boundaries, setup, commands, data locations, safety rules, current maturity and next steps from repository files alone. This handoff is a continuity package, not a claim that every planned product feature is complete.
