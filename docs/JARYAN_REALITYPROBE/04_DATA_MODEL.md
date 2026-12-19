# Assessment Request, Observation and Canonical Traceability

**Document ID:** EKTA-JRP-DATA-0001  
**Version:** 0.1.0  
**Status:** PROPOSED contract aligned to EKTA canonical traceability

## Canonical ownership

RealityProbe does not define a second EKTA Claim or Evidence ontology.

- Canonical claim records: `schemas/claim.schema.json`.
- Canonical evidence events: `schemas/evidence.schema.json`.
- Canonical traceability links: `schemas/traceability-link.schema.json`.
- Governing semantics: `docs/TRACEABILITY_MODEL.md`.
- Existing validator: `tools/validate_traceability.py`.

The RealityProbe CLI input is a run-scoped assessment request, not a canonical claim record. Its `claim_id` is local to the run unless `claim_ref` points to an existing canonical EKTA claim. No canonical ID is minted by the MVP.

## Runtime entities

### Assessment request

Contains a local request ID, optional canonical `claim_ref`, statement snapshot, target scope, supported acceptance criteria and allowlisted probe IDs. It is an execution envelope, not an authoritative claim.

Each criterion contains:
- `criterion_id`: stable within this request;
- `check_id`: one registered probe check;
- `assertion`: an exact supported assertion for that check.

### Probe observation

A transient, run-scoped observation emitted by a probe. It records source locator, method, timestamp, tool version, payload and SHA-256 digest. Its identifier uses the `RP-OBS-` namespace and is not an EKTA evidence ID.

Observations are not automatically promoted to the canonical evidence registry. Promotion requires:
- exact 40-character source revision;
- environment and method;
- canonical subject IDs;
- allowed evidence status;
- immutable artifact/log locator or digest;
- collision-checked EKTA-EVT ID allocation;
- a corresponding traceability link where required.

### Evaluation report

Binds assessment request, target scope, check results, transient observations, verdict and limitations. Reports are immutable run artifacts; reruns create new evaluation IDs.

## Canonical integration

When a run is ready for durable EKTA traceability:
1. Resolve the canonical claim reference.
2. Validate subject IDs and exact source revision.
3. Convert eligible observations into records conforming to `schemas/evidence.schema.json`.
4. Allocate IDs only through the governed EKTA namespace process.
5. Link claim/subject to evidence using `schemas/traceability-link.schema.json` and `SUPPORTED_BY` / `VERIFIED_BY` semantics as appropriate.
6. Run `tools/validate_traceability.py` and the relevant cross-reference checks.
7. Preserve the original RealityProbe report and the promoted evidence record as distinct artifacts.

A run-local observation digest is not a canonical evidence event and cannot independently satisfy a release requirement.

## Confidence and independence

No numeric confidence score is assigned in MVP. Future scoring must define evidence quality, directness, freshness, independence, reproducibility, coverage and known bias. Repeated copies of one upstream source are one evidence lineage, not independent corroboration.
