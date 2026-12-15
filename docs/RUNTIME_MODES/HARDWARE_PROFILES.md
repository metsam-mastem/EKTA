# EKTA Hardware Profiles and Capacity Planning

## 1. Sizing principles

The figures in this document are planning bands, not official EKTA minimum requirements or benchmark results. Actual capacity depends on repository size, concurrent users, file types, indexing strategy, model quantization, context length, KV cache, runtime overhead, GPU backend, thermal limits and workload mix.

Do not purchase a GPU until measurements show that local inference or accelerated processing is a real bottleneck.

## 2. Hardware classes

| Profile | Indicative configuration | Suitable workloads | Limitations |
|---|---|---|---|
| Mobile Edge Node | ARM64; 8–12 GB RAM; 20–50 GB free storage | PWA, browsing, small records, local Git, light scripts | Thermal and background execution limits; small models only |
| Basic Laptop | 4–8 CPU cores; 8–16 GB RAM; SSD | Runtime, docs, Git, basic search and development | Limited concurrency and local AI |
| Local Engineering Node | 6–8+ CPU cores; 16–32 GB RAM; 1 TB NVMe | Runtime, SQLite/FTS, document processing, tests, small models | GPU inference may be slow |
| AI Workstation | 8–16+ CPU cores; 32–64 GB RAM; 12–24 GB VRAM class GPU; 2 TB NVMe | Larger local models, embeddings, OCR/vision and parallel jobs | Power, heat, cost and VRAM limits |
| Dedicated Compute Server | 128 GB+ RAM; one or more GPUs; multi-TB NVMe; 2.5/10 GbE | Multi-user inference, remote workers, heavy indexing and simulation | Operational, security and energy cost |
| NAS / Backup Node | ECC where practical; mirrored storage; network link | Versioned artifacts and backup targets | Not a substitute for application DB or compute node |

These are indicative tiers, not promises that every model of a stated size will fit.

## 3. Mobile device profile

A compatible ARM64 Android device can be used as an edge client and experimental local runtime host. Validate:
- Python package compatibility on Android/Termux;
- available storage and RAM under actual load;
- thermal throttling and battery consumption;
- Android background process restrictions;
- local server lifecycle and browser origin behavior;
- model runtime backend support.

The prior conversational device specification is not a verified benchmark. No Android installation or offline runtime test is claimed by this document.

## 4. CPU, RAM and storage

- CPU: prioritize adequate single-thread performance for interactive APIs and enough cores for indexing/tests.
- RAM: size for concurrent processes, Python runtime, DB cache, parsers and model context—not only model weights.
- NVMe: use for database/index latency and large artifact workflows.
- Backup: use a separate physical or remote target; a second partition is not an independent backup.
- Network: Gigabit is a reasonable baseline for a single node; 2.5 GbE or 10 GbE may help with large artifacts and multi-node workloads.

## 5. GPU decision rule

Purchase/allocate a GPU only after:
1. selecting representative model and quantization;
2. measuring peak VRAM and system RAM;
3. benchmarking tokens/sec or task latency;
4. measuring concurrent request behavior;
5. estimating power and cooling;
6. comparing GPU purchase with cloud inference cost and privacy constraints.

A 12–24 GB VRAM class is a useful planning range for some local workloads, not a guarantee of any specific model/context configuration.

## 6. Recommended cost-conscious deployment

Start with an existing laptop or phone as client, plus one local engineering node if required. Use cloud inference selectively for tasks that exceed local capacity. Keep the hardware architecture upgradeable through provider adapters rather than binding EKTA to a single GPU vendor.

## 7. Measurement record

Every benchmark should record device model, OS/build, CPU, RAM, GPU/VRAM, storage, power mode, software versions, model and quantization, context size, dataset, warm-up, concurrency, latency distribution, throughput, peak memory, temperature and test logs.
