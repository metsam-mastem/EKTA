# VIBE Research Atlas

**Research snapshot:** 2026-12-23  
**Status:** `RESEARCHED` for the listed public project descriptions; detailed security, license and code audits remain pending.

## 1. Research method

Research targets were grouped by capability: end-to-end brand studio, algorithmic identity generation, MCP integration, brand guidelines, SVG/logo libraries and design-token governance. Public README/product descriptions were used for discovery. A project is not considered safe to install or integrate until its repository, license file, dependencies, maintenance, security posture and export behavior have been inspected.

## 2. Candidate projects

| Project | Observed capability | Potential EKTA use | Current decision |
|---|---|---|---|
| [Glyphfield](https://github.com/Kevin-Liu-01/Glyphfield) | Local-first brand studio; identity record; logo, brand book, motion, templates, token and API workflows | Reference architecture and possible optional adapter | Evaluate first; do not vendor yet |
| [branding-engine](https://github.com/joeseverino/branding-engine) | Config-driven marks, wordmarks, favicons, social cards, brand sheets and web tokens | Deterministic asset-generation adapter candidate | Evaluate CLI/API and rendering reproducibility |
| [branding-mcp](https://github.com/forge-space/branding-mcp) | MCP-oriented algorithmic brand system generation | Optional MCP capability adapter | Verify current tool count, license, schemas and maintenance |
| [kika-brand-lab](https://github.com/aka-kika/kika-brand-lab) | Live identity editor, palette, typography, contrast and export | UI/interaction reference | Evaluate accessibility and data persistence |
| [thesvg](https://github.com/GLINCKER/thesvg) | Large SVG brand and icon catalogue, framework/CLI/MCP access | Reference lookup and icon ingestion with attribution | Use only within source brand terms and applicable trademark rules |
| [sf-design](https://github.com/itsahmeds/sf-design) | Structured brand source, DESIGN.md, token guidance and full guideline examples | Brand-book and machine-readable documentation reference | Evaluate document structure, not as a universal standard |
| [CMS Design System](https://design.cms.gov/) | Accessible web component and design-system guidance | Accessibility and UI system reference | Use as an accessibility/design-system reference |

## 3. Observations

### 3.1 Convergence patterns

- One canonical identity record drives many downstream outputs.
- Structured design tokens are more reliable than colors and typography embedded independently in files.
- Brand-book content should be generated from the same data that drives the actual assets.
- Local-first storage reduces account and network dependencies for early-stage workflows.
- CLI/API/MCP interfaces improve automation and reproducibility.
- Export manifests and source attribution are required for maintainable asset packages.

### 3.2 Important distinctions

- A logo generator is not a brand strategy system.
- A brand book is not merely a PDF; it is a structured specification plus rendered publications.
- A logo catalogue is a reference library, not a source of freely reusable trademarks.
- AI image generation is not a deterministic vector-authoring or typesetting system.
- A visual preview does not prove that SVG, print, favicon or responsive exports are valid.

## 4. Research gaps

The next research pass should inspect each candidate's:
1. exact license file and third-party notices;
2. latest tagged release and recent commit activity;
3. runtime versions and dependency graph;
4. tests, CI and security advisories;
5. offline behavior, telemetry and data retention;
6. export formats, font embedding and SVG safety;
7. API/MCP schemas and error contracts;
8. commercial-use constraints for bundled fonts, images, shaders and example marks.

## 5. Source evidence

- Glyphfield repository and product description: https://github.com/Kevin-Liu-01/Glyphfield and https://www.glyphfield.com/
- Branding Engine repository: https://github.com/joeseverino/branding-engine
- Branding MCP repository: https://github.com/forge-space/branding-mcp
- KIKA Brand Lab repository: https://github.com/aka-kika/kika-brand-lab
- theSVG repository: https://github.com/GLINCKER/thesvg
- Software Finder brand-system example: https://github.com/itsahmeds/sf-design
- CMS Design System: https://design.cms.gov/

No repository source code has been copied into this module. No external project has been installed or executed as part of this research snapshot.
