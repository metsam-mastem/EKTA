# EKTA BOOKFORGE — Digital Book Production & Publishing

**Subsystem ID:** EKTA-BOOKFORGE  
**Version:** 0.1.0  
**Status:** PROPOSED — architecture, workflow and initial data contract  
**Execution profile:** Local-first; offline-capable; cloud-optional  
**Default autonomy:** PLAN_ONLY; external distribution requires explicit approval

## Purpose

BOOKFORGE is EKTA's specialist system for constructing complete digital book products from governed source material. It covers editorial structure, manuscript assembly, source and rights tracking, visual assets, typography, page composition, digital format generation, validation and release packaging.

A manuscript is an input to production, not the finished book. A successful text export alone does not establish a correctly composed, navigable, accessible or validated publication.

## Product boundary

| System | Authoritative responsibility | BOOKFORGE relationship |
|---|---|---|
| EKTA CODE | General content lifecycle, campaigns, channel adaptation and distribution | Receives publication metadata and release events; does not own book composition |
| Typography Atlas / FontLab | Type engineering, font assets, font QA and licensing | Supplies type knowledge and optional font-production assets |
| JARYAN Creative Studio / Media & Motion Foundry | Creative and audiovisual asset production | Supplies approved illustrations, diagrams, audio and motion assets |
| Knowledge Intelligence / EKTA graph | Canonical knowledge, typed relations, evidence and provenance | Provides traceable source records and knowledge references |
| BOOKFORGE | Book-specific editorial model, composition, rendering, publication QA and release bundle | Owns book production records and build orchestration |

BOOKFORGE must reuse existing identity, provenance, taxonomy, evidence, plugin and workflow contracts. It must not create a parallel master taxonomy, general-purpose media editor, agent runtime or distribution platform.

## Production outputs

- PDF — fixed-layout digital edition; print-production suitability is a separate profile and preflight gate.
- EPUB 3 — reflowable electronic publication.
- Web Publication — navigable browser edition.
- HTML — standalone or multi-page web edition.
- DOCX — editable interchange/review output where supported by the selected adapter.
- Source bundle — manuscript, metadata, assets, styles, build configuration and provenance manifest.
- Optional audio edition — separate production workflow; not implied by text-to-speech availability.

## Production lifecycle

SPECIFY → RESEARCH → STRUCTURE → AUTHOR → ASSEMBLE → DESIGN → COMPOSE → RENDER → VALIDATE → RELEASE

Each transition is revision-bound and evidence-recorded. A build must identify its source revision, renderer/toolchain versions, configuration, output hashes and validation results.

## Initial module map

| Module | Responsibility | Initial maturity |
|---|---|---|
| Book Manager | Project identity, metadata, revisions and lifecycle | PROPOSED |
| Editorial Structure | Parts, chapters, sections, front/back matter and navigation | PROPOSED |
| Manuscript Workspace | Source document intake and revision assembly | PROPOSED |
| Research & Rights | Bibliography, citations, source provenance and rights decisions | PROPOSED |
| Asset Manager | Images, diagrams, tables, media references and licenses | PROPOSED |
| Design System | Page geometry, typography, themes, running elements and styles | PROPOSED |
| Composition Engine | Pagination, layout and book rendering | ADAPTER EVALUATION |
| Format Builders | PDF, EPUB, Web Publication, HTML and DOCX adapters | ADAPTER EVALUATION |
| Publication QA | Structural, visual, accessibility and metadata validation | PROPOSED |
| Release Manager | Immutable release manifest, checksums and packaging | PROPOSED |

## Architecture and contracts

- [System architecture](ARCHITECTURE.md)
- [Production pipeline and quality gates](PRODUCTION_PIPELINE.md)
- [Implementation roadmap](ROADMAP.md)
- [Source register](SOURCE_REGISTER.csv)
- [Book project schema](../../schemas/bookforge-project.schema.json)
- [Example project record](../../examples/bookforge/book-project.example.json)

## Initial toolchain evaluation

1. **Vivliostyle** — primary candidate for HTML/CSS-based book composition and PDF/EPUB/Web Publication outputs. Adapter candidate; not yet installed or executed.
2. **Quarto** — candidate for computational, scientific and technical books, including notebook-backed content and multiple publishing formats. Adapter candidate; not yet installed or executed.
3. **Pandoc** — candidate for document conversion and interchange in a multi-format pipeline. Adapter candidate; not yet installed or executed.

Tool selection is profile-based. No single renderer is assumed to satisfy every language, layout, accessibility, print or interactive requirement. See the source register for official references.

## Security, rights and preservation invariants

- No manuscript, asset or source is overwritten or deleted by default.
- Source files remain canonical; generated output is reproducible and disposable.
- Third-party media, fonts and text retain independent license and attribution records.
- No external upload or publication without explicit, scoped approval.
- Credentials and private provider tokens never enter repository files.
- Cloud processing is opt-in per project and data class.
- Every release records source revision, build configuration, tool versions, output checksums and QA evidence.
- A successful build is not equivalent to editorial, legal, accessibility or print-production approval.

## Current implementation boundary

This initial deposit is a documentation and schema foundation only. No BOOKFORGE UI, editor, renderer adapter, build executor, EPUB/PDF output, audio pipeline or production release service is implemented by this change. Runtime and end-to-end tests are NOT RUN because executable implementation is not included.
