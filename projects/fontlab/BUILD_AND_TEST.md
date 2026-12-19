# FontLab Build and Test Plan

**Document ID:** EKTA-FL-QA-0001  
**Status:** PROPOSED — CLI smoke tests implemented

## 1. Environment

- Python 3.11 or later.
- Core CLI uses Python standard library.
- Optional FontTools extra for OpenType / TrueType metadata inspection.
- Optional development extra: pytest.

## 2. Install

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e ".[dev,fonts]"
ekta-fontlab doctor
pytest
```

On Windows use `.venv\\Scripts\\Activate.ps1`.

## 3. Engine installation policy

Install FontForge, HarfBuzz, FreeType, fontmake, ufo2ft and FontBakery using platform-appropriate packages or pinned upstream releases. Record exact version and source. Do not claim the engine is available merely because its documentation is present.

## 4. Test layers

| Layer | Test | Acceptance |
|---|---|---|
| CLI | doctor, help, invalid paths | deterministic exit codes |
| Intake | recursive font discovery | supported extensions only |
| Integrity | SHA-256 | matches independent sha256sum / certutil |
| Metadata | family/style/cmap | parsed only when optional FontTools exists |
| Database | initialize and upsert | repeat run does not duplicate paths |
| Unicode | representative scripts | exact expected codepoint coverage |
| Shaping | HarfBuzz fixtures | expected glyph sequence / clusters |
| Rendering | FreeType reference images | reviewed visual diffs |
| OpenType | GSUB/GPOS features | feature-specific tests |
| Variable | axes and named instances | expected axis bounds and instances |
| QA | FontBakery | report and exceptions retained |
| Offline | network disabled | local commands still function |
| Rights | license provenance | no unreviewed artifact is redistributed |

## 5. Required script coverage

At minimum, test Latin, Greek, Cyrillic, Arabic, Hebrew, Devanagari, Bengali, Thai, Han, Hiragana, Katakana, Hangul and a complex-script sample. Add language-specific test strings rather than assuming one sample covers an entire script.

## 6. Persian / Arabic shaping cases

Keep dedicated fixtures for:
- joining forms and non-joining letters;
- ZWNJ / ZWJ;
- combining marks and mark positioning;
- ligatures and contextual alternates;
- mixed RTL/LTR text and punctuation;
- Persian, Arabic, Urdu and Kurdish-specific character usage;
- numeral systems and bidi isolates.

## 7. Evidence record

Every test report records: artifact SHA-256, source revision, command, operating system, Python version, engine versions, timestamp, result, logs and known limitations.

## 8. Current evidence

The initial CLI and schema are added in this branch. Automated execution of the test suite and platform-specific integration tests must be recorded separately; do not infer a PASS from code creation.
