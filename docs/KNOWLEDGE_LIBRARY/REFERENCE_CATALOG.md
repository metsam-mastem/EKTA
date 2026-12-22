# Reference Catalog and Citation Model

## 1. Existing source locations

This catalog integrates, rather than replaces:

- `references/PRIMARY_SOURCES.md`
- `references/STANDARDS_INDEX.md`
- `references/COLLABORATION_STANDARDS_AND_SOURCES.md`
- `references/OPEN_SOURCE_PROJECTS.md`
- `references/sources/`
- `research/sources/`
- `data/inventions/source-register.json`
- `docs/ENGINEERING_ENABLEMENT/SOURCE_REGISTER.md`
- `docs/HARDWARE_ENGINEERING/SOURCE_REGISTER.md`
- `docs/UNIVERSAL_ENGINEERING_LAB/SOURCE_REGISTER.md`
- `docs/PAPERFORGE_ATLAS/RESEARCH_REGISTER.md`
- `docs/COMPUTATIONAL_ENGINEERING_ATLAS/RESEARCH_REGISTER.md`
- Specialist source registers under semiconductor, EID, vendor atlases and other domains.

This is a navigation map, not a claim that every listed source has been checked for currentness or validity.

## 2. Source classes

1. Normative standards and regulations.
2. Primary specifications and official technical documentation.
3. Peer-reviewed research and scholarly books.
4. Official source code, repositories and release artifacts.
5. Measurements, datasets and reproducible experiments.
6. Independent technical analysis and reference works.
7. Educational material and tutorials.
8. Community discussion and field reports.
9. Historical, archival, oral and situated sources.

Source class is not a universal quality score. Suitability depends on the claim and discipline.

## 3. Minimum source metadata

Use the existing `schemas/source-record.schema.json` and `schemas/SOURCE_SCHEMA.md` as governing contracts. At minimum capture: stable source ID, title, author/issuer, source class, publisher/platform, canonical URI or archive locator, publication/revision date, version/edition, access date when mutable, language, license/access terms, owning domain, status, and provenance.

## 4. Citation granularity

Prefer the most precise available locator:

- Standard: designation, edition/year, clause or section.
- Book: edition, volume, chapter and page.
- Paper: DOI, version, section, figure/table or page.
- Web documentation: canonical URL, product/version and heading/anchor.
- Repository: owner/name, immutable commit/tag, path and line range.
- Dataset: version, DOI/identifier, table/field and retrieval date.
- Experiment: experiment ID, run, instrument/configuration and raw-data reference.

A citation should support a specific claim, not merely point to a broad homepage.

## 5. Claim-evidence-source chain

```text
Claim → Evidence Item → Source Record → Exact Locator / Version
   ├── supports
   ├── contradicts
   └── qualifies
```

Keep these relations distinct. Multiple sources can disagree; retain the disagreement and assess methods, scope and independence.

## 6. Source review dimensions

Evaluate authority for the claim, proximity to primary evidence, method transparency, reproducibility, version/currentness, scope match, conflicts of interest, independence, licensing and accessibility. Record rationale and reviewer; do not reduce source quality to an unexplained numeric score.

## 7. Citation integrity checks

- Source ID resolves to one record.
- Locator resolves to the stated source revision.
- Claim wording and scope match the cited passage.
- Publication and access dates are not conflated.
- Mutable sources carry retrieval/version metadata.
- Quoted text is accurately attributed and copyright limits respected.
- Missing or inaccessible locators are marked `BLOCKED` or `NOT_RUN`, not fabricated.
