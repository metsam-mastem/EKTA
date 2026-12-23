# AI Avatar Capability Matrix for EKTA

**Target integration:** JARYAN Creative Studio  
**Execution policy:** Local-first; cloud optional; explicit capability grants required

| Capability | Input | Output | Preferred adapter family | EKTA owner | Initial state |
|---|---|---|---|---|---|
| Prompt composition | Structured brief | Main/negative prompts + variants | Native prompt compiler | JARYAN Creative Studio | SPECIFIED |
| Style and composition presets | Style/use/mood/colors | Typed visual profile | CAEA taxonomy + prompt compiler | CAEA / JARYAN | PARTIAL |
| Profile crop planning | Master image + platform | Platform derivatives + safe zones | ImageForge | ImageForge | PARTIAL |
| Text-to-image | Prompt + model profile | Raster image | Diffusers / ComfyUI | JARYAN adapter | CANDIDATE |
| Image-to-image | Source image + prompt | Variant image | Diffusers / ComfyUI | JARYAN adapter | CANDIDATE |
| Background removal | Image | Alpha image/mask | Segmentation adapter | ImageForge / Vision | CANDIDATE |
| Face/portrait quality inspection | Image | Quality observations | Vision Intelligence Agent | Vision Intelligence | CANDIDATE |
| Portrait motion transfer | Portrait + driving video | Animated portrait | LivePortrait | JARYAN adapter | CANDIDATE |
| Audio-driven talking head | Portrait + audio | Talking-head video | SadTalker | JARYAN adapter | CANDIDATE |
| Lip synchronization | Video/portrait + audio | Synchronized video | MuseTalk | JARYAN adapter | CANDIDATE |
| TTS | Script + voice profile | Audio | Piper / approved provider | Media & Motion Foundry | CANDIDATE |
| ASR/transcription | Audio | Transcript + timestamps | whisper.cpp | Media & Motion Foundry | CANDIDATE |
| Subtitle generation | Transcript + timing | SRT/VTT | Native subtitle planner | Media & Motion Foundry | SPECIFIED |
| Video composition | Clips + audio + captions | MP4/WebM | FFmpeg | Media & Motion Foundry | PARTIAL |
| Interactive avatar | User input + speech + avatar | Real-time audio/video response | LiveTalking / OpenAvatarChat | JARYAN adapter | CANDIDATE |
| Asset provenance | Inputs + execution metadata | Hashes + lineage record | Existing asset schemas | EKTA | PARTIAL |
| Rights and consent checks | Subject/voice/source declarations | Gate decision | Policy engine | Plugin Orchestration | SPECIFIED |

## Capability maturity

- SPECIFIED: contract or design documented.
- PARTIAL: existing component can perform a bounded subset.
- CANDIDATE: external engine discovered; not integrated or validated.
- IMPLEMENTED: code exists and tests demonstrate behavior.
- PASS: acceptance test executed with evidence.

No candidate in this matrix is marked IMPLEMENTED or PASS solely because its upstream repository exists.

## Resource routing

1. Prompt planning and profile calculations: CPU-only, local.
2. Image generation: GPU preferred; cloud only with explicit provider and cost approval.
3. Portrait animation and lip-sync: accelerator-dependent; benchmark per model and resolution.
4. Speech and subtitle processing: CPU-capable paths should be preferred for low-cost operation; GPU optional.
5. Mobile Android: treat as controller and review client initially; do not assume full diffusion or talking-head inference can run on a mid-range phone.
6. Every route must check VRAM/RAM, disk, model availability, latency, license, data classification and cost ceiling before execution.
