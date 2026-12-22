# Brand Book Specification

## 1. Document model

A Brand Book is a governed technical publication describing how an identity is constructed, applied, validated and maintained. The source must be structured independently of the rendered PDF.

## 2. Recommended table of contents

| Section | Required content |
|---|---|
| 00 Document control | Title, brand ID, version, owner, issue date, approval state, change log |
| 01 Brand foundation | Purpose, positioning, audience, promise, values as observable principles |
| 02 Brand architecture | Master brand, sub-brands, product brands, endorsed relationships |
| 03 Naming and language | Approved name, spelling, pronunciation, capitalization, multilingual rules |
| 04 Logo system | Primary, secondary, symbol, wordmark, compact and responsive variants |
| 05 Logo construction | Grid, proportions, clear space, minimum size and alignment |
| 06 Logo application | Light/dark backgrounds, monochrome, photography, placement and incorrect use |
| 07 Color system | Core palette, semantic roles, ramps, contrast and print conversion notes |
| 08 Typography | Font families, roles, hierarchy, fallback, licenses and multilingual coverage |
| 09 Layout system | Grid, spacing, alignment, density, breakpoints and composition |
| 10 Graphic language | Shapes, patterns, textures, illustration and iconography |
| 11 Image direction | Subject, lighting, composition, cropping, treatment and prohibited imagery |
| 12 Motion system | Timing, easing, transitions, logo animation and reduced-motion behavior |
| 13 Applications | Web, app, social, documents, packaging, signage, merchandise and presentations |
| 14 Accessibility | Contrast, legibility, text alternatives and motion considerations |
| 15 Production specifications | File formats, dimensions, color profiles, bleed, safe zones and export settings |
| 16 Governance | Ownership, approval process, exceptions, versioning and asset retirement |
| 17 Asset index | File names, formats, variants, checksums, sources and licenses |

## 3. Required logo package

- Editable vector master (prefer SVG plus the native authoring file when available).
- Primary and compact lockups.
- Symbol and wordmark as separate assets when the design supports them.
- Positive, reverse and monochrome variants.
- Transparent raster exports at documented sizes.
- Favicon/app-icon variants with platform-specific constraints.
- Print-ready vector/PDF version with color and prepress notes.
- Usage sheet showing clear space, minimum size and incorrect applications.

Do not force all variants if they are not meaningful for the approved mark. Record not-applicable cases.

## 4. Publication profiles

- **Digital:** accessible HTML and PDF, RGB assets, screen-optimized typography.
- **Print:** PDF with documented bleed, safe area, embedded/licensed fonts and color-profile assumptions.
- **Developer handoff:** Markdown/JSON, design tokens, SVGs, CSS variables and asset manifest.
- **Presentation:** slide deck with editable diagrams and approved visual examples.

## 5. Layout and editorial rules

- Each rule must include a concise statement, visual example and exception note where relevant.
- Use stable section IDs so references survive editorial changes.
- Every figure must have an asset ID and source.
- Show correct and incorrect use side by side where comparison is necessary.
- Do not use a mockup as evidence of actual file compliance.
- Persian/English editions must preserve correct RTL/LTR direction, punctuation and font coverage.

## 6. Completion criteria

A brand book is ready for approval only when all mandatory sections are present or explicitly marked not applicable, all examples use approved assets, token values match the canonical identity revision, file links resolve, and publication QA has evidence.
