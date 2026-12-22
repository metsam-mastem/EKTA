# VIA Delivery Roadmap

| Phase | Deliverable | Exit gate | Status |
|---|---|---|---|
| P0 | Architecture, requirements, data model, privacy policy, schemas and EKTA crosswalk | Review + schema/registry validation | IN PROGRESS |
| P1 | Local media intake CLI/API and manifest store | Hash, MIME, quota, safe path and provenance tests | NOT STARTED |
| P2 | Model adapter interface and image/video analysis pipeline | Evidence-linked output and deterministic tests | NOT STARTED |
| P3 | Dataset curation and annotation integration | CVAT/FiftyOne interoperability and split validator | NOT STARTED |
| P4 | Local visual retrieval and multimodal search | Retrieval benchmark and privacy tests | NOT STARTED |
| P5 | Incremental learning and fine-tuning controller | Baseline comparison, frozen test set and rollback | NOT STARTED |
| P6 | Geolocation and engineering-specialist analysis | Domain benchmark, calibration and safety review | NOT STARTED |
| P7 | Android, workstation, LAN and optional cloud deployment | Device matrix, security review and operational evidence | NOT STARTED |

## Initial implementation priority

P1 should be a small Python package and CLI that can run on a workstation and Termux-compatible environment without requiring a GPU. It should import explicit files, hash and manifest them, extract safe metadata, generate bounded thumbnails/video frames, and expose a local read-only MCP/API handoff. Heavy model execution is a later adapter layer.

Do not begin with a large model download or cloud GPU. Prove intake, integrity, provenance and dataset quality first.
