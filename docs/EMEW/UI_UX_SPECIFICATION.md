# EMEW UI / UX and Visual Design Specification

**Document ID:** EKTA-EMEW-UI-0001  
**Version:** 0.1.0  
**Status:** PROPOSED DESIGN BASELINE

## 1. Visual direction

**Persian Industrial Minimalism × iOS-grade interaction quality × Android-native behavior.**

Use iOS as a quality reference for hierarchy, ergonomics, restraint, motion, typography, sheets and touch feedback. Do not copy Apple's proprietary assets, SF Symbols, screenshots, exact screen layouts or platform-only components. The result must remain recognizably Android and use Android navigation, permission and lifecycle conventions.

## 2. Design objectives

- High information density without visual clutter.
- One clear primary action per screen.
- Strong typography and disciplined spacing.
- Calm surfaces, subtle depth and limited translucency.
- Native-feeling transitions and haptics.
- Reachable primary controls for one-handed phone use.
- Adaptive layouts for portrait, landscape, foldable and tablet widths.
- Full Persian RTL and English LTR support, including mixed-direction terminal/code content.
- Dark and light themes with accessible contrast.
- Reduced-motion mode and TalkBack semantics.

## 3. Color tokens — PTP-01

| Token | Light | Dark | Usage |
|---|---|---|---|
| canvas | #E9E1D2 | #142B35 | App background |
| surface | #F6F1E8 | #20252B | Main panels |
| surfaceElevated | #FFFDF8 | #29343A | Sheets/dialogs |
| textPrimary | #20252B | #E9E1D2 | Primary text |
| textSecondary | #535A5C | #B9C4C2 | Secondary text |
| accent | #17635D | #55C1B3 | Main interaction |
| accentContainer | #D5E8E1 | #244B4B | Selected states |
| gold | #9A702D | #E0B96E | Sparse emphasis |
| danger | #8E3B35 | #F08B7E | Destructive/error |
| outline | #B8B1A5 | #52646A | Borders/dividers |
| terminalBackground | #111A1D | #101719 | Terminal canvas |
| terminalText | #E9E1D2 | #E9E1D2 | Terminal foreground |

Gold and danger colors are not used as small text on light surfaces unless contrast is independently verified. Accent text colors are theme-specific. Every semantic color pair must pass WCAG 2.2 AA contrast checks for its actual text size and component state.

## 4. Typography

- UI: Android system sans-serif with Persian-capable fallback; do not bundle a font until its license and glyph coverage are reviewed.
- Code/terminal: monospace with tested Persian fallback behavior; preserve LTR code layout while allowing RTL labels.
- Use a compact but readable type scale; avoid thin weights and tiny metadata.
- Respect Android font scaling and accessibility settings.
- Do not use Apple San Francisco assets or fonts.

## 5. Shape, spacing and elevation

- 4 dp base spacing grid.
- Compact control heights appropriate for touch; do not shrink interactive targets below Android accessibility guidance.
- Cards use restrained corner radii and minimal elevation.
- Use dividers and tonal surfaces before shadows.
- Glass/translucent material is limited to overlays and transient sheets; never place essential text on low-contrast blur.
- Avoid excessive gradients, neon, decorative borders and repeated rounded cards.

## 6. Navigation and information architecture

Primary destinations:
1. Home
2. Terminal
3. Workspaces
4. Intelligence
5. Library

Secondary destinations are reached through contextual navigation and a command palette:
- Runtime Center
- Package Center
- Frameworks & SDKs
- Compilers & Toolchains
- IDE / Editor
- Git
- Files
- MCP
- Agents
- RAG / Knowledge Graph
- Documentation
- Device Integration
- Settings / Administration

Phone: bottom navigation with no more than five primary destinations. Larger widths: navigation rail and adaptive two-pane layouts. Terminal and editor can use split panes when width permits.

## 7. Screen specifications

### Home dashboard
- Header: workspace identity, device/runtime health and command palette.
- Primary area: current workspace and last active session.
- Compact status row: running jobs, runtime health, storage and sync state.
- Quick actions: New terminal, Open workspace, Run script, Search knowledge.
- Recent activity and warnings are prioritized over vanity metrics.

### Terminal
- Persistent session tabs and session status.
- Monospaced output, selection/copy, scrollback and search.
- Keyboard accessory row for ESC, CTRL, ALT, TAB, arrows and common symbols.
- Split view and font-size controls.
- Clear distinction between interactive shell, command runner and AI-generated proposed command.
- Command execution preview and approval for high-risk actions.

### Runtime Center
- Runtime inventory grouped by language family.
- Installed / available / incompatible / blocked states.
- Version, ABI, install footprint, source and health.
- Install/update/rollback actions with explicit artifact review.

### Package Center
- Search, filters, dependency tree and source trust.
- Separate packages from SDKs, frameworks, libraries, compilers and IDEs.
- Install plan preview, checksum/license status and disk estimate.
- No silent installation or arbitrary post-install scripts.

### File Commander
- Dual-pane option, breadcrumbs, search, preview and archive inspection.
- SAF URI permissions and app-private paths shown distinctly.
- Destructive operations require confirmation and undo where possible.
- Never imply visibility into inaccessible Android or app-private directories.

### Git Workbench
- Repository switcher, branch status, changes, diff and history.
- Stage/commit/push separated; write operations show target and diff.
- Secrets and generated binaries detected before commit.

### Intelligence Center
- MCP servers, tools, resources and transports.
- Agent capabilities and approval state.
- RAG corpus, index freshness, source citations and graph exploration.
- Retrieved content is evidence, never executable instruction.

### Device Integration
- Permission matrix with Granted / Denied / Restricted / Unsupported.
- Android public API, SAF, Overlay, Notification, Shizuku, ADB and Root adapters shown separately.
- Each permission explains its purpose, impact and revocation path.
- HyperOS-specific setup hints are advisory and version-scoped.

### Documentation Library
- Offline-first manuals, language references, API docs, code examples and runbooks.
- Source/version/license visible on every imported document.
- Search results link to exact revision and section.

## 8. Interaction behavior

- Short, purposeful transitions; target 150–250 ms for simple state changes, subject to device performance.
- Spring motion only for direct manipulation and sheet transitions.
- Respect system reduced-motion settings.
- Haptics are optional and used for meaningful state transitions, not every tap.
- Bottom sheets for contextual, reversible actions; full-screen pages for complex workflows.
- Gesture navigation must not conflict with Android system edge gestures.
- Support keyboard, mouse/trackpad and external display where available.

## 9. Component system

Core Compose components:
- AppScaffold, AdaptiveNavigation, TopBar, CommandPalette
- StatusPill, MetricRow, SectionHeader, EmptyState, ErrorState
- RuntimeCard, PackageRow, ArtifactRow, PermissionRow
- TerminalSurface, TerminalToolbar, SessionTab, ProcessRow
- FileBreadcrumbs, FileEntry, PreviewPane
- GitChangeRow, DiffViewer
- MCPServerCard, CapabilityChip, ApprovalSheet
- KnowledgeResult, CitationRow, GraphNode
- FloatingActionController, QuickActionSheet

Components must be state-driven, accessible, theme-aware and independently previewable.

## 10. Design verification

- Screenshot matrix: target Redmi device, small Android phone, large phone, tablet/landscape.
- Light/dark and Persian/English.
- Font scaling at 1.0x, 1.3x and 2.0x.
- TalkBack and keyboard navigation.
- Contrast audit for all semantic states.
- Reduced-motion mode.
- Edge-to-edge and IME/inset behavior on API 35+.
- Gesture conflict and touch-target checks.

## 11. Reference sources

- Apple HIG: https://developer.apple.com/design/human-interface-guidelines/designing-for-ios
- Apple typography: https://developer.apple.com/design/human-interface-guidelines/typography
- Apple motion: https://developer.apple.com/design/human-interface-guidelines/motion
- Android Compose Material 3: https://developer.android.com/develop/ui/compose/designsystems/material3
- Android edge-to-edge: https://developer.android.com/develop/ui/compose/system/setup-e2e
