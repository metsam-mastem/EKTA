# TTCPE Engine Contract

## CLI

```bash
SOURCE_DATE_EPOCH=1735689600 python tools/telegram_theme/build_package.py --manifest PATH --output DIR [--force]
```

Exit codes:
- 0: package generated;
- 2: invalid manifest or invalid argument;
- 3: output exists and `--force` was not supplied;
- 4: I/O or packaging error.

## Manifest schema (v1)

Required fields:
- `schema_version`: integer 1;
- `theme_name`: non-empty string;
- `channel_name`: non-empty string;
- `version`: semantic-like version string;
- `colors`: object of HEX colors;
- `theme_keys`: object mapping Telegram theme key strings to color tokens;
- `post_title`, `post_body`: strings.

Optional: `description`, `tags`.

The sample manifest is the executable reference. Unknown keys are preserved in source but are not rendered. Theme key support must be verified against the target Telegram Android build.

## Output layout

```text
OUTPUT/
├── theme/<normalized-name>.attheme
├── channel/post.md
├── preview/index.html
├── package-manifest.json
└── <normalized-name>-<version>.zip
```

The package manifest lists generated file paths and SHA-256 hashes. The manifest does not hash itself or the ZIP to avoid recursive hashing. ZIP entries are sorted and use normalized timestamps, permissions and compression settings. `SOURCE_DATE_EPOCH` controls the UTC timestamp; if omitted, the fixed ZIP-compatible epoch `315532800` (1980-01-01T00:00:00Z) is used. Values below `315532800` and non-integer values are rejected. Identical source manifests, engine versions and timestamp settings produce byte-identical ZIP archives.

## Safety

- Output directory must not be a symlink.
- Existing output directory is rejected unless `--force`.
- `--force` replaces only files inside the selected output directory; use a dedicated build directory.
- No network, Telegram token, publishing call or hidden telemetry.
- Candidate theme output is not represented as client-validated until an import test is recorded.
