# FontLab Roadmap and Acceptance Gates

**Status:** APPROVED BASELINE FOR IMPLEMENTATION PLANNING  
**Profile:** Hybrid / all scripts / basic automation

## Phase 0 — Repository foundation

Deliverables: subsystem contract, architecture, source registry, data model, offline policy, research register and initial CLI.  
Acceptance: files are versioned, parent Typography Atlas is reused, no unrelated paths are changed.

## Phase 1 — Reliable local intake

Deliverables: recursive inventory, SHA-256, format identification, optional FontTools metadata, SQLite migrations, duplicate detection and JSON export.  
Acceptance: deterministic inventory; repeated indexing is idempotent; corrupt/unsupported files are reported without crashing the full batch.

## Phase 2 — Engine adapters

Deliverables: version probes and bounded adapters for FontForge, fontmake, HarfBuzz, FreeType and FontBakery.  
Acceptance: each adapter has explicit input/output contract, timeout, captured logs and test fixtures.

## Phase 3 — Multiscript QA

Deliverables: Unicode coverage reports, script-specific test corpus, shaping and rendering comparisons, variable-font and OpenType feature tests.  
Acceptance: per-script evidence, known limitations and reproducible test commands.

## Phase 4 — Local Workbench UI

Deliverables: local API, library search, family/face details, specimens, source review, build jobs and QA reports.  
Acceptance: loopback-only by default, responsive layout, no remote dependency for local assets.

## Phase 5 — Reproducible offline bundles

Deliverables: pinned wheels/tool binaries, license notices, font assets, manifest and integrity verification.  
Acceptance: clean machine installation from local bundle with network disabled.

## Phase 6 — Basic automation

Deliverables: duplicate hints, metadata normalization, missing-field checks, source update notifications and font-pairing heuristics.  
Acceptance: suggestions are explainable and never silently modify or publish artifacts.

## Phase 7 — Vazir Next integration

Deliverables: source intake, license review, editable outlines/designspace, build, shaping fixtures, specimens and release evidence.  
Acceptance: no binary release until glyph work, license audit and platform QA pass.

## Non-goals for v1

- Training or hosting generative font models.
- Autonomous license decisions.
- Automatic installation of fonts on the host OS.
- Automatic publication or release.
- Replacing FontForge, HarfBuzz, FreeType or FontTools.
- Claiming universal script coverage without per-script test evidence.
