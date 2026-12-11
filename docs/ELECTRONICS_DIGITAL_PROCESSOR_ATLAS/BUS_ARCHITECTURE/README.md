# Bus Architecture & Interconnect Engineering

**Workstream:** BAIE 0.2.0  
**Status:** PROPOSED / ENGINEERING BASELINE  
**Parent:** EDPA  
**Integration:** HES, Semiconductor Atlas, PESA, UEIL

## Scope

BAIE specifies bus and interconnect concepts across processor, memory, embedded, board and system levels. It uses existing EKTA taxonomy, evidence and component identity systems.

## Document map

- [System bus model](01_SYSTEM_BUS_MODEL.md)
- [Data bus engineering](02_DATA_BUS.md)
- [Address bus engineering](03_ADDRESS_BUS.md)
- [Power bus and PDN engineering](04_POWER_BUS.md)
- [Control and timing engineering](05_CONTROL_AND_TIMING_BUS.md)
- [Interconnect topologies and protocol families](06_INTERCONNECT_TOPOLOGIES.md)
- [Verification, safety and fault analysis](07_VERIFICATION_AND_SAFETY.md)
- [Protocol family engineering matrix](08_PROTOCOL_FAMILY_MATRIX.md)
- [Bus and PDN calculators](09_CALCULATORS_AND_MODEL_LIMITS.md)
- [Primary source register](SOURCE_REGISTER.md)

## Executable calculation layer

- `runtime/ekta_runtime/bus_calculations.py` — deterministic first-order bus throughput, address capacity, DC power-path and capacitor transient estimates.
- `tests/test_bus_calculations.py` — numerical and invalid-input regression tests.
- `schemas/bus-interface.schema.json` — machine-readable interface record contract.
- `examples/bus-interface-record.example.json` — schema-valid illustrative record; not a real hardware specification.

Focused tests: `python -m unittest discover -s tests -p 'test_bus_*.py' -v`.

The calculators are non-actuating estimates. They do not prove protocol compatibility, SI/PI closure, electrical safety or standards compliance.

## Core distinction

Data, address and control describe information and transaction functions. Power bus describes energy distribution. A bus-powered device may use a data interface and a separate power path; these must be modeled independently even when they share one connector or cable.

## Classification

Use existing domains: computer-engineering, electrical-electronic, semiconductor-ic, embedded-firmware, energy-power, networking-telecommunications, systems-engineering, safety-reliability and testing-verification-validation-quality.

Use existing layers: hardware-architecture, physical-implementation, firmware-control, and service-data where software-visible register/API contracts apply.

No new taxonomy IDs or component IDs are created here.
