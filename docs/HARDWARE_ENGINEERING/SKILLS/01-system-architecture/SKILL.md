# HES-SK-001 — Hardware System Architecture

**Version:** 0.1.0 · **Mode:** ANALYZE · **Risk:** MEDIUM

## Objective
Convert a product or subsystem intent into a traceable, reviewable hardware architecture and verification strategy.

## Inputs
Problem statement; use environment; performance targets; cost/size/power constraints; interfaces; operating conditions; regulatory context; lifecycle expectations.

## Preconditions
Scope and intended use are explicit. Unknown requirements are marked unknown. Safety-critical use is escalated to a qualified human authority.

## Procedure
1. Define system boundary, stakeholders, operating modes and external interfaces.
2. Convert needs into measurable requirements with units and acceptance thresholds.
3. Decompose functions and allocate them to electrical, electronic, mechanical, compute and firmware elements.
4. Develop at least two viable architecture alternatives where meaningful.
5. Compare cost, power, performance, risk, supply chain, repairability and verification burden.
6. Define interfaces, power tree, clocks/resets, data/control paths and mechanical boundaries.
7. Build power, thermal, timing and resource budgets with margins and assumptions.
8. Perform preliminary hazard and failure-mode analysis.
9. Map every requirement to one or more verification methods.
10. Record decisions, open issues and evidence gaps.

## Outputs
System context; requirements matrix; block diagram; interface register; budgets; risk register; decision records; verification matrix.

## Verification
Independent reviewer confirms traceability, unit consistency, interface completeness, explicit assumptions and closure plan for critical risks.

## Stop conditions
Unbounded scope; missing operating envelope; unknown safety classification; contradictory requirements; unsupported component rating.
