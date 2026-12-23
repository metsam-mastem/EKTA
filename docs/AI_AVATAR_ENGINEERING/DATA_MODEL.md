# Data Model and Asset Lifecycle

## Canonical records

The implementation reuses Creative Studio's existing task and media asset contracts. It adds only three narrow contracts:

- `avatar-brief.schema.json`: typed user intent.
- `avatar-prompt-plan.schema.json`: deterministic, non-executing prompt output.
- `avatar-engine-profile.schema.json`: external engine identity and review state.

The platform profile catalog is a data file, not a platform-policy authority. Profiles are generic canvas presets until a dated official platform source is attached.

## Asset lifecycle

`BRIEF → PROMPT_PLAN → APPROVED_GENERATION_TASK → SOURCE_ASSET → DERIVED_ASSET → QA → ACCEPTED_EXPORT`

- The original source asset is immutable.
- Derived images and videos are separate assets with SHA-256 and lineage.
- Private face, voice and video payloads remain in user-selected local/object storage.
- Git stores schemas, non-sensitive profiles, source references and test fixtures only.
- An output is not marked accepted until rights, visual quality, technical integrity and disclosure checks complete.

## Required provenance fields

Every generation job should record task/project revision, subject-consent state, source asset IDs and hashes, adapter ID/version, model revision, prompt hash, parameters, execution location, network/provider, cost, timestamps, output hashes, QA results and approval record.

## Compatibility

Creative Studio remains authoritative for task lifecycle and media asset records. Plugin Orchestration remains authoritative for permissions and approvals. Media & Motion Foundry remains authoritative for timelines and rendering. Do not create a second project store or workflow planner.
