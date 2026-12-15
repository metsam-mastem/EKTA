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
| Runtime intake | NOT RUN | Not implemented |
| Model inference | NOT RUN | Not implemented |
| Dataset annotation/training | NOT RUN | Not implemented |
| Android gallery integration | NOT RUN | Not implemented |
| Benchmarks and CI | NOT RUN | No test evidence yet |

## Current blockers

- The Agent Ecosystem registry is a contract foundation; autonomous execution is marked NOT ENABLED.
- The current EKTA Runtime does not document direct image/video ingestion.
- VES and ICI provide adjacent capabilities but do not constitute a general visual inference engine.
- UEIL is now integrated in EKTA main and supplies reusable descriptive compute/deployment catalogs; VIA still needs an adapter.
- EEF PR #93 remains a proposal and is not a dependency.
- Model selection requires license, hardware, quality and latency evaluation against representative user data.

## Next action

Implement P1 media intake with TDD on a follow-up branch after this architecture foundation is reviewed and merged.


---

## Additive status correction — Dropbox intake — 2026-12-15

The table above describes the original general VIA foundation branch and must not be interpreted as the complete status of every VIA-related workstream. The Dropbox-specific metadata adapter is implemented separately on PR #241 branch `feat/dropbox-knowledge-intake-v0.1.0`.

| Dropbox work item | Status | Evidence / limitation |
|---|---|---|
| Metadata-only Dropbox API adapter | IMPLEMENTED | `runtime/ekta_runtime/dropbox_intake.py` on PR #241 |
| Resumable pagination and private SQLite/JSONL | IMPLEMENTED | PR #241 tests and latest recorded CI |
| Restrictive local file permissions | IMPLEMENTED | DB/export permission tests; 0700 directory / 0600 files where supported |
| Exact-head CI | PASS (recorded snapshot) | Run 49624811332; re-check current PR head before relying on it |
| Live Dropbox account scan | NOT RUN | Requires user-authorized local OAuth |
| Binary acquisition / content hashing | NOT IMPLEMENTED | Separate TDD milestone |
| OCR / VLM / ASR / video frame extraction | NOT RUN | No modality processing claimed |
| VIA knowledge graph promotion | NOT RUN | Requires evidence-linked extraction and review |
| Human review / PR merge | NOT RECORDED / NOT MERGED | PR #241 remains Draft |

See [Dropbox operational handoff](docs/dropbox-intake/OPERATIONAL_HANDOFF.md) and [Termux runbook](docs/dropbox-intake/TERMUX_RUNBOOK_FA.md).
