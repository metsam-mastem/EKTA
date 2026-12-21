# EKTA Music — Staged Implementation and Delivery Roadmap

**Document ID:** EKTA-MUSIC-ROADMAP-0001  
**Revision:** 0.1.0  
**Status:** BASELINE — staged delivery plan

## 1. Delivery principle

Each phase must produce a runnable artifact, tests and evidence. Documentation-only completion does not satisfy a phase exit criterion.

## 2. Phases

| Phase | Scope | Executable delivery | Exit gate |
|---|---|---|---|
| P0 | Repository integration and architecture | contracts, CI, module boundary | existing EKTA CI remains green |
| P1 | Local project and asset foundation | Python package, SQLite registry, CLI, safe intake | CRUD, hash, lineage and offline tests pass |
| P2 | Audio utilities | probe, convert, trim, fade, normalize, export | deterministic DSP and malformed-input tests pass |
| P3 | Composition and MIDI | Composition IR, section planner, MIDI import/export | schema and round-trip tests pass |
| P4 | Local model runtime | model manifest, install verifier, router, resource preflight | offline model load on measured hardware |
| P5 | Music generation | ACE-Step adapter first; additional adapters behind contracts | repeatable benchmark and license gate |
| P6 | Separation, voice and speech | local stem/voice adapters and consent controls | leakage, consent and provenance gates |
| P7 | Studio workspace | multitrack timeline, clip editing, mixer and project save | project recovery and export tests |
| P8 | Agent workflows | composition, revision, QA and delivery agents | bounded execution, audit logs, human approval |
| P9 | Cross-platform packaging | PC bundle, local web UI, Android companion | platform-specific install and offline tests |
| P10 | Advanced model R&D | fine-tuning, dataset tooling and model evaluation | data rights, reproducibility and compute feasibility |

## 3. P1 first vertical slice

The first end-to-end slice is deliberately small:
1. Create a project locally.
2. Import a WAV/MP3 file into a controlled staging area.
3. Inspect media metadata and compute SHA-256.
4. Create an asset record in SQLite.
5. Apply a non-destructive trim/fade operation to a derivative.
6. Link the derivative to the source asset.
7. Export an archive with a manifest and checksums.
8. Run the entire flow with network disabled.

This proves the product foundation without depending on a large generative checkpoint or unknown hardware.

## 4. Proposed repository placement

Existing Sonic Production Lab remains the parent package. New runtime code should follow established EKTA conventions and be introduced only after inspecting the current Python package/test layout.

Proposed logical modules:
- `ekta_music/core`: identifiers, settings, errors, Composition IR.
- `ekta_music/projects`: project service and SQLite repository.
- `ekta_music/assets`: intake, hashing, metadata, lineage and export.
- `ekta_music/audio`: probe and deterministic DSP.
- `ekta_music/models`: manifests, license gate, runtime preflight and router.
- `ekta_music/midi`: MIDI parsing and generation.
- `ekta_music/benchmarks`: test runner and report schema.
- `ekta_music/cli`: doctor, project, asset, export and benchmark commands.

Avoid creating a second competing media-foundry engine. Reuse shared EKTA media services where contracts already exist.

## 5. Definition of done

A deliverable is done only when:
- Its implementation exists in the repository.
- Unit and integration tests pass.
- CLI or UI path is demonstrable.
- Offline behavior is verified for applicable operations.
- Dependency and license records are present.
- Documentation matches actual behavior.
- Known limitations and non-implemented features are explicit.
- A reproducible CI or local evidence report is attached.

## 6. Initial non-goals

- Copying Suno's private source code or proprietary model.
- Claiming feature parity before capability-by-capability tests.
- Shipping unlicensed or non-commercial weights in a commercial product.
- Running large model downloads in routine CI.
- Promising mobile full-song inference before hardware measurements.
- Automatically publishing or distributing generated audio.
