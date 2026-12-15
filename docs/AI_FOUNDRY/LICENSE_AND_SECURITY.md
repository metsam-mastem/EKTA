# AI Foundry — license, provenance and security policy

## Artifact classes have independent terms

The license of a source repository does not automatically cover model weights, datasets, tokenizer files, voice assets, custom nodes, codecs, fonts or third-party dependencies. Record each separately.

## Required review fields

- SPDX license identifier or explicit `NOASSERTION` / `LicenseRef-...` when unresolved.
- Canonical license URL and exact revision.
- Model card, acceptable-use policy and attribution requirements.
- Commercial-use, redistribution, derivative, output and geographic restrictions.
- Gated access or account requirements.
- Dataset provenance, consent and personal-data restrictions.
- Source repository commit and all bundled notices.
- SHA-256 and file inventory.

## Default-deny rules

- Automatic download, installation, execution and model promotion are disabled by default.
- No model weight, dataset or third-party binary enters public Git without explicit legal and security review.
- No secret, access token, private media, voice sample or personal dataset is included in a public bundle.
- No custom node, notebook, shell script or model-provided code is executed merely because it was downloaded.
- Plugins run with least privilege, bounded paths, resource limits and network disabled unless explicitly granted.
- Model output is untrusted input; validate files and generated code before opening or executing.
- Preserve upstream notices and attribution in the bundle.

## Provenance record

For each artifact preserve: artifact ID, type, upstream URL, immutable revision, owner, retrieval time, local path, byte size, SHA-256, license, review state, downloader/tool version and transformation history.

## Approval states

`DISCOVERED → REVIEW_REQUIRED → APPROVED_FOR_LOCAL_USE → ACQUIRED → HASH_VERIFIED → INSTALLED → SMOKE_TESTED`

Commercial redistribution is a separate approval state and must never be inferred from local-use approval.


## Enforced model-acquisition gate

The `model_fetch.py acquire-model` command requires a catalog-listed model ID, an exact Hugging Face repository matching the catalog upstream, a 40-character immutable commit SHA, a model-specific license identifier, `license_reviewed: true`, a non-empty `license_review_note`, and `approved_for_acquisition: true`. The example lock is deliberately unapproved. The command refuses mutable tags/branches, unknown catalog IDs, repository mismatches, unsafe paths, symlinked model/manifest roots and existing destinations. It invokes the local `hf` CLI without placing credentials in command arguments and records the reviewed lock fields in the hash manifest.

These booleans and notes are explicit operator attestations, not legal determinations. The maintainer must inspect the exact model card, license revision, acceptable-use policy, gated-access conditions and redistribution terms before approval. Local acquisition approval does not grant redistribution rights.
