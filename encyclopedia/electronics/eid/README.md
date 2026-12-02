# EKTA / EID — Electronic Identification & Intelligence

**Status:** IN DEVELOPMENT · **Baseline:** 0.2.0-dev.1 · **Parent:** EKTA

EID is a governed electronics knowledge initiative inside EKTA. It defines a repeatable, evidence-led process for identifying components, modules, assemblies and equipment; resolving markings; classifying packages; verifying exact datasheets; planning safe tests; and publishing traceable engineering case records.

## Navigation
- [Changelog](CHANGELOG.md)
- [Charter](01-project-charter.md)
- [Architecture](02-system-architecture.md)
- [Identification SOP](03-identification-protocol.md)
- [Image acquisition](04-image-acquisition-standard.md)
- [Marking decoding](05-marking-decoding-method.md)
- [Package taxonomy](06-package-and-taxonomy.md)
- [Datasheet verification](07-source-and-datasheet-verification.md)
- [Evidence and confidence](08-evidence-and-confidence.md)
- [Electrical test and safety](09-electrical-test-and-safety.md)
- [Case data model](10-case-data-model.md)
- [Source register](11-source-register.md)
- [Roadmap](12-roadmap-and-acceptance.md)
- [Open-source landscape](13-open-source-landscape.md)
- [Runtime quickstart](15-runtime-quickstart.md)
- [7N60C marking and datasheet research](14-marking-research-7n60c.md)
- [Pilot case EID-CASE-0001](cases/EID-CASE-0001-7N60C.md)
- [Case template](templates/CASE_TEMPLATE.md)
- [Machine-readable case schema](schemas/eid-case.schema.json)
- [Component identity schema](schemas/eid-component.schema.json)
- [Manufacturer marking schema](schemas/eid-marking.schema.json)
- [Datasheet document schema](schemas/eid-datasheet.schema.json)
- [Package geometry schema](schemas/eid-package.schema.json)
- [Component class taxonomy](taxonomy/component-classes.yml)
- [Package family registry](taxonomy/package-families.yml)
- [Candidate matrix template](templates/CANDIDATE_MATRIX_TEMPLATE.md)
- [Source review template](templates/SOURCE_REVIEW_TEMPLATE.md)
- [Test report template](templates/TEST_REPORT_TEMPLATE.md)
- [Claim ledger template](templates/CLAIM_LEDGER_TEMPLATE.md)
- [ADR-0001](adr/ADR-0001-eid-as-ekta-domain.md)
- [ADR-0002 — Read-only runtime](adr/ADR-0002-read-only-runtime.md)

## Runtime API

The read-only runtime and interface expose:
- Browser workbench: `/eid` (linked from the main EKTA explorer).
- `GET /api/v1/eid/taxonomy` — component classes and package families.
- `GET /api/v1/eid/cases` — list cases; optional `q` searches case IDs, titles, observed markings and candidate strings; optional `status` filters case lifecycle.
- `GET /api/v1/eid/cases/{case_id}` — retrieve the canonical structured case record.
- `GET /api/v1/search?q=7N60C` — search indexed EID knowledge and other EKTA content.

Canonical JSON records live in `cases/*.json`; Markdown case files remain the human-readable investigation narrative. The runtime validates schema and cross-record references at startup. The API is read-only and cannot promote a case to VERIFIED.

Run `python tools/validate_eid.py` to validate EID schema and case records.

## Non-negotiable principles
- Observation is not identity.
- A visible marking is not automatically a complete manufacturer part number.
- Package resemblance is not package verification.
- Search-result similarity is not datasheet confirmation.
- A related suffix's datasheet must not silently be applied to another suffix.
- Identity, authenticity, condition, and application suitability are separate decisions.
- Contradictions and rejected hypotheses remain recorded.
- No pinout or operating limit is inferred from an unverified candidate.

## EKTA integration
EID reuses EKTA's existing territory/domain/layer/knowledge-type registries, stable IDs, source hierarchy, evidence classes, governance and intake workflow. It does not create a parallel master taxonomy.

## Maturity
The 0.2.0-dev.1 implementation includes a read-only case runtime, cross-reference validation, JSON Schema registry, component/package taxonomy APIs, Git-native case records, and a browser workbench. It does not claim automated OCR, automatic identity resolution, PDF extraction, electrical test automation, authenticity detection, or production-grade benchmarking.
