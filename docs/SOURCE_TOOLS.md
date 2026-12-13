# Local Source Tools

This implementation brings selected local-first capabilities from the supplied source archives into EKTA's existing Python runtime.

## Included capabilities

- ZIP inspection without extraction: SHA-256, file/extension inventory, license-file discovery, unsafe path detection and likely-secret detection.
- Local Git activity: branch, HEAD, tracked files, working-tree changes, language counts and 3-/30-day commit windows. It uses local Git metadata only.
- Dataset curation: deterministic token-set deduplication and reproducible instruction/validation splitting.
- Project path validation: rejects absolute paths, parent traversal and symlink traversal.

## Source adaptation

- GitDash: local commit-window dashboard metrics and weighted activity score; remote GitHub client and model-based summaries are intentionally excluded.
- AIDE: ordered deduplication and reproducible SFT-style train/validation splitting; Hugging Face collection, remote model calls and dataset downloads are excluded.
- Vibe: project-relative file operations; unsafe path behavior is replaced with strict path validation. The supplied Vibe archive did not include a standalone license, so its code is not copied.
- MatClaw: container isolation and least-privilege mount concepts inform the safety boundary; messenger/provider integrations and automatic arbitrary execution are excluded. The archive's Apache-2.0 notice must accompany any later copied code.
- MatOS: its asset/workflow concepts were reviewed only. Its PolyForm Noncommercial license prevents treating its implementation as a freely reusable commercial component.

## Workbench interface and API

Open the local page at `/source-tools` from the EKTA Workbench. It provides ZIP upload and inspection, local Git activity, text deduplication and deterministic train/validation splitting. Uploaded archives are stored under `.ekta/source-inbox/`; they are not extracted. The API is loopback-only, rejects cross-origin requests, enforces a 50 MiB upload cap and refuses symlinked inbox directories.

## Usage

Install the EKTA package in editable mode, then run:

```bash
ekta-sources inspect-archive ./source.zip
ekta-sources repo-activity ./local-repository
ekta-sources deduplicate-jsonl ./records.jsonl --threshold 1.0
```

The JSONL curation command accepts either JSON strings or objects with a `text` field.

## Boundaries

All operations are local. No network calls, remote Git commands, model-provider calls, archive extraction, project writes or arbitrary code execution are performed. The ZIP inspector reports likely secrets but is not a complete secret scanner. The Git activity score is a productivity signal, not a quality measure.
