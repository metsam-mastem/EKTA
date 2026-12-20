# BOOKFORGE Implementation Roadmap

## Delivery strategy

Build a small, testable vertical slice before implementing the full editorial platform. Preserve the existing EKTA Runtime, CODE, FontLab, Plugin Orchestration and knowledge contracts. Keep execution local-first and zero-cost by default; do not install, purchase or publish external services as part of this documentation phase.

## Phase 0 — Architecture and contract foundation

**Status:** DOCUMENTATION DEPOSITED on feature branch; repository CI not yet run.

Deliverables:
- subsystem scope and ownership boundaries;
- lifecycle and quality-gate specification;
- initial project manifest schema and example;
- official toolchain source register;
- explicit implementation and verification gaps.

Acceptance:
- no parallel taxonomy or duplicate workflow/agent/asset registries;
- schema validates example;
- docs links resolve;
- no existing files deleted or rewritten.

## Phase 1 — Project intake and manifest validator

**Status:** PROPOSED / NOT IMPLEMENTED.

Deliverables:
- local CLI to initialize a project without overwriting existing paths;
- manifest parser and JSON Schema validation;
- safe relative-path resolution;
- source and asset inventory with SHA-256;
- deterministic project report.

Acceptance:
- valid fixture accepted;
- malformed manifest rejected with actionable errors;
- traversal and symlink escape fixtures rejected;
- existing project files preserved byte-for-byte;
- offline test suite passes.

## Phase 2 — Editorial structure and source assembly

**Status:** PROPOSED / NOT IMPLEMENTED.

Deliverables:
- typed book structure and stable chapter/section identifiers;
- manuscript source references and revision snapshots;
- citation and bibliography model;
- asset placement and caption references;
- cross-reference resolver.

Acceptance:
- deterministic TOC generation;
- unresolved references block composition;
- source-to-output provenance retained.

## Phase 3 — Renderer adapters and first output

**Status:** PROPOSED / NOT IMPLEMENTED.

Prioritized experiments:
1. Vivliostyle for CSS page composition and PDF/EPUB/Web Publication.
2. Pandoc for source conversion/interchange and bibliography integration.
3. Quarto for computational/scientific books and notebook-backed content.

Deliverables:
- capability manifest per adapter;
- reproducible local build command;
- first PDF and EPUB from the same source revision;
- HTML/Web Publication preview;
- logs and output checksums.

Acceptance:
- same source and pinned toolchain reproduce declared output;
- format-specific validators pass;
- unsupported features fail explicitly;
- RTL test fixture is visually inspected in at least two target readers.

## Phase 4 — Design system and multilingual composition

**Status:** PROPOSED / NOT IMPLEMENTED.

Deliverables:
- reusable page, typography and theme profiles;
- Persian RTL / English LTR reference layouts;
- font coverage and fallback report;
- diagrams, equations, tables, footnotes, indexes and cross-references;
- cover and front/back matter templates.

Acceptance:
- golden-page regression set;
- no missing glyphs or unapproved font substitutions;
- page overflow and clipping checks;
- human visual review evidence recorded.

## Phase 5 — Release, accessibility and distribution handoff

**Status:** PROPOSED / NOT IMPLEMENTED.

Deliverables:
- release manifest and checksum index;
- EPUB/PDF/HTML accessibility review reports;
- source bundle and build recipe;
- optional audio edition adapter specification;
- handoff to EKTA CODE without coupling to external publishing APIs.

Acceptance:
- immutable release bundle reconstructs the publication;
- rights and attribution checks complete;
- external distribution remains approval-gated.

## Phase 6 — User interface and commercial packaging

**Status:** PROPOSED / NOT IMPLEMENTED.

Deliverables:
- Book Manager and editorial workspace;
- template/theme catalog;
- batch production and project dashboard;
- local-first desktop/PWA integration;
- product/service packaging and cost model.

Acceptance:
- offline workflow demonstrated;
- no paid dependency required for baseline operation;
- user-controlled export and deletion;
- tenant isolation and server-side security reviewed before hosted multi-user operation.

## Current blockers

- No BOOKFORGE runtime implementation exists in this deposit.
- No renderer was installed or executed.
- Persian RTL rendering has not been validated.
- No EPUB/PDF/HTML artifact was generated in this phase.
- No legal, accessibility or print-production certification is claimed.
