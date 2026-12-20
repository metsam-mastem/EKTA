# FontLab Build and Test

## Requirements

- Python 3.11+
- Core: Python standard library only
- Optional metadata: FontTools
- Development: pytest

## Install and smoke tests

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[dev,fonts,build,qa]"
ekta-fontlab doctor
ekta-fontlab sources validate sources.lock.json
ekta-fontlab --help
ekta-fontlab build ./sources/Example.ufo --output-dir ./var/build --format ttf\nekta-fontlab qa ./var/build/master_ttf/Example.ttf\npytest -q
```

## Local intake

```bash
ekta-fontlab inventory /path/to/font-or-directory --output ./var/inventory.json --db ./var/fontlab.sqlite3 --max-file-mb 128
```

The size limit applies to optional metadata parsing; files are still hashed and inventoried. Recursive scans skip symbolic links. The current CLI does not install fonts, download sources or execute imported code. Build and QA adapters are optional and invoke Fontmake / FontBakery without a shell, with explicit timeouts and captured output. Replace the example paths with a reviewed local UFO or Designspace project. A successful process exit is not a substitute for checking artifact contents and the QA report.

## Source governance

```bash
ekta-fontlab sources validate sources.lock.json
```

The source registry is an intake catalog, not a fully locked dependency file. Current entries intentionally have no pinned revision and remain UNREVIEWED for license status. Validation reports these as warnings. A source may be called verified-open only when license evidence is recorded.

## Test layers

| Layer | Acceptance |
|---|---|
| CLI | stable commands and exit codes |
| Intake | supported extensions, single file and directory |
| Integrity | SHA-256 matches independent implementation |
| Metadata | graceful optional dependency and malformed-file handling |
| Database | additive migration and idempotent upsert |
| Source governance | duplicate, URL, state and evidence validation |
| Unicode | script-specific cmap fixtures |
| Shaping | HarfBuzz expected glyph sequence and clusters |
| Rendering | FreeType golden images and reviewed diffs |
| Offline | local commands work without network |
| Rights | no redistribution without reviewed license evidence |

## Required script test plan

Latin, Greek, Cyrillic, Arabic, Hebrew, Devanagari, Bengali, Thai, Han, Hiragana, Katakana, Hangul and representative complex scripts. Persian/Arabic fixtures must include joining, ZWNJ/ZWJ, combining marks, contextual substitutions, RTL/LTR mixtures, punctuation and numeral systems.

## Evidence policy

Record exact commit, OS, Python and engine versions, command, fixture hashes, timestamp, test result and logs. A test definition is NOT a passing test. Do not mark an integration VALIDATED until it has run with evidence.
