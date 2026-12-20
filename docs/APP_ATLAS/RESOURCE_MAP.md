# Verified Source and Documentation Map

**Snapshot date:** 2026-12-20  
**Scope:** first four researched application identities. This map distinguishes app source from package ecosystems, docs, companion apps and other related repositories.

## 1. Termux

| Resource | Role | Status |
|---|---|---|
| https://github.com/termux/termux-app | Android app UI and terminal-emulation source | Official; verified |
| https://github.com/termux/termux-packages | Package build system and package recipes | Official; verified |
| https://termux.dev/ | Project site and documentation entry point | Official |

**Important architecture note:** the Termux README explicitly separates the app itself from installable packages. Treating the two repositories as the same codebase would produce an incorrect source map. The project also warns that APKs from different distribution channels may use different signing keys; do not mix app/plugin builds from different sources.

## 2. UserLAnd

| Resource | Role | Status |
|---|---|---|
| https://github.com/CypherpunkArmory/UserLAnd | Main project repository and documentation entry point | Official; verified |
| https://github.com/CypherpunkArmory/UserLAnd-Assets-Support | Shared runtime assets and build scripts | Official; verified |
| https://github.com/CypherpunkArmory/UserLAnd/wiki/Getting-Started-in-UserLAnd | Setup and session documentation | Official docs |
| https://github.com/CypherpunkArmory/UserLAnd/releases | Project release history | Official |

**Important architecture note:** the main README says common and distribution-specific runtime assets are stored in other repositories. Inspect each asset repository and its license separately; do not assume the main repository alone contains the full app implementation.

## 3. Acode

| Resource | Role | Status |
|---|---|---|
| https://github.com/Acode-Foundation/Acode | App source repository | Official; verified |
| https://github.com/Acode-Foundation/acode.app | Official website source | Official; verified |
| https://acode.app/ | Product site, plugins and developer information | Official |
| https://acode.app/android-ide | Android IDE, terminal and integration guide | Official docs |
| https://f-droid.org/en/packages/com.foxdebug.acode/ | F-Droid distribution metadata | Independent distribution listing |

**Important architecture note:** the project describes a WebView-based editor with native service bridges and a plugin API. Its source repository declares MIT. Store listings may expose different free/pro packages; the screenshot's installed package variant still needs package-ID confirmation.

## 4. OpenCode

| Resource | Role | Status |
|---|---|---|
| https://github.com/anomalyco/opencode | Core coding agent / CLI | Official; verified |
| https://github.com/anomalyco/opencode-mobile | Official Android/iOS mobile apps, notification relay and shared packages | Official; verified |
| https://github.com/anomalyco/opencode-android | Legacy Android repository; migration notice points to opencode-mobile | Official historical source |
| https://opencode.ai/ | Product documentation and downloads | Official |

**Important architecture note:** distinguish the core coding agent from its mobile companion. The official mobile client pairs with a server; it should not be described as a standalone local inference engine. The older Android repository states that development moved to `anomalyco/opencode-mobile`.

## Hugging Face mapping

No Hugging Face model, dataset or Space has been attached to these four applications in this initial pass. This is **not** a claim that no related resource exists. A resource is added only when its relationship to the exact app, developer or technical workflow is evidenced.

## Research coverage rule

The existence of a repository does not establish that it is the complete app source, that its license covers every bundled asset, or that the app itself is fully open source. Every resource record must state its role, owner, license evidence, last checked date and relationship confidence.

## 5. F-Droid

| Resource | Role | Status |
|---|---|---|
| https://gitlab.com/fdroid/fdroidclient | Android client source | Official; verified |
| https://gitlab.com/fdroid/fdroidserver | Repository server and maintenance tools | Official project repository |
| https://gitlab.com/fdroid/fdroiddata | App metadata and build recipes | Official project repository |
| https://f-droid.org/en/docs/Release_Channels_and_Signing_Keys/ | Release channels and signing-key documentation | Official docs |
| https://f-droid.org/packages/org.fdroid.fdroid/ | Client listing and package metadata | Official app listing |

**Important architecture note:** F-Droid's client, repository server tools and app metadata/build recipes are separate resources. The F-Droid project uses GitLab for its official source repositories. The license of the client does not automatically apply to every app distributed through its catalog.

## 6. Spck Editor

| Resource | Role | Status |
|---|---|---|
| https://docs.spck.io/en/ | Official documentation | Official |
| https://docs.spck.io/en/editor | Edition and feature guide | Official |
| https://docs.spck.io/en/git-support | Git and pull-request workflow documentation | Official |
| https://github.com/spck-io/spck-docs | Documentation source | Official; verified |

**Important source boundary:** the GitHub repository found is the documentation source, not verified source code for the Spck Android app. Do not label it as the app's source repository.

## 7. Pydroid 3

| Resource | Role | Status |
|---|---|---|
| https://play.google.com/store/apps/details?id=ru.iiec.pydroid3 | Official app listing, package ID and feature/legal statements | Official listing |
| Public app source repository | Not identified in this research pass | Unresolved; do not infer absence |

**Important licensing boundary:** the listing says some bundled binaries are GPL/LGPL and directs users to contact the developer for source. This does not make the entire Pydroid app open source and does not authorize redistribution of its APK.
