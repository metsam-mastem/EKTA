# Open-Source Software, Equipment and Reproducible Tooling

## 1. Software candidates

| Tool | Role | Reference | Integration posture |
|---|---|---|---|
| Scribus | Desktop publishing, layout and print PDF preparation | https://github.com/scribusproject/scribus | Research/reference; upstream mirror and contribution route must be respected |
| Inkscape | Vector artwork, dielines and cut-path design | https://github.com/inkscape/inkscape | External tool; file-based interoperability first |
| GIMP | Raster image editing | https://github.com/GNOME/gimp | External tool; verify color workflow and export settings |
| Krita | Digital painting and illustration | https://github.com/KDE/krita | External tool; not a print-production RIP |
| ArgyllCMS | Color measurement, calibration and ICC profiling | https://github.com/ArgyllCMS/ArgyllCMS | Candidate color-management component; hardware/instrument compatibility test required |
| ImageMagick | Batch raster processing and format conversion | https://github.com/ImageMagick/ImageMagick | Automation candidate; inspect delegate dependencies and security policy |
| Ghostscript | PDF/PostScript processing and rendering | https://github.com/ArtifexSoftware/ghostpdl | License review required for intended distribution/use; not assumed permissive |
| OpenSCAD | Parametric fixtures, jigs and machine components | https://github.com/openscad/openscad | CAD tooling candidate |
| FreeCAD | Mechanical CAD and equipment design | https://github.com/FreeCAD/FreeCAD | CAD tooling candidate |

A GitHub repository URL is a discovery pointer, not evidence that the project is active, complete, safe, compatible or legally reusable. Verify canonical upstream, exact release/commit, license, dependencies, security advisories, platform support and build instructions.

## 2. Equipment development candidates

- Manual platen or roller press for relief/letterpress experimentation.
- Screen-printing table with adjustable registration and controlled off-contact.
- XY plotter for drawing, stencil work and controlled deposition experiments.
- Manual coating/drawdown station with controlled gap and substrate support.
- Sheet cutting and creasing fixtures with guarded tooling.
- Small laminating/thermal-transfer station with temperature and pressure instrumentation.
- Optical inspection station with controlled illumination and calibrated imaging.
- Paper test fixtures for repeatable thickness, bending and water absorption experiments.

These are design candidates only. No machine CAD, BOM, safety certification, build or functional test is included in this documentation PR.

## 3. Equipment record requirements

Machine ID, manufacturer/build revision, design files and license, electrical/mechanical ratings, operating envelope, guards/interlocks, consumables, calibration, maintenance, spare parts, process capability, energy use, noise/exposure, risk assessment, test evidence and configuration baseline.

## 4. Open hardware and licensing

Before adapting a design, inspect the exact repository revision and all licenses for CAD, firmware, PCB layouts, documentation, images and third-party components. Distinguish open-source hardware documentation from permission to manufacture, trademark, certify or commercially distribute a product.

## 5. Integration sequence

1. Register tool and upstream source.
2. Review license, provenance and supply-chain risk.
3. Document supported input/output formats.
4. Define a narrow adapter contract if automation is justified.
5. Build a test corpus and golden output comparisons.
6. Run platform, security and reproducibility tests.
7. Only then consider runtime integration; never expose arbitrary external execution by default.
