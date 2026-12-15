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
