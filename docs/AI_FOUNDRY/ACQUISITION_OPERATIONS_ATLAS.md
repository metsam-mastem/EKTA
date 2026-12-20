# EKTA AI Foundry — Acquisition Operations Atlas

**Document ID:** EKTA-AIF-ACQ-0001  
**Status:** Curated acquisition plan; candidates are not yet acquired or hardware-validated  
**Updated:** 2026-12-21

## 1. Mission

This atlas turns EKTA AI Foundry into a repeatable acquisition pipeline for source repositories, model weights, datasets, runtimes, packages, documentation and release artifacts. Acquisition is a first-class deliverable: source files and model files are obtained into a controlled bundle, not merely described.

This extends the existing `tools/ai_foundry/model_fetch.py`, `source_fetch.py`, `hardware_probe.py`, `docs/AI_FOUNDRY/MODEL_CATALOG.json` and GitHub Actions source-acquisition workflows. Do not create a parallel downloader when an existing governed tool already covers the artifact class.

## 2. Artifact classes and preferred transfer protocols

| Artifact | Preferred protocol | Alternative / no-manual-download path |
|---|---|---|
| Git source repository | `git clone` then checkout immutable commit | GitHub API / codeload source archive; shallow or sparse clone |
| Hugging Face model | `hf download OWNER/REPO --revision COMMIT` | Python `snapshot_download()`; Xet-backed Hub transfer |
| Hugging Face dataset | `hf download DATASET --repo-type dataset --revision COMMIT` | Dataset streaming for inspection; snapshot for offline use |
| Hugging Face Space | `hf download OWNER/SPACE --repo-type space` | Git clone when source repo is exposed |
| GitHub release binary | GitHub Releases asset URL / `gh release download` | GitHub REST API asset endpoint |
| Python packages | hash-locked `pip download` wheelhouse | internal package mirror / uv cache export |
| OCI containers | `docker pull` / `skopeo copy` | OCI archive via `docker save` |
| Ollama models | `ollama pull` | export/copy the complete Ollama model store; preserve manifests and blobs |
| ModelScope assets | ModelScope CLI with pinned revision | Hub web/API download |
| Large artifacts | Xet, Git LFS, object storage, resumable HTTPS | external SSD / NAS artifact cache |
| Documentation | upstream docs / source checkout | offline docs snapshots and local index |

**Important:** a Git repository clone is not a model-weight download. Git LFS pointer files are not the underlying LFS objects. Model weights, code, runtime binaries and datasets have independent licenses and provenance.

## 3. Curated starter portfolio

The machine-readable candidate list is in [ACQUISITION_PORTFOLIO.json](ACQUISITION_PORTFOLIO.json). It includes general reasoning, coding, vision, image generation, speech recognition, speech synthesis, music, video generation, embeddings/reranking, local runtimes, media tooling, scientific/engineering tools and representative datasets.

All entries start as `candidate`. Before acquisition:
1. Inspect the exact upstream model card or repository README.
2. Resolve `main` or a release tag to an immutable commit SHA.
3. Review the license and any gated-access terms for that exact artifact.
4. Run hardware and storage preflight.
5. Approve a lock file explicitly.
6. Acquire into a non-Git bundle, hash every file and preserve notices.
7. Run malware/supply-chain checks and a minimal smoke test before registration.

## 4. Download and acquisition commands

### 4.1 Hugging Face CLI

Install in a dedicated acquisition environment:

```bash
python -m venv .venv-acquire
# Linux/macOS
source .venv-acquire/bin/activate
# Windows PowerShell
# .venv-acquire\\Scripts\\Activate.ps1
python -m pip install --upgrade huggingface_hub
hf auth login   # only if the selected repository requires approved access
```

Download a model repository (replace the revision with the reviewed 40-character commit):

```bash
hf download Qwen/Qwen3-4B --revision <COMMIT_SHA> --local-dir offline-bundle/models/qwen3-4b
```

Download only selected file types when appropriate:

```bash
hf download Qwen/Qwen3-4B --revision <COMMIT_SHA> --include '*.safetensors' '*.json' '*.model' --local-dir offline-bundle/models/qwen3-4b
```

Download datasets and Spaces:

```bash
hf download HuggingFaceH4/ultrachat_200k --repo-type dataset --revision <COMMIT_SHA> --local-dir offline-bundle/datasets/ultrachat_200k
hf download <OWNER>/<SPACE> --repo-type space --revision <COMMIT_SHA> --local-dir offline-bundle/spaces/<SPACE>
```

For programmatic, resumable snapshot acquisition use the official `huggingface_hub.snapshot_download()`; pin `revision`, set `local_dir`, and record the resolved commit. Avoid downloading an entire dataset blindly: inspect size, data schema, license, privacy and intended split first.

### 4.2 GitHub source repositories

```bash
# Fast source checkout; resolve and record the full commit SHA before finalizing.
git clone --filter=blob:none --no-checkout https://github.com/ggml-org/llama.cpp.git
cd llama.cpp
git checkout <FULL_COMMIT_SHA>
git submodule update --init --recursive
```

For a lightweight source archive without Git history:

```bash
curl -L -o source.tar.gz https://codeload.github.com/OWNER/REPO/tar.gz/<FULL_COMMIT_SHA>
```

For repositories with large history, use shallow/sparse checkout only when the required submodules, build files and generated assets are understood. Keep the upstream URL and full commit in the source lock.

### 4.3 GitHub release assets

```bash
gh release list --repo OWNER/REPO
gh release download <TAG> --repo OWNER/REPO --dir offline-bundle/releases/OWNER-REPO
```

Pin the release tag and verify the asset checksum/signature published by the maintainer. A tag alone may be moved; record the release ID and asset digest when available.

### 4.4 Ollama model acquisition

```bash
ollama pull qwen3:4b
ollama list
ollama show qwen3:4b
```

Ollama is a runtime distribution path, not a substitute for preserving the upstream model ID, license and model-card evidence. For offline transfer, copy the complete model store using the procedure for the pinned Ollama version; do not copy a single blob in isolation.

### 4.5 Python wheelhouse

Create a separate wheelhouse per OS, CPU architecture, Python version and accelerator profile:

```bash
python -m pip download --require-hashes -r requirements.lock -d offline-bundle/wheelhouse/<platform-tag>
python -m pip install --no-index --find-links offline-bundle/wheelhouse/<platform-tag> --require-hashes -r requirements.lock
```

GPU drivers, CUDA/ROCm, C/C++ toolchains and OS packages are separate artifacts and must be captured in the platform manifest.

### 4.6 Containers

```bash
docker pull <IMAGE>@sha256:<DIGEST>
docker save <IMAGE>@sha256:<DIGEST> -o offline-bundle/containers/image.tar
```

Use digest-pinned images, scan them, and preserve SBOM/signature evidence. For multi-platform or registry-to-registry copying, use `skopeo copy` and retain the manifest list.

## 5. Existing EKTA downloader tools

| Tool | Purpose | Entry point |
|---|---|---|
| Model fetcher | reviewed Hugging Face model acquisition, revision pinning, size preflight, hashes | `python tools/ai_foundry/model_fetch.py --help` |
| Source fetcher | immutable Git source checkout from lock file | `python tools/ai_foundry/source_fetch.py --help` |
| Hardware probe | CPU/RAM/storage/GPU inventory | `python tools/ai_foundry/hardware_probe.py --json build/ai-foundry/hardware.json` |
| Source portfolio workflow | bounded GitHub source archive acquisition | Actions → `EKTA SOURCE controlled acquisition` |
| HF resource worker | allowlisted Hugging Face tool-source bundle | Actions → `Hugging Face Initial Source Acquisition` |

GitHub Actions artifacts are temporary staging outputs, not permanent model storage. Download the artifact ZIP from the run, verify its manifest, then move accepted resources into the external EKTA artifact vault.

## 6. Bundle layout

```text
EKTA-OFFLINE/
  ekta-source/
  third-party-sources/<owner>--<repo>/<commit>/
  models/<provider>--<model>/<commit>/
  datasets/<provider>--<dataset>/<commit>/
  runtimes/<os>-<arch>/
  wheelhouse/<os>-<arch>-py<version>/
  containers/
  docs/
  manifests/
    acquisition-portfolio.json
    source-lock.json
    model-lock.json
    dataset-lock.json
    artifact-inventory.json
    licenses/
    checksums/
  reports/
    hardware.json
    preflight.json
    acquisition.json
    verification.json
    smoke-tests/
```

## 7. Integrity, security and legal controls

- Store SHA-256 for every acquired file; retain upstream checksums and signatures as separate evidence.
- Never commit multi-gigabyte weights, personal datasets, tokens or gated artifacts into public Git.
- Do not bypass gated access, click-through terms, rate limits or authentication controls.
- Treat downloaded repositories, notebooks, custom nodes, model code and pickle-based checkpoints as untrusted. Prefer safe tensor formats where available; inspect executable code before running it.
- Do not execute install scripts automatically. Build in an isolated environment and scan before use.
- Distinguish code license, weight license, dataset license, voice/likeness rights and commercial-use permission.
- Keep rejected, failed, partially downloaded and unverified states visible; never mark them installed or approved.
- Recheck upstream revision, terms, file list and hashes on each acquisition cycle.

## 8. Operational sequence

`DISCOVER → CATALOG → RESOLVE REVISION → LICENSE REVIEW → HARDWARE/STORAGE PREFLIGHT → APPROVE LOCK → DOWNLOAD → HASH → SECURITY SCAN → INSTALL → SMOKE TEST → REGISTER → BACKUP → OFFLINE RESTORE TEST`

## 9. Current limitations

This PR adds a curated acquisition map and operational runbook; it does not claim that all candidate weights have been downloaded. Large binary downloads must run on a connected machine or a configured CI runner with sufficient disk, bandwidth, permissions and artifact retention. EKTA's existing governed acquisition scripts remain the execution authority. No hardware-specific "best model" designation is made until a real hardware probe and benchmark exist.
