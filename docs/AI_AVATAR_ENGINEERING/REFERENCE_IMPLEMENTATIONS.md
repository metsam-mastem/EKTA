# Open-Source AI Avatar and Digital Human Reference Register

**Discovery date:** 2026-12-23  
**Canonical metadata authority:** `SOURCE/registry/catalog.json`  
**Acquisition policy:** metadata-first; no external source code or model weights copied into EKTA by this change.

## Portrait animation and talking-head systems

| Project | Repository | Role | License / rights note |
|---|---|---|---|
| LivePortrait | https://github.com/KlingAIResearch/LivePortrait | Efficient portrait animation and motion retargeting | Code MIT; upstream license warns bundled InsightFace detection models are non-commercial research-only |
| SadTalker | https://github.com/OpenTalker/SadTalker | Single portrait + audio to talking-head video | README reports Apache-2.0; verify exact model and dependency terms |
| MuseTalk | https://github.com/TMElyralab/MuseTalk | Real-time audio-driven lip-sync / dubbing | Code MIT; weights and third-party components need separate review |
| Wav2Lip | https://github.com/Rudrabha/Wav2Lip | Audio/video lip synchronization baseline | Non-commercial/research-only restriction; not approved for commercial route |
| AniPortrait | https://github.com/Zejun-Yang/AniPortrait | Audio-driven photorealistic portrait animation and video reenactment | License and weights must be inspected at pinned revision |
| EchoMimic | https://github.com/antgroup/echomimic | Audio-driven portrait animation with editable landmark conditioning | Inspect exact code/model/data terms |
| EchoMimicV2 | https://github.com/antgroup/echomimic_v2 | Semi-body audio-driven human animation | Apache-2.0 repository declaration; verify model/data terms |
| VideoReTalking | https://github.com/OpenTalker/video-retalking | Audio-based lip synchronization for editing existing talking-head video | Inspect exact license and checkpoint terms |
| LiveTalking | https://github.com/lipku/LiveTalking | Real-time streaming digital-human server | Apache-2.0 repository; selected backends and weights remain separate |
| OpenAvatarChat | https://github.com/HumanAIGC-Engineering/OpenAvatarChat | Modular multimodal conversational digital human | Apache-2.0 repository; submodules, model weights and voices need separate review |

## Image generation and workflow runtimes

| Project | Repository | Role | License note |
|---|---|---|---|
| ComfyUI | https://github.com/Comfy-Org/ComfyUI | Node-graph workflow runtime | Already in SOURCE catalog; verify extension licenses |
| Diffusers | https://github.com/huggingface/diffusers | Python diffusion pipeline library | Already in SOURCE catalog; model terms are separate |
| InvokeAI | https://github.com/invoke-ai/InvokeAI | Image generation and canvas workflows | Already in SOURCE catalog; review current terms |
| AUTOMATIC1111 | https://github.com/AUTOMATIC1111/stable-diffusion-webui | Extensible image generation interface | Already in SOURCE catalog; extension/model terms separate |

## Speech and media

| Project | Repository | Role | Registry status |
|---|---|---|---|
| Piper | https://github.com/OHF-Voice/piper1-gpl | Local text-to-speech | Existing SOURCE record |
| whisper.cpp | https://github.com/ggml-org/whisper.cpp | Local speech recognition | Existing SOURCE record |
| FFmpeg | https://github.com/FFmpeg/FFmpeg | Audio/video processing and encoding | Existing SOURCE record |
| OpenTimelineIO | https://github.com/AcademySoftwareFoundation/OpenTimelineIO | Editorial timeline interchange | Existing SOURCE record |

## Acquisition gates

For every candidate, record immutable revision, repository license, model/checkpoint license, dataset provenance, third-party notices, dependency SBOM, supported hardware, install footprint, offline behavior, network calls, checksum, health check, cancellation, timeout, benchmark and commercial suitability. A permissive repository license does not imply permissive model or dataset rights.

Large model weights and datasets must not enter ordinary Git history. Use the existing RAKE acquisition and SOURCE resource-registry authorities after explicit acquisition scope and rights review.
