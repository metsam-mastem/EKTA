# Model Acquisition

Model candidates are catalogued in [model-candidates.json](model-candidates.json). Model weights are not downloaded by the GitHub source acquisition workflow because they can be very large, gated, and governed by terms distinct from their code.

## Local controlled download

Install `huggingface_hub` in the intended environment, then download one model at a time:

```bash
python SOURCE/scripts/hf_model_fetcher.py \
  --repo-id Qwen/Qwen2.5-Coder-1.5B-Instruct \
  --revision main \
  --max-gb 8 \
  --accept-model-terms
```

The downloader resolves the selected revision to an immutable commit SHA, inspects model-card license metadata and gated status, preflights repository file sizes, enforces a size cap, downloads to an external cache, hashes each downloaded file and writes `ekta-model-manifest.json`. It never commits weights to EKTA or executes model code.

If the model card omits license metadata, the download is blocked unless `--allow-unverified-license` is explicitly supplied. If file sizes are missing, the download is blocked unless `--allow-unknown-size` is explicitly supplied. These flags permit acquisition despite uncertainty; they do not grant commercial or redistribution rights.

Set `HF_TOKEN` only for gated repositories after obtaining access from the model owner. Review model card, tokenizer, dataset and code terms separately. The resulting manifest always records `commercial_use_cleared=false`.

Official references: https://huggingface.co/docs/huggingface_hub/guides/download and https://huggingface.co/docs/huggingface_hub/guides/manage-cache.


## Commercial-use audit update (2026-12-17)

- Qwen2.5-Coder model cards report Apache-2.0; the code, tokenizer, datasets and dependencies still require their own checks. The 1.5B variant is the first mobile/low-memory candidate.
- Llama 3.2 uses Meta's Community License, not an OSI open-source license. Commercial use is subject to Meta's terms and restrictions.
- FLUX.1-dev is under the FLUX.1-dev Non-Commercial License and is **not approved for commercial production**. The candidate is retained only for non-commercial evaluation. FLUX.1-schnell is added as an Apache-2.0 alternative, subject to model/dependency review.
- Wan2.1 T2V 1.3B declares Apache-2.0; model/data and dependency review is still required.
- HunyuanVideo uses the Tencent Hunyuan Community License and its Hugging Face repository reports about 39.8 GB. It is not a default download.
- No model weights have been downloaded. Model revisions, file-size preflight and acceptance of terms remain mandatory.
