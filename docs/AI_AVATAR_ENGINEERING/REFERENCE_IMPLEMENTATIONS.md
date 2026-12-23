# Open-Source AI Avatar and Digital Human Reference Register

**Register status:** Initial discovery; candidates require current revision, license and model-weight verification before adoption.  
**Policy:** Register references; do not vendor or mirror external code automatically.

## 1. Portrait animation and talking-head generation

| Project | Repository | Functional role | Initial license note |
|---|---|---|---|
| LivePortrait | https://github.com/KwaiVGI/LivePortrait | Animate a portrait using driving motion; expression and head-pose transfer | Repository states MIT; verify model assets separately |
| SadTalker | https://github.com/OpenTalker/SadTalker | Generate talking-head video from portrait + audio | Apache-2.0 reported; verify bundled third-party components |
| MuseTalk | https://github.com/TMElyralab/MuseTalk | Audio-conditioned lip-sync / video dubbing | MIT repository; verify weights and dependencies |
| Wav2Lip | https://github.com/Rudrabha/Wav2Lip | Audio/video lip synchronization baseline | Research/personal-use restrictions; do not assume commercial rights |
| AniPortrait | https://github.com/Zejun-Yang/AniPortrait | Audio- or video-driven portrait animation | Apache-2.0 reported; verify checkpoints |
| LiveTalking | https://github.com/lipku/LiveTalking | Real-time interactive digital-human serving system | Apache-2.0 reported; verify runtime dependencies |
| OpenAvatarChat | https://github.com/HumanAIGC-Engineering/OpenAvatarChat | Interactive avatar conversation system | Verify repository and model licenses before use |
| Avatar Renderer MCP | https://github.com/ruslanmv/avatar-renderer-mcp | Talking-head generation exposed through API/MCP integration | Inspect exact revision and component licenses |

## 2. Image generation and workflow orchestration

| Project | Repository | Functional role | Initial license note |
|---|---|---|---|
| Hugging Face Diffusers | https://github.com/huggingface/diffusers | Python diffusion pipeline library for image/video/audio model integration | Apache-2.0 |
| ComfyUI | https://github.com/comfyanonymous/ComfyUI | Node-graph workflow runtime for reproducible generation | GPL-3.0; integration should use API boundary |
| InvokeAI | https://github.com/invoke-ai/InvokeAI | Image generation and canvas-oriented workflow environment | Verify current license and model terms |
| Fooocus | https://github.com/lllyasviel/Fooocus | Simplified Stable Diffusion image-generation interface | GPL-3.0 repository; project maintenance status requires review |
| AUTOMATIC1111 Stable Diffusion WebUI | https://github.com/AUTOMATIC1111/stable-diffusion-webui | Extensible image generation interface | AGPL-3.0; review extension and model licenses |

## 3. Speech and timing components

| Project | Repository | Functional role | License / adoption note |
|---|---|---|---|
| Piper | https://github.com/rhasspy/piper | Local text-to-speech | Check current maintained fork and voice model licenses |
| whisper.cpp | https://github.com/ggml-org/whisper.cpp | Local speech recognition and transcription | MIT code; model terms and source audio rights remain separate |
| FFmpeg | https://github.com/FFmpeg/FFmpeg | Audio/video probing, filtering, muxing and encoding | LGPL/GPL build configuration varies |
| OpenTimelineIO | https://github.com/AcademySoftwareFoundation/OpenTimelineIO | Editorial timeline interchange | Apache-2.0 |

## 4. Recommended technical grouping

- Still image generation: Diffusers or ComfyUI.
- Portrait motion transfer: LivePortrait.
- Audio-driven talking head: SadTalker.
- Lip synchronization and dubbing: MuseTalk; Wav2Lip only where license permits.
- Real-time conversational avatar: LiveTalking or OpenAvatarChat after code and dependency audit.
- Speech: Piper or another explicitly approved TTS adapter.
- Audio transcription and alignment: whisper.cpp plus forced-alignment tooling where needed.
- Timeline and final media: OpenTimelineIO + FFmpeg + Media & Motion Foundry.

## 5. Research sources

- Open-source digital-human stack overview: https://sadtalker.ai/open-source-digital-human
- Model comparison and licensing cautions: https://sadtalker.ai/open-source-lip-sync-models
- LivePortrait research overview: https://openalex.org/works/W4400376721
- LiveTalk Unity on-device integration example: https://github.com/genesisinteractive/LiveTalk-Unity
- Digital Human Studio example: https://github.com/alfredang/lipsyncdemo

## 6. Intake requirements for each candidate

Before any dependency is added, record:
- canonical repository URL and immutable commit/tag
- source license and copyright notices
- model checkpoint license and acceptable-use policy
- dataset and training-data terms where published
- dependency license inventory and vulnerability scan
- supported OS, architecture, accelerator and minimum memory
- install footprint and model download size
- offline behavior and network calls
- API/CLI contract, health check, cancellation and timeout
- reproducibility, seed support and output metadata
- commercial-use status and attribution requirements

A repository license does not automatically license model weights, training datasets, sample media, fonts, voices or third-party components.
