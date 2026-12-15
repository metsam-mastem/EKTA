# Offline acquisition, transfer and installation

## The key distinction

EKTA has five separate artifact classes. Do not mix them:

1. **EKTA source code:** the repository itself; obtain with Git clone or GitHub source archive.
2. **Third-party source code:** separate Git repositories; clone at exact immutable commits and preserve their licenses.
3. **Model weights:** large binary checkpoints from model hubs; not included by cloning source code.
4. **Runtime installers and native dependencies:** OS/CPU/GPU-specific binaries, drivers and libraries.
5. **Datasets and user media:** separately governed, consented and usually private; never add to public Git by default.

A repository ZIP does not contain model weights unless they are explicitly tracked (usually they are not). Git LFS pointers are not the underlying LFS objects.

## Recommended connected staging machine

Use a machine with reliable connectivity and enough disk space. Build a dated bundle on an external SSD:

```text
EKTA-OFFLINE/
  ekta-source/
  third-party-sources/
  models/
  runtimes/
  wheelhouse/
  manifests/
  licenses/
  reports/
  install/
```

### 1. Download EKTA source

```bash
git clone https://github.com/metsam-mastem/EKTA.git ekta-source
cd ekta-source
git checkout main
git submodule status
```

For a source archive without Git history, use GitHub's Code → Download ZIP. For a full working copy, Git clone is preferred. Preserve submodule commit IDs and fetch each submodule separately if required; do not assume a normal ZIP contains submodule contents.

### 2. Acquire third-party source repositories

Create a reviewed source lock. Each entry must contain repository URL, exact 40-character commit SHA, license, destination and expected submodule/dependency notes. The helper `tools/ai_foundry/source_fetch.py` rejects missing or malformed commit IDs.

```bash
python tools/ai_foundry/source_fetch.py --lock manifests/source-lock.json --dest third-party-sources
```

Run it only on a connected staging machine. Audit the source and build instructions before executing third-party code.

### 3. Acquire model weights

Install the official Hugging Face CLI in the staging environment. Create a lock directory and copy the example from the repository:

```bash
mkdir -p offline-bundle/manifests
cp docs/AI_FOUNDRY/model-lock.example.json offline-bundle/manifests/model-lock.json
```

Then fill in the model ID, exact OWNER/MODEL repository, immutable 40-character commit SHA, model-specific license, explicit `license_reviewed: true`, a human-readable `license_review_note`, and `approved_for_acquisition: true` only after review. The example lock is deliberately unapproved. Run:

```bash
python tools/ai_foundry/model_fetch.py acquire-model --lock offline-bundle/manifests/model-lock.json --model-id qwen3-4b --bundle-root offline-bundle
```

The acquisition tool invokes `hf download` without passing credentials as command arguments; use your authorized Hugging Face CLI auth store on the staging machine. Never place tokens in Git, manifests, shell history or the portable bundle. The tool refuses unapproved locks, mutable revisions and existing target directories. It does not grant model access or redistribution rights.

For Ollama, acquire a model through the Ollama registry while connected, then export/copy the complete model store using the supported runtime procedure for the pinned Ollama version. Preserve manifests and blobs; copying only a single weight file is insufficient.

### 4. Acquire Python dependencies

For each OS + architecture + Python version + accelerator profile, create a separate environment and wheelhouse. Use a fully resolved lock with hashes; a loose requirements file is not a reproducible offline lock.

```bash
python -m pip download --require-hashes -r requirements.lock -d wheelhouse/<platform-tag>
```

Install on the offline machine:

```bash
python -m pip install --no-index --find-links wheelhouse/<platform-tag> --require-hashes -r requirements.lock
```

Native packages, GPU drivers, CUDA/ROCm, C/C++ toolchains and OS libraries need separate platform-specific installers and license records.

### 5. Generate and verify checksums

The governed `acquire-model` command creates a SHA-256 manifest automatically. For a model directory imported by another approved method, create a manifest explicitly:

```bash
python tools/ai_foundry/model_fetch.py hash-tree offline-bundle/models/<model-id> --output offline-bundle/manifests/<model-id>.sha256.json
python tools/ai_foundry/model_fetch.py verify-bundle --root offline-bundle
```

Copy the entire bundle to an external drive. On the offline target, run `verify-bundle` again before installation.

### 6. Offline installation

- Install the matching OS runtime and GPU driver from the local installer cache.
- Install Python from the local installer cache if not already present.
- Create isolated virtual environments per engine.
- Install only from the platform-matched wheelhouse with `--no-index`.
- Configure model paths to point to the transferred model directories.
- Set offline flags for the relevant libraries (for example `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1` for compatible Transformers/Hugging Face workflows).
- Disable network egress during acceptance tests.
- Run smoke tests, record hardware/runtime/model revisions and save results in `reports/`.

## Git LFS and large artifacts

Do not commit multi-gigabyte weights to ordinary Git history. Public EKTA Git should hold source code, schemas, catalogs, manifests, acquisition scripts, documentation and small legally redistributable fixtures only. Store large weights in a user-controlled local artifact directory, external disk, or a separately governed artifact store. If Git LFS is used, verify that the actual LFS objects are fetched and that quota, access and licensing permit it.

## Reproducibility rules

- Pin source commits and model revisions.
- Pin Python dependencies transitively and require hashes.
- Record OS, architecture, Python, driver, CUDA/ROCm and runtime versions.
- Record model license and model-card revision.
- Verify every file by SHA-256 after transfer.
- Never run unreviewed install scripts automatically.
- Treat model repositories, custom nodes, notebooks and downloaded binaries as untrusted code.
- Keep personal datasets, voice samples, credentials and private media out of the public repository.

## Acceptance checklist

- [ ] Source lock uses immutable commit IDs.
- [ ] Model lock uses immutable model revisions.
- [ ] License and access review complete.
- [ ] All source and model files have SHA-256 records.
- [ ] Wheelhouse is platform-specific and hash-locked.
- [ ] Native installers and drivers are present.
- [ ] Bundle fits target storage.
- [ ] Offline machine has network disabled.
- [ ] Install and inference smoke tests pass.
- [ ] Restore and repeat-install test passes.
