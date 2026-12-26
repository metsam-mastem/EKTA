# VIDE Workflow and Runtime Contracts 0.2

## Canonical integration

VIDE reuses EKTA SOURCE, ICI, CIE, Processing Engine, Plugin Orchestration, Runtime, Knowledge Intelligence, UCM and Asset Intelligence Registry. It must not create parallel source registries, job ledgers, schedulers, agent engines or canonical graphs.

## Workflow IDs

- `VIDE-SOURCE-REGISTER`: delegate source identity and policy to SOURCE.
- `VIDE-SOURCE-DISCOVER`: sitemap/domain map and official API discovery.
- `VIDE-ACQUIRE-CRAWL4AI`: primary web extraction through CIE/Crawl4AI.
- `VIDE-ACQUIRE-CRAWLEE`: bounded same-hostname crawling through optional Crawlee worker.
- `VIDE-ACQUIRE-FIRECRAWL`: retained Firecrawl compatibility/fallback adapter.
- `VIDE-ASSET-IMPORT`: user-authorized asset import through ICI.
- `VIDE-ASSET-NORMALIZE`: MIME/signature, byte limits, hash and canonical metadata.
- `VIDE-PERCEPTION-IMAGE`: dimensions, color, OCR, layout and embedding adapters.
- `VIDE-PERCEPTION-VIDEO`: metadata and sampled-frame adapters; no full video download by default.
- `VIDE-PERCEPTION-DOCUMENT`: CIE parser routing, OCR and document structure.
- `VIDE-PATTERN-CLUSTER`: similarity search and cluster review.
- `VIDE-KNOWLEDGE-COMPILE`: evidence-backed principles, patterns and constraints.
- `VIDE-NOTE-CAPTURE`: UCM/approved memory notes linked to evidence IDs.
- `VIDE-EVALUATE-TRANSFER`: test extracted rules on held-out briefs.
- `VIDE-PUBLISH-APPROVED`: explicit human approval before canonical EKTA publication.

## Crawler routing policy

1. CIE/SOURCE authorizes the target and records rights/access constraints.
2. Crawl4AI is primary for extraction and deep crawl.
3. Crawlee is used for bounded multi-page browser/HTTP crawling when its persistent request queue is needed.
4. Firecrawl is retained for compatibility and retryable single-page fallback only.
5. Never fall back after 401/403/429, policy denial, malformed request or rights denial.
6. No crawler may bypass access controls or anti-bot protections.

## Runtime envelope

Required fields: `job_id`, `workflow_id`, `schema_version`, `idempotency_key`, `source_id`, `input_ref`, `policy_profile`, `requested_by`, `created_at`, `allowed_domains`, `resource_budget`.

Result fields: `job_id`, `stage`, `status`, `started_at`, `finished_at`, `output_refs`, `evidence_refs`, `warnings`, `error_code`, `tool_versions`, `engine`, `cost_usage`.

## Retry and worker rules

- Retry transient network and selected 5xx failures only with bounded exponential backoff.
- Never route around policy, authorization or rate-limit denials.
- Use bounded queues, concurrency, page/depth/byte/time limits.
- Persist checkpoints before long-running stages.
- Workers are stateless; persistent state belongs to EKTA's approved storage/registry authority.
- Cancellation stops new acquisition immediately.
- No proxy rotation, stealth mode, ambient cookies or session import.

## Runtime integration sequence

1. Bind source registration to SOURCE.
2. Bind user media intake to ICI.
3. Bind parsing/normalization to CIE and its Crawl4AI route.
4. Register Crawl4AI, Crawlee and Firecrawl as reviewed engine adapters.
5. Bind job dispatch to the canonical orchestration/execution authority when enabled.
6. Bind evidence writes to the canonical evidence authority.
7. Bind assets to the existing asset/resource registry.
8. Add visual inference adapters behind Processing Engine contracts.
9. Add audit telemetry, budgets and dashboard.
10. Add generation adapters only after tool grants and review gates pass.

Current limitation: Plugin Orchestration currently validates and plans workflows but does not execute external code or provide a persistent distributed worker queue. The Crawlee worker and Crawl4AI service templates are optional local pilots, not evidence that EKTA's distributed runtime is complete.
