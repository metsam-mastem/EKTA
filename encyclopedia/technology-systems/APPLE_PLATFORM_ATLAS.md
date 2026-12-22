# Apple Platform and Silicon Engineering Atlas

**Status:** DRAFT research baseline | **Date:** 2026-12-09

## System boundary

Apple's platform is best studied as a vertically integrated system spanning custom silicon, device boards, firmware, operating systems, frameworks, developer tools, services and product lifecycle. Public documentation supports platform/API claims; it does not disclose every microarchitectural, physical-design or manufacturing detail.

## Technical map

- **Silicon:** Apple-designed SoCs for iPhone, iPad, Mac and other devices. CPU, GPU, Neural Engine, media engines, memory controllers, display/I/O and security blocks vary by generation and SKU.
- **Memory:** unified-memory architecture in supported Apple silicon Macs and devices; do not generalize memory capacity, bandwidth or coherency behavior across product lines.
- **Operating systems:** macOS, iOS, iPadOS, watchOS, tvOS and visionOS; shared foundations do not mean identical APIs or entitlements.
- **Graphics/compute:** Metal is the primary low-level graphics and GPU-compute API family. Record OS version, GPU family and feature-set support.
- **ML:** Core ML and related system frameworks expose hardware-accelerated model execution; actual device placement and supported operations depend on model, OS and hardware.
- **Virtualization:** Apple Hypervisor and Virtualization frameworks provide APIs for hardware-assisted virtualization and VM lifecycle/device integration, subject to platform constraints.
- **Developer ecosystem:** Xcode, Swift, Clang/LLVM toolchains, Instruments, signing, entitlements, App Store distribution and platform SDKs.
- **Security:** Secure Enclave, hardware-backed key protection, code signing, sandboxing and platform security controls; describe exact feature support per device generation.

## Architecture questions

1. Which SoC generation and exact device SKU is under study?
2. Which CPU/GPU/Neural Engine capabilities are public and which remain undocumented?
3. What memory capacity/bandwidth and thermal envelope apply to the exact device?
4. Which Metal feature set, shader language and OS API version are supported?
5. What Core ML operations are delegated to CPU, GPU or Neural Engine for the exact model?
6. Which virtualization APIs, guest architectures and device interfaces are available?
7. How do signing, entitlements, sandbox and lifecycle constraints affect deployment?

## Evaluation protocol

Record exact device identifier, chip generation, OS build, SDK/Xcode version, API feature set, model and precision, thermal/power state, workload, latency distribution and energy if measurable. Never infer private chip details from application benchmarks alone.

## Primary sources

- Apple silicon developer documentation: https://developer.apple.com/documentation/apple-silicon
- Metal: https://developer.apple.com/metal/
- Metal documentation: https://developer.apple.com/documentation/metal
- Core ML: https://developer.apple.com/documentation/coreml
- Hypervisor: https://developer.apple.com/documentation/hypervisor
- Virtualization: https://developer.apple.com/documentation/virtualization
- Platform security: https://support.apple.com/guide/security/welcome/web

## Open gaps

Exact generation-level SoC maps, memory subsystem detail, Neural Engine operator coverage, Metal feature matrices, Core ML delegate placement, virtualization limits, product lifecycle and independent reproducible benchmarks remain to be researched per model.
