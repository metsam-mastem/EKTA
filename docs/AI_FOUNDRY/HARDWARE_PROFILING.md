# Hardware profiling and model selection

## Purpose

Profile the actual host before downloading multi-gigabyte checkpoints. Unknown CPU/GPU/RAM/storage must remain UNKNOWN; never substitute guessed values.

## Automated probe

```bash
python tools/ai_foundry/hardware_probe.py
python tools/ai_foundry/hardware_probe.py --json build/ai-foundry/hardware.json
```

The standard-library probe reports OS, architecture, CPU identity/core counts, total/available RAM where available, disk capacity and best-effort GPU discovery from common system commands. It does not install drivers or run a benchmark.

## Manual commands

### Windows PowerShell

```powershell
Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors
Get-CimInstance Win32_ComputerSystem | Select-Object TotalPhysicalMemory
Get-CimInstance Win32_VideoController | Select-Object Name,AdapterRAM,DriverVersion
Get-PhysicalDisk | Select-Object FriendlyName,Size,MediaType
nvidia-smi
```

### Linux

```bash
lscpu
free -h
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
lspci -nn | grep -Ei 'vga|3d|display'
nvidia-smi
rocminfo
```

Commands may be unavailable; missing data is reported as unknown, not as zero.

## Model fit dimensions

- Weight storage: checkpoint bytes plus tokenizer, encoders, VAE, adapters and auxiliary files.
- Runtime memory: weights plus KV cache, activations, workspaces, context length, batch size and runtime overhead.
- CPU: instruction set, core count, memory bandwidth and quantization kernels.
- GPU: exact device, VRAM, compute capability, driver, CUDA/ROCm/Metal and supported kernels.
- Storage: free space, read throughput and room for temporary files and duplicate versions.
- Media generation: resolution, frame count, temporal length, precision, offload and attention implementation.
- Edge devices: accelerator compatibility, operator coverage, RAM, flash, latency and power budget.

Do not infer VRAM needs from model parameter count alone. Use the exact upstream inference recipe and then benchmark the selected revision on the target machine.

## Conservative screening bands

These are rough candidate filters, not guarantees:

| Host profile | First candidates to test | Avoid assuming |
|---|---|---|
| 8 GB RAM, CPU only | sub-2B quantized LLMs, small ASR | image/video diffusion |
| 16 GB RAM, CPU only | 1B–4B quantized LLMs | fast large-model inference |
| 32 GB RAM, CPU or modest GPU | 4B–8B quantized LLMs; lightweight image workflows if VRAM permits | high-resolution video generation |
| 32 GB system RAM + 12 GB VRAM | 7B/8B quantized LLMs; SDXL with memory optimizations | every FLUX/Wan configuration |
| 64 GB RAM + 24 GB VRAM | medium LLMs and selected image/video models | guaranteed fit for all video checkpoints |
| 128 GB RAM + 48 GB VRAM or multi-GPU | larger LLMs and selected video pipelines | zero tuning or unlimited concurrency |

## Required benchmark record

Record model ID/revision/hash, quantization, runtime version, OS, CPU, GPU/VRAM, RAM, driver, context, resolution, batch, cold-start time, tokens/sec or frames/sec, peak RAM/VRAM, errors and thermal/power limits. Do not promote a model to recommended until a repeatable local test exists.
