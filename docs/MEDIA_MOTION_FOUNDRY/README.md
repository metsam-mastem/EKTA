# EKTA Media & Motion Foundry
**ID:** EKTA-MEDIA-FOUNDRY-0001 · **Version:** 0.1.0  
**Status:** IMPLEMENTED — bounded local project/intake/validation/render MVP; wider engines staged  
**Owners:** EKTA Studio + UWIA (workspace/adapters), CAEA (creative knowledge), Plugin Orchestration (governance)  
**Related:** StickerForge, ImageForge (PR #259), Vision Intelligence Agent, Agent Ecosystem

## Mission
One local-first production environment for still images, graphic design, motion graphics, 2D/3D animation, video/film, sound/music/voice, subtitles, VFX, interactive media and AI-assisted generation. EKTA owns project identity, provenance, orchestration, policies, adapters, workflows and evidence; mature specialist engines own craft-specific editing/rendering.

Do not create a parallel workbench, taxonomy, agent runtime or plugin registry. CAEA owns artistic knowledge; UWIA/EKTA Studio owns workspace composition; StickerForge owns sticker packs; ImageForge owns deterministic raster effects (reuse PR #259, do not duplicate); Vision Intelligence Agent owns visual understanding/retrieval.

## Capability and input map
| Family | Scope |
|---|---|
| Image/graphic | raster/vector, illustration, typography, photography, retouch, color, pixel art, compositing |
| Motion | kinetic type, logo animation, charts, diagrams, transitions, lower thirds |
| 2D animation | storyboard, animatic, frame-by-frame, cut-out, rigging, lip-sync, sprites |
| 3D/VFX | modeling, sculpting, UV, materials, rigging, keyframes, particles, simulation, tracking, compositing |
| Film/video | script, shot list, ingest, proxy, edit, multicam, color, captions, mastering, delivery |
| Audio/speech | recording, synthesis, MIDI, sound design, Foley, cleanup, mixing, ASR, TTS, dubbing, alignment |
| Generative AI | text/image/audio/video generation, in/outpainting, segmentation, depth/pose control, upscaling, interpolation |
| Interactive/publishing | games, real-time graphics, XR, projection mapping, cinema, broadcast, web, mobile, social, print, archive |

Input types: text/documents, raster/vector images, video, audio, 3D/scene/CAD, structured data, source code, model checkpoints and external project files. Each asset retains origin, original filename, byte size, SHA-256, media type, ingest time, rights/consent state and lineage. Private media, voice samples, model weights and datasets stay out of public Git by default.

## Executable MVP
`tools/media_foundry.py` uses Python standard library only. FFmpeg is an optional local renderer.
```bash
python tools/media_foundry.py init --project work/media/demo --name "Demo Film"
python tools/media_foundry.py doctor
python tools/media_foundry.py ingest --project work/media/demo --source /path/to/shot.png --kind image
python tools/media_foundry.py ingest --project work/media/demo --source /path/to/clip.mp4 --kind video
# Add asset IDs and durations to project.json -> timeline.video_clips
python tools/media_foundry.py validate --project work/media/demo
python tools/media_foundry.py render --project work/media/demo --output renders/rough-cut.mp4
python -m unittest tests.test_media_foundry -v
```
Project layout: project.json, assets/incoming (content-addressed immutable imports), assets/derived, proxies, cache, renders, evidence. Schema: `schemas/media-foundry-project.schema.json`.

Renderer v0.1 normalizes sequential still/video clips to a shared canvas and frame rate, then joins silent H.264 MP4 segments. Audio tracks, transitions, keyframes, titles, effects, color management, proxies, multitrack editing and AI inference are NOT IMPLEMENTED. FFmpeg is never downloaded automatically.

## Candidate engine ecosystem (not installed integrations)
| Family | Candidate | Connection |
|---|---|---|
| 3D/animation/VFX | Blender | headless render, Python automation, .blend |
| NLE | Kdenlive, Shotcut, OpenShot | project handoff, render profiles, interchange |
| Codec/render | FFmpeg, GStreamer | probe, transcode, filter, render |
| 2D animation | OpenToonz, Krita, Pencil2D, Synfig | native projects and image sequences |
| Vector/raster | Inkscape, GIMP, Krita | SVG/layered file handoff |
| Compositing | Natron, Blender | node graphs and image sequences |
| Audio | Ardour, Audacity, LMMS | session handoff and stems |
| Sound synthesis | Pure Data, SuperCollider | patch and offline render |
| AI workflows | ComfyUI | local workflow API, pinned nodes and model allowlists |
| Local models | Ollama, llama.cpp | local model service; hosted providers optional |
| Speech | whisper.cpp, faster-whisper, Piper | local ASR/TTS; consent gate |
| Timeline | OpenTimelineIO | editorial interchange and loss report |
| Interactive | Godot | real-time scenes and interactive media |

Candidate does not mean installed, tested, licensed for redistribution or approved. Every adapter needs pinned version, license review, platform/format matrix, offline behavior, model/data terms, permission manifest, health check, cancellation/timeout, resource ceiling and integration tests.

## AI capability map
Image: diffusion/autoregressive/transformer/GAN; text/image generation, in/outpainting, segmentation, depth, pose, guided generation, upscaling/restoration.  
Video: temporal generation, optical flow, interpolation, tracking, masks, stabilization and scene detection.  
Audio: music/sound generation, source separation, denoising, enhancement, ASR, TTS, diarization and alignment.  
3D: text/image-to-3D, reconstruction, NeRF/3D Gaussian Splatting, mesh and motion synthesis.  
Agents: brief decomposition, script/storyboard, shot planning, prompt/seed tracking, asset tagging, batch processing, QC and delivery.

Record model revision/hash, license, local path, hardware, precision, seed, prompt, parameters, dimensions, frame count and lineage. Model weights and custom nodes need independent license/security review.

## Timeline and science atlas
Target tracks/layers, sequences, scenes, clips, source ranges, transforms, keyframes, effects, transitions, audio automation, captions, markers, color metadata and nested compositions. Use OpenTimelineIO when suitable; retain native project files and report lossy conversion.

Link to CAEA for optics/image formation, color science/perception, composition/typography/semiotics, motion perception/biomechanics, cinematography/camera geometry/lighting, acoustics/psychoacoustics, sampling/quantization/codecs, linear algebra/geometry/splines, computer graphics/ray tracing/compositing, computer vision/tracking/segmentation/3D reconstruction, ML/diffusion/transformers/evaluation, narrative/dramaturgy/editing ethics, accessibility, copyright/consent/privacy/dataset governance. Knowledge records should contain sourced definitions, equations/units, assumptions, diagrams, worked examples, algorithms, failure modes, exercises and verification methods.

## Offline, hardware and safety
Core project creation, metadata, hashing, validation, manifests, deterministic transforms and local rendering must not need a network. AI inference requires locally acquired weights and compatible hardware. Profiles: portable-cpu, desktop-cpu, desktop-gpu, hybrid-local. Inspect RAM/VRAM, disk, CPU/GPU, codec support and estimated cost before scheduling; use proxies, tiled processing, batching and resumable chunks where supported. Source checkout is not an offline model library.

Preserve originals; derivatives receive new IDs. Record license, consent, attribution, source and transformation lineage. Do not synthesize an identifiable person's voice/likeness without authorization. Treat media, subtitles, project files and plugins as untrusted. Disable network by default; enforce path, file-size, duration, resolution, frame and resource limits. Keep secrets/private media out of Git; require human review before publication.

## Evidence and roadmap
Tests: `python -m unittest tests.test_media_foundry -v`. Real media render in CI: NOT RUN unless FFmpeg and fixtures exist. AI inference, advanced editor/timeline and desktop UI: NOT IMPLEMENTED. See [sources](SOURCE_REGISTER.md), [adapter matrix](ADAPTER_MATRIX.yml), [workflows](WORKFLOW_CATALOG.yml), [roadmap](ROADMAP.md), [decisions](DECISIONS.md).


## Local model acquisition

The governed model catalog, hardware profiler, model checksum tooling and offline acquisition procedure are maintained by [EKTA AI Foundry](../AI_FOUNDRY/README.md). Media model weights remain separate from this source repository and must pass the Foundry's license, revision, hardware and checksum gates.


## Game production workbench

Game-specific engine discovery, project contracts, offline launcher, toolchain doctor, runtime boundaries, production workflow and delivery gates are maintained by [EKTA GameFoundry](../GAMEFOUNDRY/README.md). GameFoundry is a domain module of this Foundry and reuses its project identity, asset provenance, orchestration, policies and evidence systems; it does not create parallel registries or a second workbench. Its catalog is not an installation record, and engine adapters remain disabled until individually verified.
