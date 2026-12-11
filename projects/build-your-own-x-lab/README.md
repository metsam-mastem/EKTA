# Build Your Own X Lab

**Project ID:** EKTA-PROJ-BYOX-LAB  
**Version:** 0.1.0  
**Status:** RESEARCHED / DESIGN PROPOSED / IMPLEMENTATION NOT STARTED  
**Primary upstream:** https://github.com/codecrafters-io/build-your-own-x

## Purpose

Build Your Own X Lab converts curated "build it from first principles" resources into an evidence-aware engineering catalogue and execution workbench. It is an independent EKTA project area. It does not mirror upstream code or claim ownership of linked tutorials.

The lab is intended to support resource discovery, taxonomy normalization, provenance and license tracking, prerequisite mapping, hardware-fit assessment, reproducible project exercises, test evidence, and product-opportunity analysis.

## Current deliverables

- [Upstream audit report](AUDIT_REPORT.md)
- [Category inventory](CATEGORY_INVENTORY.csv)
- [Curated source register](SOURCE_REGISTER.csv)
- [System architecture](ARCHITECTURE.md)
- [Validation protocol](VALIDATION_PROTOCOL.md)
- [Implementation roadmap](IMPLEMENTATION_ROADMAP.md)

## Upstream and scope

- Upstream repository: https://github.com/codecrafters-io/build-your-own-x
- Upstream default branch observed during the audit: `master`
- Audit snapshot refreshed: 2026-11-19 (latest observed upstream README commit at review time).
- Upstream commit: `94e4be4102452119008fe47199f3cb915abe0c50`; README blob: `106e5657e728748ecd60682ce27bf571bf3edaab`.
- Deterministic heading/bullet extraction: 383 resource bullets across 31 sections, including 64 `Uncategorized` entries. These are snapshot metrics, not live link or quality-validation results.
- Repository metadata observed 2026-12-11: 568,591 stars and 53,085 forks; volatile counters are informational only.

## Design principles

1. **No claim without provenance:** every resource record has a canonical URL, source type, observed date, and evidence status.
2. **No license inheritance:** upstream repository licensing does not automatically apply to linked content.
3. **No false validation:** link checks, builds, tests, and hardware runs are separately evidenced.
4. **Additive integration:** the lab does not alter EKTA's canonical taxonomy or existing subsystems without an ADR.
5. **Local-first:** initial catalogue and UI should work from static files without a paid API or mandatory cloud backend.
6. **Independent lifecycle:** this project remains separately versioned and does not merge unrelated JARYAN or other project implementations into its scope.

## Status semantics

Use EKTA's canonical evidence vocabulary. Resource-level values such as `NOT_RUN`, `UNKNOWN`, `BLOCKED`, `PASS`, and `FAIL` must not be conflated with project maturity. See [Validation Protocol](VALIDATION_PROTOCOL.md).

## Initial acceptance criteria

- The inventory is machine-readable and deterministic.
- Every curated resource has a stable local ID and canonical URL.
- License status is explicit; unknown licenses block redistribution decisions.
- The category inventory reconciles to the recorded audit snapshot.
- Validation output distinguishes static inspection from live tests.
- A future UI can consume the records without scraping Markdown.
