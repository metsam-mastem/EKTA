# Sonic Production Lab — System Architecture

**Revision:** 0.1.0  
**Status:** PROPOSED

## 1. Architecture objective

Separate creative intent, generation-provider integration, asset management and release authorization. The generation provider is replaceable; generated media and its provenance remain portable.

## 2. Logical components

```text
Creative Brief
     |
     v
Brief Normalizer ----> Rights / Reference Preflight
     |                         |
     v                         v
Creative Direction        Reference Asset Registry
     |
     v
Prompt & Composition Plan
     |
     v
Provider Adapter (ElevenLabs Music Maker / other approved provider)
     |
     v
Generation Job + Provider Response
     |
     v
Artifact Intake ----> Hash / Metadata / Provenance
     |
     v
Creative Review ----> Technical Audio QA
     |                         |
     +------------+------------+
                  v
            Rights Review
                  |
                  v
       Release / Export / Catalogue
```

The diagram is a target architecture, not a statement that these services are implemented.

## 3. Component responsibilities

| Component | Responsibility | Must not do |
|---|---|---|
| Brief Normalizer | Capture purpose, audience, duration, mood, style, usage and constraints | Invent user intent |
| Rights Preflight | Check source/reference authority and intended use | Provide a legal guarantee |
| Prompt Composer | Convert direction into prompt or section plan | Hide important constraints |
| Provider Adapter | Map neutral requests to provider-specific fields | Store long-lived secrets in prompts or Git |
| Job Controller | Track request, retries, provider IDs and failures | Retry paid generation without policy approval |
| Artifact Intake | Preserve returned bytes, metadata and hash | Overwrite an earlier master |
| Review Pipeline | Score creative and technical requirements | Convert subjective scores into objective truth |
| Release Gate | Require approvals, rights and delivery checks | Publish without explicit authorization |
| Asset Catalogue | Index versions, tags, relationships and provenance | Treat a prompt as the audio artifact |

## 4. Provider capability profile — ElevenLabs Music

Based on the official documentation reviewed on 2026-12-11:

- Text prompts and structured composition plans are supported.
- Instrumental and vocal outputs are supported; the API exposes `force_instrumental` for prompt-based requests.
- Music v2.5 is documented as the most advanced model in the current family.
- The API reference documents prompt-based durations from 3 seconds to 10 minutes.
- Audio Reference can guide sound, production style, instrumentation, tempo and mood using a short reference track (approximately 30 seconds maximum).
- UI editing supports section-level refinement/inpainting.
- MP3 and WAV are documented output formats.
- The `music_v1` model is scheduled for deprecation on 2027-01-31; integrations should explicitly select `music_v2_5` rather than rely on an implicit default.

Provider capabilities and limits can change. Re-check the official documentation before implementing or promising a feature.

## 5. Neutral request contract

A future provider-neutral request should contain:

| Field | Type | Requirement |
|---|---|---|
| `request_id` | string | Stable unique ID |
| `brief_id` | string | Link to approved creative brief |
| `provider` | string | Provider adapter identifier |
| `model_id` | string | Explicit model version |
| `prompt` | string | Required unless a composition plan is supplied |
| `composition_plan` | object | Optional; mutually exclusive with prompt where provider requires |
| `duration_ms` | integer | Requested duration within provider limits |
| `instrumental` | boolean | Explicit vocal policy |
| `reference_asset_ids` | array | Only authorized reference assets |
| `intended_use` | string | Internal, social, advertising, game, client delivery, etc. |
| `approval_token` | string | Required for paid generation in an automated runtime |

The contract is illustrative and is not yet a registered EKTA schema.

## 6. Asset record fields

Minimum metadata:

- Asset ID, title, asset class and language.
- Brief ID, project, intended audience and intended use.
- Provider, model ID, generation timestamp and provider job/song ID if available.
- Exact prompt and composition plan, including revision.
- Reference asset IDs and rights/consent evidence.
- Original output filename, media type, duration, sample rate, channel count and file hash.
- Review results, reviewer, approval state and known limitations.
- Parent/derivative IDs for edits, stems, mixes and delivery encodings.
- License/terms snapshot or source URL and review date.

## 7. Trust boundaries and security

- API keys belong in a secret manager or local credential store, never in Git.
- Provider calls are external, potentially billable operations and require explicit cost/approval policy.
- Reference uploads require authority and privacy review.
- Provider responses and generated metadata are untrusted input.
- Local asset storage should use path allowlists, size limits and checksum verification.
- Publication and client delivery are separate, explicitly authorized actions.

## 8. Failure states

Use EKTA status vocabulary: `PROPOSED`, `IMPLEMENTED`, `VALIDATED`, `NOT_RUN`, `BLOCKED`, `DEPRECATED`.

Provider failure, insufficient credits, unsupported model, invalid prompt, timeout, policy rejection and rights uncertainty must remain distinct failure reasons. A failed generation must not be reported as a successful asset.
