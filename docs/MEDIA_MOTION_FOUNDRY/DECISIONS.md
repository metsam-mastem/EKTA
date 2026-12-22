# Media Foundry — Initial Decisions
1. Extend EKTA Studio/UWIA and CAEA; no parallel workbench, taxonomy, agent runtime or plugin registry.
2. Project files, metadata, scripts and evidence are local-first. Private media and large model weights do not enter public Git by default.
3. Integrate mature engines through explicit adapters; EKTA owns provenance, orchestration, contracts and policy.
4. v0.1 uses optional FFmpeg; core intake/validation use Python standard library only.
5. Imported originals are immutable content-addressed copies.
6. Models, custom nodes and voice assets require independent version, license, provenance, privacy and hardware review.
7. PR #259 ImageForge is the upstream image-effects implementation; Media Foundry links to it and must not duplicate it.

## Open decisions
- OpenTimelineIO as canonical interchange vs. EKTA-native timeline with OTIO bridges.
- First audio workflow: WAV stems/captions vs. DAW session adapters.
- Desktop shell/preview architecture; local model manager/offline bundle.
- Rights/consent schema and public/private artifact-store policy.
- Cross-platform execution isolation and GPU worker broker.
