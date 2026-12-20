# 07 — Infrastructure, Runtime and Deployment

## Compute hierarchy
CPU (API/parsing/orchestration); GPU (parallel tensor computation); TPU/NPU (specialized acceleration); RAM/VRAM (working set and KV cache); storage (weights/indexes/media); network (provider/worker/data exchange); edge devices (local/private interaction). Record memory bandwidth, thermal/power limits, driver/compiler compatibility and data egress.

## Deployment profiles
A. **Mobile/edge:** small quantized models, bounded context/concurrency, offline mode; phone thermal and battery limits are first-class.
B. **Developer workstation:** local runtime, API, local DB, filesystem/object store and developer telemetry.
C. **Single GPU server:** model server, gateway, queue, cache and monitoring; benchmark VRAM/concurrency.
D. **Multi-GPU cluster:** scheduler, parallelism, shared artifacts, load balancing, admission control and fault-aware workers.
E. **Hybrid cloud:** policy-aware local/remote routing; sensitive data stays local unless explicitly approved for egress.
F. **Multi-region enterprise:** tenant isolation, residency, DR, federation, key management and SLO/error budgets.

## Platform building blocks
Docker/OCI; Kubernetes; vLLM/SGLang/Triton; NATS/RabbitMQ/Kafka; PostgreSQL; Redis; S3/MinIO; PostgreSQL FTS/OpenSearch; pgvector/Qdrant/Milvus/Weaviate; OpenTelemetry/Prometheus/Grafana; external secret manager. These are candidates, not mandatory dependencies.

## Scaling dimensions
Request rate, concurrent sessions, tokens/s, context/KV footprint, media decode, embedding/reranking throughput, tool queue depth, corpus size/update rate and tenant count. Average latency alone hides tail behavior.

## Reliability
Define SLOs; deadlines, backpressure, circuit breakers, bounded retries, idempotency, health checks, graceful degradation, queue recovery and tested backup/restore.

## Cost model
`C_task = inference + tools + retrieval + storage + network + operations`. Track cost per successful task, failed/retried work, idle accelerator time, cache hit rate and human review effort.

## Local-first implementation
Start with one local runtime and a model that fits the actual device. Measure RAM/VRAM, time-to-first-token, tokens/s, thermals, energy and task quality. Add a vector DB, queue or cluster only when measurements justify it.
