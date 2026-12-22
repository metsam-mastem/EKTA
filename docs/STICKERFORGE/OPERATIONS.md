# StickerForge Operations

## CLI

```bash
python tools/stickers/stickerforge.py --help
python tools/stickers/stickerforge.py init work/demo --name "Demo"
python tools/stickers/stickerforge.py add work/demo ./input.png --title "Wave" --creator "Author" --permission "owned"
python tools/stickers/stickerforge.py build work/demo --out dist/demo --targets all
```

Targets may be `all`, `telegram`, `whatsapp`, `social`, `print`, or a comma-separated subset. The input must be a decodable raster image. Keep the original master files and source license evidence.

## Offline installation

Install dependencies once from a trusted package cache or wheelhouse, then run offline. The CLI itself does not access the network. For fully air-gapped deployment, mirror pinned wheels and record hashes in the deployment bill of materials.

## Troubleshooting

- Pillow import error: install `tools/stickers/requirements.txt`.
- ReportLab import error: install requirements before requesting the print target.
- Oversized WebP: simplify artwork, reduce colors/texture, or review export settings; the tool warns but does not silently destroy detail.
- Missing source: restore the original asset or correct the relative path in `pack.json`.
- Print scale: PDF uses A4 layout; confirm printer scaling is 100% and proof one page before production.

## Manual publishing

Telegram: use official @Stickers workflow and follow its current pack setup/validation.
WhatsApp: import via a compatible sticker-pack app or implement the official platform-specific integration. This repository does not sideload an app.
Keyboards: keyboard/IME support requires a dedicated Android IME or iOS keyboard extension and platform review; PNG/WebP exports alone cannot register stickers.
