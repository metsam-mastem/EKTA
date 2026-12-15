# Runtime and Adapter Strategy

## Runtime selection

Use the existing EKTA Python 3.11+ / FastAPI runtime and workbench conventions. Do not introduce a second server, plugin registry, agent registry or canonical product database. The first implementation is a dependency-free CLI and evidence/query planner. Later services should be mounted under the existing runtime only after route and schema crosswalk.

## Recommended stack by capability

| Capability | Candidate technology | Role | Decision |
|---|---|---|---|
| Image transforms / registration | OpenCV | perspective correction, feature matching, stitching, segmentation | optional adapter; pin version and license |
| OCR | Tesseract + trained language packs; PaddleOCR or EasyOCR as alternatives | marking extraction with alternatives | benchmark per package/marking; local model assets |
| Object detection | Ultralytics YOLO or RT-DETR family | object/component regions | license and model-weight terms require per-version review |
| Image embeddings | OpenCLIP / SigLIP-compatible encoders | visual nearest-neighbor retrieval | local inference; benchmark domain shift |
| Vector index | FAISS, hnswlib or SQLite-backed exact search | local visual/text retrieval | derived/rebuildable index, not canonical knowledge |
| Text retrieval | existing EKTA search/RAG and source registry | exact codes, aliases, datasheets, repository text | reuse, do not fork |
| PCB reconstruction | KiCad + candidate image-to-netlist workflows | editable EDA handoff | never accept inferred netlist without review/ERC |
| Circuit simulation | ngspice / existing simulator adapters | circuit behavior | only after topology and model assumptions are explicit |
| Orchestration | existing EKTA orchestration/runtime | fan-out, retry, provenance and review | no second orchestrator |
| Evidence store | Git-native manifests + content-addressed asset policy | durable provenance | canonical metadata in EKTA |

## Candidate external projects from research

- PCB ReTrace: browser/local-first PCB photo workbench with image stitching, BOM, net tracing and KiCad/SPICE exports. Its upstream README states AGPLv3 plus a commercial license; do not embed or redistribute without a license decision. See SOURCE_REGISTER.
- PRISM: 2026 open-access research on semi-automatic paired PCB image analysis and KiCad schematic drafts. Research reference, not yet an adopted dependency.
- PCB-RevEng: browser-based photo-to-netlist prototype; inspect code, license, tests and false-positive behavior before use.
- OpenLens: educational visual-search reference with object detection, VLM description and related-content search; its README describes external model routing and a self-hosted VLM option. Not a fully offline product-identification engine.
- re:trace: early PCB image analysis toolkit; inspect scope, maturity, safety and license before considering reuse.

## Provider strategy

Keep provider adapters optional: search engine APIs, reverse-image search, manufacturer catalogs, distributor APIs and document retrieval. Never scrape behind authentication or bypass rate limits/robots/terms. Store query, provider, timestamp, result URL/title/snippet, provider identifier and content hash where lawful. Do not mirror full datasheets, paid content, product photos or manuals without rights.

## Security and commercial gates

No secrets in Git; use environment variables/secret store. Treat downloaded documents and repository contents as untrusted. Disable automatic code execution from discovered repositories. Sandbox parsing and image/PDF tools; limit file sizes and decompression. No autonomous hardware energizing, flashing, programming or destructive test. Review each dependency's code license, model-weight license, dataset rights, trademark/brand terms and upstream maintenance separately.
