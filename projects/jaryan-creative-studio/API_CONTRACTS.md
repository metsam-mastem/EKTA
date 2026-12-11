# JARYAN Creative Studio — API and Adapter Contracts

**Revision:** 0.1.0  
**Status:** PROPOSED; implementation coverage is partial

## 1. API conventions

- Prefix: `/api/v1/creative`.
- JSON UTF-8; timestamps RFC 3339 UTC; identifiers opaque and stable.
- Every mutating request requires `Idempotency-Key`, expected resource revision and an authenticated actor in the future secured runtime.
- Pagination uses opaque cursors; errors use stable `code`, `message`, `details`, `trace_id`.
- Binary media is uploaded/downloaded through scoped storage references, not embedded in JSON.
- API validation never implies permission to execute.

## 2. Resource endpoints

| Method | Path | Purpose | Capability |
|---|---|---|---|
| GET | /projects | list projects | VIEW |
| POST | /projects | create project | EDIT |
| GET | /projects/{id} | project detail | VIEW |
| PATCH | /projects/{id} | revision-checked update | EDIT |
| GET | /assets | search asset metadata | VIEW |
| POST | /assets/intake | register user-provided asset | IMPORT |
| GET | /assets/{id} | asset metadata and authorized URI | VIEW |
| POST | /models/validate | validate a model descriptor | INSPECT |
| GET | /models | list registered model descriptors | VIEW |
| POST | /workflows/plan | validate and plan task DAG | INSPECT |
| POST | /jobs | request an execution job | BUILD or EDIT, approval-gated |
| GET | /jobs/{id} | job status and evidence | VIEW |
| POST | /jobs/{id}/cancel | cancel job | EDIT |
| POST | /approvals | approve/reject exact plan revision | human approval |
| POST | /renders | create render request | BUILD |
| GET | /renders/{id} | render status and output manifest | VIEW |
| POST | /exports | prepare deterministic export | EXPORT |
| POST | /publish | publish approved artifact | PUBLISH + human approval |

## 3. Creative task envelope

Required fields: `task_id`, `project_id`, `task_type`, `task_revision`, `inputs`, `requested_capabilities`, `depends_on`, `resource_budget`, `approval_required`, `expected_outputs`, `evidence_policy`.

Task types: `script`, `storyboard`, `image.generate`, `image.edit`, `video.generate`, `audio.generate`, `audio.transcribe`, `timeline.assemble`, `media.render`, `media.inspect`, `content.localize`, `quality.review`, `delivery.export`.

## 4. Model descriptor

Required: `model_id`, `version`, `provider`, `task_capabilities`, `availability`, `license`, `execution_modes`, `source`, `evidence_status`. Optional: hardware profile, quantization, supported dimensions/durations, conditioning inputs, cost model, API region and known limitations.

Availability values: `research_only`, `weights_available`, `hosted_api`, `locally_verified`, `disabled`, `deprecated`. License is an explicit reviewed string, never inferred from model availability.

## 5. Asset descriptor

Required: `asset_id`, `project_id`, `media_type`, `storage_uri`, `sha256`, `created_at`, `source_kind`, `rights_status`, `lineage`, `review_status`. The URI is a storage reference, not permission to access it. Source and derivative lineage are immutable.

## 6. Adapter protocol

- `describe() -> AdapterDescriptor`
- `health_check() -> HealthResult`
- `validate_input(task) -> ValidationResult`
- `estimate(task) -> ResourceEstimate`
- `plan(task) -> ExecutionPlan` (side-effect free)
- `execute(plan, grant, cancellation) -> ExecutionResult` (future; only through broker)
- `inspect_output(result) -> OutputValidation`
- `cancel(job_id) -> CancellationResult`

Adapters must not read secrets from manifests, widen grants, or publish directly. Adapter output is untrusted until validated and reviewed.

## 7. State and error contract

Job states: `PLANNED`, `AWAITING_APPROVAL`, `QUEUED`, `RUNNING`, `REVIEW_REQUIRED`, `SUCCEEDED`, `FAILED`, `CANCELLED`, `BLOCKED`.

Error codes include `SCHEMA_INVALID`, `CAPABILITY_DENIED`, `APPROVAL_REQUIRED`, `LICENSE_UNVERIFIED`, `RESOURCE_LIMIT`, `MODEL_UNAVAILABLE`, `PROVIDER_ERROR`, `INPUT_UNSUPPORTED`, `OUTPUT_INVALID`, `STORAGE_ERROR`, `CANCELLED`, `REVISION_CONFLICT`.

## 8. Compatibility and versioning

Contracts use semantic versions. Breaking field/meaning changes require a new major version and migration notes. Unknown fields are rejected for canonical manifests. Adapter-specific extensions must be namespaced and schema-declared. No provider-specific model identifier becomes a global project ID.
