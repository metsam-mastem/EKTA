# Microsoft Platform and Cloud Engineering Atlas

**Status:** DRAFT research baseline | **Date:** 2026-12-09

## System boundary

Microsoft's technology ecosystem spans Windows and system APIs, developer tools, enterprise platforms, cloud infrastructure, virtualization, gaming/graphics and AI services. Azure service abstractions must be distinguished from the underlying hardware and region-specific capabilities.

## Technical map

- **OS/platform:** Windows client/server, Windows kernel and system services, Win32/WinRT/.NET APIs, security and compatibility layers.
- **Linux interoperability:** WSL 1 compatibility architecture and WSL 2 lightweight-VM architecture are distinct; record kernel, networking, filesystem and device integration behavior by version.
- **Graphics/compute:** DirectX, Direct3D, DirectCompute and related runtime/driver interfaces; feature level and hardware support are distinct.
- **Developer tools:** Visual Studio, VS Code, .NET, C/C++ toolchains, MSBuild, PowerShell, Windows SDK and debugging/profiling tools.
- **Cloud:** Azure compute, storage, networking, identity, Kubernetes, observability and AI services. Record SKU, region, SLA, quota and service version.
- **AI:** model hosting, inference services, developer APIs and infrastructure accelerators; avoid assuming a public service maps to a single hardware SKU.
- **Security/operations:** identity, policy, endpoint management, secure boot, virtualization-based security and cloud governance.

## Architecture questions

1. Which Windows build, kernel mode, API contract and servicing channel apply?
2. Is the target WSL 1 or WSL 2, and what are the VM/network/filesystem boundaries?
3. Which DirectX feature level, shader model and driver version are required?
4. Which .NET runtime/SDK and ABI/native interop constraints apply?
5. Which Azure region, SKU, quota, network egress and service contract are relevant?
6. What identity, isolation, secret-management and observability controls are configured?

## Primary sources

- Windows developer documentation: https://learn.microsoft.com/windows/
- WSL documentation: https://learn.microsoft.com/windows/wsl/
- WSL architecture and open-source components: https://learn.microsoft.com/windows/wsl/opensource
- DirectX developer documentation: https://learn.microsoft.com/windows/win32/directx
- .NET documentation: https://learn.microsoft.com/dotnet/
- Azure architecture center: https://learn.microsoft.com/azure/architecture/

## Open gaps

Kernel and subsystem architecture by release, Windows driver model, DirectX feature matrix, WSL device/VM boundaries, Azure custom silicon/service mappings, Azure pricing/TCO and reproducible workload deployment remain open.
