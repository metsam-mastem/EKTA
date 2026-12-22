# Nerdy Rainbow Space Sticker Pack

A playful EKTA visual asset pack remixing four cues — 🤓 nerdy curiosity, 🌈 rainbow optimism, 🚀 space exploration and 👽 friendly extraterrestrials.

## Repository assets
- `stickers.svg` — editable, scalable vector sticker sheet with 12 original sticker illustrations.
- `../../../../tools/stickers/render_sticker_sheet.py` — reproducible PNG renderer.
- `../../../../.github/workflows/export-sticker-sheet.yml` — on-demand GitHub Actions export workflow.

## Visual inventory
1. Alien reader
2. Rocket pilot
3. Winking rainbow alien
4. UFO visitor
5. Rainbow hug
6. Cosmic cool alien
7. Astronaut alien
8. Heart alien
9. Thinking alien
10. Star-glasses alien
11. GOOD VIBES
12. DREAM BIG

## Render locally
Install Python 3 and CairoSVG, then run from the repository root:

```bash
python -m pip install cairosvg
python tools/stickers/render_sticker_sheet.py
```

The default output is `dist/nerdy-rainbow-space-stickers.png` at 2400 px wide. Choose another width with `--width 3200`, for example.

## Render on GitHub
Open **Actions → Export sticker sheet → Run workflow**. The resulting PNG is attached to the workflow run as an artifact for 30 days.

## Design notes
- Palette: lime green, rainbow spectrum, violet, sky blue, warm yellow and pink.
- Motifs: oversized nerd glasses, friendly alien faces, rockets, UFOs, stars and hearts.
- Intended use: EKTA demos, workshop notes, playful UI decoration and personal sticker experiments.

## Provenance and scope
The vector artwork is an original editable interpretation of the requested theme. It is not a third-party sticker pack. The raster preview created in the original chat session was not available as a transferable binary asset through the connected GitHub interface; this repository therefore keeps the editable SVG as the source of truth and provides a reproducible PNG export path.
