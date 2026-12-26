# VIA Visual Resource and Dataset Acquisition Plan

**Catalog revision:** 0.1.0  
**Research date:** 2026-12-23  
**Status:** RESEARCHED / ACQUISITION NOT RUN  
**Canonical source authority:** `SOURCE/registry/catalog.json`  
**Model authority:** `docs/AI_FOUNDRY/MODEL_CATALOG.json`

## 1. Scope and classification

This catalog covers public source repositories, SDKs, hosted services, model checkpoints and benchmark/training datasets relevant to visual intelligence. It is a curated, evidence-backed baseline—not a claim that every visual repository or dataset worldwide has been enumerated.

Every artifact class has independent rights and acquisition states:

- **Repository/source code:** code license, commit, submodules, build dependencies and notices.
- **Model weights:** model card, model-specific license/terms, gated access, acceptable-use rules and exact revision.
- **Dataset payload:** dataset terms, image/video source rights, consent, attribution, geographic/privacy constraints and per-asset notices.
- **SDK/API/service:** client-code license does not grant rights to the hosted service, API model or submitted data.
- **Documentation:** documentation license and redistribution terms are separate from code.

The global SOURCE catalog is authoritative for resource identities. This document provides domain selection notes and does not create a competing registry.

## 2. Google ecosystem — source repositories and services

| Resource | Canonical source | Role | Availability and boundary |
|---|---|---|---|
| MediaPipe | [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | On-device vision tasks: detection, segmentation, landmarks, tracking and graph pipelines | Open-source code; Apache-2.0 declared upstream. Model files and task assets require separate review. |
| LiteRT | [google-ai-edge/LiteRT](https://github.com/google-ai-edge/LiteRT) | Cross-platform on-device inference runtime; CPU/GPU/NPU paths | Open-source runtime; Apache-2.0. Delegate and target-device compatibility require tests. |
| Big Vision | [google-research/big_vision](https://github.com/google-research/big_vision) | Google research training/evaluation code; SigLIP and PaliGemma implementation references | Apache-2.0 code; research code is dynamic and not a supported product. Weights/data have independent terms. |
| Vision Transformer | [google-research/vision_transformer](https://github.com/google-research/vision_transformer) | ViT reference implementation and transfer learning | Useful research baseline; older repository, maintenance/compatibility must be checked. |
| Gen AI Python SDK | [googleapis/python-genai](https://github.com/googleapis/python-genai) | Official Python client for Gemini API | Apache-2.0 SDK; hosted model remains proprietary and subject to API terms. |
| Objectron | [google-research-datasets/objectron](https://github.com/google-research-datasets/objectron) | Object-centric video, camera poses, point clouds and 3D bounding boxes | Repository LICENSE is C-UDA v1.0: computational use only; redistribution requires attribution and binding downstream recipients to the agreement. Provider disclaims upstream rights warranty. Verify code redistribution separately. |
| Open Images tooling | [openimages/dataset](https://github.com/openimages/dataset) | Dataset metadata, annotation formats and download tooling | Repository code Apache-2.0; dataset images and annotations use separate licenses. |
| Google Landmarks v2 | [cvdfoundation/google-landmark](https://github.com/cvdfoundation/google-landmark) | Instance-level landmark recognition and image retrieval benchmark | Approximately 5M image records; images originate from Wikimedia Commons and retain per-image rights/attribution. Repository/data license still requires independent verification. |
| ML Kit Vision | [ML Kit guides](https://developers.google.com/ml-kit/guides) | Android/iOS on-device SDK for selected vision tasks | Public docs and SDK distribution; not a complete open-source engine implementation. |
| Gemini image understanding | [Gemini API docs](https://ai.google.dev/gemini-api/docs/vision) | Hosted multimodal image reasoning, Q&A, detection and segmentation capabilities | Proprietary hosted model/service; API SDK is not model source. Check model, media-resolution and request limits. |
| Cloud Vision API | [Cloud Vision docs](https://cloud.google.com/vision/docs) | Hosted OCR, labels, landmarks, face detection and safe-search APIs | Proprietary hosted API; provider data-handling, pricing and retention settings apply. |
| Google Lens | [Google Lens](https://lens.google/) | Consumer visual search and web/product retrieval | Proprietary service; internal search/index/model source is not publicly available. |
| Open Images V7 | [Official index](https://storage.googleapis.com/openimages/web/index.html) · [Download](https://storage.googleapis.com/openimages/web/download_v7.html) | Detection, segmentation, relationships, points and image labels | Images declared CC BY 2.0; annotations CC BY 4.0. Preserve attribution and verify asset-level metadata. |
| Conceptual Captions | [Google Research download](https://ai.google.com/research/ConceptualCaptions/download) | Image-caption pairs for image-text learning | URL/metadata-oriented dataset; source image rights and availability vary. Do not assume image-byte redistribution rights. |
| WIT | [google-research-datasets/wit](https://github.com/google-research-datasets/wit) | Wikipedia-based multilingual image/text retrieval and grounding | Image licenses vary through Wikimedia Commons; review text, metadata and image rights separately. |

### 2.1 Google products that must not be misclassified

Google Lens is not an open-source repository. Gemini model weights and Google Cloud Vision internals are not exposed by the public SDK. ML Kit offers distributable SDK APIs, but its existence does not imply that all underlying model/runtime source is open. The SDK, service, model, data and docs must remain separate catalog records.

## 3. Additional source-code repositories

| Repository | Main capability | Declared code license / review note |
|---|---|---|
| [SAM 2](https://github.com/facebookresearch/sam2) | Promptable image/video segmentation and mask propagation | Apache-2.0; SA-1B and SA-V dataset terms are separate. |
| [Grounding DINO](https://github.com/IDEA-Research/GroundingDINO) | Text-conditioned/open-set object detection | Apache-2.0 declared upstream; verify revision and checkpoint terms. |
| [Ultralytics](https://github.com/ultralytics/ultralytics) | YOLO detection, segmentation, pose and tracking | AGPL-3.0 by default; commercial embedding may require Enterprise License. |
| [FAISS](https://github.com/facebookresearch/faiss) | Local vector similarity search | MIT; useful for offline retrieval benchmarks. |
| [MMDetection](https://github.com/open-mmlab/mmdetection) | Detection model zoo and training/evaluation framework | Apache-2.0; each checkpoint and dataset requires separate review. |
| [MMSegmentation](https://github.com/open-mmlab/mmsegmentation) | Semantic/instance segmentation framework | Apache-2.0; model and dataset rights are separate. |
| [COLMAP](https://github.com/colmap/colmap) | Structure from motion and multi-view stereo | Verify current BSD-3-Clause notices and bundled dependencies. |
| [Supervision](https://github.com/roboflow/supervision) | Detection/segmentation annotation and visualization utilities | MIT; not a model or dataset authority. |

Existing EKTA catalog entries already cover OpenCV, Tesseract, PaddleOCR, CVAT, FiftyOne, Open3D, Qdrant, AliceVision and Meshroom. Do not add duplicate source identities for those projects. Their current records remain authoritative.

## 4. Dataset catalog and rights constraints

| Dataset | Tasks | Access / rights status | EKTA acquisition decision |
|---|---|---|---|
| [Open Images V7](https://storage.googleapis.com/openimages/web/download_v7.html) | Multi-label classification, detection, segmentation, relationships, points | Images CC BY 2.0; annotations CC BY 4.0; retain per-image attribution | Candidate for carefully filtered benchmark subsets. |
| [Objectron](https://github.com/google-research-datasets/objectron) | 3D boxes, object pose, camera geometry, video | Dataset-specific terms not fully verified in this pass | Review terms before download. |
| [Google Landmarks v2](https://github.com/cvdfoundation/google-landmark) | Landmark instance recognition/retrieval | Wikimedia Commons image-level licenses | Use only with source/license metadata preserved per image. |
| [COCO 2017](https://cocodataset.org/#download) | Detection, segmentation, keypoints, captions | Flickr source images have individual rights; annotations separate | Standard benchmark; do not redistribute image archive without rights audit. |
| [LVIS v1](https://www.lvisdataset.org/dataset) | Long-tail instance segmentation | Uses COCO images; inherited image-level rights | Useful for rare-class evaluation after COCO rights check. |
| [Objects365](https://www.objects365.org/download.html) | Large-scale object detection | Current access and redistribution terms require verification | Research candidate; no automatic acquisition. |
| [SA-V](https://ai.meta.com/datasets/segment-anything-video/) | Video segmentation, temporal masks | CC BY 4.0 for SA-V videos and annotations per upstream README | Candidate for video segmentation benchmark; preserve attribution. |
| [SA-1B](https://ai.meta.com/datasets/segment-anything/) | Large-scale image segmentation | Custom dataset terms; do not infer unrestricted commercial use | Review terms and scope before any acquisition. |
| [DocVQA](https://www.docvqa.org/datasets) | Document visual question answering | Portal login and challenge terms; source document rights apply | Controlled download only after terms acceptance. |
| [PubLayNet](https://github.com/ibm-aur-nlp/PubLayNet) | Document layout segmentation | License not verified in this pass; inspect repository and source-image terms at pinned revision | Candidate for document-layout evaluation. |
| [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad) | Industrial anomaly detection/localization | CC BY-NC-SA 4.0; non-commercial restriction | Research-only candidate; exclude from commercial training unless terms change. |
| [Conceptual Captions 3M](https://ai.google.com/research/ConceptualCaptions/download) | Image-text alignment and captioning | URL-based image sourcing; rights vary by original host | Metadata-only acquisition until each image source is cleared. |
| [WIT](https://github.com/google-research-datasets/wit) | Multilingual image-text retrieval | Wikimedia image licenses vary per asset | Preserve per-image source, license and attribution. |

This is a researched shortlist, not an exhaustive universe of datasets. New datasets must be added to the canonical SOURCE catalog with source URL, task, license evidence, access state and review state.

## 5. Model checkpoint candidates

The following model entries are added to the existing AI Foundry model catalog. They remain `research_candidate`; no weights are acquired or approved for execution.

| Model ID | Provider | Primary role | Model license / constraint |
|---|---|---|---|
| `google-paligemma2-3b-pt-224` | Google | VLM image understanding and visual Q&A | Gemma Terms; not covered by Big Vision code license. |
| `google-siglip2-base-patch16-224` | Google | Image/text embeddings and visual retrieval | Apache-2.0 declared by model card; pin and verify. |
| `google-owlv2-base-patch16-ensemble` | Google | Text-conditioned zero-shot detection | Verify exact model card and checkpoint terms. |
| `facebook-sam2.1-hiera-small` | Meta | Promptable image/video segmentation | Apache-2.0 code/model release; dataset terms remain separate. |
| `qwen2.5-vl-3b-instruct` | Qwen | Cross-vendor multimodal reasoning and OCR assistance | Verify model-specific license and revision. |
| `microsoft-florence-2-base` | Microsoft | Captioning, grounding, detection, OCR and segmentation | MIT model card; FLD-5B training-data terms remain separate. |
| `facebook-dinov2-base` | Meta | Visual features, embeddings and clustering | Verify exact model card and source license. |

Gemma 3 4B is already present in the model catalog. It is retained rather than duplicated. Model selection must compare quality, latency, memory, quantization, supported runtimes and license constraints on the target hardware.

## 6. Acquisition and storage policy

1. **Discovery only:** this change records metadata and links. It does not download, clone, install or execute external code or data.
2. **Pin before acquisition:** select a release or immutable commit; for Hugging Face models use a 40-character commit SHA and the existing AI Foundry model-fetch gate.
3. **Separate rights:** code, weights, dataset images, annotations, docs and dependencies each need a license/terms record. A repository license never grants dataset or model rights.
4. **No bulk downloads by default:** acquire a small representative subset only after storage, hardware, network, privacy and license checks.
5. **No binary payloads in ordinary Git:** keep large weights/datasets in an approved object store, GitHub Release, DVC-compatible remote or local content-addressed cache. Git stores manifests, checksums, scripts and reviewed metadata.
6. **Integrity:** record immutable source revision, retrieval timestamp, file inventory, byte size, SHA-256, license evidence URL, downloader version and acquisition result.
7. **Security:** treat archives, notebooks, custom nodes, model configs and scripts as untrusted; inspect before execution and extract with path/size limits.
8. **Privacy:** never upload private photos, faces, documents or location-bearing media without explicit per-job authorization and provider policy.
9. **Human review:** labels and model-generated observations remain proposed until evidence-backed review; no automatic dataset promotion or self-training.
10. **Commercial gate:** AGPL, non-commercial, custom, gated and per-image rights require explicit legal review before commercial use or redistribution.

## 7. Recommended staged acquisition order

| Priority | Candidate set | Why first | Exit evidence |
|---|---|---|---|
| P0 | OpenCV + MediaPipe + LiteRT | Local preprocessing and mobile/edge baseline | Build/import tests and Android/Termux compatibility matrix |
| P1 | SigLIP 2 + FAISS (or existing Qdrant) | Low-complexity image/text retrieval baseline | Recall@K, mAP, latency, RAM and index-size benchmark |
| P2 | PaddleOCR + Tesseract + Florence-2 | Text and document extraction with cross-engine comparison | CER/WER, field accuracy and layout benchmark |
| P3 | OWLv2 or Grounding DINO + SAM2 | Open-vocabulary detection and promptable segmentation | mAP/IoU, calibration, throughput and GPU memory benchmark |
| P4 | PaliGemma 2 or Qwen2.5-VL | Multimodal reasoning and technical-image interpretation | Task-specific accuracy, evidence-grounding and hallucination audit |
| P5 | Open Images / Objectron / COCO filtered subsets | Reproducible dataset and benchmark foundation | Rights-reviewed manifests, dedupe/split checks and immutable hashes |
| P6 | Industrial/medical/geospatial datasets | Domain-specific commercial or research products | Separate domain, privacy, safety and license qualification |

For Android-first operation, do not assume 3B VLMs or SAM2 are suitable for the phone. Start with metadata, lightweight MediaPipe/LiteRT tasks and a LAN/workstation inference worker. Select mobile models only after measured memory and thermal benchmarks.

## 8. Current status and unresolved work

- Source repository and dataset metadata catalog: **RESEARCHED**; machine-readable records added to the unified SOURCE catalog.
- Vision model candidates: **RESEARCHED**; entries added to AI Foundry model catalog.
- Dataset downloads: **NOT RUN**.
- Repository clones/releases acquired: **NOT RUN**.
- License review for every individual artifact: **NOT RUN**.
- SHA-256 manifests for downloaded artifacts: **NOT RUN**.
- Model inference and hardware benchmarks: **NOT RUN**.
- Commercial redistribution approval: **NOT RUN**.

The next implementation milestone is a small, rights-cleared acquisition subset and a repeatable VIA adapter benchmark—not bulk downloading every listed dataset.

## 9. Primary references

- [Gemini image understanding](https://ai.google.dev/gemini-api/docs/vision)
- [MediaPipe Vision tasks](https://ai.google.dev/edge/mediapipe/solutions/vision)
- [LiteRT documentation](https://ai.google.dev/edge/litert)
- [Big Vision repository](https://github.com/google-research/big_vision)
- [Open Images V7 facts and figures](https://storage.googleapis.com/openimages/web/factsfigures_v7.html)
- [Open Images V7 downloads](https://storage.googleapis.com/openimages/web/download_v7.html)
- [Objectron repository](https://github.com/google-research-datasets/objectron)
- [Google Landmarks v2 paper](https://arxiv.org/abs/2004.01804)
- [SAM 2 repository](https://github.com/facebookresearch/sam2)
- [SA-V dataset terms](https://github.com/facebookresearch/sam2/blob/main/sav_dataset/README.md)
- [Ultralytics licensing](https://www.ultralytics.com/license)
- [DocVQA dataset terms](https://www.docvqa.org/datasets)
- [MVTec AD dataset terms](https://www.mvtec.com/company/research/datasets/mvtec-ad)
