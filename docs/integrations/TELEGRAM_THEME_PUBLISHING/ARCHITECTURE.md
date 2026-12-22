# TTCPE Architecture

## Context

TTCPE is a local deterministic asset-generation subsystem. It does not replace the existing Telegram Connector or ESPC.

```mermaid
flowchart TD
  A[Brand / Channel Manifest] --> B[Manifest Validator]
  B --> C[Theme Renderer]
  B --> D[Post Template Renderer]
  C --> E[Candidate .attheme]
  D --> F[Markdown Post]
  D --> G[Standalone HTML Preview]
  E --> H[Package Assembler]
  F --> H
  G --> H
  H --> I[SHA-256 Manifest + ZIP]
  I --> J[Human Review]
  J --> K[Manual Telegram Theme Import]
  J --> L[Optional Approved ESPC Publish]
```

## Components

| Component | Responsibility | Side effects |
|---|---|---|
| JSON manifest | Brand tokens, theme keys, channel metadata | None |
| Validator | Required fields, HEX colors, key syntax, output path safety | None |
| Theme renderer | Candidate key/value theme file | Local file write |
| Content renderer | Markdown post starter and HTML preview | Local file write |
| Package assembler | Hashes, manifest and ZIP | Local file write |
| Human review | Visual and device compatibility review | None |
| ESPC connector | Approved Bot API transport | External send, approval required |

## Data flow and trust boundaries

- Manifest input is untrusted until validated.
- Generator has no network access and no credential access.
- Output files are derived artifacts; source manifest remains unchanged.
- Theme import is a user-controlled client action.
- Any external post is a separately approved side effect via ESPC.
- Generated HTML is static and self-contained; no remote assets or JavaScript are required.

## Design constraints

- Python standard library only.
- Deterministic ordering for keys and manifest entries.
- No overwrites unless `--force` is explicitly supplied.
- ZIP entries are relative and cannot escape the output root.
- SHA-256 is computed after generation.
- No changes to canonical encyclopedia or social connector records are performed by the generator.
