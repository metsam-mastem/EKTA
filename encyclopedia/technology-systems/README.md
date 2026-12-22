# Global Technology & Computing Systems Atlas (GTCSA)

**EKTA knowledge workstream | Additive extension | 2026-12-07**

## Purpose

This workstream maps the technologies, architectures, engineering methods, developer ecosystems and industrial dependencies behind major computing and technology organizations. It is not a company directory or a ranking. Its unit of analysis is the **technology system**: a set of hardware, software, interfaces, supply-chain capabilities, standards, products and operational practices.

The workstream extends EKTA's existing semiconductor, processor, SoC, runtime, taxonomy, evidence and graph foundations. It does not replace existing records, taxonomies, project identities or canonical IDs.

## Navigation

- [Company and ecosystem atlas](COMPANY_ECOSYSTEMS.md)
- [Heterogeneous computing reference architecture](HETEROGENEOUS_COMPUTING_ARCHITECTURE.md)
- [Cross-vendor comparison matrix](CROSS_VENDOR_COMPARISON.md)
- [Research and source register](RESEARCH_REGISTER.md)

## Coverage model

Every organization is examined across these dimensions where applicable:

1. Business and product-system boundaries
2. Semiconductor design, IP and fabrication relationships
3. CPU, GPU, NPU, DSP, FPGA and domain-specific accelerators
4. Memory hierarchy, packaging, chiplets and interconnect
5. Firmware, drivers, operating systems and virtualization
6. Compilers, runtimes, SDKs, APIs and developer tools
7. AI frameworks, model serving, inference and distributed training
8. Cloud, data-center, edge, mobile and embedded deployment
9. Security, safety, reliability, observability and lifecycle
10. Standards, open-source projects, partner ecosystems and supply chain

Not every company owns every layer. EKTA distinguishes **design ownership**, **manufacturing**, **integration**, **platform control**, **service operation** and **ecosystem participation**. These roles must not be conflated.

## Evidence and status policy

- Official architecture manuals, specifications, developer documentation and product briefs are primary evidence for vendor-specific claims.
- Standards bodies and peer-reviewed work are preferred for vendor-neutral claims.
- Product-family claims must not be silently applied to every SKU, stepping, package or region.
- Marketing terms are captured as vendor terminology, not accepted as neutral engineering definitions.
- Every time-sensitive statement records an access date and should be rechecked before a release.
- This workstream's records are research baselines, not independent silicon validation.

## Existing EKTA integration

- Domains: `semiconductor-ic`, `computer-engineering`, `operating-systems-platforms`, `embedded-firmware`, `ai-ml-systems`, `networking-telecommunications`, `materials-manufacturing`, `systems-engineering`, `software-engineering`, `devops-sre`, `security-privacy`.
- Layers: existing EKTA layer IDs only; primarily `hardware-architecture`, `physical-implementation`, `firmware-control`, `operating-system`, `platform-runtime`, `service-data`, `application-agent`.
- Knowledge types: existing controlled values such as `architecture`, `component`, `specification`, `research`, `evidence`, `implementation`, `tool`, `platform`.
- Relations: use the existing controlled predicate vocabulary. Do not invent edge types inside canonical graph data.

## Non-goals

- No claim that EKTA is affiliated with, endorsed by, or partnered with any listed organization.
- No copying proprietary source code, confidential documents, restricted specifications or vendor assets.
- No unsupported ranking of companies or architectures.
- No automatic modification of existing canonical concepts.
- No merging of ACNF or Hybrid Fabric Lab into EKTA; EKTA may document public concepts and explicitly scoped cross-references only.

## Research maturity

Initial baseline compiled from retrievable prior conversation context and public vendor documentation on 2026-12-07. Coverage is intentionally broad; detailed model-level records, benchmark reproduction, supply-chain due diligence and independent hardware tests remain future work.

## Vendor engineering dossiers

The following focused dossiers extend the company-level atlas. They are research drafts, not exhaustive product/SKU specifications:

- [Apple platform and silicon engineering](APPLE_PLATFORM_ATLAS.md)
- [Intel CPU, GPU and oneAPI engineering](INTEL_PLATFORM_ATLAS.md)
- [Microsoft Windows, developer and Azure platform](MICROSOFT_PLATFORM_ATLAS.md)
- [Google TPU, Android and distributed systems](GOOGLE_PLATFORM_ATLAS.md)
- [Vendor source register](VENDOR_ATLAS_SOURCE_REGISTER.md)

NVIDIA's deeper engineering coverage is maintained separately in [NVIDIA Computing & Engineering Atlas](../nvidia-engineering/README.md). The GTCSA company-level overview remains the shared orientation layer; do not duplicate it in vendor dossiers.
