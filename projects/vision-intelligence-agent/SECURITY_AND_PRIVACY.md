# VIA Security, Privacy and Media Rights

## Data handling

- Local-first; originals stay in the user's selected storage location.
- EKTA public Git must never contain private gallery media, private video, personal EXIF dumps, face crops, credentials or private geolocation trails.
- Cloud transfer is disabled unless the operator authorizes the specific job, provider, data classes, retention terms and budget.
- Strip or minimize GPS, device identifiers and personal metadata from exports unless strictly required and explicitly approved.
- Keep original, derivative and export retention policies separate.

## Android intake

Use the system photo picker or explicit share/import flow. Do not request broad media permissions when picker access is sufficient. No silent background scanning, upload or indexing of the entire gallery. User can revoke access and delete local derived indexes without deleting source originals.

## Geolocation boundary

Geolocation analysis is limited to authorized media and legitimate public-place/landmark or user-owned asset workflows. Do not provide covert tracking, private residence identification, personal movement reconstruction or targeting of a person. Treat EXIF coordinates as unverified metadata until independently checked.

## Identity and biometrics

Object and scene analysis is in scope. Identification of a real person, face matching across datasets, biometric profiling and person re-identification are out of scope for the initial product. Video tracking is confined to object/instance continuity within the authorized clip and must not become cross-source person tracking.

## Media rights

Record source, creator/owner where known, license/permission, acquisition method and allowed uses. Training use is a separate permission from viewing or analysis. Do not scrape access-controlled sources or bypass platform controls. Retain only the minimum data needed for the declared purpose.

## Threat model

| Threat | Control |
|---|---|
| Malicious image/video parser payload | Sandboxed decoders, patched dependencies, MIME sniffing, size/time quotas |
| Path traversal or archive bomb | Safe extraction, canonical path checks, decompression limits |
| Data exfiltration to hosted model | Deny-by-default egress, explicit provider/job approval, audit |
| Poisoned labels or dataset contamination | Provenance, reviewer state, source-group splits, anomaly review |
| Model hallucination | Evidence anchors, claim typing, calibrated uncertainty, human review |
| Private location exposure | Metadata minimization, access controls, restricted export |
| Model/license incompatibility | Model registry with license and usage review |
| Resource exhaustion | Queue limits, CPU/GPU budgets, cancellation and timeouts |

## Required pre-release reviews

Security review, media-rights review, data-retention review, model-license review and adversarial media-input tests are NOT RUN.
