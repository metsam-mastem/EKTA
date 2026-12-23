# VIA Technical Source Register

Sources below are discovery and implementation references, not blanket approval of every feature, license or deployment model. Recheck versions, licenses and security posture before adoption.

| Area | Source | Intended use | Review status |
|---|---|---|---|
| Annotation | [CVAT documentation](https://docs.cvat.ai/) | Image/video annotation, tracks, masks and dataset export | RESEARCHED |
| Dataset inspection | [FiftyOne documentation](https://docs.voxel51.com/) | Dataset visualization, similarity, evaluation and error analysis | RESEARCHED |
| Segmentation | [Meta SAM 2 repository](https://github.com/facebookresearch/sam2) | Promptable image/video segmentation | RESEARCHED |
| Detection | [Ultralytics documentation](https://docs.ultralytics.com/) | Detection/segmentation inference and export; license review required | RESEARCHED |
| Image processing | [OpenCV documentation](https://docs.opencv.org/) | Decode, transforms, geometry and classical vision | RESEARCHED |
| Structure from motion | [COLMAP documentation](https://colmap.github.io/) | Camera estimation and multi-view reconstruction | RESEARCHED |
| 3D processing | [Open3D documentation](https://www.open3d.org/docs/) | Point clouds, registration and geometry | RESEARCHED |
| Retrieval | [FAISS repository](https://github.com/facebookresearch/faiss) | Local vector similarity search | RESEARCHED |
| Retrieval service | [Qdrant documentation](https://qdrant.tech/documentation/) | Optional local/LAN vector service if scale requires it | RESEARCHED |

## Selection constraints

- Prefer permissive, locally executable components when quality is adequate.
- Evaluate model licenses separately from code licenses and dataset rights.
- Avoid introducing a vector database until measured query/scale requirements justify it.
- Benchmark on representative data and target hardware before selecting default model sizes.
- CVAT and FiftyOne are annotation/dataset tools, not replacements for VIA's orchestration, provenance or policy layer.


## Expanded visual-intelligence research set — 2026-12-23

The canonical machine-readable source inventory is `SOURCE/registry/catalog.json`; this VIA register is the domain-level reading map. The following official source families were researched and indexed:

- Google AI Edge: [MediaPipe](https://github.com/google-ai-edge/mediapipe), [LiteRT](https://github.com/google-ai-edge/LiteRT), [ML Kit Vision](https://developers.google.com/ml-kit/guides).
- Google Research: [Big Vision](https://github.com/google-research/big_vision), [Vision Transformer](https://github.com/google-research/vision_transformer), [PaliGemma/SigLIP implementation references](https://github.com/google-research/big_vision).
- Google developer/API sources: [Google Gen AI Python SDK](https://github.com/googleapis/python-genai), [Gemini image understanding](https://ai.google.dev/gemini-api/docs/vision), [Cloud Vision API](https://cloud.google.com/vision/docs), [Google Lens](https://lens.google/).
- Google datasets: [Open Images V7](https://storage.googleapis.com/openimages/web/index.html), [Objectron](https://github.com/google-research-datasets/objectron), [Google Landmarks v2](https://github.com/cvdfoundation/google-landmark), [Conceptual Captions](https://ai.google.com/research/ConceptualCaptions/download), [WIT](https://github.com/google-research-datasets/wit).
- Additional implementations: [SAM 2](https://github.com/facebookresearch/sam2), [Grounding DINO](https://github.com/IDEA-Research/GroundingDINO), [Ultralytics](https://github.com/ultralytics/ultralytics), [FAISS](https://github.com/facebookresearch/faiss), [MMDetection](https://github.com/open-mmlab/mmdetection), [MMSegmentation](https://github.com/open-mmlab/mmsegmentation), [COLMAP](https://github.com/colmap/colmap), [Supervision](https://github.com/roboflow/supervision).
- Additional datasets: [COCO](https://cocodataset.org/), [LVIS](https://www.lvisdataset.org/), [Objects365](https://www.objects365.org/), [SA-V](https://ai.meta.com/datasets/segment-anything-video/), [SA-1B](https://ai.meta.com/datasets/segment-anything/), [DocVQA](https://www.docvqa.org/datasets), [PubLayNet](https://github.com/ibm-aur-nlp/PubLayNet), [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad).

**Important boundary:** Google Lens, hosted Gemini models, and Cloud Vision API are proprietary services; their public documentation or SDK does not expose the internal model source. Source-code, model-weight, dataset and documentation licenses are recorded separately. See the acquisition plan before any download or commercial use.
