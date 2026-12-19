# RealityProbe Source Register

**Document ID:** EKTA-JRP-SOURCES-0001  
**Status:** INITIAL / PARTIAL

| Source | Type | Use | Qualification |
|---|---|---|---|
| EKTA `AGENTS.md` | Repository governance | evidence status, non-destructive workflow, TEIR and no fabricated PASS | Canonical repository contract |
| EKTA `docs/TRACEABILITY_MODEL.md` | Canonical data contract | claim/evidence/traceability semantics and ID allocation gate | Authoritative; RealityProbe must reuse |
| EKTA `schemas/claim.schema.json` | JSON Schema | durable EKTA claim records | Canonical |
| EKTA `schemas/evidence.schema.json` | JSON Schema | durable verification evidence events | Canonical |
| EKTA `schemas/traceability-link.schema.json` | JSON Schema | typed lifecycle traceability links | Canonical |
| EKTA `tools/validate_traceability.py` | Validator | canonical schema validation | Existing validation entry point |
| EKTA `docs/UNIFIED_ARCHITECTURE.md` | Architecture | authority order, canonical evidence and verification lifecycle | Canonical integration contract |
| EKTA `docs/KNOWLEDGE_INTELLIGENCE/README.md` | Architecture | provenance, untrusted inputs, distinction between retrieval and verification | Existing subsystem authority |
| EKTA `docs/AI_SYSTEMS_ENGINEERING_ATLAS/README.md` | Engineering atlas | agent/runtime evaluation crosswalk | Research/proposed atlas |
| JARYAN `JARYAN_AI_Web_Repository_Automation_Runtime_Spec_0.1.0.md` | Prior Library specification, 2026-12-11 | read-only Git inspection, approval gates, evidence store and artifact provenance | Related runtime, not a RealityProbe implementation |
| Prior JARYAN conversations (2026-10-04, 2026-11-25, 2026-12-18) | Historical design input | workflow, TEIR, evidence collection, RealityProbe initial concept | Conversation-derived; not independent implementation evidence |
| NIST SSDF / SLSA / in-toto / OpenTelemetry | Standards and technical references | future secure lifecycle, provenance and telemetry adapters | Candidate sources; exact versions and mappings remain to be reviewed |

## Source acquisition status

The external references above are candidate primary sources for future research. This initial commit does not claim that their latest editions were downloaded, fully reviewed or compliance-mapped. Add exact URLs, versions, access dates and supported claims after source review.

## Canonical evidence rule

RealityProbe's run observations are not canonical EKTA evidence events. Persistent evidence must conform to `schemas/evidence.schema.json`, use the governed identifier allocation process, include an exact 40-character source revision and environment, and be connected through `schemas/traceability-link.schema.json`.
