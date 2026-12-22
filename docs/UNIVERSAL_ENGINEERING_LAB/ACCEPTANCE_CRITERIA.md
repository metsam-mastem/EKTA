# UEIL Acceptance Criteria and Verification Matrix

Status values: PASS, FAIL, NOT RUN, BLOCKED. Runtime criteria are NOT RUN unless exact evidence is linked.

| ID | Area | Acceptance criterion | Required evidence |
|---|---|---|---|
| UEIL-AC-001 | Architecture | No duplicate EKTA control plane, canonical store or registry | Architecture review and crosswalk |
| UEIL-AC-002 | Local install | Clean install on declared supported OS | Reproducible install log |
| UEIL-AC-003 | Offline | Core workflow succeeds without external network | Network-disabled test |
| UEIL-AC-004 | Identity | Project/device/adapter/artifact references stable | Schema and ID tests |
| UEIL-AC-005 | Capability | Schema rejects invalid or overbroad declarations | Positive/negative tests |
| UEIL-AC-006 | Authorization | Deny-by-default and operation-level grants enforced | Negative authorization tests |
| UEIL-AC-007 | Agent | Agent cannot grant itself access or bypass approval | Adversarial tool-call tests |
| UEIL-AC-008 | Sandbox | Untrusted task confined to declared workspace/resources | Isolation tests |
| UEIL-AC-009 | Device | Unknown device or unsupported command fails closed | Adapter fault tests |
| UEIL-AC-010 | Safety | E-stop/interlock works without host/network | Independent physical test |
| UEIL-AC-011 | Measurement | Calibration/setup metadata required for calibrated claims | Measurement audit |
| UEIL-AC-012 | Simulation | Solver, model, parameters and assumptions recorded | Reproducibility report |
| UEIL-AC-013 | Evidence | Outputs bind to inputs, revision and digest | Manifest/hash verification |
| UEIL-AC-014 | Network | No public device-control endpoint by default | Network scan/config review |
| UEIL-AC-015 | Cloud | Egress, cost and residency policy enforced | Deny/allow tests and cost record |
| UEIL-AC-016 | Recovery | Backup restore succeeds independently | Restore drill |
| UEIL-AC-017 | Supply chain | Tool/adapter versions and licenses recorded | SBOM and license report |
| UEIL-AC-018 | UX | Persian RTL and technical LTR fields render correctly | UI test evidence |
| UEIL-AC-019 | Resource control | CPU/RAM/VRAM/disk/time quotas stop runaway tasks | Load and timeout tests |
| UEIL-AC-020 | Release | Clean package install and documented rollback | Release evidence bundle |

No criterion is PASS merely because this table exists. Each result cites exact commit, environment, command/procedure, timestamp and artifact.
