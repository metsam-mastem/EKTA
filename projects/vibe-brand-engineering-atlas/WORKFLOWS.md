# VIBE Operational Workflows

## 1. Brand creation workflow

| Stage | Activities | Required evidence | Exit condition |
|---|---|---|---|
| 01 Intake | Capture entity type, market, audience, geography, language, budget, deliverables and constraints | Approved brief | No critical brief gaps |
| 02 Discovery | Research category, competitors, conventions and references | Source register | Claims trace to sources |
| 03 Strategy | Positioning, promise, proof, differentiation and voice | Strategy record | Stakeholder approval |
| 04 Naming | Generate territories, evaluate semantics, pronunciation and language | Candidate matrix | Selected name and screening caveat |
| 05 Logo exploration | Produce distinct concept families and usage tests | Concept board and rationale | Direction selected |
| 06 Logo engineering | Refine geometry, spacing, variants and source files | Editable vector master | Technical checks pass |
| 07 Identity system | Define color, typography, grid, iconography, imagery and motion | Token and rule sets | Cross-application consistency |
| 08 Applications | Test website, mobile, social, print, packaging and signage contexts | Application previews | Required use cases covered |
| 09 Brand book | Compose structured guidelines and examples | Source document + rendered preview | Content and export QA pass |
| 10 Approval | Review rights, claims, assets and stakeholder decisions | Approval record | Explicit approval |
| 11 Release | Package files, manifest, checksums and version notes | Release package | Integrity and manifest checks pass |
| 12 Maintenance | Track changes, deprecated assets and new applications | Change record | Revision traceability maintained |

## 2. Logo production workflow

1. Define logo role: primary lockup, symbol, wordmark, monogram, responsive mark or product mark.
2. Define constraints: name spelling, script, minimum reproduction size, backgrounds, production methods and legal exclusions.
3. Generate at least three materially different concept families when exploration is requested.
4. Evaluate semantic fit, distinctiveness, simplicity, scalability, monochrome behavior and reproduction cost.
5. Select one direction before detailed refinement.
6. Build vector masters with editable geometry; do not use an AI raster output as the final vector master.
7. Create primary, compact, monochrome, reverse and small-size variants as applicable.
8. Validate clear space, minimum size, contrast, legibility, SVG structure and raster outputs.
9. Record source, authoring tool, font outline status, license and approvals.

## 3. Prompt-to-production workflow

- Prompts create candidate directions and structured drafts.
- The prompt output must state assumptions, excluded claims and missing inputs.
- A human selects or rejects candidate directions.
- Exact text, logo geometry, dimensions, tokens and legal statements are finalized with deterministic composition.
- Each generation run stores prompt version, model/tool version, input references, output path and run timestamp.

## 4. Change-impact workflow

When a canonical identity field changes:
1. create a new identity revision;
2. identify dependent tokens, assets, templates and brand-book sections;
3. mark affected derivatives as `STALE`;
4. regenerate only affected outputs;
5. rerun relevant QA;
6. publish a new release after approval;
7. preserve the previous release and map it to its successor.

## 5. Minimum release package

- `identity.json` — canonical approved identity record.
- `tokens/` — JSON and platform exports.
- `logo/source/` — editable vector masters.
- `logo/exports/` — approved raster/vector variants.
- `brand-book/` — source and PDF/HTML exports.
- `applications/` — approved templates and examples.
- `manifest.json` — file inventory, checksums, dimensions and provenance.
- `LICENSES.md` — third-party license and attribution records.
- `CHANGELOG.md` — revision history and migration notes.

## 6. Operating rules

- No unapproved direction is labelled final.
- No generated asset silently replaces a master.
- No source file is overwritten during iteration; create a revision.
- No logo is released without light/dark and monochrome evaluation where applicable.
- No font is embedded or redistributed without verified rights.
- No trademark, domain or company-name clearance is claimed without the appropriate external legal/search process.
