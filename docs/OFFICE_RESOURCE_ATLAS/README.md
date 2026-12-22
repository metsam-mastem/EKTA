# EKTA Office Resource Vault

**Status:** compact, style-curated resource catalog. See [Curated Pro Collection](./CURATED_PRO_COLLECTION.md) and the [machine-readable manifest](../../resources/office/manifest.json).

## Selection rules

- Nine visual styles, exactly three distinct candidate assets per style (27 candidates total).
- No more than 10 assets in any functional topic.
- Remove duplicates and reject broken, unsafe, obsolete, uneditable or unclear-license files.
- Discovery pages are not direct download URLs. Only exact, individually verified `direct_url` entries are downloaded.

## Preferred office software

| Product | Official source | Use |
|---|---|---|
| LibreOffice | https://www.libreoffice.org/download/ | Primary open-format suite; Writer, Calc, Impress, Draw, Base, Math |
| ONLYOFFICE Desktop Editors | https://www.onlyoffice.com/download-desktop | Additional DOCX/XLSX/PPTX compatibility testing |
| Microsoft 365 / Office | https://www.microsoft.com/microsoft-365 | Reference compatibility target; proprietary licensed installation |

Apache OpenOffice is not part of this compact preferred shortlist. This is a scope and maintenance choice, not a claim that the software is defective.

## Approved template discovery portals

- Word: https://word.cloud.microsoft/create/en/templates/
- Word business templates: https://word.cloud.microsoft/create/en/business-templates/
- Excel: https://excel.cloud.microsoft/create/en/templates/
- PowerPoint: https://powerpoint.cloud.microsoft/create/en/templates/
- Microsoft Create: https://create.microsoft.com/
- LibreOffice templates/extensions: https://extensions.libreoffice.org/
- LibreOffice template manager: https://help.libreoffice.org/latest/en-US/text/shared/guide/template_manager.html

Each asset needs its own license and file-level review. Do not scrape catalogs or mirror assets without permission.

## Formats

| Family | Preferred editable formats |
|---|---|
| Documents | DOCX, ODT, DOTX, OTT |
| Spreadsheets | XLSX, ODS, XLTX, OTS, CSV |
| Presentations | PPTX, ODP, POTX, OTP |
| Databases | ACCDB, ODB, SQL, SQLite |
| Diagrams | VSDX, ODG, SVG, DRAWIO |
| Interchange | PDF/A, PDF/UA, XML, JSON, CSV |

## Download and package

```bash
python tools/office_resources.py --manifest resources/office/manifest.json --output build/office-vault --dry-run
python tools/office_resources.py --manifest resources/office/manifest.json --output build/office-vault
```

The downloader processes only entries with a verified `direct_url`. It does not crawl catalog pages, execute installers, or extract downloaded archives. It produces a report, SHA-256 list and ZIP archive.

## Current status

The curated manifest currently contains **27 discovery candidates and 0 verified direct binary URLs**. This means the list has been organized and deduplicated, but no asset payload is yet approved for automated download. Actual downloaded and compressed sizes remain **0 bytes** until exact files and licenses are verified.

## QA gate

- [ ] Exact file URL and source page verified.
- [ ] License and storage/redistribution rights recorded.
- [ ] File opens and is editable in its target suite.
- [ ] Representative cross-suite open/export test passes.
- [ ] Persian/RTL, fonts, page breaks, formulas, charts and slide masters checked as applicable.
- [ ] File scanned; archive integrity checked; SHA-256 recorded.
- [ ] Actual uncompressed and compressed sizes measured.
