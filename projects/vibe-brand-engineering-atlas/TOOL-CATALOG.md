# VIBE Tool Catalog

This is a capability catalogue, not an endorsement or an installation manifest. Candidate status remains `RESEARCHED` until version, license, security and behavior are verified.

## 1. Tool classes

| Class | Required capability | Input | Output |
|---|---|---|---|
| Strategy research | Market/category/audience analysis | Brief and cited sources | Strategy evidence |
| Naming | Semantic and linguistic exploration | Naming brief | Candidate set and screening notes |
| Vector authoring | Precise geometry and editable paths | Logo specification | SVG/PDF source |
| Image exploration | Visual directions and material exploration | Creative brief | Review concepts |
| Token management | Structured colors, type and spacing | Identity record | JSON/CSS/SCSS tokens |
| Font management | Font discovery, licensing and glyph coverage | Language and usage needs | Font manifest |
| Brand book composition | Structured guideline authoring | Approved identity | HTML/PDF/Markdown |
| Asset conversion | Deterministic raster/vector conversion | Source asset | Validated exports |
| Accessibility | Contrast, legibility and semantic checks | Tokens and assets | Test report |
| Asset registry | Checksums, provenance and versions | Files and metadata | Manifest |
| Design collaboration | Review, comments and approvals | Design artifacts | Decision records |

## 2. Candidate software

| Candidate | Class | Integration hypothesis | Verification required |
|---|---|---|---|
| Glyphfield | Brand studio | Optional full-studio adapter or architecture reference | License, source audit, local persistence, API contract |
| branding-engine | Asset generator | CLI adapter for reproducible logo/web assets | License, font handling, deterministic outputs, tests |
| branding-mcp | MCP server | Tool adapter for token and identity generation | License, exact tool schemas, dependencies, transport |
| KIKA Brand Lab | Interactive editor | UX reference or optional editor adapter | License, data model, export validity, accessibility |
| theSVG | Logo/icon catalogue | Search/reference connector | Brand asset permissions, attribution, source provenance |
| sf-design | Guideline example | Documentation fixture | Font and asset licenses, structure applicability |
| CMS Design System | Design-system reference | Accessibility guidance | Applicability outside US federal digital services |

## 3. Foundational formats and standards to evaluate

- SVG 2 for vector logo source and export.
- PDF for print-ready guideline and production handoff.
- PNG and WebP for raster applications; preserve transparent and opaque variants as required.
- JSON Schema for identity record validation.
- Design Tokens Community Group (DTCG) format for interoperable token exchange; verify current specification version before implementation.
- CSS custom properties and platform-specific token exports.
- OpenType font metadata and glyph coverage for multilingual typography.
- WCAG contrast criteria for text and UI color combinations.
- SPDX identifiers and license notices for source and bundled assets.
- SHA-256 checksums and immutable release manifests for integrity.

## 4. Integration priority

1. **P0 — internal contracts:** identity schema, asset manifest, provenance, QA gates.
2. **P1 — deterministic generation:** SVG/PNG/PDF and token exporters.
3. **P1 — document production:** brand-book renderer through existing EKTA publishing capability.
4. **P2 — design environment:** Figma or local-first editor adapter.
5. **P2 — AI/MCP:** algorithmic generation and creative exploration adapters.
6. **P3 — reference libraries:** logo/icon catalogues with strict source and trademark controls.

## 5. Non-goals

- Automatically claiming trademark availability.
- Automatically granting rights to third-party logos, fonts, stock images or templates.
- Treating generated visual concepts as approved master artwork.
- Replacing EKTA's existing asset registry, typography atlas, document publishing or delivery subsystems.
