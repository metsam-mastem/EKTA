# Benchmark and Evaluation Plan

## Why benchmark

A commercial product-identification system must measure exact-match performance, abstention, false identification cost, source quality, latency, reproducibility and domain coverage. A confident-looking answer is not a metric.

## Evaluation sets

1. **Exact marking retrieval:** literal manufacturer/model strings, suffixes, revision codes and OCR confusables.
2. **Physical object identity:** multiple views, lighting, pose, scale and partial occlusion.
3. **Electronics component identity:** package, pin count, logo, board context and exact datasheet revision.
4. **PCB reconstruction:** paired top/bottom images, known netlists/Gerbers as ground truth, trace/pad segmentation.
5. **Cross-domain products:** mechanical assemblies, tools, appliances, sensors, modules and consumer products.
6. **Open-set/unknown objects:** deliberately include items absent from indexed catalogs to test abstention.

## Metrics

- exact model/MPN accuracy at top-1 and top-k;
- exact suffix/revision accuracy;
- false-positive VERIFIED rate (target: zero in adjudication policy);
- abstention coverage and risk-coverage curve;
- marking character error rate and per-character confusion;
- package/dimension and pinout contradiction recall;
- source authority, freshness and independence;
- provenance completeness;
- latency and cost per lane;
- offline task completion rate;
- human review time and inter-reviewer agreement.

## Dataset governance

Keep train/validation/test splits by product family and manufacturer to avoid near-duplicate leakage. Retain source/license, capture conditions, labels, reviewer adjudication and hashes. Do not scrape or redistribute datasets without permission. Separate public benchmark data from user-private photos.

## Release gates

- **Prototype:** deterministic query planner and case schema tests.
- **Alpha:** local image preprocessing/OCR/embedding adapters benchmarked on an adjudicated set.
- **Beta:** parallel source adapters, source lineage/deduplication, user review and audit trail.
- **Commercial:** security/privacy/tenant isolation, legal and license clearance, calibrated confidence if probabilities are exposed, documented SLA and reproducible benchmark report.

No accuracy claim is approved until benchmark artifacts and test results are committed.
