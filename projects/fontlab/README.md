# EKTA FontLab

**Status:** IMPLEMENTED — offline CLI intake, source governance and chat-independent handoff. Full product completion remains staged.  
**Profile:** Hybrid acquisition / offline-first operation / all scripts / basic AI assistance  
**Knowledge authority:** [Typography & Type Engineering Atlas](../../docs/TYPE_ATLAS/README.md)  
**Flagship consumer:** [Vazir Next](../../docs/TYPE_ATLAS/VAZIR_NEXT/README.md)

FontLab coordinates font source discovery, provenance, licensing, local inventory, metadata inspection, build pipelines, shaping/rendering adapters, QA evidence and distribution records. It does not replace specialist font editors or typography standards.

## Implemented commands

- `ekta-fontlab doctor`
- `ekta-fontlab init-db PATH`
- `ekta-fontlab inventory PATH [--output JSON] [--db SQLITE] [--max-file-mb N]`
- `ekta-fontlab sources validate [MANIFEST]`\n- `ekta-fontlab build SOURCE --output-dir DIR [--format ttf|otf|variable]`\n- `ekta-fontlab qa FONT [--profile universal|googlefonts]`

The inventory is local-only, hashes files using streaming SHA-256, accepts a single file or recursive directory, skips symlinks in recursive scans, limits optional metadata parsing for oversized files, and stores inspection status and variable axes in SQLite. FontTools is optional. No remote download, Git clone, font installation, binary rewriting or automatic license approval occurs.\n\nOptional engine adapters are now implemented: `.[build]` installs Fontmake for UFO/Designspace compilation; `.[qa]` installs FontBakery. Adapters use argument arrays (no shell), enforce timeouts, capture logs and record SHA-256 for generated artifacts. Missing optional tools fail with an explicit diagnostic; no tool is installed automatically. Example: `python -m pip install -e ".[dev,fonts,build,qa]"`, then `ekta-fontlab build ./sources/Example.ufo --output-dir ./var/build --format ttf` and `ekta-fontlab qa ./var/build/master_ttf/Example.ttf`.

The source validator checks a machine-readable JSON registry, duplicate IDs, HTTPS URLs and license-state/evidence consistency. Three build/QA engine repositories are pinned to immutable commits with exact upstream license-file evidence. The remaining 12 catalog entries are unpinned and unreviewed. Missing immutable revisions and unverified licenses are warnings, not approvals.

## Quick start

Python 3.11+:

```bash
python -m venv .venv
# Linux/macOS: . .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install -e ".[dev,fonts]"
ekta-fontlab doctor
ekta-fontlab sources validate sources.lock.json
ekta-fontlab init-db ./var/fontlab.sqlite3
ekta-fontlab inventory ./resources/typography/fonts --output ./var/inventory.json --db ./var/fontlab.sqlite3
pytest -q
```

## Operating documents

- [Continuity and handoff](CONTINUITY_AND_HANDOFF.md)
- [Chat session archive](CHAT_SESSION_ARCHIVE_2026-12-19.md) — structured archive, not verbatim transcript
- [Autonomy and operating contract](AUTONOMY_AND_OPERATING_CONTRACT.md)
- [Completion matrix](COMPLETION_MATRIX.md)
- [Test matrix](TEST_MATRIX.md)
- [Progress ledger](PROGRESS.md)
- [Architecture](ARCHITECTURE.md)
- [Data model](DATA_MODEL.md)
- [Source catalog](SOURCE_REGISTER.yml)
- [Machine-readable source/license registry](sources.lock.json)
- [Offline synchronization policy](OFFLINE_SYNC.md)
- [Build and test plan](BUILD_AND_TEST.md)
- [Research register](RESEARCH_REGISTER.md)
- [Roadmap](ROADMAP.md)

## Safety and maturity

Imported code is never auto-executed and fonts are never auto-installed. Redistribution requires explicit license evidence. A valid source registry is not the same as a pinned source checkout or an approved license. A successful inventory is not proof of correct shaping/rendering. Planned engines and UI must remain marked PLANNED until implemented and tested.
