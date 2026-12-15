# Media Foundry — Roadmap
| Milestone | Deliverable | Acceptance evidence | State |
|---|---|---|---|
| M0 | Manifest, secure intake, SHA-256, path safety, validation, tool detection | Unit tests, traversal/tamper tests | IMPLEMENTED IN PR |
| M1 | FFmpeg still/video renderer | Fixture render, ffprobe verification, render report | IMPLEMENTED IN PR; real media run NOT RUN |
| M2 | ffprobe metadata, thumbnails, waveforms, proxies, image sequences | Fixture corpus and metadata tests | PROPOSED |
| M3 | Audio tracks, subtitles, captions, titles, transitions, keyframes | Timeline schema and render tests | PROPOSED |
| M4 | OpenTimelineIO import/export and loss report | Golden round-trip fixtures | PROPOSED |
| M5 | Blender, Kdenlive, Krita, Inkscape, OpenToonz, Audacity/Ardour | Adapter tests and license review | PROPOSED |
| M6 | ComfyUI local workflows and model registry | Pinned workflows, hashes/licenses, offline inference | PROPOSED |
| M7 | ASR/TTS, voice, sound and music models | Language/audio evaluation and consent gates | PROPOSED |
| M8 | Video generation, temporal consistency, tracking, interpolation | Quality benchmarks and VRAM profiles | PROPOSED |
| M9 | Timeline UI, node graph, preview, job queue, agent pipeline | UI/API, recovery and security tests | PROPOSED |
| M10 | Offline installer and hardware-aware workers | Clean-machine offline install and resource benchmarks | PROPOSED |

Profiles: portable-cpu, desktop-cpu, desktop-gpu, hybrid-local. No generic VRAM estimate: each pinned model release needs tested CPU/RAM/VRAM, storage, platform, precision and throughput evidence.
