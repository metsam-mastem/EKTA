# Artifact Acquisition and Offline Execution Policy

## 1. Separate source classes

Treat source code, compiled binaries, model weights, tokenizer/configuration files, datasets, documentation, generated outputs and hosted services as separate artifacts. Their licenses and redistribution rights may differ.

## 2. Required manifest fields

Every acquired artifact must record:
- source record ID and upstream project URL;
- exact release tag or immutable commit;
- asset filename, media type, byte size and platform/architecture;
- license identifier and the exact license/terms URL;
- SHA-256 (and upstream signature/checksum where available);
- acquisition timestamp and acquisition method;
- dependency/runtime requirements;
- provenance and local storage location;
- security scan and validation result.

## 3. Storage classes

- Small text metadata and schemas: Git.
- Small source patches/adapters: Git, with attribution and required notices.
- External repositories: pinned submodule or reproducible source snapshot; do not mirror blindly.
- Large model weights and datasets: external artifact store, Git LFS or user-managed disk cache.
- Credentials, private datasets and personal media: never commit to Git.

## 4. License gate

Do not download for redistribution or vendor code until code, model and data terms are independently reviewed. A project may be source-available while its weights or training data have separate restrictions. Custom, noncommercial, research-only, field-of-use and attribution requirements must remain explicit.

## 5. Integrity and security gate

Verify SHA-256 after acquisition. Prefer signed releases and upstream checksums. Scan archives for path traversal, symlinks, executable payloads and secrets. Do not execute install scripts or model code during intake. Pin dependencies and record known vulnerabilities before integration.

## 6. Offline acceptance

An offline bundle must include all legally redistributable runtime dependencies, required model/data artifacts, configuration and a tested launch path. Test with network access disabled. Record target device, OS, CPU architecture, accelerator, RAM, storage, model quantization, startup result and functional test evidence.

A successful download is not an offline test. A source tree without its weights is not an offline model. A model file without a compatible runtime is not an offline service.

## 7. Physical systems

Robot, CNC, firmware, FPGA, instrument and hardware-control adapters default to read-only or simulation. Flashing, actuation, power switching and network/device mutation require an explicit operation-level authorization and safety review.
