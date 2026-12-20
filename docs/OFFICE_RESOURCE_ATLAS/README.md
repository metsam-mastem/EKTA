# EKTA Office Resource Vault

**Status:** resource atlas and downloader foundation; not a claim that all vendor files or templates have been mirrored.

## Purpose
A license-aware, platform-neutral catalog for office suites, document formats, templates, sample files, add-ins, automation, fonts and documentation. Canonical metadata lives in `resources/office/manifest.json`; downloaded payloads are generated locally and are not committed by default.

## Start here
- [Machine-readable resource manifest](../../resources/office/manifest.json)
- [Downloader, checksum and archive tool](../../tools/office_resources.py)

## Software and official download portals
| Product | Official source | Notes |
|---|---|---|
| LibreOffice | https://www.libreoffice.org/download/ | Free/open-source suite; platform-specific packages |
| Apache OpenOffice | https://www.openoffice.org/download/ | Free/open-source; verify release signatures/checksums |
| ONLYOFFICE Desktop Editors | https://www.onlyoffice.com/download-desktop | Desktop editors; [GitHub releases](https://github.com/ONLYOFFICE/DesktopEditors/releases) |
| Microsoft 365 / Office | https://www.microsoft.com/microsoft-365 | Proprietary; install through licensed account |

Some vendors use platform, language, account or mirror selectors. Those are official download portals, not stable direct binary URLs. The manifest marks them as catalog-only so the script will not guess an installer URL.

## Template and sample catalogs
- Microsoft Create: https://create.microsoft.com/
- Microsoft pre-built templates: https://support.microsoft.com/en-us/office/foundations-experiences/download-free-pre-built-templates
- LibreOffice extensions/templates: https://extensions.libreoffice.org/
- Apache OpenOffice extensions/templates: https://www.openoffice.org/eo/extensions/index.html
- EXAV office sample files (DOCX/XLSX/PPTX, with per-file license and size): https://www.exav.org/viewer/examples/

Templates are obtained individually. Do not scrape a catalog or mirror its entire contents unless its terms and license expressly permit it.

## Format atlas

| Family | Main formats | Template formats |
|---|---|---|
| Word processing | DOCX, DOC, ODT, RTF, TXT, PDF, HTML, EPUB | DOTX, OTT |
| Spreadsheets | XLSX, XLS, ODS, CSV, TSV, FODS | XLTX, OTS |
| Presentations | PPTX, PPT, ODP, PPSX | POTX, OTP, FODP |
| Databases | ACCDB, MDB, ODB, SQL, DB | application-specific |
| Diagrams | VSDX, VSD, ODG, SVG, DRAWIO | application-specific |
| Email/calendar | EML, MSG, MBOX, ICS, VCF | application-specific |
| Publishing/notes | PUB, IDML, SLA, ONE, PDF | application-specific |
| Interchange/archive | XML, JSON, ZIP, PDF/A, PDF/UA | schemas and profiles |

## Content coverage
1. Word: business correspondence, reports, contracts, proposals, CVs, manuals, policies, forms, labels, mail merge, academic publishing and Persian/RTL layouts.
2. Excel: budgets, accounting, inventory, procurement, cash flow, project plans, Gantt, KPI dashboards, risk registers, timesheets, engineering calculators, pivot tables and data-cleaning examples.
3. PowerPoint: pitch decks, strategy, training, lectures, posters, reviews, demos, storyboards and infographics.
4. Access/Base: relational schemas, sample databases, queries, forms and reports.
5. Visio/Draw: flowcharts, BPMN, UML, ERD, network, electrical and architecture diagrams.
6. Outlook/OneNote/Publisher/Project: email, calendar, notes, brochures, newsletters and schedules.
7. Cross-cutting: fonts, themes, icons, macros, VBA, Office Scripts, LibreOffice Basic/Python, add-ins, accessibility and test fixtures.

## Download and package
Run:
```bash
python tools/office_resources.py --manifest resources/office/manifest.json --output build/office-vault
```
Only manifest entries with a verified `direct_url` are downloaded. The tool writes SHA-256 checksums, a download report and a ZIP archive. Catalog pages are listed but not crawled. Use `--dry-run` to preview. The initial manifest intentionally has no guessed direct binary URLs; add direct links only after validating their target, license and checksum.

## Storage and size policy
- Keep the manifest, documentation, scripts and license/provenance metadata in Git.
- Put bulk installers, template collections and generated archives in GitHub Releases, Git LFS, or external object storage—not ordinary Git history.
- Commit a small, license-compatible starter set of original/CC0 fixtures only after validation.
- Record original URL, retrieval date, version, byte size, SHA-256, license, author and redistribution permission for every payload.
- Estimate actual storage from the downloader report; catalog pages alone have no meaningful payload size.

## Acceptance checklist
- [ ] Every downloadable asset has a verified direct URL and license.
- [ ] SHA-256 recorded; archive integrity checked.
- [ ] No vendor installer or restricted template redistributed without permission.
- [ ] DOCX/XLSX/PPTX and ODT/ODS/ODP fixtures open in at least two engines.
- [ ] Persian/RTL rendering, fonts, formulas, charts, links and accessibility checked.
- [ ] Archive reproducibility and extraction path safety tested.
- [ ] Actual compressed/uncompressed sizes reported from downloaded bytes.
