# Research Sources and Evidence Register

Access date: 2026-12-23. Repository claims must be rechecked against pinned revisions before dependency acquisition.

| Source | Supported claim | Evidence class |
|---|---|---|
| https://github.com/OpenTalker/SadTalker | Single portrait + audio talking-head generation; repository README announces Apache-2.0 update | Upstream repository statement |
| https://github.com/KlingAIResearch/LivePortrait | Official LivePortrait implementation and install requirements | Upstream repository statement |
| https://github.com/TMElyralab/MuseTalk | Real-time audio-driven lip-sync; code and model components require separate review | Upstream repository statement |
| https://github.com/Rudrabha/Wav2Lip | Lip-sync research implementation; commercial restrictions require review | Upstream repository statement |
| https://github.com/Zejun-Yang/AniPortrait | Audio-driven photorealistic portrait animation and video reenactment | Upstream repository statement |
| https://github.com/lipku/LiveTalking | Real-time digital-human streaming implementation; Apache-2.0 LICENSE | Upstream repository statement |
| https://github.com/HumanAIGC-Engineering/OpenAvatarChat | Modular multimodal digital-human conversation system; Apache-2.0 | Upstream repository statement |
| https://github.com/antgroup/echomimic | Audio-driven portrait animation with editable landmark conditioning | Upstream repository statement |
| https://github.com/antgroup/echomimic_v2 | Semi-body audio-driven human animation; Apache-2.0 declaration | Upstream repository statement |
| https://github.com/OpenTalker/video-retalking | Audio-based lip synchronization for talking-head video editing | Upstream repository statement |
| https://github.com/huggingface/diffusers | Diffusion pipelines; already registered in SOURCE catalog | Existing SOURCE record |
| https://github.com/Comfy-Org/ComfyUI | Node-based generation workflow; already registered in SOURCE catalog | Existing SOURCE record |
| https://github.com/ggml-org/whisper.cpp | Local speech recognition; already registered in SOURCE catalog | Existing SOURCE record |
| https://github.com/OHF-Voice/piper1-gpl | Piper TTS maintained source; already registered in SOURCE catalog | Existing SOURCE record |
| https://github.com/FFmpeg/FFmpeg | Media processing; already registered in SOURCE catalog | Existing SOURCE record |

## High-value license findings

- SadTalker README reports its code license updated to Apache 2.0; verify the exact LICENSE file and all weights/dependencies before commercial deployment.
- LivePortrait's upstream LICENSE is MIT but explicitly warns that InsightFace detection models are non-commercial research-only; replace those models or clear their rights before commercial use.
- MuseTalk's LICENSE is MIT. Its repository NOTICE and third-party components remain separate. A 2026 clarification in upstream issue discussion states that bundled third-party checkpoints have their own terms; verify each one.
- Wav2Lip's research implementation must not be assumed commercially usable.
- LiveTalking and OpenAvatarChat declare Apache-2.0 repository licenses; submodules, model weights, voices and third-party services still need review.

## Research pages

- https://sadtalker.ai/open-source-digital-human
- https://sadtalker.ai/open-source-lip-sync-models
- https://github.com/TMElyralab/MuseTalk/issues/428
- https://github.com/TMElyralab/MuseTalk/issues/432
- https://github.com/KlingAIResearch/LivePortrait
- https://github.com/antgroup/echomimic_v2
