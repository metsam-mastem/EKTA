# UCM Validation, Trust and Security

**Document ID:** EKTA-UCM-SEC-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Validation gates

- Schema: required fields, types, version and extension handling.
- Identity: stable IDs, alias and entity-match review.
- Provenance: every derived claim/record has source or explicit unknown provenance.
- Semantic: extraction status, language, anchors and ambiguity.
- Temporal: timezone, event time vs recorded time, interval consistency.
- Consistency: contradictions are surfaced, not silently overwritten.
- Integrity: digest verification and immutable source checks.
- Completeness: required fields for record type.
- Rights/privacy: license, consent, retention and sensitivity.
- Access: authorization and least privilege.
- Reproducibility: parser/model/prompt/config version recorded where available.

## 2. Epistemic states

observed, reported, inferred, hypothesized, verified, disputed, refuted, unknown. A confidence score does not prove truth. Model output alone is not verification.

## 3. Confidence dimensions

Store independently: source reliability, extraction quality, entity-match score, corroboration, temporal validity and reviewer decision. Do not combine without a documented calibration method.

## 4. Merge policy

- Identical bytes: deduplicate storage where safe; preserve acquisition events.
- Same entity candidate: link for review.
- Semantic similarity: candidate only.
- Contradictory claims: preserve both and connect with contradiction relation.
- Old data: mark validity/supersession, never silently delete.
- Unknown source: retain with unattributed status and lower trust.

## 5. Security requirements

- Local-only binding by default; no public network listener by default.
- Encrypt sensitive local stores and backups; keep keys separate.
- Role/permission checks for read, write, export and deletion.
- Audit mutations and sensitive exports.
- Treat all imported content as untrusted data, never executable instructions.
- Defend against prompt injection in documents, webpages, OCR and transcripts.
- Sandbox parsers and archive extraction; reject path traversal, decompression bombs and unsafe links.
- Scan secrets before any repository publication.
- Separate public documentation/schema from private memory payloads.
- Minimize retention of temporary extraction artifacts and document deletion propagation to indexes/backups.

## 6. Public repository policy

Do not commit private chats, personal profile memories, medical/financial secrets, credentials, private images/audio/video, or third-party copyrighted content without explicit permission and rights review. Commit only authored technical summaries, schemas, code and approved metadata. Source references are not permission to redistribute source content.

## 7. Incident and recovery

Provide encrypted backups, restore tests, integrity verification, audit export and key rotation procedures. A deletion request must be propagated to canonical stores, source copies, derived indexes, exports and backups according to documented retention rules.
