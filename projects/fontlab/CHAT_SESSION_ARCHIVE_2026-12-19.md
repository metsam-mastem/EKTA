# FontLab Chat Session Archive — 2026-12-19

## Archive scope and fidelity

This is a structured archival record of the FontLab conversation and decisions available to the repository authoring process on 2026-12-19. It is **not a verbatim transcript** and does not claim to include hidden system messages, inaccessible earlier turns or platform metadata. Its purpose is to preserve actionable user intent, decisions, technical content and repository state.

## User's explicit configuration

> روش اجرا=hybrid؛ اولویت=all؛ زبان=all؛ هوش مصنوعی=basic؛ خروجی=repository.

Interpretation:
- hybrid acquisition and operation, with offline-first execution;
- all languages/scripts as the eventual scope;
- basic AI assistance rather than mandatory model dependence;
- repository-native deliverables, including source, documentation and tests.

## User's requested deliverables

The user requested complete design and development of:
- engineering architecture and repository structure;
- Git source/repository strategy and scientific sources including Nature;
- offline acquisition and synchronization;
- execution engines and adapters;
- database and local interface;
- implementation plan and tests;
- transfer of all accessible knowledge and discussion from the chat into EKTA;
- completion sufficient to continue the project without depending on this chat.

## Technical decisions preserved

1. FontLab belongs in `projects/fontlab/`.
2. The existing `docs/TYPE_ATLAS/` remains the canonical typography knowledge authority.
3. `docs/TYPE_ATLAS/VAZIR_NEXT/` is the first flagship consumer project.
4. FontLab is an engineering workbench and coordinator, not a replacement for specialist editors or engines.
5. Git is for code, documentation, manifests, schemas, tests and small fixtures.
6. Large font corpora and upstream repositories belong in a local asset store with pinned revisions and provenance.
7. SQLite is a rebuildable local index, not the canonical source of truth.
8. Imported code and fonts must not be executed or installed automatically.
9. Licenses must be reviewed per source and, where needed, per font file.
10. AI is optional/basic and must not silently replace deterministic checks or human approval.

## Proposed engine ecosystem

- FontTools: font parsing and metadata inspection.
- FontForge: font editing and conversion.
- fontmake and ufo2ft: compilation from UFO/designspace workflows.
- HarfBuzz: OpenType shaping.
- FreeType: font loading and rasterization.
- FontBakery: font QA.
- ICU and FriBidi: Unicode and bidirectional text.
- Pango: paragraph layout integration.
- Graphite: advanced smart-font shaping.
- UFO specification, GlyphsLib and gftools: source and production workflows.

These are candidate integrations; listing an engine is not proof that its adapter is implemented.

## Research references discussed

1. Choi & Hyun, “Typeface network and the principle of font pairing”, *Scientific Reports* 14, Article 30820 (2024-12-28): https://www.nature.com/articles/s41598-024-81601-w
   - Relevant ideas: typeface morphology, network representation, font pairing and data-driven similarity.
   - Potential feature: Font Pairing Analyzer.
2. Scaltritti et al., “Investigating Effects of Typographic Variables on Webpage Reading Through Eye Movements”, *Scientific Reports* 9, Article 12711 (2019-09-03): https://www.nature.com/articles/s41598-019-49051-x
   - Relevant ideas: reading behavior, eye movement, typographic variables and contextual accessibility.
   - Potential feature: Typography Readability Evaluator.

Research papers are evidence sources, not direct product specifications. Claims must be scoped to each paper's method and population.

## Initial repository implementation

PR #316, titled “EKTA FontLab: local-first font engineering foundation”, was merged on 2026-12-19. It added:
- architecture, data model, source register, offline policy, research register, roadmap and progress ledger;
- a Python CLI for doctor, init-db and inventory;
- SHA-256, optional FontTools metadata and SQLite upsert;
- initial unit tests and a GitHub Actions workflow;
- navigation links from repository documentation.

The initial implementation did not include full source acquisition, font authoring, shaping, rendering, engine adapters, GUI, automated license approval or production Vazir Next font binaries. Initial tests were added but not confirmed as passing at the time of the first PR.

## Follow-up request and actions

The user asked to archive all accessible knowledge and content from this chat in EKTA and make the project independent of chat history.

The follow-up work:
- created a branch from current `main`;
- added continuity, archive, autonomy, completion and test documents;
- hardened the CLI for single-file scans, clearer path errors, metadata parser failures and guaranteed font closure;
- added SQLite fields for metadata state, parser errors and variable axes, with additive migration;
- created `sources.lock.json` with 15 candidate upstreams and implemented `sources validate`;
- added duplicate-ID, HTTPS URL, license-state and license-evidence validation;
- added file-size guard for optional metadata parsing and tests for malformed manifests;
- configured a CI matrix for Ubuntu, Windows and macOS with Python 3.11 and 3.12;
- updated PR #317: https://github.com/metsam-mastem/EKTA/pull/317.

PR #317 remains draft. GitHub Actions lookup for latest commit `bed351b0e793a853439d49e436c04722c241b968` returned no workflow runs and no combined status checks. The code is therefore not marked validated.

## Current product boundary

The branch implements local inventory, hashing, optional metadata, SQLite persistence, source manifest validation and continuity documents. Source entries remain unpinned and unreviewed. No upstream repository or font corpus was downloaded. Engine adapters, full multiscript QA, GUI/API, portable offline bundle and production Vazir Next artifacts remain unimplemented.
