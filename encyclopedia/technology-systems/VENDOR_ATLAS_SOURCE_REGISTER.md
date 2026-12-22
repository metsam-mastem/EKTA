# Vendor Atlas Source Register — Apple, Intel, Microsoft, Google

**Access baseline:** 2026-12-09  
**Evidence class:** primarily vendor/standards documentation. Vendor sources establish published vendor claims and API contracts, not independent performance validation.

| ID | Scope | Source | Use / caveat |
|---|---|---|---|
| VAS-APL-001 | Apple silicon | https://developer.apple.com/documentation/apple-silicon | Developer-facing platform information; not full internal microarchitecture disclosure |
| VAS-APL-002 | Metal | https://developer.apple.com/documentation/metal | Graphics and GPU compute API contracts; feature support is OS/GPU-family specific |
| VAS-APL-003 | Core ML | https://developer.apple.com/documentation/coreml | ML model deployment APIs; execution placement depends on device/model/runtime |
| VAS-APL-004 | Apple virtualization | https://developer.apple.com/documentation/virtualization | VM and device integration APIs; platform constraints apply |
| VAS-INT-001 | Intel SDM | https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html | ISA and system programming reference; cite exact volume/revision |
| VAS-INT-002 | oneAPI 2026 | https://www.intel.com/content/www/us/en/developer/articles/release-notes/oneapi-toolkit/2026.html | Release and hardware support changes; version-specific |
| VAS-INT-003 | SYCL | https://www.intel.com/content/www/us/en/docs/sycl/introduction/latest/index.html | Intel compiler implementation guidance; distinguish Khronos spec from implementation |
| VAS-INT-004 | OpenVINO | https://docs.openvino.ai/ | Model conversion/runtime/device plugins; version-specific operator support |
| VAS-MS-001 | Windows | https://learn.microsoft.com/windows/ | OS and API documentation; build/version matters |
| VAS-MS-002 | WSL | https://learn.microsoft.com/windows/wsl/ | WSL setup and behavior; distinguish WSL 1/2 |
| VAS-MS-003 | DirectX | https://learn.microsoft.com/windows/win32/directx | Graphics/compute API docs; feature-level and driver dependencies |
| VAS-MS-004 | Azure architecture | https://learn.microsoft.com/azure/architecture/ | Reference architectures; not a guarantee of service availability or cost |
| VAS-GOO-001 | TPU architecture | https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm | TPU VM/system architecture; generation and cloud SKU specific |
| VAS-GOO-002 | TPU platform | https://cloud.google.com/tpu | Product/service overview; availability and pricing change |
| VAS-GOO-003 | JAX TPU stack | https://docs.cloud.google.com/tpu/docs/jax-ai-stack | Framework/compiler stack; release compatibility matters |
| VAS-GOO-004 | XLA | https://openxla.org/xla | Open compiler project documentation; distinguish upstream behavior from cloud deployment |
| VAS-GOO-005 | Android | https://source.android.com/ | AOSP architecture and implementation; device vendor extensions differ |

## Standards and open ecosystems

- Khronos SYCL registry: https://registry.khronos.org/SYCL/ — SYCL 2020 revision 13 dated 2026-11-06 is listed by the registry. This is a standards source; implementation conformance and backend availability must be checked separately.
- Khronos OpenCL registry: https://registry.khronos.org/OpenCL/ — registry lists OpenCL 3.1, published 2026-09-17.
- UCIe specifications: https://www.uciexpress.org/specifications — UCIe 3.0/4.0 claims must be sourced to exact spec/revision and publicly accessible text before technical record promotion.
- CXL specification: https://computeexpresslink.org/ — use exact revision and public specification text; distinguish CXL.io, CXL.cache and CXL.mem.
- LLVM: https://llvm.org/docs/
- MLIR: https://mlir.llvm.org/

## Research discipline

Capture source title, organization, publication/revision date, retrieval date, product generation, exact claim, evidence class and confidence. Do not treat this register as proof that all sources have been read exhaustively. Use claim-level citations in final concept records.
