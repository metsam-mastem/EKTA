# MIV Verifiable Claims & Evidence Atlas

**Status:** RESEARCHED / FIRST DETERMINISTIC ADAPTER IMPLEMENTED  
**Date:** 2026-12-19  
**Scope:** MIV professional identity, portfolio claims, evidence review and privacy-preserving presentation.

## Executive decision

MIV should remain the canonical owner-controlled identity vault. It should not become a blockchain-first identity wallet and must not equate a valid signature with a true professional claim.

Adopt a layered model:

1. **MIV claim:** the person's bounded assertion, with an MIV claim ID, status and visibility.
2. **Evidence record:** an immutable observation or review linked to the claim and exact source revision.
3. **Issuer / reviewer trust policy:** whether the source or reviewer is acceptable for this claim type and audience.
4. **Cryptographic credential adapter:** optional W3C Verifiable Credentials import/export and proof verification, only after a maintained implementation and interoperable test suite are selected.
5. **Audience presentation:** disclose only the minimum claims and evidence references needed for a specific purpose.

A cryptographically valid credential proves integrity/authorship under a key. It does **not** by itself prove that the issuer is authoritative or that the asserted fact is true. Trust policy and claim validation remain separate.

## GitHub source-code reconnaissance

| Repository | What was inspected | Reuse decision |
|---|---|---|
| [w3c/vc-data-model](https://github.com/w3c/vc-data-model) | Specification repository, README, contribution workflow and W3C document license | Normative model reference; do not copy the specification into runtime |
| [w3c/vc-json-schema](https://github.com/w3c/vc-json-schema) | README, credential-schema role and W3C document license | Future schema interoperability reference |
| [w3c/vc-data-model-2.0-test-suite](https://github.com/w3c/vc-data-model-2.0-test-suite) | Test-suite README, issuer/verifier test model, local configuration, exact license statement | Future interoperability test target; do not import test code until its dual license and dependencies are reviewed |

### Important implementation observations

- The W3C test suite tests issuer and verifier endpoints through an HTTP API and expects signed credentials/presentations for its relevant test profile. MIV has no issuer, verifier or signing endpoint today.
- The test suite documentation notes that a pinned implementation-repository snapshot can be stale while tests use the current main branch. A reproducible MIV test run must therefore record the exact suite and implementation commits.
- The W3C repository documents are under the W3C Software and Document License. The test suite is distributed under both the W3C test-suite license and W3C 3-clause BSD license. These are not interchangeable; this tranche adds no copied upstream implementation code.
- W3C VC Data Model v2.1 is an Editor's Draft dated 13 December 2026, not a final Recommendation. MIV should target the stable v2.0 Recommendation profile first and track 2.1 changes separately.

## Standards and research

1. [W3C Verifiable Credentials Data Model v2.0](https://www.w3.org/TR/vc-data-model-2.0/) — issuer, holder and verifier roles; credentials and presentations.
2. [W3C Verifiable Credentials Overview, 17 June 2026](https://www.w3.org/TR/2026/NOTE-vc-overview-20260617/) — ecosystem, proof mechanisms and privacy context.
3. [W3C VC Data Model v2.1 Editor's Draft, 13 December 2026](https://w3c.github.io/vc-data-model/index.html) — monitor only; explicitly a work in progress.
4. [Nature Careers: Researchers: here's how to audit your fragmented digital identity, 14 April 2026](https://www.nature.com/articles/d41586-025-04132-y) — fragmented researcher profiles and identity consistency.
5. [Self-sovereign identity: A conceptual framework and research agenda](https://link.springer.com/article/10.1007/s12525-025-00867-8) — issuance, holder presentation, verifier trust, validity and governance.
6. [Making research more reproducible: eleven paths forward](https://link.springer.com/article/10.1186/s41073-026-00273-4) — persistent identifiers, open metadata, provenance and reproducibility.

## Architecture mapped to MIV

### Claim lifecycle

`DRAFT → ASSERTED → EVIDENCE_ATTACHED → REVIEWED → VERIFIED`

Terminal or exceptional transitions: `EXPIRED`, `REVOKED`. Reopening an expired claim returns it to `ASSERTED` and requires fresh evidence/review. Historical evidence is append-only; a rerun creates a new evidence event.

### Evidence acceptance gate

A claim is eligible for the MIV `VERIFIED` transition only when:
- at least one referenced evidence record resolves;
- a PASS record names the claim in `subject_ids`;
- the record binds to a 40-character source revision;
- method, environment and timestamp are present;
- a PASS human-review event names a reviewer present in the caller's trusted-reviewer policy.

This is a deterministic application gate, **not** a digital-signature verifier, issuer registry, proof of real-world truth, or server authorization system. The caller must supply a governed trusted-reviewer list. No default reviewer is trusted.

### Conflict handling

Claims with the same `subjectId + predicate` but different normalized values are returned as unresolved conflicts. No timestamp-based or AI-based automatic winner is selected. Owner review must record the decision and preserve superseded assertions.

### Audience projection

- `PUBLIC`: only public claims and minimal status/evidence count.
- `SHARED`: public and explicitly shared claims.
- `OWNER`: all claims, provenance and evidence references.
- Exact contact data, raw documents, private source payloads and private notes are not projected by this adapter.

## Code deposited in this tranche

- `engine/identity/claims.js`: zero-dependency validation, evidence assessment, lifecycle gate, conflict detection and audience projection.
- `engine/identity/claims.test.mjs`: negative and positive tests for the critical boundaries.
- The adapter uses the existing MIV claim ID namespace and EKTA evidence-record shape; it does not mint EKTA global IDs or create a parallel evidence ontology.

## Not implemented yet

- W3C VC signing, cryptographic proof verification, DID resolution or key management.
- Issuer registry, credential status/revocation-list fetch and trust framework.
- Selective disclosure / zero-knowledge proofs.
- Authenticated API, server-side authorization or multi-device sync.
- UI for claim review and conflict adjudication.
- Browser IndexedDB integration and end-to-end issuer/verifier interoperability tests.

## Acceptance gates for the next tranche

1. Add versioned migration fixtures for MIV claims.
2. Build an issuer trust-policy registry with explicit jurisdiction and credential type.
3. Add a standards-compliant VC adapter behind a capability interface; pin dependency versions and license notices.
4. Run the W3C VC v2.0 interoperability suite against a local test issuer/verifier only after endpoints exist.
5. Add browser tests for audience leakage, revocation and conflict review.
6. Keep every public claim opt-in and every consequential promotion owner-approved.
