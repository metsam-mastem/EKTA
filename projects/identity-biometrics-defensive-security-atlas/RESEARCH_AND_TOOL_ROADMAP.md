# IBDSA Research and Tool Roadmap

## Work packages

### WP-01 — Knowledge atlas
- Concepts, glossary, standards map, source register, methods, evidence grading.
- Cross-links to security-privacy, safety-reliability, human-factors-ux, AI/ML, computer vision, media/graphics, and systems engineering.
- Deliverable: searchable, cited domain corpus.

### WP-02 — Identity engineering
- Identity lifecycle, proofing assurance, authentication factors, credential storage, federation, recovery, access governance.
- Tool candidates: identity-flow modeler, assurance-level worksheet, access-policy analyzer, credential lifecycle simulator.
- Deliverable: reference architectures and testable policy examples.

### WP-03 — Biometric engineering laboratory
- Fingerprint/face/iris/voice/palm/gait modality survey, sensor characteristics, signal processing, quality assessment, liveness and presentation-attack evaluation.
- Tool candidates: synthetic sample generator, capture-quality analyzer, ROC/DET evaluator, threshold explorer, dataset card generator.
- Restriction: default to synthetic or properly licensed/consented datasets; no covert identification.
- Deliverable: reproducible benchmark harness, not a person-tracking service.

### WP-04 — Forensic evidence laboratory
- Evidence intake, hashing, metadata, image/audio integrity, latent-print methodology, uncertainty, chain of custody.
- Tool candidates: evidence manifest builder, hash verifier, metadata inspector, timeline builder, report generator.
- Deliverable: evidence workflow with reproducibility and audit trail.

### WP-05 — Defensive security laboratory
- Threat modeling, physical/cyber controls, attack-surface inventory, log normalization, anomaly triage, incident response, resilience.
- Tool candidates: threat-model builder, security-control mapper, log anomaly sandbox, incident timeline, response checklist, tabletop simulator.
- Deliverable: authorized defensive test environment and detection evaluation.

### WP-06 — Cognitive and human factors
- Validated psychometric instruments, experimental design, human-computer interaction, usability, workload and decision-bias research.
- Tool candidates: assessment protocol registry, consent-aware survey runner, usability test recorder, bias review worksheet.
- Restriction: no clinical diagnosis or employment/security suitability conclusions without validated domain-specific governance; no face-based personality inference.
- Deliverable: evidence-based assessment library.

### WP-07 — Art, visualization and education
- Facial anatomy for drawing and animation, proportion studies, forensic sketch methodology, biometric signal visualization, 2D/3D teaching models.
- Tool candidates: landmark visualization on synthetic/reference imagery, anatomy atlas, signal plotter, evidence annotation workspace.
- Restriction: illustration is not identity proof and must retain source/provenance labels.
- Deliverable: educational visual library.

## Suggested implementation sequence

1. Documentation, taxonomy links, source register, data classification and safety contracts.
2. Synthetic-data benchmark utilities and evaluation reports.
3. Evidence manifest and integrity verification utilities.
4. Defensive log-analysis sandbox using synthetic telemetry.
5. Identity assurance and access-policy modeling.
6. Human-factors assessment and educational visualization tools.
7. Controlled integrations only after legal, privacy, security and validation gates.

## Initial acceptance tests

- Every concept has a definition, scope, source, status, and relation.
- Dataset cards identify provenance, license/consent, collection context, limitations, and permitted use.
- Evaluation reports include sample size, threshold, error metrics, confidence intervals, and known limitations.
- Synthetic data is explicitly labeled and never represented as real forensic evidence.
- All processing jobs are reproducible and auditable.
- No person-level threat, personality, or criminality label is produced from biometrics.
- All tools have negative tests for unauthorized input, missing consent/authority, and data leakage.
