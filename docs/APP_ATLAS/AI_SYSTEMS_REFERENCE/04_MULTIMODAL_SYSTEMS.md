# 04 — Multimodal AI Systems

## Modality pipeline
| Modality | Preprocessing | Model tasks | Validation |
|---|---|---|---|
| Text | Encoding, language detect, normalization | LLM, classification, embedding | Schema, citations, language |
| Image | Decode, orientation, resize, crop, OCR | VLM, detection, image generation | Dimensions, artifacts, provenance |
| Audio | Decode, resample, VAD, segmentation | ASR, TTS, audio understanding | Alignment, clipping, intelligibility |
| Video | Demux, timestamps, frame sampling | Video understanding/generation | Timeline, sync, codec |
| Documents | Layout, OCR, table extraction | VLM + parser + LLM | Page anchors, reading order |
| 3D/spatial | Units, coordinate frames, mesh/point-cloud normalization | Spatial models/tools | Units, collision and geometry checks |
| Sensor streams | Calibration, timestamps, filtering | Forecasting/anomaly detection | Drift, missingness, calibration |

## Video processing
```mermaid
flowchart LR
 V[Video source] --> D[Demux]
 D --> F[Frame sampling]
 D --> A[Audio segmentation]
 F --> VP[Visual perception]
 A --> ASR[Speech recognition]
 VP --> SY[Temporal synchronization]
 ASR --> SY
 SY --> EV[Event timeline]
 EV --> R[Reasoning / retrieval]
 R --> OUT[Captions / report / clips]
```
Preserve original timestamps, hashes and source locators. A summary without temporal anchors is not frame-accurate evidence.

## Asset record
Record asset ID, source URI, MIME/codec, dimensions, duration/frame rate/sample rate, content hash, derivative parent, acquisition date, transformations, creator/license, permitted use, privacy class, retention, transcript/OCR, tool/model versions and validation status.

## Generation workflow
Brief → rights check → storyboard → shot list → model/prompt manifest → generation → technical QA → content/accessibility review → export profile → publication approval. Synthetic output must not be presented as documentary evidence.

## Quality gates
Image dimensions/color/alpha/OCR; audio sample rate/clipping/loudness; video codec/frame rate/duration/sync/captions; motion contrast/timing/reduced-motion fallback; documents OCR confidence/table integrity/page anchors.

## Tool candidates
[FFmpeg](https://github.com/FFmpeg/FFmpeg), [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO), [OpenCV](https://github.com/opencv/opencv), [Pillow](https://github.com/python-pillow/Pillow), [Whisper](https://github.com/openai/whisper), [Blender](https://www.blender.org/), [Manim](https://github.com/ManimCommunity/manim). Verify platform, license and language suitability.
