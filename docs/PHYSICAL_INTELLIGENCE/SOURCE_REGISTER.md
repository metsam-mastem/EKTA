# Physical Intelligence — Research Source Register

**Access date:** 2026-12-15  
**Status:** RESEARCHED — initial technical review; no dependency adopted.

| ID | Source | Evidence class | Relevant capability | Findings / limitations | Adoption state |
|---|---|---|---|---|---|
| PI-SRC-001 | https://github.com/dev-lab/pcb-retrace | E1 (upstream project documentation) | local-first PCB photo inspection, stitching, BOM, net tracing, KiCad/SPICE export, offline marking database | README reports browser-local storage and optional AI providers; some libraries/CDNs still require network. AGPLv3 plus commercial license; license review mandatory. | RESEARCHED; not embedded |
| PI-SRC-002 | https://doi.org/10.1016/j.softx.2026.102959 | E2 (peer-reviewed software paper) | PRISM paired-side PCB registration, pad/via detection, trace segmentation, OCR-assisted inference, graph net reconstruction, KiCad schematic draft | Semi-automatic workflow; human correction remains necessary. | RESEARCHED; reproduction NOT RUN |
| PI-SRC-003 | https://github.com/gamerpaddy/PCB-RevEng | E1 | browser PCB photo-to-netlist prototype | Candidate for code/license/test audit; do not assume production accuracy from README. | DISCOVERY LEAD |
| PI-SRC-004 | https://github.com/acts-se-2026/openlens | E1 | visual-search UX, object detection, VLM description, related-content retrieval | Educational project; README indicates external model routing and self-hosted VLM option. | REFERENCE ONLY |
| PI-SRC-005 | https://github.com/ericrihm/retrace | E1 | photo-based PCB feature/trace analysis | Early-stage project; scope includes security-focused analysis and optional ML. | DISCOVERY LEAD |
| PI-SRC-006 | https://github.com/ShadowsKeep/pcb-reverse-engineering | E1 | phone-photo stitching, board maps, via/trace analysis, KiCad export | Requires multiple overlapping close-ups and measured board dimensions; inspect license, maintenance and accuracy before use. | RESEARCHED |
| PI-SRC-007 | https://www.mdpi.com/2079-9292/15/14/3125 | E2 (academic paper) | vision-based PCB schematic reconstruction | Describes color-profile estimation, pad/hole detection, trace segmentation, OCR, evidence graph and editable schematic draft. | RESEARCHED |
| PI-SRC-008 | https://github.com/jade-raizen/Vision-AI-PCB | E1 (dataset index) | PCB component/defect/trace/OCR dataset discovery | Dataset index is a lead, not a dataset license grant; inspect each original dataset's terms and class definitions. | DISCOVERY LEAD |

## Source-use policy

- E1 denotes credible project/vendor/community documentation; E2 denotes primary technical or peer-reviewed documentation. These labels are local research classifications, not claims of independent validation.
- Upstream README feature claims are not EKTA test results.
- Source code, model weights, training data, images and documentation can have different licenses.
- No upstream code or dataset has been copied into EKTA in this change.
- Revisit source availability, commit/release, license and maintenance before adoption.


## Additional foundational tools (reviewed 2026-12-15)

| ID | Source | Evidence class | Relevant capability | License / limitation | Adoption state |
|---|---|---|---|---|---|
| PI-SRC-009 | https://github.com/opencv/opencv | E1 (upstream project) | Image decoding, geometric correction, feature detection, calibration, video frame processing | OpenCV license and third-party notices must be checked for pinned release | RESEARCHED; adapter not implemented |
| PI-SRC-010 | https://github.com/PaddlePaddle/PaddleOCR | E1 (upstream project) | Multilingual OCR and document/image parsing | Apache-2.0 repository; audit model weights and transitive dependencies separately | RESEARCHED; adapter not implemented |
| PI-SRC-011 | https://github.com/tesseract-ocr/tesseract | E1 (upstream project) | Offline OCR baseline and independent OCR cross-check | Apache-2.0; language packs have separate provenance | RESEARCHED; adapter not implemented |
| PI-SRC-012 | https://www.kicad.org/ | E1 (upstream project) | Editable PCB and schematic engineering reconstruction | Verify current release license and symbol/footprint library provenance | RESEARCHED; integration not implemented |
| PI-SRC-013 | https://ngspice.sourceforge.io/ | E1 (upstream project) | Circuit simulation after evidence-backed topology and component parameters exist | Simulation is only as valid as the reconstructed circuit and models | RESEARCHED; integration not implemented |

These are tool candidates, not evidence that AU1210 V3 has been identified or reconstructed.
