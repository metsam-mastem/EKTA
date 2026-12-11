# UEIL Capability Model

## Purpose

The capability model describes what a node, device, adapter or toolchain can do. It is descriptive and discoverable; it is not an authorization grant. A capability is usable only after identity, policy, safety, compatibility, resource and approval checks succeed.

## Required capability fields

Stable capability key and semantic version; provider node, adapter and tool version; operation and engineering domain; input/output schemas and formats; preconditions, postconditions and side effects; execution mode; CPU/RAM/GPU/VRAM/storage/network/time requirements; risk class and approvals; safety interlocks; license and data-handling constraints; observability, timeout, cancellation and recovery behavior; and evidence required to claim success.

## Capability groups

| Group | Examples | Default exposure |
|---|---|---|
| Knowledge | Search, retrieve, cite, compare | Read-only |
| AI inference | Local inference, embeddings, vision | Bounded local process |
| Compute | CPU/GPU/HPC jobs | Sandboxed |
| CAD / EDA | Inspect, import, export, design checks | Read-only before mutation |
| Simulation | SPICE, FEM, CFD, multibody, thermal | Sandboxed |
| Embedded | Compile, static analysis, package | Sandboxed; flashing separately gated |
| Device discovery | Identify, enumerate interfaces, read health | Read-only |
| Measurement | Acquire samples and instrument metadata | Instrument and calibration checks |
| Fabrication | Slice, toolpath preview, job preparation | Preview-only before machine enable |
| Robotics | Simulate, inspect state, plan motion | Simulation-only before actuation |
| Network / cloud | Provision worker, transfer, dispatch | Deny by default |
| Verification | Run procedure and compare limits | Evidence-bound |

## Risk classification

- R0_INFORMATIONAL: no external side effects.
- R1_REVERSIBLE_LOCAL: bounded local file generation in approved workspace.
- R2_RESOURCE_CONSUMING: CPU/GPU/storage/network jobs with quotas.
- R3_DEVICE_INTERACTION: USB, serial, GPIO or instrument configuration.
- R4_PHYSICAL_HAZARD: motion, heat, laser, high voltage/current, pressure or hazardous process.
- R5_SAFETY_CRITICAL: failure may cause serious injury, major damage or critical-function loss.

R4/R5 require independent safety engineering, physical interlocks and competent human supervision. An AI agent cannot approve its own action or override an interlock.

## Lifecycle

DISCOVERED → DESCRIBED → CONTRACT_VALIDATED → POLICY_REVIEWED → ENABLED. Other states: SUSPENDED, DEPRECATED and BLOCKED. Enablement is deployment-specific and tied to exact adapter/device versions.

## Scheduling

Consider capability match, node health, hardware compatibility, memory/VRAM, thermal and power envelope, storage, data locality, license, privacy, cost, queue, priority and deadline. Scheduler proposes placement; policy authorizes it. No workload is sent to cloud by default.

A zero process exit code is not sufficient engineering success. PCB export, ERC, DRC, manufacturability review and physical validation are separate results.
