# Google Platform, TPU and Distributed Systems Atlas

**Status:** DRAFT research baseline | **Date:** 2026-12-09

## System boundary

Google's ecosystem spans Android, large-scale distributed services, Google Cloud, TPU accelerator systems, AI compilers/frameworks, Kubernetes and developer platforms. Distinguish public research, open-source projects, managed services and internal production infrastructure.

## Technical map

- **Accelerators:** TPU generations and pod/system topologies; exact matrix units, memory, interconnect and host configuration vary by generation.
- **Compiler/runtime:** XLA graph compilation and lowering, JAX programming model, TensorFlow ecosystem and framework-to-device execution.
- **Distributed AI:** SPMD partitioning, collectives, sharding, checkpointing, input pipelines, topology-aware placement and fault recovery.
- **Cloud:** Google Cloud compute/network/storage, GKE, Vertex AI and managed accelerator services; record region and SKU availability.
- **Mobile:** Android platform, Linux kernel base, HAL, ART runtime, framework APIs, security model and device/vendor fragmentation.
- **Developer/open source:** Kubernetes, Android Open Source Project, JAX, TensorFlow and associated tooling; governance/license varies by project.

## Architecture questions

1. Which TPU generation, host type, topology and runtime are involved?
2. Which JAX/XLA versions, compiler flags, sharding and precision policies are used?
3. How do interconnect topology, collective communication and input pipeline affect scaling?
4. What is the distinction between TPU VM, orchestration layer and managed cloud service?
5. Which Android version, kernel, HAL and device-specific implementation is relevant?
6. Which components are open source, managed service or proprietary internal implementation?

## Primary sources

- Cloud TPU architecture: https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm
- Cloud TPU overview: https://cloud.google.com/tpu
- JAX AI stack on TPU: https://docs.cloud.google.com/tpu/docs/jax-ai-stack
- JAX documentation: https://docs.jax.dev/
- XLA documentation: https://openxla.org/xla
- Android Open Source Project: https://source.android.com/
- Kubernetes documentation: https://kubernetes.io/docs/

## Open gaps

Generation-by-generation TPU architecture, exact topology and memory details, XLA lowering/partitioning behavior, compiler reproducibility, Android HAL and driver architecture, cloud SKU/region availability and independent scaling benchmarks remain open.
