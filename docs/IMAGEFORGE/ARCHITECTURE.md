# ImageForge Architecture

## Layered design

    Creative Studio UI / CLI / Agent brief
                     |
             Job + source record
                     |
             ImageForge orchestration
                     |
        +------------+------------------+
        |            |                  |
    Raster effects  Vector tools    Local model adapters
    Pillow          Inkscape etc.   Diffusers / ComfyUI
        |            |                  |
        +------------+------------------+
                     |
             Normalized asset + variants
                     |
             StickerForge / exports

Only Pillow-based raster effects and CLI are implemented in v0.1. Other branches are target architecture.

## Core boundaries

- Source assets are immutable inputs; output paths must differ from source paths.
- Every output report records source hash, operation, parameters and timestamp.
- The current worker is synchronous and local. No queue, daemon or agent execution is claimed.
- AI models are optional, replaceable adapters. Model weights, code and datasets have independent licenses and hardware requirements.
- No remote provider is called by the current engine.

## Pipeline

1. Intake: validate regular file, decoder and pixel-count limit.
2. Normalize: apply EXIF orientation and convert to RGBA.
3. Plan: select preset and bounded parameters.
4. Execute: apply raster transformation.
5. Export: write PNG/WebP/JPEG to a new path.
6. Evidence: record SHA-256, dimensions, engine and parameters.
7. Review: inspect fidelity, alpha edges, palette and output size.
8. Handoff: pass reviewed asset to StickerForge or Creative Studio.

## Future adapter families

| Family | Candidate | Intended role | State |
|---|---|---|---|
| Local diffusion | Hugging Face Diffusers + local weights | Text/image-to-image generation | RESEARCH / NOT IMPLEMENTED |
| Node workflow | ComfyUI local server/workflow runner | Reproducible graph generation | RESEARCH / NOT IMPLEMENTED |
| Computer vision | OpenCV | Filtering, geometry, segmentation primitives | CANDIDATE |
| Raster editing | GIMP / Krita | Layered manual authoring | EXTERNAL TOOL |
| Vector | Inkscape / CairoSVG / potrace | SVG authoring, rendering and tracing | CANDIDATE |
| 3D and render | Blender | Procedural scenes and rendered assets | EXTERNAL TOOL |
| Animation | Pillow / ImageMagick / Blender | GIF, sprite sheets and frame sequences | CANDIDATE |

Do not auto-download model weights. Each adapter needs pinned versions, offline bundle, model/license manifest, resource limits, safety review and repeatable tests.
