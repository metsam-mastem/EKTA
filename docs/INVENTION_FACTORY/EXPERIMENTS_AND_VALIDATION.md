# Experiments, Verification and Validation

**Status:** Proposed test governance

## 1. Experiment record

Every experiment must record:

- experiment ID and linked product/requirement IDs;
- hypothesis and null/alternative interpretation where applicable;
- apparatus, wiring/mechanical setup and revision;
- bill of materials and component variants;
- instrument identity, calibration status and measurement uncertainty;
- firmware/software/tool versions and configuration;
- environment (temperature, humidity, lighting, RF conditions, load);
- procedure, safety controls and stop conditions;
- raw data location and digest;
- analysis method, exclusions and uncertainty;
- result, deviations, conclusion and next action;
- operator/reviewer and timestamp.

Never store only a chart or summary when raw data can be retained safely.

## 2. Initial experiment matrix

| Experiment | Baseline | Primary metrics | Stop / safety conditions |
|---|---|---|---|
| Solar intermittent sensor | Battery-powered reference logger | energy in/out, cold starts, sample loss, uptime | overvoltage, cell heating, unstable supply |
| RF harvesting feasibility | calibrated RF power measurement without active device | received power vs distance/orientation, conversion efficiency | RF exposure and legal power limits |
| PHYSICS-CORE audio | conventional MCU/DSP pipeline | latency, energy/inference, precision/recall, false alarms | unsafe motor coupling, clipping, excessive temperature |
| FIELDWEAVE sensor node | fixed wired sensor | packet loss, coverage, timestamp drift, recovery | loss of safe operator control |
| Vine robot | passive kinematic model | reach, steering error, force, recovery, fatigue | pressure/force limit, material rupture, entrapment |
| Swarm prototype | one-agent and no-communication controls | collision rate, synchronization, task completion | uncontrolled motion or unsafe battery condition |
| Modular assembly | manual assembly baseline | placement error, cycle time, failed connections | pinch points, unexpected actuation |
| Hardware IR | manually reviewed design | schema validity, traceability, unresolved constraints | invalid pin/power/thermal assumptions |

## 3. Verification versus validation

- **Verification:** did the artifact satisfy its specified requirements?
- **Validation:** does it solve the intended real-world problem for its intended users and environment?

A passing unit test verifies a bounded software behavior; it does not validate physical performance.

## 4. Stage gates

1. **G0 — Intake:** problem statement, source and owner recorded.
2. **G1 — Evidence:** primary sources, license, prior-art search plan and uncertainty reviewed.
3. **G2 — Feasibility:** bounded requirements, risk and first experiment approved.
4. **G3 — Prototype:** reproducible artifact and build instructions exist.
5. **G4 — Verification:** tests pass with retained evidence.
6. **G5 — Validation:** target users/environment and acceptance criteria are evaluated.
7. **G6 — Productization:** maintainability, supply chain, safety, security, documentation and support reviewed.

Passing one gate does not imply passing later gates.

## 5. Evidence statuses

Use only evidence-backed states: PASS, FAIL, NOT RUN, BLOCKED. Include tool and version, date, exact command or procedure, result summary and artifact reference.

## 6. Initial 90-day sequence (planning estimate)

- Days 1–15: source audit, licenses, requirements and test protocols.
- Days 16–30: solar intermittent sensor and audio baseline.
- Days 31–45: PHYSICS-CORE signal pipeline and metrics.
- Days 46–60: FIELDWEAVE fixed-node demonstrator and local dashboard integration.
- Days 61–75: safe soft-robotics or modular-mechanics bench feasibility spike.
- Days 76–90: reproducibility review, deviations, cost/supply analysis and next-stage decisions.

This is a proposed schedule, not a commitment or evidence that work has begun.
