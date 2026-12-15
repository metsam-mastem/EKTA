# 03 — Model Families and Inference Systems

## Capability families
| Family | Input | Output | Typical use |
|---|---|---|---|
| Autoregressive LLM | Tokens/context | Tokens | Dialogue, code, extraction |
| Reasoning-tuned model | Context/problem | Text or structured output | Multi-step analysis |
| Vision-language | Images/video + text | Text/structured output | Visual QA, OCR, scene analysis |
| Image generation | Text/image conditioning | Image | Synthesis and editing |
| ASR | Audio | Text/timestamps | Transcription |
| TTS | Text/voice conditioning | Audio | Speech synthesis |
| Audio understanding/generation | Audio | Labels/text/audio | Sound analysis/creation |
| Video generation | Prompt/frames/video | Video | Synthetic clips/editing |
| Embedding | Text/image/audio | Vector | Similarity and retrieval |
| Reranker | Query + candidates | Scores/order | Retrieval precision |
| Classification/detection | Raw/structured input | Labels/boxes/scores | Routing and perception |
| Forecasting | Time series | Forecast/distribution | Operations |
| Spatial/action | Images/state/geometry | Coordinates/actions | Robotics |

A product may compose models; product capabilities do not prove separately exposed models or microservices.

## Architecture concepts
Transformer/attention; dense and Mixture-of-Experts models; encoder, decoder and encoder-decoder; diffusion/flow generative models; contrastive and dual-encoder representation learning; multimodal fusion; fine-tuning, adapters and preference optimization. Retrieval and policy controls are not replaced by fine-tuning.

## Inference stack
Model artifact and integrity → tokenizer/processor → admission/queue → scheduler/batching → KV cache → accelerator kernels → decoding/constrained output → streaming/cancellation → metrics/traces.

Optimization techniques include quantization, continuous batching, prefix caching, paged KV cache, speculative decoding, tensor/pipeline/expert parallelism, kernel fusion and distillation. Every optimization requires benchmarks on target hardware; lower precision can affect quality.

## Serving topology
```mermaid
flowchart LR
 C[Client] --> G[Gateway] --> Q[Admission queue] --> S[Scheduler] --> W[Worker pool]
 W --> M[Weights] 
 W --> K[KV cache]
 W --> O[Streamed response]
 S --> T[Metrics and traces]
 O --> C
```

## Model selection
Evaluate task quality, language/modality support, context, structured output, tool reliability, p50/p95/p99 latency, throughput, cost per successful task, privacy/retention/residency, local availability, license and support. Do not route solely by brand or a single benchmark.

## Lifecycle
Acquire → verify provenance/license → evaluate → register/version → staging → canary → monitor → promote → rollback/retire. Retain model card, artifact hash, runtime configuration, evaluation evidence and rollback reference.

## Runtime candidates
[vLLM](https://github.com/vllm-project/vllm), [SGLang](https://github.com/sgl-project/sglang), [TGI](https://github.com/huggingface/text-generation-inference), [llama.cpp](https://github.com/ggml-org/llama.cpp), [Ollama](https://github.com/ollama/ollama), [Triton](https://github.com/triton-inference-server/server). Candidates only; check license, hardware, model compatibility and release status.
