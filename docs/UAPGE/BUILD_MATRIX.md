# UAPGE — Build Compatibility Matrix

**Document ID:** EKTA-MATRIX-UAPGE-BUILD-0001  
**Version:** 0.1.0  
**Status:** PROPOSED; target matrix only

| Target | Expected route | Host/toolchain boundary | Current evidence |
|---|---|---|---|
| Web / HTML | Static web adapter | Any host capable of filesystem operations | Prior prototype output created; EKTA integration NOT RUN |
| PWA | Web adapter + manifest/service worker validation | Any host; installability/runtime checks require browser | Prior prototype scaffold created; browser validation NOT RUN |
| Android APK | UAPGE route planner → JAF adapter → Gradle/Android SDK | Compatible JDK, Android SDK and Gradle wrapper; native host/device validation | Android project scaffold previously created; APK compilation BLOCKED in prior environment |
| Windows EXE | Windows desktop adapter (framework-specific) | Windows-compatible native toolchain; framework-specific build prerequisites | NOT RUN |
| ZIP bundle | Safe archive adapter | Local filesystem and archive library | Prior prototype created ZIP; source-mutation behavior requires correction before reuse |
| Portable bundle | Platform-specific portable adapter | Target OS and runtime-specific packaging rules | NOT RUN |
| Windows installer | Inno Setup / NSIS / WiX adapter | Windows build host and corresponding toolchain | Template-only in prior prototype; compilation NOT RUN |
| Linux installer | Native package adapter | Distribution-specific packaging tools | NOT RUN |
| macOS installer | macOS package adapter | macOS host and signing/notarization policy | NOT RUN |

## Compatibility rule

A file extension or source-language marker is not sufficient proof of compatibility. A route is selectable only when project type, adapter version, host platform, architecture, toolchain requirements, dependency constraints and requested output are all compatible.

## Status interpretation

- `PASS`: exact operation completed and evidence exists.
- `FAIL`: operation ran and failed.
- `BLOCKED`: required prerequisite or approval is absent.
- `NOT RUN`: operation has not been executed.
