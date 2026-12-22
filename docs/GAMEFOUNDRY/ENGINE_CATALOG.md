# GameFoundry Engine & Tool Atlas
**Registry source:** `registry/gamefoundry/engines.json`

## Engine families
| Family | Candidates | Typical use |
|---|---|---|
| Full 2D/3D engines | Godot, Unity, Unreal Engine, Defold, Cocos Creator, O3DE, Stride | visual editor, scene systems, physics, animation and multi-platform packaging |
| Code-first engines | Bevy, raylib, SDL, MonoGame, LÖVE, libGDX | custom gameplay systems and native code workflows |
| Web 2D | Phaser, PixiJS, melonJS, Kaboom.js | browser-first 2D games |
| Web 3D | Babylon.js, Three.js, PlayCanvas | interactive 3D and WebGL/WebGPU experiences |
| No/low-code | GDevelop, Construct | rapid prototypes and event-driven authoring |
| Narrative / RPG | Ren'Py, RPG Maker | visual novels and RPG-oriented workflows |
| Fantasy console / retro | TIC-80, PICO-8, SGDK | constrained retro games; some products are proprietary |
| Creation & support | Blender, Tiled, LDtk, Aseprite, LibreSprite, Krita, Audacity, LMMS, Reaper, FFmpeg | assets, levels, animation, audio and packaging |

The catalog is intentionally broader than the set of supported EKTA adapters. A listing is not an endorsement, compatibility promise, or installation record.

## Selection guide
- Lightweight web 2D: start with Phaser; use PixiJS only when custom scene/game systems are justified.
- Browser 3D: Babylon.js for a more complete engine; Three.js for a rendering library with custom architecture.
- General-purpose 2D/3D and visual authoring: evaluate Godot first.
- Lightweight cross-platform 2D/mobile: evaluate Defold.
- High-end 3D and commercial production: evaluate Unreal or Unity after reviewing hardware, export targets, licensing and storage costs.
- Rust/ECS experimentation: Bevy.
- Console-like 16-bit ROM: SGDK is a distinct hardware-targeted toolchain; it is not a browser game engine.
- Narrative games: Ren'Py; RPG-specific workflow: RPG Maker.
- Art pipeline: Blender + Krita/LibreSprite + Tiled/LDtk + FFmpeg/Audacity as required.

## Important distinctions
- Phaser is a 2D game framework, not a full 3D engine.
- PixiJS is primarily a renderer; gameplay systems and physics are assembled separately.
- Three.js is a 3D library; it does not supply a complete game editor/workflow by itself.
- Babylon.js is a more integrated web 3D engine.
- Blender is a content-creation suite, not a game runtime.
- FFmpeg is a media processing tool, not a game engine.
- SGDK targets Mega Drive/Genesis ROM development; HTML Canvas is not equivalent hardware execution.
- Proprietary products and SDKs must be labeled as such and never mirrored into EKTA without redistribution rights.

## Sources
Each registry entry links to an official project or documentation site. Before installation, confirm current release, supported OS, architecture, license, export modules, download size and third-party dependency requirements. Record a retrieval date and SHA-256 for each acquired package.
