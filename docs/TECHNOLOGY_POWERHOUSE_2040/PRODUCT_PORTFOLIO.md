# TP2040 — Product Portfolio and Entry Strategy

**Document ID:** EKTA-TP2040-PORT-0001  
**Version:** 0.1.0  
**Status:** PROPOSED portfolio hypotheses

## 1. Portfolio rule

Do not launch a conglomerate of unrelated products. Establish one beachhead product, prove demand and delivery economics, then expand into adjacent capabilities. Each candidate must have an owner, customer, measurable job, alternatives, cost model, validation plan and explicit stop condition.

## 2. Candidate portfolio

| Candidate | Customer problem hypothesis | Initial form | Capital profile | Dependency |
|---|---|---|---|---|
| Heterogeneous Compute Toolkit | Mixed hardware is difficult to inventory, benchmark and deploy consistently | Software toolkit and adapters | Low–medium | Existing CPU/GPU hardware |
| Edge AI Node | Industrial/robotics teams need maintainable local inference | Modular edge appliance | Medium | Commodity compute, sensors |
| Engineering Lab Automation Kit | Small labs need controlled test/data workflows | Instrument adapters and evidence software | Low–medium | UEIL and supported instruments |
| FPGA Prototyping Modules | Developers need reproducible accelerator experiments | Reference designs and boards | Medium | FPGA access and toolchain |
| Industrial Vision Stack | Integrators need edge vision with measurable performance | Software + selected hardware | Medium | Camera, accelerator, customer data |
| Compute/Storage Appliance | Teams need local AI/data services with controlled cost | Integrated system | Medium–high | Hardware supply, support |
| Semiconductor IP | Customers need specialized reusable RTL or verification IP | Licensed IP | High expertise; variable capital | EDA, verification, foundry access |
| Semiconductor test tooling | Labs need affordable measurement/automation | Instruments and software | Medium–high | Calibration, safety, metrology |
| Robotics control platform | Integrators need reusable perception/control components | Software and reference hardware | High | Safety and field validation |
| Manufacturing equipment | Producers need specialized process automation | Industrial equipment | High | Production engineering and service |

Capital profile is qualitative, not a budget estimate.

## 3. Entry product selection

Score each candidate from 1 to 5 using evidence-backed ratings:

- Pain severity (20%)
- Access to identifiable buyers (15%)
- Time to demonstrable value (15%)
- Technical feasibility with current resources (15%)
- Differentiation and defensibility (10%)
- Gross-margin potential (10%)
- Reuse across adjacent products (10%)
- Regulatory and delivery risk (5%; inverse score)

Do not assign scores until interviews, competitor analysis and prototype feasibility evidence exist. A blank score is preferable to a fabricated score.

## 4. Recommended first hypothesis

Explore the **Heterogeneous Compute Toolkit** as the first product hypothesis because it can begin with software, reproducible benchmarking and commodity hardware. It can later inform edge appliances, FPGA modules and accelerator IP. This is a recommendation for discovery, not an approved product or proof of demand.

Minimum viable scope:
1. Detect and describe supported compute resources without privileged or unsafe probing.
2. Record software and driver versions.
3. Run a small set of transparent, reproducible workloads.
4. Report latency, throughput, memory use, power where measurable, and cost assumptions.
5. Compare results without unsupported cross-device generalization.
6. Export a signed or hashed evidence bundle.
7. Provide a clear compatibility and limitation matrix.

Out of scope for v0: universal device support, proprietary GPU compiler, autonomous firmware flashing, kernel replacement, custom silicon, multi-cloud scheduling and claims of performance leadership.

## 5. Product stage gates

- G0 Problem: at least 10 structured interviews across one target segment; repeated problem evidence; named buyer and budget context.
- G1 Feasibility: architecture, dependency and threat review; runnable prototype on at least two materially different compute configurations where available.
- G2 Value: benchmark protocol and baseline; measurable improvement or reduced operator effort against a stated alternative.
- G3 Pilot: at least one authorized pilot with success criteria, data handling and support boundaries.
- G4 Commercial: pricing tested, delivery process documented, support cost estimated and legal/licensing review completed.
- G5 Scale: repeatable onboarding, reliability, supply continuity, gross margin and customer retention evidence.

These are proposed gates; maintainers may revise thresholds based on segment and product risk.

## 6. Portfolio expansion rule

An adjacent product may begin only when the beachhead product has a validated user problem, a working deliverable, an accountable support owner and evidence of willingness to pay or strategic reuse. New business units are not created merely to reflect a technology category.
