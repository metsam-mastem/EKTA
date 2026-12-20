# BOOKFORGE Production Pipeline

## Lifecycle states

`INTAKE → SPECIFIED → RESEARCHED → STRUCTURED → AUTHORING → ASSEMBLED → DESIGNED → COMPOSED → RENDERED → VALIDATED → RELEASED`

Terminal or exception states: `BLOCKED`, `FAILED`, `REJECTED`, `SUPERSEDED`, `WITHDRAWN`.

State transitions are revision-bound. A state label records workflow progress; it does not prove quality unless accompanied by evidence.

## Stage contracts

| Stage | Required inputs | Main operations | Exit evidence |
|---|---|---|---|
| Intake | Project request and source files | Inventory, classify, hash and rights triage | Intake manifest and unresolved-items list |
| Specification | Book brief | Audience, purpose, languages, format targets, publication profile | Approved project specification |
| Research | Claims, citations and reference material | Source verification, citation normalization and attribution | Source register and rights assessment |
| Structure | Editorial outline | Parts, chapters, sections, front/back matter and navigation | Validated structural tree |
| Authoring | Structured manuscript | Revision, editorial review, terminology and references | Revisioned manuscript snapshot |
| Assembly | Manuscript and assets | Resolve references, captions, notes, citations and cross-references | Complete assembly report |
| Design | Design and language profiles | Page geometry, typography, grids, themes and components | Versioned design profile |
| Composition | Assembled content and design profile | Pagination, layout and renderer execution | Build record and renderer logs |
| Rendering | Composition output | Emit target formats | Artifact inventory and hashes |
| Validation | Artifacts and QA profiles | Structural, visual, metadata, accessibility and rights checks | Machine-readable QA report |
| Release | Validated artifacts | Package source, outputs, manifest and checksums | Immutable release bundle |

## Quality gate model

Every check returns one of: `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`. A gate is PASS only when its required checks have evidence.

### G1 — Source integrity
- All input files are inventoried and hashed.
- No source file was overwritten or deleted.
- Imported archive paths and media types are safe.
- Required source and asset references resolve.

### G2 — Editorial structure
- Exactly one publication title and valid language metadata.
- Heading hierarchy and section ordering are valid.
- Required front matter, navigation and back matter are present for the selected profile.
- No unresolved cross-references, citations or footnotes.

### G3 — Rights and provenance
- Every third-party asset has a rights state and source reference.
- Attribution requirements are present.
- Unknown or restricted rights block the relevant release profile.
- Font embedding and redistribution conditions are reviewed separately.

### G4 — Composition and typography
- No missing glyphs or unapproved font substitutions.
- RTL/LTR direction, punctuation and mixed-script runs are reviewed.
- No unintended overflow, clipping, collisions or blank pages.
- Page furniture, headers, footers, folios and section starts follow the design profile.

### G5 — Format conformance
- EPUB package and navigation pass structural validation.
- PDF opens and has expected page count, metadata and embedded-font report.
- Web Publication links and navigation resolve.
- HTML and DOCX outputs pass format-specific checks.
- Output claims are limited to formats actually generated and checked.

### G6 — Accessibility
- Semantic heading order and landmarks are present.
- Images have meaningful alternatives or are marked decorative.
- Reading order, language metadata, links and tables are reviewed.
- Automated checks are supplemented by manual review where required.

### G7 — Release integrity
- Source revision and build configuration are recorded.
- Output SHA-256 checksums match the release manifest.
- Validation report is included.
- Release is immutable and reproducible to the declared level.

## Verification protocol

Apply TEIR: Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.

Do not infer visual quality from successful process exit codes. Rendered-page inspection is required for typography, pagination, RTL and layout acceptance. Do not infer accessibility conformance from metadata or automated scans alone.

## Failure handling

- Preserve failed build inputs and logs.
- Record adapter, version, environment and failing stage.
- Never silently downgrade output quality or omit unsupported features.
- Retry only deterministic or explicitly retryable failures.
- A fallback adapter requires capability re-evaluation and a new build record.
