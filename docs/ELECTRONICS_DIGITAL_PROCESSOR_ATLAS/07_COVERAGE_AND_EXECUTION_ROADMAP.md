# 07 — Coverage and execution roadmap

## Work packages
| ID | Work package | Outputs |
|---|---|---|
| EDPA-WP-01 | Scientific foundations | Concept map, equations, unit conventions and source-backed lessons |
| EDPA-WP-02 | Circuit theory and analog | Circuit methods, device models, worked analysis and simulation manifests |
| EDPA-WP-03 | Digital logic | Boolean methods, logic catalogs, timing, HDL examples and verification |
| EDPA-WP-04 | Processor engineering | ISA/microarchitecture concepts, datapath, memory and performance models |
| EDPA-WP-05 | Embedded interfaces | Peripheral/bus contracts, firmware boundary and real-time analysis |
| EDPA-WP-06 | EDA and verification | Tool capability dossiers, test matrices and evidence manifests |
| EDPA-WP-07 | Standards and sources | Standards metadata, applicability and provenance |
| EDPA-WP-08 | Laboratory curriculum | Safe exercises, fixtures, measured evidence and repair cases |

## Delivery phases
A. Structural coverage: validate ownership, cross-links, topic matrix and gaps.  
B. Canonical records: convert reviewed concepts into stable encyclopedia records and typed relations.  
C. Reproducible assets: add tested calculations, circuit examples, HDL examples and simulation manifests.  
D. Laboratory validation: select low-voltage/current-limited exercises after risk review and record actual measurements.  
E. Knowledge integration: connect search, graph, taxonomy, source and evidence systems.

## Acceptance criteria
- Every topic has a scope and owning EKTA subsystem.
- No duplicate component identity, taxonomy or standard registry.
- Technical claims have sources or are marked as derived hypotheses.
- Formulae use consistent units and documented assumptions.
- Digital timing and electrical compatibility are analyzed separately.
- ISA, microarchitecture, product class and physical package remain separate dimensions.
- Simulation, emulation, measurement and validation states are distinct.
- Safety gates precede physical execution.
- Cross-links resolve and existing files/IDs remain intact.
- CI/schema/validator checks run before VERIFIED status.

## Candidate open toolchain categories
Research candidates include ngspice, Qucs-S, KiCad, Verilator, Icarus Verilog, Yosys, GTKWave, cocotb, Renode, QEMU, OpenOCD, GHDL, LLVM and RISC-V GNU toolchains. Inclusion requires license, platform, maintenance, reproducibility, security and resource assessment. Listing a tool does not mean it is installed or validated.

## Initial maturity
PROPOSED / STRUCTURED RESEARCH BASELINE. No claim is made of exhaustive coverage, a complete component/standard database or executed laboratory experiments.
