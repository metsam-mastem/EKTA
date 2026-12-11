# Invention Factory — Primary Source Audit 001

**Access date:** 2026-12-11  
**Status:** Primary-source metadata reviewed; independent builds and reproductions NOT RUN.

## Executive findings

This audit promotes six source records from unverified discovery leads to primary-source-reviewed metadata. It does not promote the underlying engineering concepts to independently validated or reusable components.

| Source ID | Project | Pinned revision | License finding | Most useful EKTA implication |
|---|---|---|---|---|
| EKTA-SRC-000101 | ANCHOR | da716bf | Asset-level split: BSD-3-Clause software, CERN-OHL-W-2.0 hardware, CC-BY-4.0 docs/gesture data, ODC-BY-1.0 ECG data | Strongest concrete PHYSICS-CORE analog temporal-compute study; reproduce a conventional baseline first. |
| EKTA-SRC-000102 | BFree | 9c01c42 | MIT | Practical intermittent-computing architecture, but tied to a specific MCU/shield/interpreter stack. |
| EKTA-SRC-000103 | YANA | 0656ec4 | EUPL-1.2 software, CERN-OHL-W hardware, MIT-derived RTL portions | Candidate FPGA SNN toolchain; licensing and target-board requirements must be handled per component. |
| EKTA-SRC-000104 | OpenForma | cdd796e | MPL-2.0 | Strong reference architecture for typed hardware IR and agent-to-engineering workflows; alpha limits are explicit. |
| EKTA-SRC-000105 | WISP5 firmware | 604eee2 | BSD-2-Clause | Battery-free UHF RFID firmware and reader compatibility research. |
| EKTA-SRC-000106 | WISP5 hardware | 08332bc | BSD-2-Clause | Separate Altium hardware repository and BOM; revision age makes component lifecycle review essential. |

## Technical discoveries and non-obvious caveats

### 1. ANCHOR is not a generic memristor crossbar accelerator

The pinned project describes a 16×4 COTS memristor array. Its own architecture note says the encoder selects at most one row per sample; temporal memory is provided by analog leaky integrators. This is a more bounded and reproducible design than a claim of general-purpose analog matrix-vector compute.

The reported held-out results have important evaluation limits: gesture and ECG splits are segment-disjoint, not recording-disjoint. The stated read-path power excludes the host, acquisition equipment, oscilloscope and integrator circuits. These caveats must travel with every comparison or benchmark.

### 2. BFree's core invention is the execution-resume contract

BFree is not simply a solar panel connected to a microcontroller. It combines energy harvesting and buffering with FRAM checkpoint storage and a modified CircuitPython interpreter that restores program state after power failure. It also documents peripheral reinitialization caveats and a beta/recovery warning. The right EKTA experiment is a bounded compatibility study, not copying a generic "battery-free" label.

### 3. YANA and ANCHOR are complementary, not interchangeable

ANCHOR is an analog mixed-signal COTS memristor experiment. YANA is a digital FPGA SNN accelerator with an NIR-based software flow. A fair PHYSICS-CORE comparison should use the same signal task, dataset split, input conditioning, accuracy target, latency boundary and whole-system energy accounting. Compare system energy, not just a single array or accelerator block.

### 4. OpenForma changes the Hardware Compiler opportunity

OpenForma demonstrates a broad typed Hardware IR and domain-specific artifact workflow, but explicitly calls itself alpha and bounds its electrical validation. EKTA should not clone it. The differentiated opportunity is an EKTA-owned, tool-neutral requirements/evidence IR that maps to existing EID/HES records, imports/export adapters, and refuses to mark unvalidated output fabrication-ready.

### 5. WISP firmware and hardware must be treated as separate source packages

The WISP project wiki identifies WISP as an open, hackable battery-free sensing/computation/communication platform and links WISP5 firmware and hardware separately. Both repositories expose BSD-2-Clause metadata, but the firmware branch and hardware history differ. Reader models, regional RF rules, antenna and BOM lifecycle are separate engineering gates.

## License and reuse decision

- **Reference-only now:** all six source records remain reference material for this audit.
- **No source code or design assets copied:** EKTA's repository-wide license remains undecided.
- **No blanket project-level license assumption:** ANCHOR and YANA have mixed asset licenses; review file-level notices and dependencies before any reuse.
- **No patent or freedom-to-operate conclusion:** this is not a prior-art or legal opinion.

## Next bounded experiments

1. **PHYSICS-CORE baseline:** microphone or vibration sensor → analog conditioning → ADC → MCU/DSP classifier. Freeze a recording-disjoint test set; report latency, whole-board energy, precision/recall and false alarms.
2. **Intermittent sensing:** solar panel + energy buffer + power monitor + MCU logger. First measure cold-start, brownout, data-loss and recovery without adopting BFree's modified runtime.
3. **Hardware IR spike:** define one sensor-device system in an EKTA-owned typed IR; produce block diagram, pin/interface table and candidate BOM only. Run schema and constraint checks; no fabrication output.
4. **RF backscatter feasibility:** inspect WISP reader/antenna/region requirements and measure received power under legal, controlled conditions before any custom RF design.

## Provenance

Pinned commit SHAs and license notes are stored in [source-register.json](../../data/inventions/source-register.json). Claims are recorded in [claim-register.json](../../data/inventions/claim-register.json), using EKTA's existing claim ID and claim schema conventions. Upstream source material remains owned by its respective authors and licensors.
