# BOOKFORGE System Architecture

## 1. Architectural objective

Transform a revisioned book project into one or more validated publication artifacts while preserving source integrity, editorial structure, rights, provenance and reproducibility.

The initial architecture is an additive modular subsystem within EKTA's existing Modular Monolith and Engineering Fabric. Renderer and conversion tools are replaceable adapters, not canonical data stores.

## 2. Logical planes

| Plane | Components | Responsibility |
|---|---|---|
| Project plane | Book Manager, Project Manifest, Revision Manager | Identity, metadata, revisions, lifecycle and configuration |
| Editorial plane | Structure Model, Manuscript Assembler, Editorial Review | Parts, chapters, sections, notes, citations and editorial state |
| Knowledge plane | Research Manager, Bibliography, Provenance Resolver | Source identity, citations, evidence, rights and attribution |
| Asset plane | Asset Registry, Derivative Manager | Images, diagrams, tables, audio/video references, hashes and licenses |
| Design plane | Theme Registry, Typography Profile, Layout Profile | Page geometry, scripts, fonts, styles, components and templates |
| Build plane | Build Planner, Renderer Adapters, Format Builders | Deterministic orchestration and artifact generation |
| Quality plane | Structural QA, Render QA, Accessibility QA, Metadata QA | Independent checks and evidence |
| Release plane | Package Assembler, Manifest, Checksum Index | Immutable release bundle and delivery metadata |

## 3. Data flow

```text
Book Project Manifest
        |
        v
Editorial Structure + Manuscript Revisions
        |
        +------ Research / Citation / Rights Records
        |
        +------ Asset Registry / Provenance
        |
        v
Design Profile + Publication Profile
        |
        v
Build Planner
        |
        +------ Composition Adapter (e.g. Vivliostyle)
        +------ Technical Publishing Adapter (e.g. Quarto)
        +------ Conversion Adapter (e.g. Pandoc)
        |
        v
PDF / EPUB / Web Publication / HTML / DOCX
        |
        v
Independent QA + Output Hashes
        |
        v
Release Manifest + Portable Source Bundle
```

The build planner chooses adapters from declared capabilities and project constraints. It does not silently substitute a renderer when a required feature is unsupported.

## 4. Canonical data ownership

- The project manifest identifies the book and its configuration.
- Manuscript sources and editorial structure remain source-controlled inputs.
- Bibliographic and evidence references point to EKTA's existing source/evidence records where possible.
- Asset records store identity, path or URI, media type, hash, rights status and attribution; large binary assets are not copied into metadata records.
- Design profiles define composition intent; renderer-specific settings are isolated in adapter configuration.
- Build records identify exact inputs and toolchain versions.
- Release manifests reference immutable artifacts and validation evidence.

Generated page numbers, rendered HTML and format-specific navigation are derived outputs. They must not become canonical manuscript data.

## 5. Adapter contract

Each renderer or converter adapter must declare:

- adapter ID and version;
- supported input representations;
- supported output formats;
- language and script support, including RTL and bidirectional text limitations;
- support for footnotes, citations, equations, tables, cross-references, indexes and complex figures;
- font embedding/subsetting behavior;
- accessibility capabilities and known limitations;
- offline requirements and external network behavior;
- license, runtime dependencies and platform support;
- deterministic-build guarantees or known sources of nondeterminism;
- validation commands and machine-readable result format.

Capability discovery is not execution authorization. External process execution remains behind EKTA's existing Plugin Orchestration security and approval controls.

## 6. Publication profiles

| Profile | Primary requirements |
|---|---|
| Reflowable eBook | EPUB 3 structure, navigation, semantic headings, adaptable text and metadata |
| Fixed-layout digital book | Stable page geometry, page navigation, font and image rendering |
| Web Publication | Browser navigation, responsive layout, searchability and accessible semantics |
| Technical / computational book | Code, equations, citations, generated figures and reproducible computational content |
| Review edition | Comments or review markup, editable interchange and revision identification |
| Print-production PDF | Trim/bleed, embedded fonts, color profile, image resolution and preflight; separate validation required |

A PDF generated successfully is not automatically print-ready.

## 7. Multilingual and script architecture

Language is a project and content-section property, not merely a global UI setting. Profiles must support:

- Persian/Arabic-script RTL paragraphs and mixed-direction text;
- Latin LTR paragraphs and bilingual pairing;
- Unicode normalization and language metadata;
- script-aware font selection, shaping and glyph coverage;
- direction-aware punctuation, numerals, tables, lists and page furniture;
- per-language hyphenation and line-breaking policy;
- fallback-font reporting and missing-glyph detection.

Actual RTL correctness must be verified in rendered artifacts and target readers; CSS declarations alone are insufficient evidence.

## 8. Build reproducibility and provenance

A build identity is derived from the project revision, asset hashes, design profile, publication profile, adapter versions and build configuration. The build record must capture:

- source revision and manifest hash;
- exact input file list and SHA-256 values;
- adapter and dependency versions;
- locale, timezone and environment inputs where relevant;
- output format, path, size and SHA-256;
- validation profile, tool version, findings and status;
- build timestamp and reproducibility classification.

Build outputs are never silently committed as replacements for their source files.

## 9. Integration boundaries

- EKTA CODE receives book metadata and release references; BOOKFORGE retains book-specific composition and QA.
- FontLab supplies font engineering outputs and licensing metadata; BOOKFORGE consumes fonts through explicit asset references.
- JARYAN Creative Studio and Media & Motion Foundry produce visual/audio assets; BOOKFORGE tracks their provenance and placement.
- Knowledge Intelligence resolves canonical concepts, sources and graph relations; BOOKFORGE stores references rather than copying the knowledge graph.
- EKTA Runtime and Plugin Orchestration provide shared execution, permissions and observability when implementation is approved.

## 10. Threat and failure boundaries

Treat imported manuscripts, images, fonts, EPUB archives and converter inputs as untrusted. Build workers should use isolated temporary directories, safe path resolution, resource limits, no implicit network access and no execution of embedded content. Reject path traversal, symlink escapes, malformed archives and unsupported active content. Preserve failed-build logs and inputs for diagnosis without exposing secrets.

## 11. Architecture status

Architecture: PROPOSED. Adapter evaluation: RESEARCHED from official project documentation. Adapter installation, local execution, format conformance, RTL rendering and end-to-end reproducibility: NOT RUN.
