# Source and tool provenance

This file separates primary project sources from external tools and background references.

## External open-source tools reviewed

| Project | Role in pipeline | License / adoption note | Source |
|---|---|---|---|
| OpenCV | Image decoding, geometric correction, denoising, feature extraction, calibration and video frame handling | Open-source computer-vision library; verify the exact release and bundled third-party licenses before redistribution | https://github.com/opencv/opencv |
| PaddleOCR | OCR for board markings, package markings, labels and documents; multilingual text extraction | Repository identifies Apache-2.0; verify model-specific and dependency notices for the exact release | https://github.com/PaddlePaddle/PaddleOCR |
| Tesseract OCR | Lightweight offline OCR baseline and cross-check | Apache-2.0; language data has separate provenance and licensing considerations | https://github.com/tesseract-ocr/tesseract |
| KiCad | Editable schematic/PCB reconstruction and engineering interchange | Open-source EDA suite; verify the current license and third-party library provenance | https://www.kicad.org/ |
| ngspice | Circuit simulation after topology and component parameters are evidence-backed | Open-source simulator; do not infer circuit correctness from a guessed netlist | https://ngspice.sourceforge.io/ |

## Web research references

- OpenCV project and module documentation: https://docs.opencv.org/5.x/
- PaddleOCR repository and license: https://github.com/PaddlePaddle/PaddleOCR
- Tesseract OCR repository: https://github.com/tesseract-ocr/tesseract
- KiCad documentation: https://docs.kicad.org/
- ngspice documentation: https://ngspice.sourceforge.io/docs.html

## Adoption gates

1. Pin a release or commit, not a floating branch.
2. Record SPDX license identifier, upstream URL, exact version, retrieval date, and checksums.
3. Audit transitive dependencies, pretrained weights, language packs, sample datasets, and fonts separately.
4. Do not vendor a project merely because its source repository is public.
5. Prefer optional adapters with local/offline execution and a documented removal path.
6. Record whether each tool is required, optional, or research-only.

## Evidence note

External tools are capabilities, not proof of the identity or electrical behavior of AU1210 V3. Product identity requires independent corroboration from primary manufacturer or distributor documentation, matching board markings, and physical/electrical evidence.
