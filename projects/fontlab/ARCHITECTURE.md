# FontLab Architecture

**Document ID:** EKTA-FL-ARCH-0001  
**Status:** IMPLEMENTED — architecture baseline; adapters staged  
**Date:** 2026-12-19

## 1. Design invariants

1. The existing Typography Atlas remains the canonical knowledge authority.
2. FontLab is an additive execution subsystem under `projects/fontlab/`.
3. Canonical project records are versioned in Git; local indexes are rebuildable.
4. No font is redistributed until its exact license, notices and provenance are reviewed.
5. External engines remain replaceable adapters, not copied implementations.
6. Offline runtime must not require network access.
7. Importing an untrusted font is data processing, not permission to install or execute it.
8. Status claims require evidence and exact tool versions.

## 2. Logical components

| Component | Responsibility | Initial status |
|---|---|---|
| Source Registry | Upstream repository identity, revision and license state | DOCUMENTED |
| Intake / Inventory | Local file discovery, hashing, format and metadata | IMPLEMENTED — minimal CLI |
| Canonical Metadata | Family, face, script, axes, features and artifacts | DOCUMENTED |
| Build Orchestrator | fontmake/ufo2ft and reproducible commands | IMPLEMENTED — optional Fontmake adapter; integration validation pending |
| Shaping Adapter | HarfBuzz and script test vectors | PLANNED |
| Rendering Adapter | FreeType and reference render captures | PLANNED |
| Editor Adapter | FontForge and UFO workflow | PLANNED |
| QA Adapter | FontBakery and EKTA-specific tests | IMPLEMENTED — optional FontBakery CLI adapter; integration validation pending |
| Local API / UI | Local browser workbench and API | PLANNED |
| SQLite Index | Fast local query projection | IMPLEMENTED — initial schema |

## 3. Runtime flow

```text
Local Files / Curated Upstreams
              |
              v
       Source Registry
              |
              v
       Intake + SHA-256
              |
              v
   Format / Metadata Inspection
              |
              v
  License + Provenance Review
              |
              v
   Canonical Font Project Record
              |
       +------+------+
       |             |
       v             v
   Build Adapter  Preview Adapter
       |             |
       v             v
   QA / Reports  Shaping & Rendering
       |             |
       +------+------+
              |
              v
     Release Evidence Bundle
```

## 4. Recommended engine composition

- **FontTools:** inspect and manipulate OpenType/TrueType tables; Python API.
- **fontmake + ufo2ft:** compile UFO / Designspace sources into distributable fonts.
- **HarfBuzz:** Unicode text shaping and OpenType layout.
- **FreeType:** font loading and glyph rasterization.
- **FontForge:** interactive outline and font editing.
- **FontBakery:** established font QA checks.
- **ICU / FriBidi:** Unicode services and bidirectional text support.
- **Pango:** paragraph and text layout integration where needed.

Do not implement a second shaping engine or outline rasterizer in FontLab. Add adapters and reproducible test fixtures around proven engines.

## 5. Process boundaries

The initial CLI is a local process. Future API/UI services should bind to loopback by default, require explicit opt-in for LAN access, and never expose arbitrary shell execution. External tools must be invoked with argument arrays (not shell-concatenated strings), bounded timeouts, captured stdout/stderr and recorded versions.

## 6. Canonical vs derived data

Canonical: project manifests, source records, license decisions, test definitions, authored UFO/Designspace, release notes and evidence summaries.

Derived: SQLite indexes, preview images, generated binaries, caches, temporary extraction directories and search indexes. Derived data must be reproducible or explicitly marked non-reproducible.

## 7. Extension contracts

Each engine adapter must declare:
- adapter ID and version;
- executable / library detection;
- supported input and output formats;
- command or API contract;
- license and distribution notes;
- timeout and resource limits;
- deterministic / nondeterministic behavior;
- test fixtures and evidence output;
- offline availability.

## 8. Security and rights

Treat downloaded archives and font binaries as untrusted. Do not auto-install fonts. Do not overwrite source files. Keep third-party licenses and notices with each imported artifact. Do not infer redistribution rights from public availability or a repository's general license alone.
