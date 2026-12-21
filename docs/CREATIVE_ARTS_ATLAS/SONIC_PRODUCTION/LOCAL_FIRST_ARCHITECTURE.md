# EKTA Music — Local-First System Architecture

**Document ID:** EKTA-MUSIC-ARCH-0001  
**Revision:** 0.1.0  
**Status:** IMPLEMENTATION BASELINE — architecture approved for staged implementation  
**Parent:** Creative Arts & Engineering Atlas / Sonic Production Lab

## 1. Product decision

EKTA Music is a local-first, offline-capable music production environment. Its primary execution path MUST NOT require Suno, ElevenLabs, a hosted database, remote inference, or a third-party account. External providers are not part of the baseline runtime.

The product is not a source-code clone of Suno. It is an independently implemented creative system that composes open, licensed components into a coherent local workflow.

## 2. Capability domains

| Domain | Required capability | First implementation boundary |
|---|---|---|
| Composition | Brief, structure, tempo, key, sections, arrangement plan | Deterministic planner + editable project data |
| Lyrics | Draft, meter, section alignment, revision history | Text tools; no voice imitation |
| Generation | Text/lyrics-conditioned music generation | Model adapter; model availability is hardware-dependent |
| Audio understanding | Duration, loudness, tempo estimate, spectral and format analysis | CPU-capable deterministic analysis |
| Voice and speech | Local TTS, voice recording, vocal workflow | Separate adapter and consent/rights checks |
| Editing | Trim, concatenate, fade, time stretch, resample, format conversion | FFmpeg-based pipeline |
| Source separation | Vocal/instrumental and multi-stem extraction | Optional local model package |
| MIDI | Import, inspect, create, export | MIDI parser/editor baseline |
| Mixing/mastering | Gain, EQ, dynamics, effects, loudness targets | Reproducible DSP graph |
| Visuals | Cover art and music-video workflow | Separate media-foundry integration |
| Project management | Versioning, assets, provenance, approvals | SQLite + content-addressed files |
| Agents | Plan and execute auditable workflows | Bounded local task runner |

A capability is not considered implemented merely because a model repository or a command-line executable is catalogued.

## 3. Logical architecture

```text
UI (desktop / web-local / mobile client)
             |
       Local API boundary
             |
  Project + Workflow Orchestrator
       |        |          |
   Planner   Model Router  Audio Graph
       |        |          |
   Music IR  Model Adapters  DSP Tools
       |        |          |
       +---- Artifact Intake ----+
                    |
       SQLite metadata + file store
                    |
        Provenance / QA / Benchmark
```

### 3.1 Core services

- **Project Service:** project identity, sections, revisions, timelines and state.
- **Composition IR:** provider-neutral representation of tempo, meter, key, sections, bars, lyrics, cues, instruments and arrangement intent.
- **Prompt Compiler:** translates Composition IR to model-specific prompts without making the model contract the canonical project format.
- **Model Registry:** model metadata, license evidence, files, hashes, runtime requirements and validation status.
- **Model Router:** selects only locally installed and validated models; never silently falls back to cloud.
- **Job Runner:** queued, cancellable, resumable tasks with bounded resource use.
- **Audio Graph:** deterministic DSP stages and explicit input/output formats.
- **Artifact Registry:** immutable originals, derivatives, checksums and parent-child lineage.
- **Evaluation Service:** objective measurements and human review kept separate.
- **Local API:** versioned API used by desktop/web/mobile clients.

## 4. Runtime and platform strategy

### PC
Primary authoring and inference target. Heavy model execution, multitrack editing, model management and benchmark execution live here.

### Web
The web interface is a local client served by the local runtime. A browser tab does not imply hosted inference. Offline PWA assets may be cached, but model execution remains in the local service/worker environment supported by the host OS.

### Mobile
Mobile is a companion client first: project review, lyric editing, recording, capture, queue management and lightweight audio tasks. Full music generation on mobile is not promised until measured on representative devices. Android packaging is a separate deliverable.

### Portable
Projects and small models can be moved through a versioned portable package. Large model weights are optional external payloads, not embedded in source-control history.

## 5. Offline contract

- First launch, project creation, metadata operations, import/export and deterministic audio utilities work without network access.
- Model discovery may read a local manifest; network model downloads are an explicit acquisition operation, never an implicit runtime action.
- Missing model weights produce a clear `MODEL_NOT_INSTALLED` state with install instructions.
- No network fallback, telemetry, remote fonts, CDN JavaScript or remote inference is allowed in offline mode.
- A clean offline test must block outbound network and still pass the offline acceptance suite.
- User data, prompts, recordings and artifacts remain local unless the user explicitly exports them.

## 6. Storage contract

- SQLite stores metadata, job state, indexes and relations.
- Filesystem stores audio, MIDI, project bundles, model manifests and derived artifacts.
- SHA-256 is computed from actual bytes on intake.
- Originals are immutable; edits create new artifact IDs and lineage edges.
- Large model weights are stored outside Git history, with checksums and license records.
- Temporary staging has quotas, expiry policy and explicit cleanup.

## 7. Security and rights

- No model weights are admitted without a recorded source, license, version, checksum and intended-use decision.
- Code license and weight license are separate fields.
- Unknown or non-commercial weight terms block commercial packaging.
- User-provided recordings require explicit ownership/permission attestation before model use.
- Voice cloning or speaker identity workflows require documented consent and provenance.
- Archives and model files are treated as untrusted; extraction paths and file sizes are constrained.
- No secrets or personal audio are committed to Git.

## 8. Failure and state vocabulary

Jobs: `QUEUED`, `RUNNING`, `SUCCEEDED`, `FAILED`, `CANCELLED`, `BLOCKED`.

Models: `DISCOVERED`, `LICENSE_REVIEW`, `APPROVED_LOCAL`, `DOWNLOADED`, `VERIFIED`, `READY`, `DEPRECATED`, `REJECTED`.

Features: `PROPOSED`, `IMPLEMENTED`, `VALIDATED`, `NOT_RUN`, `BLOCKED`, `DEPRECATED`.

Never report a feature as validated unless reproducible test evidence exists.

## 9. Architecture decision records

- ADR-MUS-001: Local-only primary inference; no silent cloud fallback.
- ADR-MUS-002: Provider-neutral Composition IR is canonical.
- ADR-MUS-003: SQLite + content-addressed filesystem for initial local persistence.
- ADR-MUS-004: Model weights are acquired separately from source code.
- ADR-MUS-005: Mobile begins as a companion client; full inference is gated by device benchmarks.

## 10. Acceptance

1. App starts and creates a project with network disabled.
2. Model router refuses cloud-only models in local-only mode.
3. Unknown model/license status blocks execution or distribution as applicable.
4. Artifact intake verifies hashes and rejects path traversal.
5. Jobs can be cancelled and failures are persisted.
6. Project export/import preserves metadata and artifact hashes.
7. A missing model never causes an implicit remote call.
8. PC, web-local and mobile clients consume the same versioned project/API contract.
