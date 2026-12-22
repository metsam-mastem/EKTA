# VIDE Workflow and Runtime Contracts

## Workflow IDs

- `VIDE-SOURCE-REGISTER`: validate and register an allowed source.
- `VIDE-SOURCE-DISCOVER`: map allowed public URLs or call a provider's official API.
- `VIDE-ASSET-ACQUIRE`: scrape permitted text/metadata or import a user-authorized asset.
- `VIDE-ASSET-NORMALIZE`: MIME check, size bounds, SHA-256, canonical metadata.
- `VIDE-PERCEPTION-IMAGE`: image dimensions, color, OCR, layout and embedding adapters.
- `VIDE-PERCEPTION-VIDEO`: metadata and sampled-frame adapters; no full video download by default.
- `VIDE-PERCEPTION-DOCUMENT`: text extraction, OCR and document structure.
- `VIDE-PATTERN-CLUSTER`: similarity search and cluster review.
- `VIDE-KNOWLEDGE-COMPILE`: evidence-backed principles, patterns and constraints.
- `VIDE-NOTE-CAPTURE`: persist observations linked to asset/evidence IDs.
- `VIDE-EVALUATE-TRANSFER`: test extracted rules on held-out briefs.
- `VIDE-PUBLISH-APPROVED`: explicit human approval before canonical EKTA publication.

## Runtime envelope

Required fields: `job_id`, `workflow_id`, `schema_version`, `idempotency_key`, `source_id`, `input_ref`, `policy_profile`, `requested_by`, `created_at`.

Result fields: `job_id`, `stage`, `status`, `started_at`, `finished_at`, `output_refs`, `evidence_refs`, `warnings`, `error_code`, `tool_versions`.

## Retry and worker rules

- Retry only transient network/rate-limit/server errors with exponential backoff and jitter.
- Never retry policy denials, invalid URLs, invalid MIME, or authorization failures without configuration changes.
- Use bounded queues, concurrency and payload sizes.
- Persist checkpoints before long-running stages.
- Workers are stateless; persistent state belongs to EKTA's approved storage/registry layer.
- Cancellation is cooperative and must stop new acquisition immediately.

## Runtime integration sequence

1. Resolve existing EKTA registry and runtime interfaces.
2. Register VIDE capability and workflow manifests.
3. Bind acquisition adapter to existing ICI where available.
4. Bind job dispatch to existing orchestration/DAG runtime.
5. Bind evidence writes to the canonical evidence authority.
6. Bind assets to the existing asset/resource registry.
7. Add visual inference adapters behind provider contracts.
8. Add event/audit telemetry and cost budgets.
9. Add UI and generation adapters only after runtime contracts pass.

No duplicate global registry, scheduler, agent runtime or delivery control plane is permitted.
