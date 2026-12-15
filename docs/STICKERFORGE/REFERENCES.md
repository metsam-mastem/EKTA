# StickerForge References and Knowledge Base

Checked-in references are starting points, not a claim that every external requirement is frozen. Re-check current specifications before release.

## Official platform documentation

- Telegram Stickers: https://core.telegram.org/stickers
- Telegram Bot API: https://core.telegram.org/bots/api
- WhatsApp sticker overview: https://developers.facebook.com/docs/whatsapp/
- Android Input Method Framework: https://developer.android.com/develop/ui/views/touch-and-input/creating-input-method
- Apple App Extensions / keyboard: https://developer.apple.com/documentation/uikit/keyboards_and_input
- Apple App Store Review Guidelines: https://developer.apple.com/app-store/review/guidelines/
- Instagram publishing: https://developers.facebook.com/docs/instagram-platform/
- Discord emoji/sticker developer docs: https://discord.com/developers/docs/resources/emoji

## Open-source building blocks

- Pillow (PIL): https://github.com/python-pillow/Pillow — raster decode, transforms, compositing.
- CairoSVG: https://github.com/Kozea/CairoSVG — SVG to raster rendering.
- ReportLab: https://github.com/MrBitBucket/reportlab — PDF generation.
- rembg: https://github.com/danielgatis/rembg — optional background-removal adapter candidate; not bundled or invoked.
- Inkscape: https://inkscape.org/ — vector authoring and conversion.
- potrace: https://potrace.sourceforge.net/ — bitmap-to-vector tracing candidate.
- OpenRaster: https://www.openraster.org/ — layered raster interchange format.

## Image and typography knowledge

Research topics to curate as versioned encyclopedia records: alpha compositing and premultiplied alpha; color spaces (sRGB/Display-P3/CMYK); raster/vector trade-offs; Bézier paths; silhouette and contour design; stroke expansion and cutlines; perceptual scaling; typography at small sizes; anti-aliasing; dithering and palette quantization; ICC profiles; bleed, trim, safe area and print resolution; animation frame timing; accessibility and contrast.

## Licensing and provenance

- Pillow: HPND; CairoSVG: LGPL-3.0-or-later; ReportLab: BSD-style (verify exact release metadata).
- Each imported asset retains per-item provenance and permission status. External fonts, model weights, datasets and generated outputs require independent license review.
- Do not redistribute an open-source library or model solely because its source code is public; comply with its license and model/data terms.
