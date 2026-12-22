# AI Foundry tools

All scripts in this directory use Python's standard library only.

## Hardware inventory

`python tools/ai_foundry/hardware_probe.py --json build/ai-foundry/hardware.json`

## Catalog validation

`python tools/ai_foundry/model_fetch.py validate-catalog`

## Model bundle checksums

`python tools/ai_foundry/model_fetch.py hash-tree offline-bundle/models/MODEL-ID --output offline-bundle/manifests/MODEL-ID.sha256.json`

The manifest output must be placed under `offline-bundle/manifests/`. The verifier expects each model folder at `offline-bundle/models/<root_name>/`.

`python tools/ai_foundry/model_fetch.py verify-bundle --root offline-bundle`

## Third-party source acquisition

Prepare a reviewed lock file with exact immutable commit SHAs (40 lowercase hexadecimal characters). See `docs/AI_FOUNDRY/OFFLINE_ACQUISITION.md`. The script refuses branch names and tags without a resolved immutable commit. It never runs install/build scripts.


## Approved model acquisition

1. Copy `docs/AI_FOUNDRY/model-lock.example.json` to a private bundle lock file.
2. Fill in the exact OWNER/MODEL repository and immutable 40-character commit SHA.
3. Review the exact model card/license; set `license_reviewed: true`, provide a non-empty `license_review_note`, and set `approved_for_acquisition: true` only after review.
4. Install the official Hugging Face CLI on a connected staging machine and authenticate using its normal local auth store.
5. Run:

```bash
python tools/ai_foundry/model_fetch.py acquire-model --lock offline-bundle/manifests/model-lock.json --model-id qwen3-4b --bundle-root offline-bundle
python tools/ai_foundry/model_fetch.py verify-bundle --root offline-bundle
```

The command refuses mutable revisions, unreviewed or unapproved locks, unsafe destinations and overwrites. It records repository ID, revision, license-review note, acquisition timestamp, file inventory and SHA-256. A successful hash check proves byte integrity against the manifest, not publisher authenticity or redistribution permission. No model weights are committed to public Git.
