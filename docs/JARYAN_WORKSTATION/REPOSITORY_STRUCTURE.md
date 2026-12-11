# JARYAN Workstation — Repository Structure

## Current additive implementation

```text
docs/JARYAN_WORKSTATION/
  README.md
  ARCHITECTURE.md
  WBS.md
  API_CONTRACTS.md
  REPOSITORY_STRUCTURE.md
  SECURITY_MODEL.md
  CICD.md
  ACCEPTANCE_TESTS.md
  MVP.md
  DEVICE_COMPATIBILITY.md
schemas/
  jaryan-workstation-action.schema.json
runtime/ekta_runtime/
  jaryan_workstation.py
tests/
  test_jaryan_workstation.py
.github/workflows/
  jaryan-workstation-ci.yml
```

## Target structure

```text
JARYAN Workstation subsystem
├── contracts/
│   ├── openapi/
│   ├── json-schema/
│   └── compatibility/
├── android/
│   ├── app/
│   ├── pairing/
│   └── device-bridge/
├── web/
│   ├── console/
│   └── operator-ui/
├── runtime/
│   ├── control-plane/
│   ├── workspace/
│   ├── process-broker/
│   ├── policy/
│   ├── audit/
│   └── adapters/
├── mcp/
│   ├── server/
│   └── tool-contracts/
├── sandbox/
│   ├── linux/
│   ├── oci/
│   └── capability-probes/
├── os-track/
│   ├── device-support/
│   ├── kernel/
│   ├── device-tree/
│   ├── firmware/
│   ├── build/
│   └── validation/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── security/
│   └── acceptance/
└── release/
    ├── manifests/
    ├── sbom/
    └── provenance/
```

The target tree is a logical allocation, not a claim that those directories or implementations already exist. Keep the subsystem under EKTA's existing ownership conventions; avoid a nested repository or duplicated master taxonomy.
