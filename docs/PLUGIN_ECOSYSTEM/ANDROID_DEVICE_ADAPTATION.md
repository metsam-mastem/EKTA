# Android Device and Hardware Adaptation

**Status:** PROPOSED implementation specification  
**Target:** EKTA Android node / local AI selection  
**Scope:** Device capability discovery, safe model recommendation, package compatibility and post-install validation.

## 1. Goal

EKTA Android must inspect its own execution environment and select a compatible tool/model profile from observed device capabilities. It must not guess hardware from the device name alone, assume advertised RAM equals available RAM, or download a model before checking free storage and runtime compatibility.

## 2. Device capability profile

Collect the following through Android APIs or a user-approved diagnostic adapter:

| Field | Source | Handling |
|---|---|---|
| Android release / API level | Build.VERSION.SDK_INT | Required compatibility gate |
| Manufacturer / model / product | Build properties | Informational; not sole compatibility criterion |
| CPU ABI list | Build.SUPPORTED_ABIS | Select matching native binary |
| CPU cores / architecture | Runtime.availableProcessors and supported ABI | Scheduling and build selection |
| Total RAM | ActivityManager.MemoryInfo.totalMem | Capacity estimate |
| Available RAM | ActivityManager.MemoryInfo.availMem | Runtime safety headroom |
| Low-memory state | ActivityManager.MemoryInfo.lowMemory | Block large-model launch |
| Storage free/total | StorageStats / filesystem stat with scoped access | Download/install budget |
| GPU / graphics API | EGL/Vulkan capability query | Only use a backend after capability probe |
| Thermal state | PowerManager thermal status | Reduce load or pause inference |
| Battery level / charging | BatteryManager | Energy policy |
| ABI-specific native libraries | PackageManager / app manifest | APK compatibility |
| Network state | ConnectivityManager | Explicit online/offline mode |
| App permissions | PackageManager | Least-privilege review |

Avoid IMEI, serial number, advertising ID, contact data, location, microphone/camera data, and unrelated personal data. Do not upload hardware inventory automatically. Store the profile locally and expose a user-readable export.

## 3. Android implementation notes

- Use standard Android platform APIs for OS version, ABI, memory, storage, battery, network and thermal state.
- Use AndroidX/Jetpack compatibility libraries where needed.
- Use SAF or scoped storage; never request broad storage access unless a documented workflow requires it.
- Treat GPU backend discovery as a capability probe, not a marketing-name lookup.
- Native model runtimes require ABI-specific builds and validated operator/backend coverage.
- Do not assume Termux's process environment can inspect all system details or maintain long-running jobs on all Android versions.
- Hardware inventory must be refreshed before model installation and before a major model upgrade.

## 4. Model selection policy

Selection pipeline:

1. Detect API level, ABI, memory, free storage, thermal state and available accelerators.
2. Reject incompatible runtime binaries and model formats.
3. Estimate model memory using weight size, quantization, context length, KV cache, runtime overhead and backend allocations.
4. Reserve headroom for Android, foreground apps and memory fragmentation.
5. Check free storage for model + temporary download + unpack/cache + rollback reserve.
6. Rank compatible models by quality/latency/energy/storage.
7. Download only after the user approves the exact model, source, license, checksum and size.
8. Run a small smoke test and record latency, peak memory, temperature and battery impact.
9. Fall back to a smaller quantization/model or CPU backend if accelerator validation fails.

Never select a model solely from total RAM. A conservative policy should leave significant headroom and be calibrated with measured peak memory on the target device.

## 5. Initial profile tiers (heuristics, not guarantees)

| Profile | Device characteristics | Default strategy |
|---|---|---|
| A — constrained | 4 GB RAM or low available memory | No resident LLM by default; tiny quantized model only after measurement |
| B — entry | 6 GB RAM | Small quantized model; short context; CPU-first |
| C — balanced | 8 GB RAM | Small-to-medium quantized model; benchmark CPU/GPU |
| D — capable | 12 GB RAM | Medium quantized model after runtime validation |
| E — high-memory | 16 GB+ RAM | Compare larger models, still constrained by free RAM, thermal and storage |

These are initial planning tiers, not promises that a particular model will run. Device-specific benchmark results override tier assumptions.

## 6. Android model/runtime candidates

- llama.cpp Android / GGUF: portable CPU baseline; GPU backends require exact device/backend validation.
- MLC LLM: mobile-oriented compiled model/runtime path; model and device support must be checked against the selected release.
- PocketPal AI: convenient mobile UI candidate; verify app license, in-app purchases, model-source policy and privacy before selection.
- ExecuTorch / LiteRT: consider for task-specific compact models and supported accelerators, not as a blanket replacement for a general LLM runtime.

Ollama and Unsloth remain PC/server-side components in the standard EKTA topology; do not treat them as native Android packages.

## 7. Security and privacy requirements

- Device profile is local by default.
- No telemetry or hardware inventory upload without explicit opt-in.
- Model downloads use pinned sources, checksums and license records.
- Do not execute arbitrary model-provided code or shell commands.
- Keep model files in app-scoped storage unless the user explicitly selects a shared location.
- Do not grant accessibility, overlay, device-admin, VPN, SMS, contacts, microphone or location permissions for ordinary local inference.
- Model prompts and outputs are untrusted data.
- Enforce per-model memory, context, CPU/GPU time, thermal and battery limits.
- Provide a visible stop control and clean rollback path.

## 8. Acceptance tests

- [ ] Correctly report Android API level and ABI.
- [ ] Report total and available RAM without confusing the two.
- [ ] Report free storage and refuse downloads that exceed the configured budget.
- [ ] Detect low-memory and thermal-throttling conditions.
- [ ] Reject a model/runtime with incompatible ABI or unsupported operators.
- [ ] Estimate memory with context/KV cache included.
- [ ] Run a small offline smoke test with network disabled.
- [ ] Record model license, source, checksum, version and benchmark evidence.
- [ ] Stop safely on memory pressure or thermal limit.
- [ ] Verify no hardware inventory is transmitted without opt-in.

## 9. Current implementation status

This document is a design specification only. No Android device scan, model download, APK build, install, benchmark or hardware compatibility test was performed by this documentation change. Device values are currently unknown and must be obtained by the Android app itself or supplied by the user.
