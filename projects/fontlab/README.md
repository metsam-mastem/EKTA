# EKTA FontLab

**Status:** full-stack local-first implementation in active validation; release gates remain evidence-based.  
**Knowledge authority:** [Typography & Type Engineering Atlas](../../docs/TYPE_ATLAS/README.md)  
**Flagship consumer:** [Vazir Next](../../docs/TYPE_ATLAS/VAZIR_NEXT/README.md)

FontLab coordinates local font inventory, metadata, source provenance, build, shaping, rasterization, QA and offline workflows. It uses replaceable specialist engines rather than reimplementing font technology.

## Commands

- `ekta-fontlab doctor`
- `ekta-fontlab init-db PATH`
- `ekta-fontlab inventory PATH [--output JSON] [--db SQLITE] [--max-file-mb N]`
- `ekta-fontlab sources validate [MANIFEST]`
- `ekta-fontlab sources fetch REPOSITORY REVISION --sha256 HASH --destination DIR`
- `ekta-fontlab build SOURCE --output-dir DIR [--format ttf|otf|variable]`
- `ekta-fontlab qa FONT [--profile universal|googlefonts]`
- `ekta-fontlab fontforge SOURCE OUTPUT`
- `ekta-fontlab shape FONT TEXT [--direction ltr|rtl|ttb|btt] [--script TAG] [--language TAG]`
- `ekta-fontlab render FONT TEXT [--pixel-size N]`
- `ekta-fontlab serve WORKSPACE [--host 127.0.0.1] [--port 8765]`
- `ekta-fontlab bundle --output PATH.zip`

## Quick start

Python 3.11+:

```bash
python -m venv .venv
# Linux/macOS: . .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install -e ".[dev,fonts,build,qa,shaping,rendering]"
ekta-fontlab doctor
ekta-fontlab sources validate sources.lock.json
ekta-fontlab init-db ./var/fontlab.sqlite3
ekta-fontlab inventory ./resources/typography/fonts --output ./var/inventory.json --db ./var/fontlab.sqlite3
ekta-fontlab build ./tests/fixtures/minimal.ufo --output-dir ./var/build --format ttf
ekta-fontlab shape ./var/build/master_ttf/EKTAFixture-Regular.ttf "A" --direction ltr --script Latn --language en
ekta-fontlab render ./var/build/master_ttf/EKTAFixture-Regular.ttf "A" --pixel-size 32
ekta-fontlab serve ./resources/typography/fonts
python -m pytest -q
```

## Source acquisition and security

Source fetching is explicit and checksum-gated. Only canonical GitHub repository URLs and full 40-character commit IDs are accepted. A SHA-256 digest is mandatory; mismatches abort before extraction. Archive traversal, symlinks, hardlinks, device files, excessive entry counts and oversized unpacked payloads are refused. Existing destinations are never overwritten. No imported code is automatically executed and no font is installed.

The local HTTP workbench binds to loopback only, serves no external assets, and limits inventory requests to the configured workspace. Parent traversal and symlink traversal are rejected. It exposes read-only health and inventory endpoints; it does not expose shell execution or file writes.

## Optional engines

- Fontmake: UFO / Designspace compilation.
- FontBakery: font QA profiles.
- FontForge: conversion adapter; the native FontForge application must be installed separately.
- HarfBuzz through uharfbuzz: shaping with explicit direction, script and language.
- FreeType through freetype-py: glyph bitmap inspection and rasterization.
- FontTools: metadata and table inspection.

Install optional extras explicitly. The CLI never installs engines automatically. The offline bundle command builds a wheelhouse and records wheel SHA-256 values; native tools such as FontForge are not bundled.

## Source and licensing policy

Pinned engine revisions and license evidence are recorded in `sources.lock.json` and `SOURCE_REGISTER.yml`. FontForge is marked RESTRICTED because its distribution includes GPL and component-specific licensing obligations. Font collections (Google Fonts, Noto, SIL) require per-font or per-family review; a repository-level license is not blanket permission to redistribute every font.

## Operating documents

- [Continuity and handoff](CONTINUITY_AND_HANDOFF.md)
- [Structured chat archive](CHAT_SESSION_ARCHIVE_2026-12-19.md) — not a verbatim transcript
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

