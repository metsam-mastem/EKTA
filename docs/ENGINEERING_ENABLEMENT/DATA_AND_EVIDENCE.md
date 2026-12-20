# YEKSOO Engineering Enablement — Data, Identity and Evidence Contracts
**Document ID:** YEE-DATA-0001 · **Status:** PROPOSED CONTRACT PROFILE

## Canonical ownership
YEKSOO stores only metadata needed to coordinate capabilities/workflows. It references canonical EKTA/UPDS records rather than copying authoritative content.

## Identity
Enablement capabilities use `YEE-CAP-NNN`; registry identity is `YEE-REG-0001`. Existing EKTA IDs are never reassigned. New ID ranges require collision scan and maintainer approval. Paths are navigation attributes, not identity; stable IDs are preferred.

## Capability manifest
Future adapter manifests include schema/version, adapter ID/version, owning project, supported capabilities, input/output contract versions, permissions/resource limits, platform/runtime support, health/compatibility checks, source/license/artifact provenance and deprecation policy.

## Evidence
Every consequential operation records immutable evidence ID, subject/action, exact source revision and artifact digest, actor/principal and approval reference, tool/version/command/parameters, environment/timestamp, result (PASS/FAIL/NOT_RUN/BLOCKED), redacted output references, limitations and reviewer disposition. Reuse `schemas/evidence.schema.json` and `docs/TRACEABILITY_MODEL.md`; do not introduce a parallel evidence ontology.

## Traceability
`Problem → Requirement → Claim/Source → Decision → Design → Implementation → Test → Evidence → Release`. Links establish relationships, not correctness. A requirement is satisfied only when acceptance criteria and verification evidence are assessed.

## Data lifecycle
`CAPTURED → QUARANTINED → EXTRACTED → NORMALIZED → CLASSIFIED → REVIEW_REQUIRED → ACCEPTED / REJECTED → PROMOTED`. Promotion is controlled by canonical subsystem. Rejected and superseded candidates remain auditable under retention policy.

## Classification
PUBLIC, INTERNAL, CONFIDENTIAL and RESTRICTED. Classification/retention policies remain proposals until adopted by EKTA governance. Minimize personal data.

## Versioning
Use semantic versioning for stable public contracts. Minor versions may add backward-compatible optional fields. Breaking changes require new major version, migration guide, compatibility window and test fixtures. Unknown fields are rejected for security-sensitive manifests unless an extension namespace is defined.


## Manifest-driven traceability coverage

The authoritative collection locator is `config/traceability-collections.yml`. It registers the existing claim and source collections without copying or renumbering their records. The typed evidence and traceability-link collections are explicitly `NOT_REGISTERED`; legacy evidence indexes are listed as references only and are not promoted into canonical records.

Run:

```bash
python tools/audit_traceability_coverage.py --revision HEAD --format markdown
python tools/audit_traceability_coverage.py --revision HEAD --format json --output build/traceability-coverage.json
```

The audit validates each registered record against its existing JSON Schema, checks duplicate IDs, resolves claim/source references in both directions, detects mature claims without typed evidence, and emits a revision-bound report. It is read-only and does not allocate IDs or change claim status. See [Traceability Coverage](TRACEABILITY_COVERAGE.md).
