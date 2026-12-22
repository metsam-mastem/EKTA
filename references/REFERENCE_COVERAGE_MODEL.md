# EKTA Reference Coverage Model

**Status:** PROPOSED CONTROL MODEL  
**Scope:** Repository-wide external reference discovery, qualification, registration and claim traceability.  
**Canonical source records:** `research/sources/` and `research/RESEARCH_REGISTER.md`.  
**Discovery matrix:** `references/SOURCE_COVERAGE_MATRIX.yml`.

## 1. Purpose

EKTA contains a broad knowledge, runtime, schema, tooling and test surface. Reference quality must scale with that surface. This model establishes one cross-domain inventory without replacing subsystem source registers or creating duplicate canonical taxonomies.

The current top-level `references/` directory contains 7 tracked files. This is a directory file count, not the total number of references: source registers also exist across `research/`, `docs/` and `encyclopedia/`. A repository-wide deduplicated source count has not yet been established. The matrix in this change is a discovery baseline, not a claim that every candidate has been fully reviewed.

## 2. Source classes and precedence

| Class | Meaning | Permitted use |
|---|---|---|
| A — Normative / issuing authority | Official standards body, regulator, specification owner | Normative requirements only after edition, scope and access are verified |
| B — Primary technical | Official project, vendor, maintainer or institutional documentation | Product behavior, implementation details and supported capabilities |
| C — Peer-reviewed / scholarly | Peer-reviewed paper, academic publisher or recognized research index | Research findings with method and limitations |
| D — Reproducible implementation | Open-source repository, test suite, benchmark or reference implementation | Implementation evidence, not automatic correctness |
| E — Secondary synthesis | Books, surveys, tutorials and technical analysis | Orientation and triangulation; not sole support for high-impact claims |

Source class is not a quality score. An official vendor page may be authoritative about its own product but not independent evidence of comparative performance.

## 3. Qualification record

Every source promoted from discovery into the canonical source registry must include:
- Stable `EKTA-SRC-NNNNNN` identifier; title; issuing organization/authors; source type.
- Canonical URL and, where possible, immutable version, edition, DOI, release, commit or document identifier.
- Publication/revision date and access date.
- License/access status and reuse constraints.
- EKTA domain and concept scope; exact claims or sections supported.
- Limitations, known conflicts, and review status.
- Related concept, implementation, test and evidence identifiers where they exist.

A URL-only entry remains DISCOVERED. Do not infer that a standard is current, freely accessible, legally reusable, or implemented by EKTA.

## 4. Balanced coverage requirements

Each domain should have a balanced source portfolio rather than a raw link quota:

1. At least one authoritative/normative or official primary source where such an authority exists.
2. At least one implementation or reproducibility source.
3. At least one scholarly, independent or cross-vendor source where the domain supports it.
4. At least one standards/safety/regulatory source for safety-critical or regulated domains.
5. Explicitly record when a source class is not applicable; do not fabricate coverage to satisfy a quota.

The 11 entries in `SOURCE_COVERAGE_MATRIX.yml` are **coverage cohorts**, not a second EKTA domain registry. Each cohort must cross-walk to existing `canonical_domain_ids` and/or `canonical_territory_ids`. Use `mapping_status: PARTIAL` with an explicit `unmapped_scope` when a broad science area is not represented in the current taxonomy; do not invent new domain IDs to fill a gap. A source may support multiple cohorts, but its mappings must be explicit. Count unique candidate IDs, unique URLs and domain-to-source mappings separately.

## 5. Claim-level traceability

Use the chain:

`Knowledge item → claim → source/version/section → evidence → validation method → status`

A source supports only the claims and scope actually reviewed. Conflicting sources must remain visible as competing evidence until resolved by a documented decision. Secondary summaries must not silently replace primary sources.

## 6. Lifecycle and freshness

Use the following states: `DISCOVERED`, `TRIAGED`, `PRIMARY_SOURCE_REVIEWED`, `REPRODUCED`, `INDEPENDENTLY_VALIDATED`, `REFERENCE_ONLY`, `REUSE_REVIEW_REQUIRED`, `INCOMPATIBLE`, `STALE`.

Review cadence is risk-based: standards and security advisories at each use/release; fast-moving software documentation at least every 6 months; stable scholarly foundations at least every 24 months. These are review triggers, not guarantees of validity.

## 7. Quantitative controls

Report separately:
- unique source records;
- unique canonical URLs/DOIs/identifiers;
- domain-to-source mappings;
- sources by class and review state;
- domains with no primary source;
- claims with no source;
- stale or inaccessible sources;
- unresolved source conflicts;
- source records missing version, date, license or limitations.

Do not use file counts as source counts. Do not report a PASS until the registry and claim links are machine-checked against the current repository tree.

## 8. Non-destructive integration

This model is additive. Existing domain source registers remain valid local indexes. New source records should be canonicalized in the research registry and linked from the relevant domain register; do not copy the same source record into multiple directories. Existing IDs and historical records remain unchanged.

## 9. Validation

Run:

```bash
python tools/audit_reference_coverage.py
pytest -q tests/test_reference_coverage.py
```

The validator checks matrix structure and minimum discovery coverage only. It does not verify that URLs resolve, standards are current, licenses permit reuse, or claims are supported. Those require separate source review and evidence.
