# 07 — Verification, safety and fault analysis

## 1. Verification layers

1. Requirements review: measurable bandwidth, latency, address, power, timing and fault requirements.
2. Architecture review: topology, endpoint roles, protocol and boundary assumptions.
3. Static checks: pin map, net constraints, address overlap, clock constraints and power budgets.
4. Simulation/modeling: protocol behavior, transaction ordering, timing, SI/PI and thermal models as appropriate.
5. Implementation inspection: schematic, PCB, connector, routing, return path, protection and component ratings.
6. Bench verification: measured electrical behavior and protocol operation on an identified revision.
7. System validation: workload, environment, reliability, recovery and acceptance conditions.

## 2. Required fault cases

Data contention, stuck-at, short/open and intermittent connection; address alias, overlap, decode failure and access violation; clock loss, excessive skew/jitter, CDC failure and reset race; timeout, deadlock, starvation, buffer overflow and protocol desynchronization; brownout, overvoltage, overcurrent, reverse current, inrush and thermal shutdown; ground offset, ESD, surge, EMI and isolation breakdown where applicable; hot-plug, partial insertion, cable mismatch and power/data sequencing faults.

## 3. Evidence record

Every test should include requirement ID, design revision, exact component/firmware/tool versions, procedure revision, setup, environment, instrument identity and calibration status, raw data/logs, uncertainty, expected limits, observed result, deviations and reviewer.

## 4. Status semantics

Use PASS, FAIL, NOT RUN and BLOCKED for test outcomes. Use PROPOSED, RESEARCHED, IMPLEMENTED, VERIFIED and VALIDATED for artifact maturity. Never mark a physical interface VERIFIED from documentation review alone.

## 5. Safety gates

Physical energization, high-current testing, mains/high-voltage work, hot-plug testing, programming and destructive device operations require exact hardware identification, rated equipment, reviewed procedures and explicit authorization. Unknown pinouts and unverified connector mappings are a stop condition.

## 6. Release criteria

A bus implementation is ready for release only when compatibility, timing, power, fault behavior, security/isolation, test coverage, limitations and evidence lineage are reviewed against the intended operating envelope.
