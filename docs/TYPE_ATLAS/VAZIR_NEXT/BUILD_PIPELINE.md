# Reproducible Build Pipeline

## Canonical source
Editable outlines and designspace files are the source of truth. Compiled OTF/TTF/WOFF2 are generated artifacts. Choose one canonical editor format (UFO or native Glyphs source) through an architecture decision before importing outlines.

## Toolchain
Glyphs or RoboFont; fontTools; ufo2ft; fontmake; HarfBuzz; FontBakery; WOFF2 encoder; Python regression harness. Pin exact versions before release.

## Proposed layout
- source/persian
- source/latin-text
- source/latin-display
- source/mono
- source/shared
- source/designspace
- source/glyph-data
- build/scripts and build/config
- tests/corpus, tests/shaping, tests/rendering, tests/metadata
- specimens and licenses

## Stages
1. Verify source revision, licenses and hashes.
2. Validate glyph names, Unicode mapping, components, anchors and compatible masters.
3. Compile static OTF/TTF.
4. Build variable fonts; inspect fvar, avar, STAT and name tables.
5. Run HarfBuzz corpus for fa, ar, en and mixed-direction text.
6. Run FontBakery and custom coverage/metadata checks.
7. Generate WOFF2 and specimens.
8. Compare visual regression renders against approved baselines.
9. Record checksums, source commit, tool versions and provenance.

## Reproducibility
Record source commit, hashes, tool versions, build command, environment and licenses. Cache dependencies and upstream sources for offline builds. Commands and scripts are not advertised as runnable until implemented and tested.
