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
