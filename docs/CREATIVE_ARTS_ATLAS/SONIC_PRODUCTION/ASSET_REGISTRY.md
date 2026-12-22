# Sonic Asset Registry

**Revision:** 0.1.0  
**Status:** PROPOSED — machine-readable contract and operating rules

## 1. Purpose

The registry tracks identity, storage, production provenance, technical properties, review state and declared usage rights for each audio artifact. It is an additive domain registry; it does not replace EKTA's general Knowledge Asset Model or source/evidence registries.

## 2. Canonical contracts

- [Sonic asset record schema](../../../schemas/sonic-asset-record.schema.json)
- [Provider adapter manifest schema](../../../schemas/sonic-provider-adapter.schema.json)
- [Example asset record](ASSET_RECORD_EXAMPLE.json)
- [Example provider manifest](PROVIDER_MANIFEST_EXAMPLE.json)

## 3. Identity and versioning

Each audio file or materially distinct derivative receives its own stable asset_id. Revisions are represented by new records linked through parent_asset_id and typed relationships. Never replace an approved master in place.

A prompt is provenance, not the asset. A provider job ID is an external locator, not a canonical identity. A storage URI is a locator, not proof of integrity. SHA-256 binds the record to the exact bytes reviewed.

## 4. Intake states

BRIEFED → PLANNED → GENERATED → IN_REVIEW → APPROVED → RELEASED → ARCHIVED

Alternative outcome: REJECTED. Provider errors and credit failures are job outcomes and must not be mislabeled as generated assets.

## 5. Release gate

Release requires creative review PASS, technical review PASS, rights review CLEARED_FOR_DECLARED_USE, rights status CLEARED, terms reviewed, artifact checksum and required technical metadata, and intended use matching the reviewed scope.

A schema-valid record can still describe an unsuitable or unauthorized file. Schema validity is not quality approval or legal clearance.

## 6. Provider adapter boundary

Provider adapters declare capabilities, execution mode, network/filesystem permissions, secret handling, cost controls and provenance output. They must not receive broad filesystem access or publish assets. Paid generation requires per-job approval unless a separately approved bounded budget policy exists.

## 7. Integrity rules

- Every derivative points to its immediate parent.
- Every checksum is computed from exact stored bytes.
- Model and provider identifiers are explicit; no implicit defaults.
- Reference inputs are individually identified and rights-reviewed.
- API keys and payment data are never stored in asset records or Git.
- Unknown metadata stays unknown; do not infer sample rate, rights or model version.
- Failed, blocked and rejected jobs remain auditable without creating fictitious audio assets.

## 8. Implementation boundary

Schemas and examples are data contracts. They do not yet provide a runtime database, upload service, checksum worker, provider execution, audio decoder or rights determination engine.
