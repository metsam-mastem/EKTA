# FontLab Data Model

**Document ID:** EKTA-FL-DATA-0001  
**Status:** PROPOSED — SQLite v0.1 schema implemented by CLI

## 1. Identity model

Use stable EKTA IDs for authored canonical records. External font family names, PostScript names, filenames and upstream repository IDs are attributes, not primary identities.

Suggested IDs:
- `EKTA-FAM-000001` — font family
- `EKTA-FACE-000001` — face / style
- `EKTA-ART-000001` — binary or source artifact
- `EKTA-SRC-000001` — source repository or publication
- `EKTA-LIC-000001` — license assessment
- `EKTA-BLD-000001` — build
- `EKTA-TST-000001` — test run

## 2. Core entities

| Entity | Important fields |
|---|---|
| FontFamily | family ID, canonical name, designer, foundry, status |
| FontFace | face ID, family ID, style, weight, width, italic |
| Glyph | glyph name, glyph ID, Unicode mapping, outline metadata |
| Script | ISO 15924 script code, language tags, coverage status |
| Axis | tag, min/default/max, localized labels |
| Feature | OpenType feature tag, description, script/language scope |
| Artifact | path, format, bytes, SHA-256, source, license |
| Source | URL, host, repository, exact commit/tag, retrieval time |
| LicenseAssessment | SPDX expression if known, evidence URL, reviewer, status |
| Build | input hashes, tool versions, command, output hashes |
| TestRun | test suite, environment, tool versions, result, evidence path |
| Relation | typed source-target relation, provenance and context |

## 3. License state

Allowed values: `UNREVIEWED`, `VERIFIED_OPEN`, `RESTRICTED`, `PROPRIETARY`, `UNKNOWN`, `CONFLICT`.

A license label is not sufficient evidence by itself. Record the exact license file or terms URL, commit/release, copyright notices and any Reserved Font Names or attribution conditions.

## 4. Evidence state

Allowed test results: `PASS`, `FAIL`, `NOT_RUN`, `BLOCKED`. Keep parser success, shaping success, rendering success, coverage and license review as separate dimensions.

## 5. Initial SQLite projection

The CLI creates a minimal `font_artifacts` table with:
- path (unique within the indexed database);
- SHA-256;
- byte size;
- extension / detected format;
- family and style when FontTools can read them;
- Unicode codepoint count when a cmap is available;
- inspection status and timestamp.

This is an intake index, not yet the complete normalized relational model. Migrations must be versioned before adding more tables.
