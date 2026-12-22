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
