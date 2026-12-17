# PDF Resource Register — Offline Bunker v4

**Review date:** 2026-12-17  
**Source:** Dropbox PDF «دانلود .pdf»  
**Purpose:** Convert the PDF's broad offline-bunker proposal into separate, auditable acquisition classes. This register is intentionally separate from the 50-repository processing-engine allowlist.

## 1. Acquisition classes

| Class | Contents | Acquisition rule | Current state |
|---|---|---|---|
| Engine source | 50 curated repositories | Immutable commit, bounded snapshot, SHA-256 | Automated acquisition running |
| Toolchains | Compilers, SDKs, build systems | Official release, exact OS/architecture, installer checksum | NOT RUN |
| Package dependencies | Python, Cargo, NPM, vcpkg | Lockfile-derived dependency closure per target | NOT RUN |
| Model weights | 17 model candidates | Exact revision, model-card terms, size preflight, file hashes | NOT RUN |
| Technical documents | Datasheets, standards, manuals | Official source, revision, redistribution rights | NOT RUN |
| Knowledge datasets | ZIM archives, DevDocs, Zeal indexes | Selective datasets, version and size pin | NOT RUN |
| Device-service tools | ADB, EDL, MTK, Samsung, iOS tooling | Chipset/model compatibility, license and safety gate | NOT RUN |
| Reverse-engineering tools | Firmware, binary and protocol analysis | Isolated lab, provenance, license review | NOT RUN |
| Automation stack | Home Assistant, ESPHome, MQTT, Node-RED, PLC/CAN | Separate runtime profile; do not install wholesale | NOT RUN |

## 2. Toolchain vault

### 2.1 Native build and debug

- GCC, G++, Clang, LLVM/LLD, NASM, GNU AS, GDB.
- CMake, Ninja, Make, Meson.
- vcpkg, Conan, Boost, Eigen, POCO, gRPC, Protobuf, SQLite, OpenSSL, fmt, spdlog.
- Rust stable toolchain, rustup, Cargo.
- Go toolchain.
- Node.js LTS, npm, TypeScript.
- PHP runtime and Composer.
- JDK.
- Android SDK, platform-tools, NDK, CMake and build-tools.
- Visual Studio Build Tools and Windows SDK.

**Policy:** acquire one pinned toolchain per target profile (Windows x86_64, Linux x86_64, Android ARM64/Termux where supported). Do not mirror entire package registries. Visual Studio and proprietary SDKs require official licensing/installer terms.

## 3. Package vaults

The PDF's package list is a dependency candidate pool, not an instruction to mirror all of PyPI, crates.io, npm or vcpkg.

### 3.1 Python candidates

FastAPI, Uvicorn, Django, Flask, Requests, HTTPX, AioHTTP, BeautifulSoup4, Scrapy, NumPy, Pandas, SciPy, scikit-learn, Matplotlib, Pillow, SQLAlchemy, Pydantic, Rich, Typer, Pytest, PyCryptodome, PySerial, esptool, PlatformIO, Hugging Face Hub, Transformers, Diffusers, PyTorch, OpenCV, PyMuPDF and document/OCR dependencies.

### 3.2 Rust crate candidates

Tokio, Serde, Serde JSON, Reqwest, Axum, Tonic, SQLx, Clap, Rand, Anyhow, Thiserror, Rayon, Embedded HAL, Embassy, wgpu, probe-rs and Candle.

### 3.3 NPM candidates

React, React DOM, Next.js, Express, Axios, dotenv, TypeScript, ts-node/tsx, Nodemon, Lodash, Prisma, Prisma Client, Zod and the official MCP TypeScript SDK.

### 3.4 C/C++ dependency candidates

Boost, OpenCV, Eigen, POCO, gRPC, Protobuf, SQLite, OpenSSL, fmt and spdlog.

**Dependency closure rule:** for each selected engine, resolve dependencies from its pinned lockfile/build manifest. Produce separate caches by OS, CPU architecture, ABI, compiler and target triple. A Linux wheel is not a Termux wheel; a Windows binary is not a Linux binary. Store package name, version, source URL, license, checksum and target compatibility.

## 4. EDA, FPGA and embedded toolchain

Already included in the 50-source set:
- KiCad, ngspice, Verilator, Yosys, nextpnr, OpenROAD and OpenROAD-flow.

Additional PDF candidates:
- Icarus Verilog, GTKWave.
- PlatformIO, ESP-IDF.
- arm-none-eabi-gcc, avr-gcc.
- OpenOCD, probe-rs.
- esptool, avrdude, flashrom.
- sigrok and PulseView.
- Datasheet and reference-document packs for STM32, ESP32, AVR, ARM, RISC-V and Intel; interface specifications for I2C, SPI, USB and CAN.

These are a separate embedded/EDA profile. PDKs, FPGA vendor tools and silicon libraries require their own licensing checks; do not assume that open-source RTL tools make proprietary PDKs redistributable.

## 5. Reverse-engineering and firmware-analysis candidates

- Ghidra.
- Radare2 and Cutter.
- Frida and Objection.
- Unicorn Engine and angr.
- Binwalk.
- SecLists.
- Firmware extraction, filesystem inspection, binary diffing and protocol-analysis utilities.

**Isolation requirement:** run untrusted firmware and binaries in disposable sandboxes. Hardware write/flash operations must be separate from read-only inspection, with explicit device identity checks and audit logs.

## 6. Mobile device-service candidates

- Android Platform Tools: ADB and Fastboot.
- scrcpy.
- Qualcomm: QPST/QFIL and bkerler/edl.
- MediaTek: SP Flash Tool and mtkclient.
- Samsung: Odin and Heimdall.
- Apple: libimobiledevice and idevicerestore.
- OpenBoardView and boardview datasets.

**Download gate:** QPST/QFIL, SP Flash Tool and Odin are proprietary/distribution-controlled; only obtain from authorized official sources. EDL/MTK tooling must be reviewed per chipset, device state and legal scope. Do not mix these tools into the processing-engine batch.

## 7. Agent, MCP and automation candidates

### 7.1 Agent frameworks

- Already selected: Aider, LangGraph, PydanticAI and MCP Python SDK.
- Conditional: OpenHands, n8n.
- Excluded from initial acquisition due overlap: CrewAI, AutoGen, LangChain, Semantic Kernel.

### 7.2 MCP server roles

- Filesystem, database, serial, ADB, hardware telemetry and build-system adapters.
- Git MCP server is excluded: EKTA already uses Git and has Git activity/source tooling. Do not acquire another Git service unless an offline self-hosted Git server is explicitly required.
- Hardware MCP must default to read-only; write/flash commands require allowlists, per-device checks and an explicit approval boundary.

### 7.3 Industrial automation

Home Assistant, ESPHome, Mosquitto, Node-RED, OpenPLC, pymodbus and can-utils. Keep these in a separate automation profile, not in the default compute-engine source set.

## 8. Knowledge and reference vault

- Vector store: Qdrant selected; ChromaDB remains an alternative, not a second default.
- Documentation: Zeal and DevDocs offline indexes.
- Knowledge datasets: Kiwix and selected ZIM archives (Wikipedia and Stack Overflow only if size and rights are justified).
- Technical documents: official chip datasheets, programming/reference manuals and bus/interface specifications.
- PartKeepr and component metadata are candidates for the electronics knowledge domain.

Do not mirror entire websites blindly. Store canonical URL, source date, revision, language, license/rights, byte size and checksum for every document.

## 9. Model-weight candidates

The current model registry contains 17 candidates. They are separate from the 50 source repositories and have not been downloaded.

| Candidate family | Primary role | Acquisition decision |
|---|---|---|
| Qwen2.5-Coder 1.5B / 7B | Coding | 1.5B first for low-memory; 7B only on suitable host; Apache-2.0 signal, verify files |
| Llama 3.2 3B | General assistant | Meta Community License; commercial use subject to terms |
| DeepSeek-R1-Distill-Qwen 7B | Reasoning | Review exact model-card and inherited terms |
| Qwen2.5-VL 3B | Vision-language | Review exact model-card and size |
| BGE-M3, Nomic Embed Text | Embeddings | Select one after multilingual retrieval benchmark |
| Whisper large-v3-turbo | ASR | Server/desktop profile; not a mobile default |
| Kokoro 82M | TTS | Compare against OHF Piper; inspect voice/model terms |
| FLUX.1-dev | Image generation | **Reject for commercial production:** non-commercial license |
| FLUX.1-schnell | Image generation | Preferred candidate alternative; Apache-2.0 signal, verify exact assets |
| Wan2.1 T2V 1.3B | Video generation | Apache-2.0 signal; GPU profile only |
| HunyuanVideo | Video generation | Tencent Hunyuan Community License; repository reports ~39.8 GB |
| SAM2, Depth Anything V2 | Vision | Review model-specific terms and size |
| SDXL Base 1.0 | Image generation | Open RAIL terms, not an unrestricted OSI license |
| Llama 3.2 3B GGUF | Quantized edge model | Inherits base model terms; verify quantization provenance |

**Commercial-use rule:** model code, weights, tokenizer, voice, datasets and generated asset restrictions are separate. A model being downloadable or open-weight does not make it unrestricted for commercial redistribution.

## 10. Archive and packaging tools

- tar, Zstandard, split and checksum tooling.
- Ghostscript for supported PDF processing.
- Immutable source archives and per-batch manifests.
- Health checks, restore tests and archive receipts.
- Existing EKTA scripts: source_fetcher.py, hf_model_fetcher.py, dropbox_uploader.py and validate_compute_catalog.py.

The PDF's sample commands contain invalid placeholders and unsafe assumptions. They are treated as design input, not copied into production. In particular, placeholder Git URLs, platform-agnostic pip caches, incomplete Cargo/NPM offline handling and destructive archive-cleanup scripts are not accepted.

## 11. Final acquisition order

1. Finish the 50 pinned source snapshots.
2. Run per-source license/NOTICE and dependency inventory; resolve all 17 NOASSERTION entries.
3. Build dependency closures from the selected engine lockfiles for each target platform.
4. Acquire official toolchains and SDKs per platform.
5. Download only the model subset selected by hardware profile and commercial-use gate.
6. Acquire technical documents and ZIM datasets selectively.
7. Evaluate reverse-engineering, device-service and industrial-automation profiles as separate workstreams.
8. Build offline bundles, verify hashes, perform restore tests and publish manifests.

**Volume statement:** the 50 selected GitHub repositories report 24.77 GiB of repository metadata size. This is not the final archive size. Package caches, SDKs, model weights, datasets and documentation have not been included in that number and must be preflighted independently.
