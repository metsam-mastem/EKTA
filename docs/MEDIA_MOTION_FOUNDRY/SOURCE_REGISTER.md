# Media & Motion Foundry — Source Register
**Status:** RESEARCHED — candidate sources, access checked 2026-12-16. Official docs take precedence. Candidate listing is not proof of integration, endorsement, redistribution rights or tested compatibility.

| ID | Project | Official source | Use / review |
|---|---|---|---|
| MMF-001 | Blender | https://www.blender.org/ | 3D, animation, VFX, compositing, tracking; review GPL distribution |
| MMF-002 | Blender Video Editing Manual | https://docs.blender.org/manual/en/latest/video_editing/ | Sequencer, compositing, audio sync, OTIO |
| MMF-003 | Kdenlive | https://kdenlive.org/ | Multitrack NLE; GPL |
| MMF-004 | Kdenlive Manual | https://docs.kdenlive.org/ | Effects, transitions, proxies, subtitles, animation |
| MMF-005 | FFmpeg | https://ffmpeg.org/documentation.html | Codec, probe, filter, render; build/codec legal review |
| MMF-006 | OpenTimelineIO | https://opentimeline.io/ | Editorial interchange; test mapping loss |
| MMF-007 | Krita | https://krita.org/ | Painting and frame animation |
| MMF-008 | Inkscape | https://inkscape.org/ | SVG/vector authoring and export |
| MMF-009 | GIMP | https://www.gimp.org/ | Raster image editing |
| MMF-010 | OpenToonz | https://opentoonz.github.io/ | 2D animation |
| MMF-011 | Natron | https://natrongithub.github.io/ | Node compositing; assess maintenance |
| MMF-012 | Audacity | https://www.audacityteam.org/ | Audio editing/restoration |
| MMF-013 | Ardour | https://ardour.org/ | DAW, recording, mixing |
| MMF-014 | Pure Data | https://puredata.info/ | Visual audio programming |
| MMF-015 | SuperCollider | https://supercollider.github.io/ | Algorithmic synthesis |
| MMF-016 | ComfyUI | https://github.com/comfyanonymous/ComfyUI | Local node AI; review custom nodes and weights |
| MMF-017 | Ollama | https://ollama.com/ | Local model serving; model licenses differ |
| MMF-018 | llama.cpp | https://github.com/ggml-org/llama.cpp | Quantized local inference |
| MMF-019 | whisper.cpp | https://github.com/ggml-org/whisper.cpp | Offline ASR; assess language/model coverage |
| MMF-020 | OpenShot | https://www.openshot.org/ | Video editing, animation, FFmpeg media |
| MMF-021 | Godot | https://godotengine.org/ | Real-time 2D/3D interactive media |
| MMF-022 | OpenColorIO | https://opencolorio.org/ | Color management |
| MMF-023 | OpenEXR | https://openexr.com/ | HDR image interchange |
| MMF-024 | SMPTE | https://www.smpte.org/ | Media standards; may require purchase |
| MMF-025 | W3C WebVTT | https://www.w3.org/TR/webvtt1/ | Subtitle/caption format |

## Evidence notes
Blender's manual describes a Video Sequencer with multiple video channels, effects, transitions and audio sync, and documents OpenTimelineIO interchange. Kdenlive documents multitrack editing, effects, transitions, proxy editing, title/subtitle workflows and animation integration. OpenShot documents keyframes, compositing, overlays, audio mixing and image sequences. Krita's animation export uses image sequences before encoding. FFmpeg codec/filter support depends on the local build.

Access date 2026-12-16. Recheck versions, advisories, licenses and model terms before adapter activation.
