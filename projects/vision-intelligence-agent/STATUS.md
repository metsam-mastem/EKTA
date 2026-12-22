# VIA Status

**Version:** 0.1.0-foundation  
**Current maturity:** PROPOSED  
**Branch:** feat/vision-intelligence-agent-foundation-v2

| Work item | Status | Evidence |
|---|---|---|
| EKTA repository inspection | IMPLEMENTED | Current mainline files and open PR inventory inspected |
| Architecture and boundary design | PROPOSED | ARCHITECTURE.md |
| Functional requirements | PROPOSED | REQUIREMENTS.md |
| Data model | PROPOSED | DATA_MODEL.md |
| Security/privacy policy | PROPOSED | SECURITY_AND_PRIVACY.md |
| Machine-readable contracts | PROPOSED | schemas/ |
| Runtime intake | PARTIAL | Dropbox metadata-only worker and fixture tests; binary acquisition and general visual runtime not implemented |
| Model inference | NOT RUN | Not implemented |
| Dataset annotation/training | NOT RUN | Not implemented |
| Android gallery integration | NOT RUN | Not implemented |
| Benchmarks and CI | PARTIAL | Exact-head CI for metadata intake is required on PR #280; VIA model/performance benchmarks NOT RUN |

## Current blockers

- The Agent Ecosystem registry is a contract foundation; autonomous execution is marked NOT ENABLED.
- The current EKTA Runtime does not document direct image/video ingestion.
- VES and ICI provide adjacent capabilities but do not constitute a general visual inference engine.
- UEIL is now integrated in EKTA main and supplies reusable descriptive compute/deployment catalogs; VIA still needs an adapter.
- EEF PR #93 remains a proposal and is not a dependency.
- Model selection requires license, hardware, quality and latency evaluation against representative user data.

## Next action

Complete the next bounded VIA milestone with TDD: revision-pinned local binary acquisition, streaming SHA-256, quotas, resume/retry safety and source-revision checks. Keep OCR/VLM/ASR and knowledge-graph promotion as separate, independently gated milestones.


## Additive status correction — Dropbox metadata intake

| Work item | Status | Evidence / limitation |
|---|---|---|
| Metadata-only Dropbox API adapter | IMPLEMENTED | `runtime/ekta_runtime/dropbox_intake.py` |
| Resumable pagination and private SQLite/JSONL | IMPLEMENTED | Fixture tests in `tests/test_via_dropbox_intake.py` |
| Manifest schema validation | IMPLEMENTED | `tests/test_via_dropbox_schema.py` and CI |
| Live Dropbox account scan | NOT RUN | Requires user-authorized local OAuth |
| Binary acquisition / content hashing | NOT IMPLEMENTED | Separate TDD milestone |
| OCR / VLM / ASR / video extraction | NOT RUN | No modality processing claimed |
| VIA knowledge graph promotion | NOT RUN | Requires evidence-linked extraction and human review |
| Backup/restore and retention qualification | NOT RUN | Required before any deletion eligibility |

This is a bounded metadata-intake milestone, not completion of the full VIA media-processing pipeline. See [Dropbox operational handoff](docs/dropbox-intake/OPERATIONAL_HANDOFF.md).
