# VIBE QA and Validation

## 1. Evidence states

Use `PASS`, `FAIL`, `NOT RUN` or `BLOCKED`. Each result requires test ID, input revision, tool/version, evidence location, timestamp and reviewer/operator.

## 2. Validation matrix

| ID | Test | Method | Acceptance |
|---|---|---|---|
| VIBE-QA-001 | Identity schema | Validate JSON against schema | No schema errors |
| VIBE-QA-002 | Required fields | Check canonical identity and version | Required fields present |
| VIBE-QA-003 | Exact naming | Compare visible name with approved string | Exact match |
| VIBE-QA-004 | SVG parsing | XML parse and SVG safety checks | Valid, no prohibited external references/scripts |
| VIBE-QA-005 | Vector integrity | Inspect viewBox, bounds and path presence | Non-empty and bounded |
| VIBE-QA-006 | Logo variants | Compare variant metadata to approved set | All required variants present |
| VIBE-QA-007 | Monochrome | Render single-ink and reverse versions | Recognizable and legible |
| VIBE-QA-008 | Small-size | Rasterize at declared minimum sizes | No critical feature collapse |
| VIBE-QA-009 | Contrast | Calculate relevant text/background contrast | Meets selected WCAG target |
| VIBE-QA-010 | Typography | Inspect font license, glyph coverage and fallback | Rights and required glyphs documented |
| VIBE-QA-011 | Token consistency | Compare assets and token values | No unexplained divergence |
| VIBE-QA-012 | Export dimensions | Inspect raster/PDF dimensions and profiles | Match export specification |
| VIBE-QA-013 | Brand book consistency | Compare rendered rules to canonical identity | No stale values |
| VIBE-QA-014 | Provenance | Check source, license, authoring tool and checksum | Traceable or explicitly blocked |
| VIBE-QA-015 | Bidi rendering | Inspect RTL/LTR text and punctuation | No directional corruption |
| VIBE-QA-016 | Release manifest | Verify all listed files and hashes | All entries resolve and hashes match |

## 3. Severity

- **Critical:** rights uncertainty, wrong legal name, broken/altered approved logo, missing source master, corrupted release.
- **High:** unreadable logo at required size, contrast failure, incorrect token values, missing mandatory brand-book rules.
- **Medium:** missing optional variant, inconsistent layout spacing, incomplete metadata.
- **Low:** editorial inconsistency without effect on identity application.

Critical and High defects block release.

## 4. TEIR cycle

1. Test against the current approved identity revision.
2. Evaluate the evidence, not the appearance of a preview alone.
3. Identify the exact deviation and affected derivatives.
4. Correct in a new revision without destroying prior approved files.
5. Retest the corrected scope.
6. Re-evaluate the release package and record residual deviations.

## 5. Release gate

Release requires: schema validation, asset existence, checksum verification, SVG and raster inspection, typography/license review, required application checks, brand-book consistency, approval record and no unresolved Critical/High defects.

## 6. Current execution status

The v0.1 documentation and schema proposal have not yet been executed through a CI test suite. Therefore schema validation and all asset-generation tests are `NOT RUN` at this revision.
