# EKTA GameFoundry
**Subsystem ID:** EKTA-GAMEFOUNDRY-0001  
**Version:** 0.1.1  
**Status:** FOUNDATION IMPLEMENTED; Browser Canvas static packaging available; external engine adapters NOT INSTALLED / NOT VALIDATED  
**Parent:** EKTA Media & Motion Foundry; shared EKTA runtime, registry, artifact store and orchestration.

## Mission
GameFoundry is EKTA's game-production subsystem: an engine/tool atlas, project workbench, adapter contract, safe toolchain doctor, playable-runtime launcher, build/test pipeline and delivery/evidence registry. It complements (does not replace) the existing `apps/ekta-world-retro/` game and `docs/EKTA_WORLD/RETRO_GAME/` production package.

## Current repository delivery
- `registry/gamefoundry/engines.json`: curated engine/framework/tool catalog with roles, source links, target profiles and local executable probes.
- `runtime/ekta_runtime/gamefoundry.py`: read-only catalog and local executable discovery CLI. It does not install, launch or execute an engine.
- `runtime/ekta_runtime/game_project.py`: static project-manifest and entry-point validator; it does not execute project code.
- `runtime/ekta_runtime/browser_canvas.py`: Browser Canvas static adapter with inspect and deterministic ZIP package operations; no project code execution.
- `tests/test_gamefoundry.py`, `tests/test_gamefoundry_sample.py`, `tests/test_game_project.py`, `tests/test_browser_canvas.py`: registry, sample, validator and adapter contract tests.
- `apps/gamefoundry/index.html`: offline-capable launcher/catalog view with a link to the existing playable EKTA World Retro game.
- `docs/GAMEFOUNDRY/`: architecture, engine selection, workflow, runtime and delivery documentation.
- `.github/workflows/gamefoundry.yml`: static validation on relevant changes.

## Start here
1. Open `apps/gamefoundry/index.html` in a browser for the local launcher.
2. Run `PYTHONPATH=runtime python -m ekta_runtime.gamefoundry list` to list catalog entries.
3. Run `PYTHONPATH=runtime python -m ekta_runtime.gamefoundry doctor` to detect known local executables. Detection is not a version check or a proof that a toolchain can build.
4. Validate the Canvas sample without running it: `PYTHONPATH=runtime python -m ekta_runtime.game_project apps/gamefoundry/samples/canvas-starter`.
5. Inspect the sample: `PYTHONPATH=runtime python -m ekta_runtime.browser_canvas inspect apps/gamefoundry/samples/canvas-starter`.
6. Package it: `PYTHONPATH=runtime python -m ekta_runtime.browser_canvas package apps/gamefoundry/samples/canvas-starter --output /tmp/ekta-canvas-starter.zip`.
7. Open `../ekta-world-retro/index.html` through the launcher to play the already committed offline browser game.

## Design rules
- **Catalog != installation.** Upstream source links and executable probes do not mean the engine is installed, downloaded, licensed for every use, or validated.
- **No bulk downloads.** Provision only the chosen engine and target toolchain, pin versions, record size/checksum/license and keep optional engines separate.
- **One project, one primary engine.** Cross-engine conversion is an explicit import/export operation, never implicit.
- **Existing EKTA services are reused.** Project identity, asset provenance, job orchestration, artifact storage, access policy and knowledge links remain shared platform services.
- **Safe by default.** Intake never runs project scripts. Future execution adapters must use allowlisted binaries, bounded environments, timeouts, resource limits and isolated working/output directories.
- **Offline-first.** Keep docs, catalog, launcher, tests and browser-native sample usable without a remote service. External engine binaries are provisioned separately.
- **Evidence before status.** Mark adapters DETECTED, INSTALLED, BUILD_VERIFIED or RUNTIME_VERIFIED only with corresponding evidence.

## Status vocabulary
| Status | Meaning |
|---|---|
| CATALOGED | Metadata and upstream references recorded |
| NOT_INSTALLED | No known executable found on PATH |
| DETECTED | Executable name found; version/build not verified |
| INSTALLED | Version and installation location verified |
| BUILD_VERIFIED | Pinned sample project built successfully |
| RUNTIME_VERIFIED | Target launch and smoke tests passed |
| BLOCKED | Required platform, license, toolchain or permission is missing |

## Scope boundary
This foundation does not download all engines, bundle proprietary SDKs, provide console SDK access, or claim Unity/Unreal/Godot/Bevy/Defold builds. It provides a usable launcher, curated catalog, safe discovery, a real browser game and a static Browser Canvas packaging path. The static package is not a compiled build and is not runtime verification.

## Executable starter
A zero-dependency browser-native Canvas starter is available at [apps/gamefoundry/samples/canvas-starter](../../apps/gamefoundry/samples/canvas-starter/index.html). It is an actual offline-playable sample, not a native engine adapter.
