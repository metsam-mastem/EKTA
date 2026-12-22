# Ganjoor extraction guide

## Pipeline
1. Run scripts/download_ganjoor_zips.py.
2. Review ganjoor_direct_zips/download_manifest.json.
3. Run scripts/parse_zips_to_sources.py.
4. Review the generated catalog and audit report.
5. Check upstream licenses and attribution obligations before redistribution.

## Non-destructive requirements
- Do not delete or overwrite pre-existing EKTA files.
- Keep acquired material inside sources/ganjoor_ingestion/.
- Preserve source repository identity and source-relative paths.
- Use SHA-256 to detect byte-identical files; retain every source occurrence and record duplicate relationships.
- A hash match proves byte identity, not semantic equivalence.
- Do not infer canonical poems from file hashes alone.
- Review archive size and licensing before committing large ZIPs or generated databases.

## Output layout
- ganjoor_direct_zips/: downloaded archives and download manifest.
- sources/repos/<owner>__<repo>/: extracted repository files.
- sources/data/<owner>__<repo>/: mirrored data-classified files.
- sources/audit/: machine-readable audit.
- sources/CATALOG.md: human-readable catalog.

The supplied specification names schema.sql and build_ganjoor_omni.py but does not include their source contents. They are not represented as implemented in this package.
