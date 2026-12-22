# HES-SK-005 — Embedded Platform Bring-up

**Version:** 0.1.0 · **Mode:** PLAN_ONLY · **Risk:** HIGH when connected to hardware

## Objective
Prepare a staged, observable bring-up plan for MCU, MPU, FPGA or SBC platforms while separating offline build validation from physical device operations.

## Inputs
Board model/revision; schematic and pin map; datasheet/reference manual; boot configuration; firmware source; toolchain and dependency lock; power and debug interfaces.

## Procedure
1. Verify board identity, revision and authoritative pinout.
2. Review supply rails, sequencing, current limits, reset and clock requirements.
3. Confirm boot straps, flash layout, recovery path and debug access.
4. Validate toolchain, board support package, dependencies and reproducible build inputs.
5. Run static checks and host-side tests where applicable.
6. Produce a build-only manifest and binary hash.
7. Prepare a human-reviewed bench procedure with current limits, probes, stop conditions and recovery.
8. Confirm the exact target device and explicit authorization before any programming or power-on action.
9. Capture serial/debug logs and measurements with setup metadata.
10. Compare observed behavior with expected boot/state transitions and preserve anomalies.

## Outputs
Board profile; pin/interface map; build manifest; staged bring-up procedure; log and measurement record; issue list.

## Verification
Build reproducibility is tested separately from device boot verification. A build PASS never implies flash or hardware PASS.

## Stop conditions
Unverified board identity; unknown voltage levels; missing current limit; no recovery path; ambiguous target; absent authorization.
