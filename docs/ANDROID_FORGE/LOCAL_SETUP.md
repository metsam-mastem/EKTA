# JARYAN Android Forge — Local Setup and Operations

**Status:** Operator guide for the planned V0.1 implementation. Commands marked *target command* are design contracts and are not executable until the CLI is implemented.

## 1. Host model

The primary build host should be a supported Windows, Linux or macOS workstation with sufficient storage and memory for Android SDKs, Gradle caches and emulators. A phone running Termux may be used for project inspection, lightweight editing and orchestration experiments, but native Android compilation on Android/Termux is not a guaranteed V0.1 host.

## 2. Prerequisite families

Install only the toolchain required by the selected engine.

| Engine | Required tool families |
|---|---|
| Kotlin / Android Native | JDK compatible with the selected Android Gradle Plugin, Android SDK command-line tools/platform/build-tools, Gradle Wrapper |
| Flutter | Flutter SDK, Dart (bundled), Android SDK, compatible JDK |
| React Native / Expo | Node.js LTS, package manager, Java/JDK, Android SDK, Gradle; native local build depends on project workflow |
| Capacitor | Node.js LTS, Android Studio/SDK, JDK and Gradle |

Exact version pins must be taken from the chosen template and official compatibility matrix at implementation time. Do not install arbitrary latest versions into a reproducible project.

## 3. First-run procedure

1. Create a dedicated workspace directory, for example `~/JARYAN/android-forge/`.
2. Install Git and the required engine toolchain.
3. Configure Android SDK paths using the host OS's standard environment settings.
4. Accept Android SDK licenses through the official SDK tooling.
5. Verify free disk space and Java/SDK versions.
6. Run the Forge environment doctor once the CLI is implemented.
7. Initialize a project into a new directory.
8. Review the generated file plan and manifest before accepting writes.
9. Validate the project.
10. Run a debug build only after explicit approval.
11. Inspect the artifact, build log and SHA-256 record.

## 4. Target CLI contract

These commands describe the intended interface; they are not yet implemented:

```text
jaf doctor
jaf engines list
jaf engines inspect android-native
jaf project init --name "SampleApp" --engine android-native --path ./SampleApp
jaf project validate ./SampleApp
jaf build debug ./SampleApp
jaf test ./SampleApp
jaf artifacts list ./SampleApp
jaf export source ./SampleApp --output ./exports/SampleApp-source.zip
```

The CLI must fail closed when a command is unsupported, the adapter is missing, the toolchain is incompatible, or required approval has not been granted.

## 5. Workspace layout (target)

```text
android-forge/
├── config/                 # owner-level non-secret configuration
├── engines/                # installed adapter packages
├── templates/              # pinned, license-reviewed templates
├── projects/
│   └── <project-id>/
│       ├── forge.project.json
│       ├── app/             # generated application source
│       ├── tests/
│       └── .forge/
│           ├── state.json
│           ├── builds/
│           └── reports/
├── artifacts/              # APK/AAB/ZIP outputs, outside source tree
├── logs/
└── backups/
```

This is a target layout, not an existing generated directory tree.

## 6. Safety rules

- Do not run as administrator/root.
- Do not commit `.env`, keystores, passwords, tokens or signing properties.
- Do not place credentials in `forge.project.json`.
- Never run generated scripts automatically.
- Review Gradle tasks, npm scripts and Flutter hooks before execution.
- Do not install an APK on a personal device without inspecting its source and permissions.
- Use debug signing for local development; release signing requires a separate approved workflow.
- Keep generated artifacts and caches out of canonical source control unless explicitly required.

## 7. Troubleshooting baseline

| Symptom | First checks |
|---|---|
| Java/Gradle incompatibility | Compare JDK, Gradle Wrapper and Android Gradle Plugin versions |
| Android SDK not found | Verify SDK path and installed platform/build-tools |
| Dependency resolution fails | Check network/proxy, repository configuration and pinned versions |
| Build runs out of memory | Reduce parallelism, close emulator/IDE, inspect heap and available RAM |
| Flutter doctor reports issues | Resolve Android toolchain and license warnings before build |
| Expo native build fails | Confirm workflow (managed/prebuild/native), Node version and local Android toolchain |
| APK missing | Inspect process exit code and Gradle output path; never infer success from a task start |

## 8. Support boundaries

No build has been executed by this documentation change. Host compatibility, exact version pins, commands, UI behavior and artifact locations must be validated against the implemented adapter and its tests.
