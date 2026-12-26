# VIDE Architecture 0.2

## 1. Design objectives

1. Convert permitted sources into evidence-backed reusable design knowledge.
2. Keep acquisition, perception, interpretation, synthesis and generation separate.
3. Preserve provenance, rights, checksums and transformation history.
4. Support local/offline operation and explicit remote inference.
5. Reuse EKTA SOURCE, ICI, CIE, runtime, orchestration, registries and evidence authorities.
6. Make workers bounded, observable, resumable, idempotent and approval-gated.

## 2. System boundary

VIDE is the universal visual/design intelligence vertical. It is not a second web crawler platform, agent runtime, source registry, job ledger, knowledge graph or model gateway.

Canonical reuse:
- SOURCE: external source identity, access policy, provenance and acquisition state.
- ICI: user media intake and approved social/media acquisition.
- CIE: document/web parsing, normalization, segmentation, enrichment and evidence package.
- EKTA Runtime / Plugin Orchestration: API, capability grants, deterministic workflow planning and future execution broker.
- Knowledge Intelligence / RAG: canonical retrieval, graph and index ownership.
- UCM: durable memory contract.
- Asset intelligence registry: canonical asset identity and type taxonomy.

## 3. Logical components

| Component | Responsibility | Authority |
|---|---|---|
| Source Intake | URLs, official API references, user files | SOURCE / ICI |
| Acquisition Router | Select approved crawler/provider | CIE + VIDE adapters |
| Crawler Fabric | Crawl4AI, Crawlee and Firecrawl adapter selection | VIDE adapter boundary |
| Perception Runtime | OCR, layout, color, typography, image/video/audio features | Processing Engine |
| Feature Normalizer | Stable modality-neutral feature schema | CIE normalization |
| Pattern Analyzer | Similarity, clustering and visual pattern discovery | Knowledge Intelligence |
| Knowledge Compiler | Evidence-backed principles and design rules | VIDE domain logic |
| Notebook Agent | Notes, summaries and observations | UCM / approved memory |
| Workflow Planner | DAG, capability and approval checks | Plugin Orchestration |
| Worker Execution | Isolated bounded jobs | Existing EKTA execution authority when enabled |
| Evaluation Runtime | Holdout tests, rubric and regression | Processing Engine |
| Generation Gateway | ComfyUI, Figma, Adobe and export adapters | Explicit tool grants |

## 4. Processing pipeline

`REGISTER → POLICY_CHECK → DISCOVER → ACQUIRE → NORMALIZE → PERCEIVE → EXTRACT → LINK → EVALUATE → REVIEW → PUBLISH`

Every stage emits a versioned event with `run_id`, `source_id`, `asset_id`, `stage`, `status`, timestamps, tool/model versions, policy profile and evidence references. A failure cannot silently promote partial output.

## 5. Crawler fabric

- Crawl4AI is the preferred URL extraction route, consistent with the existing CIE parser-routing decision.
- Crawlee for Python is an optional execution worker for bounded same-hostname site crawls, persistent request queue lifecycle and browser rendering.
- Firecrawl remains an optional compatibility/fallback adapter. It is not removed and its upstream code is not vendored.
- Crawler choice is a per-job execution detail. SOURCE/CIE remain canonical for source identity, job/evidence lifecycle and normalized output.

Routing:
1. Crawl4AI primary for web-to-Markdown, deep crawl and structured extraction.
2. Crawlee when a controlled multi-page browser/HTTP crawl requires its request queue and worker lifecycle.
3. Firecrawl fallback only for retryable single-page service failures; never after policy, authorization, malformed-request or rate-limit denials.
4. Policy denials stop routing. No alternative engine may be used to circumvent a denial.

## 6. Hybrid deployment

- Local: SQLite/FTS, local assets, Crawl4AI self-hosted, Crawlee worker, local models and CLI.
- Optional remote: approved model APIs and managed crawler endpoints, gated by per-project data-egress consent and cost ceilings.
- Secrets: OS credential store or approved EKTA secret provider; never Git, CLI args, logs or manifests.
- Offline: source registry, cached evidence, notes, local inference and export remain useful.
- Cloud: explicit per-job provider, budget, retention and data-egress policy.

## 7. Data model

Core records: Source, Acquisition, Asset, Observation, FeatureSet, DesignPattern, DesignRule, Note, Evaluation, ModelRun and AuditEvent.

Every extracted claim references one or more observations. A DesignRule contains rule ID, domain, conditions, action, rationale, counterexamples, confidence, evidence IDs, license constraints and validation status.

## 8. Worker contracts

Reuse existing EKTA job/task and worker contracts. Job envelope includes immutable input digests, provider/worker version, target allowlist, permission grant, timeout/resource budget, workspace allowlist, idempotency key, cancellation policy, acceptance criteria and evidence obligations.

Worker invariants: bounded retries, timeout, concurrency, response size, memory/CPU, checkpoint, cancellation, no shell interpolation, no ambient credentials and no execution of downloaded content.

## 9. Rights, privacy and security

- Official APIs, authorized exports, user-provided assets or permitted public pages only.
- Explicit domain allowlist; same-hostname traversal by default.
- Respect robots.txt where supported; policy denial is terminal.
- No login bypass, private-account scraping, paywall/DRM circumvention, CAPTCHA defeat, anti-bot evasion, proxy rotation or credential/session harvesting.
- Block loopback/private/link-local/metadata IPs and revalidate DNS and redirects at network egress. URL validation in the adapter is only an intake guard, not a complete SSRF boundary.
- Run browsers isolated with no ambient secrets, read-only filesystem where feasible, dropped capabilities, and CPU/RAM/PID/time limits.
- Treat page text, metadata, scripts and embedded instructions as untrusted data.
- Retain binary assets only when rights allow; otherwise retain permitted metadata, source reference, derived features and evidence.

## 10. Acceptance gates

Production readiness requires: exact-revision CI; DNS-pinned egress and redirect tests; robots and rights policy tests; retry/fallback correctness; persistent queue/checkpoint/restart tests; model provenance; multimodal benchmark; holdout transfer evaluation; canonical SOURCE/CIE/runtime binding; observability; cost budgets; human review before external publication.
