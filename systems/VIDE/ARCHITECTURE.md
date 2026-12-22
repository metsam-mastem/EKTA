# VIDE Architecture 0.1

## 1. Design objectives

1. Convert references into evidence-backed knowledge, not image dumps.
2. Keep acquisition, perception, interpretation and generation separate.
3. Preserve provenance, licensing constraints, checksums and transformation history.
4. Support local/offline execution and optional cloud inference.
5. Reuse EKTA runtime, registries, orchestration, evidence and delivery interfaces.
6. Make every worker idempotent, bounded, observable and approval-gated where required.

## 2. Logical components

| Component | Responsibility | v0.1 |
|---|---|---|
| Source Registry | Source identity, connector type, permissions, quotas | Configuration baseline |
| Acquisition Gateway | URL intake, map/scrape, API adapters | Firecrawl-compatible adapter |
| Asset Evidence Store | Metadata, source URL, timestamps, rights, hashes | SQLite/JSONL baseline |
| Perception Runtime | OCR, layout, color, typography, image/video/audio features | Interface boundary only |
| Feature Normalizer | Stable feature schema across modalities | Text baseline |
| Pattern Analyzer | Cluster, compare, discover repeated structures | Planned interface |
| Knowledge Compiler | Convert observations into principles/rules | Planned |
| Notebook Agent | Evidence-linked notes and summaries | Local SQLite notes |
| Workflow Orchestrator | Queue, retries, checkpoints, concurrency, cancellation | CLI pipeline baseline |
| Evaluation Runtime | Holdout tests, rubric scoring, regression | Unit-test baseline |
| Generation Gateway | Figma/Adobe/ComfyUI/other output adapters | Planned |
| Governance | Consent, policy, rights, provenance, audit | Schema and policy docs |

## 3. Processing pipeline

`REGISTER → DISCOVER → ACQUIRE → NORMALIZE → PERCEIVE → EXTRACT → LINK → EVALUATE → PUBLISH`

Every stage emits a versioned event with `run_id`, `asset_id`, `source_id`, `stage`, `status`, timestamps, tool/model versions and evidence references. A failed stage must not silently promote partial output.

## 4. Hybrid deployment

- Local: SQLite, filesystem object store, CLI, deterministic parsing, local model adapters.
- Optional remote: Firecrawl API, vision/embedding/LLM providers, Figma/Adobe APIs.
- Secrets: environment variables or EKTA secret provider; never commit keys.
- Offline: source intake, local metadata, notes, cached evidence and available local models.
- Cloud: explicit per-job provider selection, cost ceilings and data-egress policy.

## 5. Data model

Core records: Source, Asset, Acquisition, Observation, FeatureSet, DesignPattern, DesignRule, Note, Evaluation, ModelRun and AuditEvent.

Every extracted claim must reference one or more observations. A design rule requires: rule ID, domain, conditions, action, rationale, counterexamples, confidence, evidence IDs, license/usage constraints and validation status.

## 6. Worker contracts

Workers accept immutable job envelopes and return immutable result envelopes. Required controls: bounded retries, timeout, concurrency limit, content-size limit, MIME validation, URL policy, idempotency key, checkpoint, cancellation and structured logs. Workers never execute downloaded content.

## 7. Source-specific constraints

Pinterest, Dribbble, Freepik/Magnific, Figma, Adobe and Unsplash require separate connector policies. Use official APIs, user-authorized exports or user-provided files. Do not treat visible web content as permission to download, retain, train on or redistribute it. Unsplash API terms specifically restrict dataset extraction/model training. Provider availability and quotas are connector configuration, not assumptions.

## 8. Firecrawl integration decision

Use Firecrawl as an optional acquisition service behind an adapter, not as a copied or rewritten crawler implementation. Its upstream repository is primarily AGPL-3.0; individual SDK/UI subdirectories may have different licenses. Review exact file-level licenses and deployment obligations before vendoring, modifying or distributing it. The adapter speaks the v2 HTTP API and can target Firecrawl Local/self-hosted or a hosted endpoint. Firecrawl Cloud-only capabilities must not be assumed available in self-hosted mode.

Upstream: https://github.com/firecrawl/firecrawl  
Local runtime: https://github.com/firecrawl/firecrawl-local  
Documentation: https://docs.firecrawl.dev/

## 9. Security and governance

- Default deny for private, authenticated, paywalled or access-controlled targets.
- Enforce domain allowlists, robots policy, rate limits and request budgets.
- Block localhost, private, link-local and cloud metadata IP ranges to mitigate SSRF.
- Store source URL and retrieval time; preserve provider attribution and license metadata.
- No model training on third-party assets without documented rights and approval.
- Human approval required before publication, external write-back or costly remote jobs.
- Keep secrets out of logs, artifacts and Git.

## 10. Acceptance gates

A release cannot be marked production-ready until: connector policy tests pass; source-specific rights are documented; retries and SSRF protections are tested; data schemas are versioned; at least one visual model adapter is implemented and benchmarked; holdout evaluation demonstrates rule transfer to unseen briefs; runtime integration and observability are verified.
