# HES-SK-004 — PCB Design Review

**Version:** 0.1.0 · **Mode:** READ_ONLY · **Risk:** MEDIUM

## Objective
Review an existing PCB design for electrical, layout, manufacturing, assembly, test and service constraints.

## Inputs
Schematic, PCB source/export, stack-up, design rules, footprints, BOM, fabrication/assembly constraints and target manufacturer capabilities.

## Procedure
1. Confirm board revision, CAD tool/version and source/export integrity.
2. Cross-check schematic/netlist against PCB connectivity.
3. Review layer stack-up, dielectric data, copper weights and impedance constraints.
4. Inspect power/return paths, decoupling loops, current capacity and thermal relief.
5. Review high-speed, clock, analog, RF and isolation boundaries as applicable.
6. Check clearances, creepage, edge constraints, vias, annular rings and manufacturing tolerances against applicable design rules.
7. Inspect footprints, polarity, pin-1, connector orientation and component substitutions.
8. Review DFM, DFA, DFT, programming/debug access and test points.
9. Record ERC/DRC results with tool version and rule-set revision.
10. Produce prioritized findings and recommended corrections; do not silently edit source.

## Outputs
Review checklist; findings with severity/location; netlist comparison; DFM/DFT risks; release-readiness recommendation.

## Verification
Critical findings are reproducible from the exact revision and rule set. Fabrication outputs are compared with the approved source revision.

## Stop conditions
Missing source revision; unknown stack-up for controlled impedance; absent safety spacing requirements; incomplete manufacturing constraints.
