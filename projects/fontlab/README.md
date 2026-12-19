# EKTA FontLab

**Status:** IMPLEMENTED — documentation and minimal local CLI foundation  
**Profile:** Hybrid acquisition / offline-first operation / all scripts / basic automation  
**Parent knowledge authority:** [Typography & Type Engineering Atlas](../../docs/TYPE_ATLAS/README.md)  
**Flagship consumer project:** [Vazir Next](../../docs/TYPE_ATLAS/VAZIR_NEXT/README.md)

FontLab is EKTA's local-first font engineering workbench. It coordinates source discovery, provenance, license review, font inventory, metadata inspection, build pipelines, shaping/rendering adapters, QA evidence and distribution records. It does not replace the parent typography atlas or third-party font editors and engines.

## Scope

- Discover and register font-engineering upstreams.
- Import local font files without executing them.
- Record SHA-256, file size, detected format and optional FontTools metadata.
- Keep source provenance, exact revisions and license review separate from technical compatibility.
- Provide reproducible offline build and test workflows.
- Integrate specialist engines through replaceable adapters.
- Preserve canonical knowledge in Git; treat SQLite indexes and generated reports as rebuildable projections.

## Current implementation boundary

The initial Python CLI provides:
- `ekta-fontlab doctor`
- `ekta-fontlab inventory PATH [--output FILE] [--db SQLITE]`
- `ekta-fontlab init-db SQLITE`

FontTools metadata extraction is optional. If FontTools is unavailable, the inventory still records file identity, size, extension and SHA-256. No remote download, Git clone, font installation, binary rewriting, or automatic license approval is performed by this CLI.

## Quick start

Python 3.11+:

```bash
python -m venv .venv
# Linux/macOS
. .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1

pip install -e ".[dev]"
ekta-fontlab doctor
ekta-fontlab init-db ./var/fontlab.sqlite3
ekta-fontlab inventory ./resources/typography/fonts --output ./var/inventory.json --db ./var/fontlab.sqlite3
```

Install FontTools metadata support:

```bash
pip install -e ".[fonts]"
```

## Navigation

- [Architecture](ARCHITECTURE.md)
- [Data model](DATA_MODEL.md)
- [Source register](SOURCE_REGISTER.yml)
- [Offline and synchronization policy](OFFLINE_SYNC.md)
- [Build and test plan](BUILD_AND_TEST.md)
- [Research register](RESEARCH_REGISTER.md)
- [Roadmap and acceptance](ROADMAP.md)

## Status vocabulary

Use `PROPOSED`, `RESEARCHED`, `IMPLEMENTED`, `VALIDATED`, `NOT_RUN`, and `BLOCKED`. A planned adapter is not an implemented adapter; an inventory record is not a license grant; a successful parser run is not proof of correct shaping or rendering.
