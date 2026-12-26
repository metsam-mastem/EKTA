# GameFoundry Delivery, Quality and Acceptance
**ID:** EKTA-GAMEFOUNDRY-QA-0001

## Delivery bundle
Every distributable game release should include:
- versioned game manifest and engine/toolchain versions;
- native project source or approved source archive;
- target package(s) and SHA-256 checksums;
- dependency inventory / SBOM and license notices;
- asset provenance ledger and redistribution permissions;
- build logs, test reports and performance profile;
- platform compatibility matrix and known limitations;
- changelog, release notes, rollback instructions and artifact lineage.

## Test pyramid
1. **Schema/registry:** manifest, asset references, adapter descriptors and license metadata.
2. **Static analysis:** source lint, dependency scan, secret scan, archive safety and prohibited network/dependency checks.
3. **Unit tests:** deterministic gameplay logic, math, state machines, save migration and serialization.
4. **Integration:** engine import, resource loading, scene transitions, input, audio and build export.
5. **Runtime smoke:** launch, title/menu, core interaction, pause/resume, save/load, exit and crash-free run.
6. **Gameplay acceptance:** complete representative levels, difficulty/progression, boss/ending and edge cases.
7. **Performance:** frame-time p50/p95/p99, memory, load time, dropped frames, GPU/CPU where measurable.
8. **Accessibility:** keyboard, remapping, touch targets, gamepad, contrast, captions, text scaling and reduced motion.
9. **Release security:** package contents, signatures/checksums, permissions, dependency/license review and clean-machine launch.

## Target matrix
| Target | Minimum evidence |
|---|---|
| Web | supported browsers, console/network audit, offline mode, keyboard/touch/gamepad |
| PWA | install, offline reload, cache update and rollback |
| Desktop | clean OS install, input/audio, file permissions, update/uninstall |
| Android | APK/AAB inspection, install, lifecycle, orientation, touch/controller and low-memory behavior |
| iOS | signing/provisioning, lifecycle, touch, device matrix and store policy |
| Console | authorized SDK/export path, certification constraints and target hardware evidence |
| Retro ROM | emulator plus hardware test where possible, region/video mode, input, audio and checksum |

## Performance interpretation
Average FPS alone hides spikes. Capture frame-time percentiles and dropped-frame counts. Define target budgets before optimization and profile representative scenes. Optimize only against measured bottlenecks.

## Release blockers
- unlicensed or untraceable assets/code/audio;
- missing required source attribution or notices;
- reproducible crash or data-loss bug;
- build not reproducible from pinned inputs;
- failed target install/launch;
- unbounded network or filesystem behavior;
- no rollback path for updates;
- release claims without matching evidence.

## Status reporting
Use PASS, FAIL, NOT RUN, BLOCKED or NOT APPLICABLE. Attach exact commit, platform, OS/browser, engine version, toolchain version, test command, date and logs. A static source test does not prove a game plays correctly.
