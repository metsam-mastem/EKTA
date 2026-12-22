# VIA Data Model

## 1. Record classes

- **Original Asset:** user-controlled immutable image/video/document bytes.
- **Derivative Asset:** normalized image, thumbnail, sampled frame, crop, OCR output or visualization linked to an original.
- **Observation:** a typed output from a model or deterministic parser.
- **Evidence Reference:** pointer to exact asset hash, frame/time, region and transformation.
- **Annotation:** human- or model-proposed label with reviewer, ontology version and status.
- **Dataset Version:** immutable sample set, label set, split assignments and source lineage.
- **Model Artifact:** model identity, weights digest, license, runtime, task and hardware requirements.
- **Evaluation Run:** dataset version, frozen split, metrics, thresholds, environment and result.
- **Analysis Report:** claims, evidence, uncertainty, methods and limitations.

## 2. Identity and lineage

Use content-addressed IDs derived from SHA-256 where practical. Do not use filenames as stable identities. Every derivative records its parent asset, transformation name/version, parameters and creation time. A re-encoded or resized file is a derivative, not a replacement original.

## 3. Annotation status

Allowed review states: `PROPOSED`, `ACCEPTED`, `REJECTED`, `NEEDS_REVIEW`, `SUPERSEDED`. Model-generated labels begin as PROPOSED. Only accepted labels enter a release dataset unless a dataset policy explicitly defines another reviewed protocol.

## 4. Dataset partitioning

Split at source-group level, not random frame level. Frames from the same video, burst, physical object, capture session or near-duplicate cluster must not leak across train/validation/test. Preserve class balance where statistically valid and record split algorithm/seed.

## 5. Learning lifecycle

1. Retrieval learning: index embeddings and metadata; no weight updates.
2. Incremental learning: collect reviewed examples into a versioned candidate dataset.
3. Fine-tuning: train a candidate from a pinned base model and dataset version.
4. Evaluation: compare against frozen baseline and test set.
5. Release: approve model digest, metrics, limitations and rollback target.
6. Monitor: detect drift and route uncertain samples to review.

No automatic promotion of model-generated labels or self-training output.
