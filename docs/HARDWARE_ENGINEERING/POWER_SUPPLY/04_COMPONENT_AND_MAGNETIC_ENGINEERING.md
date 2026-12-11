# PESA 04 — Component and Magnetic Engineering

## Identity and evidence
Use exact manufacturer part number and authoritative manufacturer evidence. Reuse EID and the semiconductor atlas. Capture manufacturer, MPN, package, marking, datasheet revision/date, lifecycle, electrical/thermal limits, recommended conditions, absolute maximum ratings, application notes and source hash. Absolute maximum ratings are stress limits, not normal operating targets.

## Semiconductor devices
- Diodes: reverse voltage, forward/surge current, reverse recovery, leakage, junction capacitance, thermal impedance and package.
- MOSFETs: VDS, ID under stated thermal conditions, RDS(on) versus gate voltage/temperature, gate charge, Coss, Crss, body diode, SOA, avalanche, switching energy and package inductance.
- IGBT, GaN and SiC: switching/conduction trade-offs, gate drive, short-circuit/SOA behavior, parasitics, EMI sensitivity, temperature and cost using device-specific evidence.
- Controllers/drivers: UVLO, current sense, oscillator, soft-start, control mode, slope compensation, fault response, drive current, delay, dead time and isolation.

## Passive components
Capacitors: tolerance, voltage rating, ripple current, ESR/ESL, bias derating, temperature and lifetime. Inductors: inductance under bias, saturation current, RMS heating current, DCR, core/winding loss and temperature. Resistors: power, pulse energy, voltage coefficient, tolerance and thermal behavior. Current-sense elements: Kelvin connection, parasitic inductance, pulse rating and thermal drift.

## Magnetics design
Record topology, waveform, frequency, input/output envelope, volt-second balance, target inductance, peak/RMS current, flux density, core geometry/material, effective area, magnetic path, turns, gap, winding arrangement, insulation, copper area, skin/proximity effects, core/copper loss and temperature rise.

First-order relations include v = L di/dt and E = 1/2 L I². Transformer induced voltage follows Faraday's law. Equations must state waveform, units, core assumptions and limits. Analyze saturation, fringing, winding capacitance, leakage inductance and insulation coordination separately.

## Thermal design and derating
Estimate conduction, switching, magnetic, gate-drive, control and snubber losses. Build a junction-to-ambient thermal network including interface, copper, vias, heatsink, airflow and enclosure. Use transient thermal impedance for pulsed operation and verify with calibrated measurement. Derating is project/standard-specific; record rationale, not invented universal percentages.

## Selection record
Each critical part links to designator, function, MPN, manufacturer source, datasheet revision, operating point, worst-case stress, derating analysis, thermal calculation, alternate approval, procurement evidence and verification status.