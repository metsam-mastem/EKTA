# Engine Selection and Integration Decision

## Functional decomposition

| Need | First candidate | Alternative | Why |
|---|---|---|---|
| Still image generation | ComfyUI or Diffusers | InvokeAI | ComfyUI offers graph-based workflow/API; Diffusers offers code-level pipelines |
| Portrait motion transfer | LivePortrait | AniPortrait | Motion retargeting from driving video versus audio-driven animation |
| Single-image talking head | SadTalker | EchoMimic | Audio-driven head animation |
| Lip synchronization / dubbing | MuseTalk | VideoReTalking | Modify mouth region of an existing video |
| Real-time conversational digital human | OpenAvatarChat | LiveTalking | Modular multimodal conversation and streaming |
| Speech recognition | whisper.cpp (already in SOURCE catalog) | faster-whisper | Local transcription |
| Text-to-speech | Piper (already in SOURCE catalog) | provider adapter | Local speech synthesis |
| Media composition | FFmpeg / Media Foundry | OpenTimelineIO | Encode and interchange timeline |

## Selection constraints

1. The source catalog is the canonical external repository inventory. Do not create duplicate catalog entries.
2. Select by capability fit, not star count.
3. Pin immutable commit/tag before acquisition.
4. Review repository code, model weights, training datasets, bundled models, fonts, voices and sample media independently.
5. Reject research-only or non-commercial terms for commercial workloads unless a separate written license covers the intended use.
6. Benchmark actual resolution, frame rate, latency, memory, disk, quality and failure rate on target hardware.
7. Do not install ComfyUI custom nodes or model checkpoints automatically.
8. Keep mobile devices as control/review clients until a specific on-device model passes resource and thermal tests.

## Important license distinctions

- SadTalker repository states Apache-2.0; inspect the exact repository revision and downloaded model files.
- MuseTalk code has an MIT license, but its own notices identify third-party models and datasets that need separate review.
- LivePortrait code is MIT, but its upstream license notes that bundled InsightFace detection models are non-commercial research-only; commercial deployment requires replacing those models or separately clearing them.
- Wav2Lip must be treated as non-commercial/research-only unless written rights state otherwise.
- OpenAvatarChat and LiveTalking repository declarations do not automatically clear every selected avatar backend, model or voice.

## Initial decision

Use the CPU-only prompt compiler and generic canvas profile resolver first. For the first GPU experiment, compare LivePortrait and SadTalker on the same consenting/fictional test subject and the same short audio/video inputs. Evaluate MuseTalk only as a distinct lip-sync stage, not as a substitute for portrait animation.
