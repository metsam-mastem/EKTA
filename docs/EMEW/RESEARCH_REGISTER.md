# EMEW Research Register

**Document ID:** EKTA-EMEW-RESEARCH-0001  
**Review date:** 2026-12-16  
**Status:** RESEARCHED — preliminary; source-specific validation remains open

## 1. Platform and visual design

| Source | Evidence captured | Design consequence | State |
|---|---|---|---|
| Android Developers — Compose Material 3: https://developer.android.com/develop/ui/compose/designsystems/material3 | Compose supports Material 3 and Material 3 Expressive, including theming, components, motion and dynamic color | Use Compose/Material 3 as the native component base; apply PTP-01 tokens | RESEARCHED |
| Android Developers — Edge-to-edge: https://developer.android.com/develop/ui/compose/system/setup-e2e | Android 15+ enforces edge-to-edge for target API 35+; insets and IME behavior must be handled | Implement insets, cutout and keyboard-safe layouts | RESEARCHED |
| Apple HIG — Designing for iOS: https://developer.apple.com/design/human-interface-guidelines/designing-for-ios | Focus primary tasks, adapt appearance and Dynamic Type, make common controls reachable | Adopt interaction-quality principles, not copied assets/layouts | RESEARCHED |
| Apple HIG — Typography: https://developer.apple.com/design/human-interface-guidelines/typography | Legibility, hierarchy, scalable text and limited typeface count | Define accessible type scale and test Persian fallback | RESEARCHED |
| Apple HIG — Motion: https://developer.apple.com/design/human-interface-guidelines/motion | Motion should be purposeful, optional and brief | Provide reduced-motion mode and avoid decorative animation | RESEARCHED |

## 2. Runtime and terminal candidates

| Source | Evidence captured | EMEW consequence | State |
|---|---|---|---|
| CPython Android docs: https://docs.python.org/3/using/android.html | CPython documents embedding approaches and points to Chaquopy, Briefcase, Buildozer, Flet and other tools | Compare embedding and package support; do not assume desktop wheels work on Android | RESEARCHED |
| Chaquopy: https://github.com/chaquo/chaquopy | Gradle-integrated Python SDK with Kotlin/Java interop and third-party package support | Candidate Python adapter; commercial terms, supported ABIs and package coverage require review | RESEARCHED |
| Termux app license: https://github.com/termux/termux-app/blob/master/LICENSE.md | Termux app is GPL-3.0-only; terminal-view and terminal-emulator have separate Apache-2.0 exceptions | Do not copy the whole Termux app; inspect exact terminal library source and notices separately | RESEARCHED |
| libvterm fork: https://github.com/neovim/libvterm | MIT license reported; repository archived in June 2026 | Candidate reference only; maintenance risk must be assessed | RESEARCHED |

## 3. Intelligence and device integration candidates

| Source | Evidence captured | EMEW consequence | State |
|---|---|---|---|
| Official Kotlin MCP SDK: https://github.com/modelcontextprotocol/kotlin-sdk | Kotlin Multiplatform MCP client/server SDK; current license transition includes Apache-2.0 new contributions and legacy MIT code | Use a pinned SDK only after file-level license and Android transport review | RESEARCHED |
| SQLite-Vector: https://github.com/sqliteai/sqlite-vector | Upstream states Apache-2.0 and Android support | Candidate vector extension; verify ARM64 build, SQLite compatibility and extension loading | RESEARCHED |
| Shizuku API: https://github.com/RikkaApps/Shizuku-API | API allows calls using Shizuku/Sui ADB or root identity; API README documents Android/ADB limitations | Optional adapter with operation-level permission checks; never imply universal system access | RESEARCHED |
| Tree-sitter: https://github.com/tree-sitter/tree-sitter | MIT license reported for core parser | Candidate parser; each grammar requires separate license and ABI review | RESEARCHED |
| Acode: https://github.com/Acode-Foundation/Acode | MIT-licensed code editor with WebView shell and native bridge | Product reference for editor/plugins; not the native UI foundation | RESEARCHED |

## 4. Important constraints

- A repository's root license may not cover bundled fonts, icons, models, datasets, examples, submodules or documentation.
- A library's desktop support does not prove Android ARM64 compatibility.
- A source download does not prove a successful build, functional runtime or offline readiness.
- An SDK listed in a catalog is not installed or licensed for redistribution.
- Android API behavior and HyperOS restrictions must be validated on the target device and firmware build.

## 5. Next research gates

1. Inspect exact releases, tags and nested license files for P0 candidates.
2. Confirm current Android API 36 / ARM64 compatibility.
3. Build a minimal terminal PTY spike and Python embedding spike.
4. Benchmark SQLite FTS and vector options on the target phone.
5. Verify MCP transports supported by the selected Kotlin SDK on Android.
6. Generate an SBOM for the actual Gradle dependency graph.
7. Only then promote selected candidates from METADATA_ONLY to an acquisition mode.
