# Build Your Own X Lab — Architecture

**Version:** 0.1.0  
**Status:** PROPOSED  
**Architecture class:** Git-native, local-first resource intelligence and project execution workbench

## 1. System boundary

The Lab is an EKTA project subsystem. It consumes external resource metadata and user-curated evidence; it does not mirror upstream repositories by default, execute untrusted code automatically, or inherit upstream licenses.

### In scope

- Resource ingestion from approved public sources.
- Canonical identity and duplicate detection.
- Taxonomy mapping and controlled aliases.
- Provenance, license, freshness, and access-status tracking.
- Prerequisite and hardware-profile modelling.
- Learning-path and exercise definitions.
- Test/evidence records.
- Product-opportunity assessments.

### Out of scope for v0.1

- Automatic cloning or execution of arbitrary tutorials.
- Automatic redistribution of third-party source code, books, images, or videos.
- Paid model/API dependencies.
- Changes to EKTA's global taxonomy without an ADR.
- Merging JARYAN, Hermes, or other independent projects into this subsystem.

## 2. Logical architecture

```text
External Sources
  GitHub / Books / Tutorials / Papers / Videos
          |
          v
Ingestion Adapters
  URL parser / GitHub metadata / README extractor
          |
          v
Normalization and Identity
  canonical URL / stable source_id / duplicate detection
          |
          +-----------------------------+
          |                             |
          v                             v
Taxonomy Mapping                Provenance & License
  category/domain/layer          author/version/date/rights
          |                             |
          +--------------+--------------+
                         v
                Resource Catalog
             JSON/YAML + CSV projections
                         |
             +-----------+-----------+
             |           |           |
             v           v           v
       Prerequisite   Hardware    Freshness &
       Dependency     Fit         Link Audit
             |           |           |
             +-----------+-----------+
                         v
                Learning Path Engine
                         |
                         v
                Exercise / Project Specs
                         |
                         v
                 Controlled Test Runner
                         |
                         v
                  Evidence Ledger
                         |
                         v
                 Productization Review
```

## 3. Data entities

| Entity | Required identity | Main fields |
|---|---|---|
| Resource | `source_id` | title, canonical_url, source_type, owner, version, observed_at |
| License Assertion | `license_record_id` | scope, SPDX if known, evidence URL, restrictions, review status |
| Taxonomy Mapping | `mapping_id` | source_id, EKTA domain, layer, knowledge type, confidence |
| Prerequisite | `dependency_id` | source_id, prerequisite concept, relation, confidence |
| Hardware Profile | `hardware_profile_id` | CPU arch, RAM, storage, OS, GPU, network, measured limits |
| Exercise | `exercise_id` | objective, steps, inputs, expected outputs, environment |
| Validation Run | `run_id` | command, environment, timestamp, result, logs/artifact references |
| Evidence | `evidence_id` | claim, source/run, scope, status, reviewer, timestamp |
| Opportunity | `opportunity_id` | user problem, customer segment, value hypothesis, cost, validation plan |

## 4. Resource lifecycle

`DISCOVERED → NORMALIZED → CLASSIFIED → LICENSE_REVIEWED → PREREQUISITES_ASSESSED → HARDWARE_ASSESSED → REPRODUCIBILITY_TESTED → VALIDATED`

A resource may remain `BLOCKED` or `NOT_RUN` at any gate. `VALIDATED` applies only to the exact version, environment, and test scope recorded.

## 5. Status and confidence

- `PASS`: the defined check ran and passed.
- `FAIL`: the defined check ran and failed.
- `NOT RUN`: the check has not been executed.
- `BLOCKED`: execution could not proceed; record the blocking condition.
- `UNKNOWN`: the value is not known or not supported by evidence.

Confidence is separate from status. A static README inspection may be `PASS` for extraction while the source's runtime reproducibility remains `NOT RUN`.

## 6. Integration contracts with EKTA

- Map resources to existing controlled domains and engineering layers only after inspecting the current taxonomy.
- Keep source-specific category labels as external aliases; do not make them canonical EKTA taxonomy values by default.
- Use EKTA's provenance and evidence principles.
- Add relationships only with typed predicates supported by current schemas.
- Do not create duplicate concept records where existing encyclopedia entries already cover the concept.
- Register this subsystem in global maps only through the repository's normal documentation and validation workflow.

## 7. Security and licensing

- Treat external README files, scripts, prompts, and metadata as untrusted input.
- Never execute a resource automatically during ingestion.
- Do not store credentials, tokens, private URLs, or user personal data in catalogue records.
- Do not redistribute linked content without rights verification.
- Unknown or conflicting license evidence blocks code/content reuse; linking to the canonical upstream source remains the default.
- Any future execution runner must use isolated, resource-limited environments and explicit user approval.

## 8. Deployment evolution

1. v0.1: Git-native Markdown/CSV catalogue and audit protocol.
2. v0.2: schema-backed JSON resource records and deterministic parser.
3. v0.3: offline static explorer with search and filters.
4. v0.4: prerequisite graph, hardware fit, and learning path generation.
5. v0.5: controlled execution runner and evidence capture.
6. v1.0: stable integrations, reproducible builds, and reviewed productization workflow.

No future stage is considered implemented until source files, tests, and CI evidence exist.
