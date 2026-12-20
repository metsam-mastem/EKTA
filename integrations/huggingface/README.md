# Hugging Face Resource Integration

Status: IMPLEMENTED (initial worker and catalog) / VALIDATION: NOT_RUN in GitHub Actions at authoring time.

## Purpose

Provide EKTA with a controlled, reproducible intake path for Hugging Face ecosystem resources and selected open-source AI tools. The integration separates:
- catalog metadata committed to EKTA;
- third-party source snapshots produced by the worker as workflow artifacts;
- model weights and datasets, which are not committed by default.

## Resource classes

| Class | Examples | Acquisition policy |
|---|---|---|
| Hub client | huggingface_hub | Shallow source snapshot |
| Model tooling | transformers, tokenizers, safetensors | Shallow source snapshot |
| Data tooling | datasets, evaluate | Shallow source snapshot |
| Training | accelerate, peft, trl | Shallow source snapshot |
| Image/audio | diffusers | Shallow source snapshot |
| Runtime | llama.cpp, Ollama, vLLM | Shallow source snapshot; host constraints apply |
| GPU kernels | kernels, flash-attn2 | Metadata/source reference; CUDA compatibility required |
| Serving/UI | Gradio, TGI, TEI | Shallow source snapshot |
| Model assets | tiny-gpt2, Qwen family | Metadata only by default; weights require a separate size/license/runtime decision |

## Worker

Run locally:

```bash
python scripts/huggingface_resource_worker.py --plan
python scripts/huggingface_resource_worker.py --download-tools --output-dir build/huggingface-resource-bundle
```

The plan command does not download anything. The download command clones only the allowlisted GitHub repositories in the catalog using shallow clones. It records source URLs, resolved commit SHAs, timestamps, and failures in a JSON report.

## GitHub Actions

The workflow supports manual execution and a weekly schedule. It uploads source snapshots and the report as a GitHub Actions artifact. The catalog, worker, and workflow are versioned in EKTA; downloaded third-party source trees are kept as run artifacts rather than copied into the EKTA Git history. This avoids repository bloat, preserves upstream licensing notices, and prevents unreviewed vendor code from silently becoming part of EKTA.

## Security and integrity

- The worker accepts no arbitrary repository URL from command-line input.
- It downloads only repositories explicitly listed in `registry/tool-catalog.json`.
- It uses shallow clones and records the resolved commit SHA.
- It does not execute downloaded code.
- It does not download model weights or datasets.
- It does not use Hugging Face tokens or GitHub secrets.
- It does not commit, push, publish, merge, or modify the default branch.
- Review each upstream license and security posture before integrating or redistributing source.

## Compatibility notes

Android/Termux is suitable for the Hub CLI, metadata work, and small CPU workflows. CUDA-based kernels (including FlashAttention) require a compatible NVIDIA CUDA/PyTorch environment; they are not a direct Android GPU installation target. Cloud GPU execution is a separate, cost-bearing operation and must be explicitly configured.

## Evidence states

- Catalog and worker source: IMPLEMENTED on the feature branch.
- Unit tests: included; NOT_RUN by this authoring operation.
- Source downloads: NOT_RUN until the workflow or local command is executed.
- Runtime/GPU compatibility: NOT_RUN.
- Third-party license review: required before redistribution or vendoring.
